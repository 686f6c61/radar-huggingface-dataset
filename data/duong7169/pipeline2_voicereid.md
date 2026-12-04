# duong7169/pipeline2_voicereid

## Resumen

`duong7169/pipeline2_voicereid` no es un modelo de lenguaje, sino un pipeline de recoleccion y anotacion automatica de datos de voz en vietnamita, empaquetado en un repositorio de Hugging Face de 0,3 GB. Su funcion es descargar audio de videos de YouTube con conversaciones, segmentarlo, agrupar los fragmentos por hablante y exportar clips WAV de 5 a 15 segundos con un identificador de hablante en la carpeta `data/groundtruth/`. El objetivo declarado es construir un dataset de referencia (ground truth) para tareas de reconocimiento de hablante (speaker re-identification) en vietnamita.

El sistema esta disenado para ejecutarse exclusivamente en CPU: procesa cada video en unos 3 minutos sobre una CPU de 8 nucleos y utiliza componentes ONNX (entre ellos `sherpa-onnx`) para la deteccion de actividad de voz (VAD), la segmentacion y la extraccion de embeddings de hablante. Incluye un filtro de voces sinteticas (IA) basado en similitud coseno con un umbral configurable de 0,55, y aplica una politica conservadora: solo escribe un hablante si acumula al menos 10 clips que superan el control de calidad, con un maximo de 50 clips por hablante.

La relevancia de este repositorio es practica: automatiza la creacion de corpus de voz etiquetados por hablante, una tarea habitualmente manual y costosa, para un idioma con pocos recursos como el vietnamita. No obstante, el proyecto esta en una fase muy inicial (0 descargas, 0 likes, licencia no declarada) y presenta limitaciones explicitas de validacion: los scripts solo se han probado en Windows, no se verifica el idioma a partir del audio y el control de calidad es automatico, por lo que el autor recomienda escuchar los clips antes de usarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de procesamiento de audio (VAD + segmentacion + embeddings de hablante sobre ONNX); no es un modelo generativo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa fragmentos de audio de 1000 s por video por defecto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX en el directorio `models/`) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (modelos incluidos en `models/`); clips de salida en WAV 16 kHz mono |
| Tamano del repositorio | 0,3 GB |
| Entorno de ejecucion | Python 3.12, torch 2.15.0 y torchaudio 2.11.1 (build CPU), `sherpa-onnx==1.10.46` |
| Dependencias externas | ffmpeg, yt-dlp (descarga de YouTube) |

## Arquitectura y entrenamiento

El repositorio implementa una cadena de procesamiento por etapas documentada en `DESIGN.md`: busqueda y filtrado de metadatos de videos, descarga de un tramo de 1000 segundos, deteccion de actividad de voz y segmentacion, agrupamiento (clustering) de fragmentos por similitud de voz, corte de clips, puntuacion de calidad y filtrado de voces sinteticas antes de escribir en `data/groundtruth/`. La agrupacion se apoya en embeddings de hablante calculados con modelos ONNX incluidos en el propio repositorio, de modo que no es necesario descargar pesos adicionales.

