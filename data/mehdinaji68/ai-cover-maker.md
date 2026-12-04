# mehdinaji68/AI-Cover-Maker

## Resumen

AI Cover Maker es una aplicacion de conversion de voz y creacion de versiones musicales (AI covers) empaquetada como repositorio de Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional entrenado por el autor: es un pipeline de audio-to-audio que orquesta varias herramientas de codigo abierto. El autor del repositorio es mehdinaji68, aunque el proyecto original procede de Eddycrack864 (AI HUB) y se distribuye bajo licencia MIT.

El flujo de trabajo es el siguiente: primero se separa la cancion en pistas (voz e instrumental) usando python-audio-separator con modelos UVR (Roformer, MDX23C, MDX-NET, VR Arch); despues se convierte la voz con RVC mediante Applio (variantes rmvpe, fcpe, crepe, swift); finalmente se vuelve a mezclar todo. El resultado es una version de la cancion con la voz de otro cantante o personaje.

Es relevante para desarrolladores de audio porque ofrece una interfaz Gradio unificada, cacheo por etapa, soporte de lotes, descarga de canciones via yt_dlp y despliegue en Windows, Linux y Google Colab. El repositorio ocupa 8,8 GB, lo que refleja el peso de los pesos de separacion y de los modelos RVC incluidos o descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de audio-to-audio: separacion de fuentes (UVR) + conversion de voz RVC (Applio) + mezcla |
| Parametros totales | no disponible (depende de los modelos UVR y RVC cargados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la interfaz UI soporta 19 idiomas; el audio es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos RVC y UVR gestionados por las dependencias) |

## Arquitectura y entrenamiento

El sistema no entrena un modelo propio. Es un orquestador de dos etapas: separacion de fuentes con modelos UVR (arquitecturas Roformer, MDX23C, MDX-NET y VR Arch) y conversion de voz con RVC sobre Applio. RVC (Retrieval-based Voice Conversion) emplea un encoder de contenido, un extractor de pitch (rmvpe, fcpe, crepe o swift) y un decoder que sintetiza la voz objetivo; el indice de caracteristicas permite recuperar timbres similares del conjunto de entrenamiento del modelo de voz concreto.

Cada etapa esta cacheada, de modo que cambiar de voz, de efecto o de mezcla solo recalcula lo que ha cambiado. La separacion admite desreverberacion, de-eco y denoising, y el pipeline permite convertir coros con una segunda voz o conservarlos. No se documentan en la informacion disponible ni el volumen de datos de entrenamiento ni si hubo ajuste fino con RLHF/DPO, ya que los modelos subyacentes se importan de terceros.

## Capacidades

- Separacion de voz e instrumental con modelos UVR seleccionables y presets Fast, Balanced y Best quality.
- Separacion de voz principal y coros, con desreverberacion, de-eco y denoising.
- Conversion de voz (audio-to-audio) con RVC: pitch automatico, autotune, formant shifting, protect, indice y embedders personalizados.
- Cambio de tonalidad de la cancion completa manteniendo el tempo.
- Efectos vocales (high-pass, compresor, reverb) y mezcla que evita clipping.
- Conversion de coros con una segunda voz o conservacion de los originales.
- Cacheo por etapa para experimentar con voces, efectos y mezclas sin recalcular todo.
- Carga de modelos de voz por enlace (Hugging Face, Google Drive, enlaces directos) o subida manual.
- Descarga de canciones desde cualquier sitio soportado por yt_dlp.
- Procesamiento por lotes de varias canciones.
- Interfaz Gradio con soporte de 19 idiomas, temas y guardado de ajustes.
- Despliegue en Windows, Linux y Google Colab.

## Casos de uso

