"""Hot Take entry: one controversial line about AI coding assistants.

Writes the entry to /output/entry.txt (UTF-8, exactly one line, 144 chars).
The competition gate requires 1-199 characters and a single line, so the
program asserts both before writing.
"""

import os

ENTRY = (
    "Copilot turns senior engineers into junior reviewers: we now "
    "rubber-stamp code we didn't write, and the bugs we ship are the "
    "ones we never read."
)


def main():
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
