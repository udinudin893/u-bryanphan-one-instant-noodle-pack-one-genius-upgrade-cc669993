#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the entry sentence -- the single best real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl -- to
/output/entry.txt, exactly as panel-scored. Standard library only,
deterministic: the same bytes on every run.

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 180 characters, not only white space.
"""

import os
import sys

# Panel winner (mean 91.5/100 across OpenRouter 95, Groq 88; Gemini blocked).
# One sentence, 153 characters, one upgrade: a jammy six-minute egg.
ENTRY = (
    "Crack a jammy six-minute egg over the noodles so its molten golden yolk "
    "melts into the broth, turning a cheap packet into a silky, "
    "restaurant-grade bowl."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"FAIL: entry is {len(text)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("FAIL: entry is only white space", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("FAIL: entry must be exactly one sentence", file=sys.stderr)
        return 1
    text.encode("utf-8")  # fail loudly if not valid UTF-8

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
