# avanevis/tinyasr

## Resumen

TinyASR es una coleccion de modelos compactos de reconocimiento automatico del habla (ASR) publicados por los creadores de TinyASR (repositorio original `TelegramMessenger/TinyASR`) y redistribuidos aqui en una copia sin modificar por AvaNevis bajo el identificador `avanevis/tinyasr`. El paquete reune 38 modelos de voz, cada uno orientado a uno o varios idiomas, junto con un detector de actividad de voz (Silero VAD) y un identificador de idioma (`tinylid`).

El modelo resuelve la transcripcion local de audio en el procesador (CPU) en Windows, macOS y Linux, sin depender de servicios en la nube. Su relevancia actual radica en que ofrece cobertura multilingual amplia (mas de 80 codigos de idioma) con ficheros de apenas 30-39 MB comprimidos por modelo, lo que facilita el despliegue en equipos de escritorio o entornos con recursos limitados.

Esta ficha describe la copia de AvaNevis, que es byte a byte identica a la publicada por los autores originales en el commit `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239`. La arquitectura concreta, el numero de parametros y la longitud de contexto no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ficheros `.tzf.gz` propietarios del formato TinyASR) |
| Idiomas soportados | mas de 80 codigos: af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh |
| Licencia | Apache 2.0 (modelos de voz y `tinylid`); MIT para Silero VAD y Whisper tiny |
| Formato de pesos | `.tzf.gz` (formato TinyASR comprimido con gzip), `.onnx.gz` (VAD), `.bin.gz` (identificador de idioma) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modelos de voz TinyASR (no se especifica si son transformers, conformer u otra familia). Si se indica que los modelos fueron entrenados principalmente con el dataset YODAS v3 de ESPnet (licencia CC BY 3.0), y que el modelo de uzbeko se desarrollo en colaboracion con kotib.ai.

El componente de deteccion de idioma (`tinylid`) se basa en Whisper tiny de OpenAI (MIT). El detector de actividad de voz es Silero VAD (MIT). Todos los ficheros se distribuyen comprimidos con gzip tal como los publican sus autores, y el paquete incluye un manifiesto de hashes SHA-256 para verificacion de integridad.

## Capacidades

- Reconocimiento automatico del habla en mas de 80 idiomas y variantes, incluyendo agrupaciones multilingues (por ejemplo `en-es-it-pt`, `fr-de`, `bg-sr-hr-bs-sl-mk`, `hi-mr-ur`, `ta-te-kn-ml`, `nl-sv-no-da-is-af`).
- Deteccion de actividad de voz (VAD) mediante Silero VAD para segmentar audio con y sin habla.
- Identificacion automatica del idioma hablado mediante `tinylid`.
- Ejecucion local en CPU en Windows, macOS y Linux, sin dependencia de servicios externos.
- Soporte de un pipeline de Hugging Face etiquetado como `automatic-speech-recognition`.
- Uso de la libreria propia `tinyasr` como interfaz de carga.
- No se documentan capacidades de traduccion, diarizacion de hablantes ni salida con marcas de tiempo.

## Casos de uso

- Transcripcion local de reuniones en escritorio: el modelo procesa el audio en la propia maquina (CPU) usando el VAD para segmentar turnos y el identificador de idioma para enrutar cada segmento al modelo de voz correspondiente, evitando enviar audio confidencial a la nube.
- Subtitulado de videos en varios idiomas: se selecciona el modelo `.tzf.gz` adecuado al idioma detectado por `tinylid` y se generan transcripciones para posterior edicion o traduccion.
- Notas de voz en aplicaciones de mensajeria: integracion del VAD para detectar voz y del modelo ASR para convertir mensajes de audio en texto, con cobertura de decenas de idiomas en un paquete de ~1,4 GB.
- Busqueda por voz en aplicaciones de escritorio: transcripcion en tiempo real sobre CPU para indexar o consultar contenidos hablados sin infraestructura de servidor.
- Accesibilidad y dictado: dictado por voz para usuarios con movilidad reducida en sistemas operativos de escritorio, aprovechando la ejecucion local y el reducido tamano de cada modelo (30-39 MB comprimido).
- Analisis de archivos de audio historicos o de archivo: procesamiento por lotes de grabaciones en distintos idiomas con el VAD para filtrar silencios y `tinylid` para clasificar el idioma antes de transcribir.
- Verificacion de integridad en entornos regulados: el manifiesto SHA-256 permite auditar los ficheros antes de descomprimirlos en despliegues con requisitos de cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con ficheros de 30-39 MB por modelo, es esperable que la inferencia se realice en CPU sin requerir GPU, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion en CPU mediante la libreria `tinyasr` en Windows, macOS y Linux. El componente VAD se distribuye en ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TinyASR (esta copia) | no disponible | no disponible | mas de 80 | Apache 2.0 | `.tzf.gz` |
| Whisper (OpenAI) | no disponible aqui | no disponible aqui | 99 | MIT | safetensors / GGUF / etc. |
| Silero VAD | no disponible | no disponible | no aplica (VAD) | MIT | ONNX |

No se dispone de datos comparativos de rendimiento entre TinyASR y Whisper en la informacion proporcionada. La principal diferencia documentada es el formato y el enfoque local en CPU; el identificador de idioma `tinylid` se basa en Whisper tiny.

## Limitaciones y advertencias

- La arquitectura, el numero de parametros y la longitud de contexto no estan documentados, lo que dificulta estimar el rendimiento real sin mediciones propias.
- La calidad de los modelos es heterogenea entre idiomas: algunos son monolingues y otros cubren solo una o dos lenguas.
- Los ficheros son copias sin modificar; los autores originales no respaldan a AvaNevis. Para nuevas versiones o usos adicionales debe acudirse al repositorio original `TelegramMessenger/TinyASR`.
- La licencia global es Apache 2.0, pero los componentes derivados (Silero VAD y `tinylid` basado en Whisper tiny) tienen licencia MIT; hay que respetar las atribuciones correspondientes.
- El dataset de entrenamiento YODAS v3 esta bajo CC BY 3.0, lo que implica obligaciones de atribucion en productos derivados.
- Riesgo de errores en transcripcion (omisiones, sustituciones, confusion de idiomas particularmente entre lenguas proximas como las eslavas) no cuantificado en la informacion disponible; se recomienda evaluacion propia.
- Sensibilidad al ruido y a acentos no documentada.
- El formato `.tzf.gz` es propio de TinyASR; no existe evidencia de compatibilidad directa con herramientas estandar como llama.cpp o vLLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/avanevis/tinyasr
- Repositorio original en Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio original en GitHub: https://github.com/dkaraush/tinyasr
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Silero VAD: https://github.com/snakers4/silero-vad
- Whisper tiny (OpenAI): https://huggingface.co/openai/whisper-tiny
- Sitio de AvaNevis: https://avanevis.com
- Colaborador del modelo en uzbeko: https://kotib.ai/
