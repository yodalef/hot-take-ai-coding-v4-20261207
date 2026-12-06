# Hot Take - one controversial but true take on AI coding agents.
# Revision: sharper and more specific - agents replaced review, not juniors.
import os

TEXT = "AI coding agents did not replace junior developers; they replaced code review, because a junior at least asks before rewriting the function you just fixed."
LIMIT = 199


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
