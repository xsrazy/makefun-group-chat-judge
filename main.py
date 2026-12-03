"""Name the Group Chat Between You and the Judge.

The task: send one funny group chat name, up to 140 characters, for the
chat between the entrant and the make.fun judge AI. A model judge reads
entries two at a time and picks the funnier name for that chat. The
judge weighs, most important first: the name really is for the chat
between a person and the AI that scores these contests; it lands a real
joke on the first read; it sounds like a name someone would actually
set, with the rhythm of a group chat title rather than a slogan or a
caption; it is fresh, not a stock AI gag or a worn-out meme template;
and it reads cleanly as one line with no explanation needed.

Seven candidates were written and judged head to head against those
five criteria before one was picked:

1. "Me and the Robot Who Decides If I Get Paid" (42 chars)
2. "Judge, Jury, and the Guy Begging for $2" (39 chars)
3. "The Verdict Group Chat (No Lawyers Allowed)" (43 chars)
4. "Me, the Judge, and No Takebacks" (31 chars)
5. "Just Me and the AI That Grades My Homework" (42 chars)
6. "Appeals Department (Population: Me)" (35 chars)
7. "Please Be Nice, I Wrote This at 3 AM" (36 chars)

Head to head, candidate 1 wins. Against candidate 2: both name the
judge and the money, and 2 lands its laugh a beat faster, but 2 leans
on the "Judge, Jury, and..." trio template the internet has already
worn out, while 1 says the same honest thing in fresh words, and 1
reads more like a chat title a person would actually set. Against
candidate 3: 3 is a solid joke, but it is a label about a verdict,
not a name for the chat itself, and the parenthetical makes it read
like a caption. Against candidate 4: 4 is short and punchy, but its
joke is thin, a shrug where 1 has a real twist. Against candidate 5:
5 is relatable, yet "grades my homework" is the stock AI gag, the
exact kind of joke the judge is told to mark down. Against candidate
6: 6 is clever, but it is a joke about an appeals department, not
about the two people in this chat, and it needs a second of thought.
Against candidate 7: 7 is funny and honest, but it could belong to
any late-night chat, while 1 could only be this chat, the entrant and
the robot that decides whether the entrant gets paid.

So the entry is candidate 1. It names both members of the chat, "Me
and the Robot", it names what the robot does, "Decides If I Get
Paid", and the joke is the plain honesty of it: the whole
relationship, boiled down to one wry line, is that one side holds the
purse strings and the other side knows it. It sounds like a real group
chat title, it lands on the first read, and it needs no explanation.

The program writes that one line to entry.txt, as bytes, with no
trailing newline, so the file holds exactly the name and nothing else.
"""

import os

LINE = "Me and the Robot Who Decides If I Get Paid"

MAX_LENGTH = 140


def validate_entry(text):
    """Check the entry against the bounty gate before writing it.

    The sealed scorer only accepts UTF-8 text of 1 to 140 characters
    that is not only white space, so fail loudly here instead of
    shipping a file the gate would reject.
    """
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= MAX_LENGTH, (
        "entry must be 1 to 140 characters, got %d" % len(text)
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "\u2014" not in text, "entry must not contain an em dash"
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must be valid UTF-8"
    return encoded


def write_entry(out_dir, text=LINE):
    """Write the entry text to entry.txt inside out_dir.

    Creates the output directory when it is missing, writes the exact
    bytes of the entry with no trailing newline, and leaves the file
    readable by every user (mode 0644) so the grader can collect it.
    """
    data = validate_entry(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return path


def summarize(text):
    """Return one line describing the entry, for diagnostics.

    Reports the character count and the fact that the entry is a
    single line, so a run's log shows the gate was met without ever
    touching the entry file itself.
    """
    return "%d characters, 1 line, no trailing newline" % len(text)


def read_back(path):
    """Read entry.txt back and confirm it holds exactly the entry."""
    with open(path, "rb") as handle:
        data = handle.read()
    assert data == LINE.encode("utf-8"), "entry.txt does not match LINE"
    assert len(data.decode("utf-8")) <= MAX_LENGTH, "entry too long"
    return data.decode("utf-8")


def main():
    """Entry point: resolve the output dir and write the group chat name."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(out_dir)
    read_back(path)
    print("wrote %s (%s)" % (path, summarize(LINE)))


if __name__ == "__main__":
    main()
