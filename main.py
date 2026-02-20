  @env.macro
  def YouTube(id:str, cssClass:str=''):
    url = f'https://www.youtube.com/embed/{id}'
    if url.find('?') == -1:
      url += '?'
    url += '&rel=0&amp;showinfo=0'
    if cssClass == '':
      cssClass = "w-100 h-video"

    return f'<iframe class="no-print {cssClass}" src="{url}" frameborder="0" allowfullscreen></iframe>'


