# -*- mode: python ; coding: utf-8 -*-

import sys
import os

block_cipher = None

# customtkinter is used on Windows; on macOS we avoid Tk-based UI.
ctk_path = None


app_name = "TgWsProxy"

a = Analysis(
    [os.path.join(os.path.dirname(SPEC), os.pardir, "windows.py")],
    pathex=[],
    binaries=[],
    datas=[
        # Keep empty by default; avoids bundling Tk UI stack.
    ],
    hiddenimports=[
        # pystray backends and helpers
        "pystray._appindicator",
        "pystray._darwin",
        "pystray._gtk",
        "cryptography.hazmat.primitives.ciphers",
        "cryptography.hazmat.primitives.ciphers.algorithms",
        "cryptography.hazmat.primitives.ciphers.modes",
        "cryptography.hazmat.backends.openssl",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

icon_ico = os.path.join(os.path.dirname(SPEC), os.pardir, "icon.ico")
icon_icns = os.path.join(os.path.dirname(SPEC), os.pardir, "icon.icns")

if os.path.exists(icon_ico):
    a.datas += [("icon.ico", icon_ico, "DATA")]
if os.path.exists(icon_icns):
    a.datas += [("icon.icns", icon_icns, "DATA")]

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name=app_name,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=True,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=icon_icns if os.path.exists(icon_icns) else (icon_ico if os.path.exists(icon_ico) else None),
)

app = BUNDLE(
    exe,
    name=f"{app_name}.app",
    icon=icon_icns if os.path.exists(icon_icns) else (icon_ico if os.path.exists(icon_ico) else None),
    bundle_identifier="com.tgwsproxy.app",
)

