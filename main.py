#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one line to /output/entry.txt: a specific end-of-the-world date
plus a short funny reason. Standard library only, fully deterministic.
"""

import os
import sys

ENTRY = (
    "1 January 2030: the world ends because Earth fails its "
    "4.5-billion-year performance review, and HR makes its last day "
    "New Year's Day."
)


def main() -> int:
    # Gate: the scorer requires UTF-8 text of 1 to 200 characters,
    # not only white space, in a single line.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip() or "\n" in ENTRY:
        print("entry fails the gate: must be 1-200 chars, one line",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