No se proporciona informacion sobre el entrenamiento de los modelos subyacentes (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que el pipeline reutiliza modelos preentrenados de terceros en formato ONNX. La innovacion principal es de ingenieria: un flujo reproducible en CPU con scripts (`setup.sh`, `get_video.sh`, `process.sh`, `run.sh`), configuracion centralizada en `config.yaml` y registro detallado en `logs/`. El filtro de voces IA compara cada clip contra vectores de referencia almacenados en `data/AI/vectors/` y descarta los que superan el umbral de coseno de 0,55. Cada identificador `y-spkXXXX` es especifico de un video: el pipeline no fusiona hablantes entre videos distintos.

## Capacidades

- Descarga automatizada de audio desde YouTube a partir de busquedas por consulta, canal o URL directa.
- Deteccion de actividad de voz (VAD) y segmentacion en clips de 5 a 15 segundos con un unico hablante por clip.
- Agrupamiento de fragmentos por identidad de voz mediante embeddings de hablante.
- Puntuacion automatica de calidad de los clips y descarte de los que no superan el umbral.
- Filtrado de voces sinteticas (IA) por similitud coseno contra un banco de vectores de referencia.
- Exportacion de clips WAV a 16 kHz mono con `metadata.json` por hablante.
- Ejecucion completa en CPU, sin GPU.
- Reanudacion parcial: los videos ya descargados se registran en `data/downloaded.csv` y no se vuelven a bajar.
- Soporte de configuracion por linea de comandos (`--set clave=valor`) y de procesamiento por lotes.

## Casos de uso

- Creacion de corpus de reconocimiento de hablante en vietnamita: el pipeline genera carpetas `y-spkXXXX` con clips etiquetados por hablante dentro de cada video, listas para entrenar o evaluar modelos de speaker verification.
- Diarizacion de reuniones y podcasts: a partir de una URL de YouTube con una conversacion, se obtienen segmentos atribuidos a cada participante, utiles para validar sistemas de diarizacion.
- Aumento de datos para TTS y clonacion de voz: los clips de 5 a 15 segundos con calidad verificada y hablante identificado sirven como material de referencia para sintesis de voz en vietnamita.
- Construccion de datasets libres de voces sinteticas: el filtro de IA con umbral 0,55 permite excluir narraciones generadas y reducir la contaminacion del corpus.
- Investigacion en procesamiento de habla con recursos limitados: el repositorio ofrece un flujo reproducible en CPU para generar datos de un idioma con escasez de corpus publicos.
- Evaluacion de pipelines de calidad de audio: los registros en `logs/videos/<video>.json` documentan el numero de hablantes, clips y motivos de descarte, lo que permite auditar y ajustar umbrales.
- Prototipado rapido sin infraestructura GPU: con 3 minutos por video en una CPU de 8 nucleos, es viable procesar lotes pequenos en un portatil o en un servidor modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia un archivo `BENCHMARK.md` con resultados de evaluacion, pero su contenido no se ha proporcionado. Tampoco se incluyen cifras de WER, EER ni metricas de clustering. El unico dato de rendimiento disponible es el tiempo de ejecucion: aproximadamente 3 minutos por video en una CPU de 8 nucleos, segun `PIPELINE_TIMING.md`.

## Requisitos de hardware

- VRAM: no aplica; el pipeline esta disenado para ejecutarse en CPU.
- CPU: se ha validado en una CPU de 8 nucleos con un tiempo de unos 3 minutos por video.
- GPU: no necesaria; las dependencias de PyTorch se instalan desde el indice de wheels de CPU (`--index-url https://download.pytorch.org/whl/cpu`).
- RAM y disco: no disponibles de forma explicita; cada video descargado ocupa unos 32 MB en `data/input/`, y el repositorio completo pesa 0,3 GB.
- Almacenamiento: los clips WAV de salida se acumulan en `data/groundtruth/`; conviene planificar espacio segun el volumen de videos.
- Despliegue: scripts de shell (`setup.sh`, `get_video.sh`, `process.sh`, `run.sh`) sobre Python 3.12 con entorno virtual; requiere ffmpeg y `sherpa-onnx==1.10.46`.
- Latencia y throughput: aproximadamente 3 minutos por video de 1000 segundos en CPU de 8 nucleos; no se dispone de datos de throughput para otras configuraciones.

## Comparativa con modelos similares

| Proyecto | Tipo | Idioma | Ejecucion | Licencia | Estado |
|---|---|---|---|---|---|
| `duong7169/pipeline2_voicereid` | Pipeline de recoleccion y etiquetado de voz | Vietnamita | CPU | no disponible | 0 descargas, validado solo en Windows |
| pyannote.audio | Toolkit de diarizacion y segmentacion | Multilingue | GPU recomendada | Licencia propia con restricciones | Proyecto consolidado |
| NeMo (NVIDIA) | Toolkit de ASR y diarizacion | Multilingue | GPU | Apache 2.0 | Proyecto consolidado |
| SpeechBrain | Toolkit de reconocimiento de hablante | Multilingue | CPU/GPU | Apache 2.0 | Proyecto consolidado |

La comparacion es orientativa: los tres proyectos alternativos son toolkits de investigacion con modelos y documentacion publicos, mientras que este repositorio es un pipeline de recoleccion de datos especifico para vietnamita y sin licencia declarada. No se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide determinar si el uso comercial es posible; debe consultarse con el autor antes de cualquier despliegue en produccion.
- El control de calidad de los clips es automatico: el propio autor advierte que hay que escuchar las muestras antes de usarlas.
- No se verifica el idioma a partir del audio; el filtrado linguistico depende de los metadatos y de las busquedas.
- El filtro de voces IA solo detecta las voces presentes en `data/AI/vectors/` o declaradas en los metadatos del video; otras voces sinteticas pueden colarse.
- Los scripts solo se han probado en Windows; Linux y macOS no han sido validados por el autor.
- Cada identificador de hablante es valido unicamente dentro de un video; no hay reidentificacion entre videos distintos.
- El audio procede de videos de YouTube de terceros: existe riesgo de infraccion de derechos de autor si se redistribuye, y el autor recomienda verificar la licencia antes de compartir.
- El acceso a YouTube puede bloquearse (comprobacion anti-bot, errores 429) y requiere esperas o cookies en `data/youtube_cookies.txt`.
- El proyecto tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso o mantenimiento por parte de la comunidad.
- No se dispone de informacion sobre sesgos de los modelos de embeddings subyacentes ni sobre su comportamiento con acentos o registros regionales del vietnamita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/duong7169/pipeline2_voicereid
- Dataset de salida referenciado: `groundtruth_voicereid2` (repositorio de Hugging Face del mismo autor; URL no proporcionada en la informacion disponible)
- Documentacion interna del repositorio: `DESIGN.md`, `BENCHMARK.md`, `STATE.md`, `PIPELINE_TIMING.md` (contenido no disponible)
- `sherpa-onnx`: https://github.com/k2-fsa/sherpa-onnx
- PyTorch (wheels de CPU): https://download.pytorch.org/whl/cpu
- ffmpeg: https://ffmpeg.org
