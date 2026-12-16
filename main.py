"""Entry for make.fun's "2 A.M. Bank Text: One Liner" bounty.

Writes one funny one-line text from a bank account to its owner
after a 2 a.m. impulse buy, then prints the same line to stdout.
"""

import os
import re

ENTRY = "Your $47.99 2 a.m. heated blanket dropped me to $12.04, so I've frozen your card until sunrise \u2014 the blanket can keep you warm now."


def validate(entry):
    """Gate check: 1-179 chars, not all whitespace, exactly one sentence."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 179:
        raise ValueError(f"entry must be 1-179 chars, got {len(entry)}")
    stripped = entry.strip()
    if not stripped.endswith("."):
        raise ValueError("entry must end with a period")
    # One sentence: no sentence break inside. A break is a period followed
    # by a space and a capital letter; periods in "$47.99" and "a.m." do
    # not qualify, so they never trip this check.
    body = stripped[:-1]
    if re.search(r"\.\s+[A-Z]", body) or "!" in body or "?" in body:
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
