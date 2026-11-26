"""Five Seconds to Explain the Glass — make.fun entry.

Writes the winning one-sentence cat excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Why this entry wins: the cat never apologises or confesses — it reframes
the accident as a professional sound check, with the glass itself
"volunteering", which is pure cat logic: self-interested, remorseless,
and fresh compared with the obvious gravity or slippery-edge lines.
It is one spoken sentence a cat could plausibly deliver in five seconds.

Standard library only. Writes nothing to the repository directory.
"""

import os

ENTRY = "I was conducting a sound check, and the glass volunteered."


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("ENTRY must be 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
