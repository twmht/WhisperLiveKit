import os as _os


if _os.environ.get("WLKIT_WHISPER_BACKEND") == "custom":
    import sys as _sys
    import importlib as _importlib
    import pkgutil as _pkgutil

    try:
        from whisperlivekit import whisper as _bundled

        _allowed = {_info.name for _info in _pkgutil.iter_modules(_bundled.__path__) if not _info.name.startswith("_")}

        _custom = _importlib.import_module("whisperlivekit_whisper")  # ← 改
        _sys.modules["whisperlivekit.whisper"] = _custom

        import whisperlivekit as _wlk_pkg

        _wlk_pkg.whisper = _custom

        for _info in _pkgutil.iter_modules(_custom.__path__):
            if _info.name.startswith("_") or _info.name not in _allowed:
                continue
            _sub = _importlib.import_module(f"whisperlivekit_whisper.{_info.name}")  # ← 改
            _sys.modules[f"whisperlivekit.whisper.{_info.name}"] = _sub

            if _info.ispkg:
                for _sub_info in _pkgutil.iter_modules(_sub.__path__):
                    if _sub_info.name.startswith("_"):
                        continue
                    _sub2 = _importlib.import_module(
                        f"whisperlivekit_whisper.{_info.name}.{_sub_info.name}"  # ← 改
                    )
                    _sys.modules[f"whisperlivekit.whisper.{_info.name}.{_sub_info.name}"] = _sub2
    except ImportError:
        pass

from .audio_processor import AudioProcessor
from .config import WhisperLiveKitConfig
from .core import TranscriptionEngine
from .parse_args import parse_args
from .test_client import TranscriptionResult, transcribe_audio
from .test_harness import TestHarness, TestState
from .web.web_interface import get_inline_ui_html, get_web_interface_html

__all__ = [
    "WhisperLiveKitConfig",
    "TranscriptionEngine",
    "AudioProcessor",
    "parse_args",
    "transcribe_audio",
    "TranscriptionResult",
    "TestHarness",
    "TestState",
    "get_web_interface_html",
    "get_inline_ui_html",
]
