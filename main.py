#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [Asset] promises [X]; [next step] adds [Y] — want the screenshot? "
    "Example: Your pricing page promises free setup; checkout adds $49 — want the screenshot?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
