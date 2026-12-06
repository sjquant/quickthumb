import os
import tempfile
from collections.abc import Generator
from contextlib import contextmanager


@contextmanager
def isolated_filesystem() -> Generator[str, None, None]:
    """Run the block inside a fresh temporary working directory."""
    previous = os.getcwd()
    with tempfile.TemporaryDirectory() as directory:
        os.chdir(directory)
        try:
            yield directory
        finally:
            os.chdir(previous)
