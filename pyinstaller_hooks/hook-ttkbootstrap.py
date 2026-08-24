from PyInstaller.utils.hooks import collect_data_files


# ttkbootstrap reads the bootstrap icon font, the element images and the glyph
# metadata out of ``ttkbootstrap/assets`` while building a theme. None of it is
# importable code, so PyInstaller does not pick it up on its own.
datas = collect_data_files("ttkbootstrap")
