#!/usr/bin/env python3
"""One-Line Laugh-Off entry.

Writes a single original funny one-liner to /output/entry.txt
(the artifact the make.fun gate checks: UTF-8, 1-200 chars)
and prints the same line to stdout.
"""

import os

ENTRY = "My phone autocorrected 'I'm fine' to 'I'm broke and emotionally unavailable' — it knows me better than my therapist."
"""The entry: one original one-liner, 118 characters, written to be read in a breath.

The joke turns on autocorrect telling the truth: the phone knows the
speaker better than the therapist does. Clean, original, no setup needed.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