- Creacion de AI covers musicales: el usuario introduce una cancion (archivo o enlace) y una voz RVC, y el pipeline separa, convierte y mezcla en un solo flujo. Adecuado porque automatiza las tres etapas con cacheo.
- Produccion musical y remixes: el guardado de cada stem en su propia carpeta permite reutilizar voces e instrumentales en un DAW para remezclas posteriores.
- Karaoke y versiones instrumentales: la separacion vocal/instrumental con modelos Roformer o MDX23C genera pistas instrumentales limpias sin necesidad de masters originales.
- Doblaje y locucion creativa: la conversion RVC con control de pitch y formant permite adaptar una locucion a otro timbre manteniendo el contenido linguistico.
- Investigacion en conversion de voz: la posibilidad de cambiar extractores de pitch (rmvpe, fcpe, crepe, swift), indices y embedders facilita experimentos comparativos reproducibles.
- Prototipado rapido en Colab: para equipos sin GPU local, el notebook de Colab permite probar el pipeline completo sin instalacion.
- Automatizacion por lotes: el modo batch procesa catalogos de canciones de forma desatendida, util para creadores de contenido que publican volumenes altos de covers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA GTX 10 series o superior con CUDA 12.8; la CPU funciona pero con latencia muy alta.
- Espacio en disco: aproximadamente 15 GB (el repositorio ocupa 8,8 GB y las dependencias y modelos adicionales suman el resto).
- VRAM estimada: no disponible de forma explicita; depende del modelo UVR y del modelo RVC cargados simultaneamente.
- Cabe en GPU de consumo: si, segun el requisito declarado de GTX 10 series o superior.
- Opciones de despliegue: aplicacion Gradio local (Windows/Linux), scripts de instalacion y ejecucion, y Google Colab. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles; el autor solo advierte que en CPU sera muy lento.

## Comparativa con modelos similares

| Proyecto | Tipo | Separacion | Conversion de voz | Interfaz | Licencia |
|---|---|---|---|---|---|
| AI Cover Maker (este repo) | Pipeline orquestado | UVR (Roformer, MDX23C, MDX-NET, VR Arch) | RVC via Applio | Gradio, 19 idiomas, Colab | MIT |
| RVC AI Cover Maker UI (predecesor) | Pipeline orquestado | UVR5 UI | RVC | Gradio | MIT |
| Applio | Framework RVC | No integrada | RVC | Gradio | MIT |
| python-audio-separator | Herramienta de separacion | UVR | No | CLI/API | MIT |

## Limitaciones y advertencias

- No es un modelo fundacional ni un LLM: no genera texto, codigo ni razonamiento; cualquier evaluacion debe centrarse en calidad de audio.
- El rendimiento depende por completo de los modelos UVR y RVC de terceros cargados; el repositorio no aporta pesos propios entrenados por el autor.
- La calidad de la conversion depende del modelo de voz RVC concreto y de su dataset de entrenamiento; no se documentan sesgos ni metricas objetivas.
- Riesgo de artefactos y alucinaciones auditivas (tonos irreales, perdida de prosodia) en voces fuera de dominio.
- Requiere GPU NVIDIA para uso practico; en CPU la latencia es prohibitiva.
- Dependencia de yt_dlp para descargar canciones: el uso debe respetar derechos de autor y las condiciones de las plataformas.
- La licencia MIT cubre el codigo del pipeline, pero no necesariamente los modelos UVR/RVC descargados, cuyas licencias deben verificarse por separado.
- No se especifican idiomas de audio soportados; el soporte de 19 idiomas se refiere solo a la interfaz.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/mehdinaji68/AI-Cover-Maker
- Repositorio original: https://github.com/Eddycrack864/AI-Cover-Maker
- Documentacion: https://github.com/Eddycrack864/AI-Cover-Maker/blob/main/info/docs.md
- Solucion de problemas: https://github.com/Eddycrack864/AI-Cover-Maker/blob/main/info/troubleshooting.md
- Notebook de Colab: https://colab.research.google.com/github/Eddycrack864/AI-Cover-Maker/blob/main/AI_Cover_Maker_Colab.ipynb
- Releases: https://github.com/Eddycrack864/AI-Cover-Maker/releases
- Predecesor RVC AI Cover Maker UI: https://github.com/Eddycrack864/RVC-AI-Cover-Maker-UI
- UVR5 UI: https://github.com/Eddycrack864/UVR5-UI
- python-audio-separator: https://github.com/nomadkaraoke/python-audio-separator
- Applio: https://github.com/IAHispano/Applio
- yt_dlp: https://github.com/yt-dlp/yt-dlp
- Sitios soportados por yt_dlp: https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md
- Comunidad Discord AI HUB: https://discord.gg/aihub
