#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single Yelp-style review line, in the wallet's own tired
first-person voice, to /output/entry.txt.

The review: a worn leather wallet rates its owner one star for paying
$14.99 a month for a gym he last visited in spring, then blaming the
wallet for being empty. The wallet was in his pocket the whole time --
it has the receipts, literally.

Deterministic: the same line is written on every run. Stdlib only.
"""

import os
import sys

REVIEW = (
    "\u2605 One star. My owner pays $14.99 a month for a gym he last "
    "visited in spring, then blames me for being empty. I live in his "
    "pocket. I have the receipts. Literally."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = REVIEW
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-199")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
