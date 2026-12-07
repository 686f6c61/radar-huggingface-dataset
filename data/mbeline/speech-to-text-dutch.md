# MBeline/Speech-to-text-dutch

## Resumen

MBeline/Speech-to-text-dutch es un repositorio de Hugging Face publicado por el usuario MBeline que, segun la informacion disponible, no contiene un modelo de pesos entrenado, sino un script de Python para transcribir y etiquetar hablantes en entrevistas en neerlandes. El repositorio no incluye pesos, configuracion de modelo ni tarjeta de modelo en el sentido habitual: el contenido del README es un script (`transcribeer_interview.py`) que orquesta herramientas externas.

El script se apoya en WhisperX, que a su vez utiliza los modelos Whisper de OpenAI (por defecto `large-v3`) para la transcripcion, un modelo de alineacion forzada para neerlandes y el pipeline de diarizacion de hablantes de pyannote (`speaker-diarization-3.1` y `segmentation-3.0`). El resultado es un transcript etiquetado con dos nombres fijos, "Matthias" y "Marie", pensado para un caso de uso muy concreto: entrevistas de dos personas en neerlandes.

Por tanto, este repositorio no debe evaluarse como un modelo de IA entrenado por su autor, sino como una utilidad de orquestacion sobre modelos de terceros. No hay informacion sobre arquitectura propia, datos de entrenamiento, licencia ni evaluacion. La relevancia es limitada y practica: sirve como ejemplo de pipeline de transcripcion con diarizacion para neerlandes, pero no aporta un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se publican pesos; el script usa Whisper via WhisperX, por defecto `large-v3`) |
| Parametros totales | No disponible (depende del modelo Whisper elegido; `large-v3` tiene 1,55 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa audio en ventanas de 30 segundos) |
| Tipos de cuantizacion | No disponible en el repositorio; el script usa `float16` en CUDA e `int8` en CPU |
| Idiomas soportados | Neerlandes (`language="nl"` fijado en el script) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene un script `.py`, no pesos) |

## Arquitectura y entrenamiento

El repositorio no define ni entrena ninguna arquitectura propia. El script encadena cuatro etapas sobre modelos de terceros: (1) transcripcion con WhisperX cargando un modelo Whisper (por defecto `large-v3`) con `language="nl"` y `batch_size` de 16 en GPU o 4 en CPU; (2) alineacion a nivel de palabra con `whisperx.load_align_model(language_code="nl")`; (3) diarizacion de hablantes con `whisperx.diarize.DiarizationPipeline` (pyannote) forzando `min_speakers=2` y `max_speakers=2`; y (4) asignacion de hablantes a palabras con `whisperx.assign_word_speakers` y formateo del transcript.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion tipo RLHF o DPO, porque el autor no entrena ningun modelo. La unica logica propia es la asignacion de etiquetas: el primer hablante detectado se etiqueta como "Matthias" y el segundo como "Marie", con una opcion `--swap` para invertirlos. El script requiere Python 3.10 o superior, `ffmpeg`, el paquete `whisperx` y un token de Hugging Face con acceso aceptado a los repositorios de pyannote.

## Capacidades

- Transcripcion de audio en neerlandes a texto mediante Whisper (por defecto `large-v3`).
- Alineacion temporal a nivel de palabra para neerlandes.
- Diarizacion de hablantes limitada a exactamente dos hablantes.
- Etiquetado fijo de hablantes como "Matthias" y "Marie", con opcion de intercambio.
- Salida en un fichero de texto plano con formato `Nombre: texto` separado por lineas en blanco.
- Seleccion del modelo Whisper mediante el argumento `--model` (`large-v3` por defecto, `medium` como alternativa mas rapida).
- Ejecucion en GPU CUDA con `float16` o en CPU con `int8`.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento; es una utilidad de transcripcion.

## Casos de uso

- Transcripcion de entrevistas periodisticas en neerlandes: el script esta disenado explicitamente para entrevistas de dos personas, con etiquetado de entrevistador y entrevistada, lo que agiliza la publicacion de transcripciones.
- Generacion de subtitulos con marcas de hablante: la alineacion a nivel de palabra permite obtener marcas temporales utiles para subtitulado, aunque el script no exporta SRT de forma nativa.
- Investigacion cualitativa: transcripcion de entrevistas semiestructuradas en neerlandes para analisis posterior, con separacion clara de turnos de palabra.
- Archivado y busqueda de contenido audiovisual: convertir grabaciones en neerlandes a texto indexable para busqueda interna.
- Prototipado rapido de pipelines ASR con diarizacion: sirve como referencia de codigo para integrar WhisperX y pyannote en un flujo de cuatro etapas.
- Docencia y demostraciones: ejemplo minimo de uso de WhisperX con un idioma no ingles y diarizacion de dos hablantes.
- Verificacion manual de transcripciones: el transcript etiquetado facilita la revision humana de entrevistas con dos interlocutores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluacion de WER, DER ni metricas de latencia, y no aporta pesos propios que puedan evaluarse de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Como referencia, Whisper `large-v3` en `float16` requiere del orden de 10 GB de VRAM; el modelo `medium` reduce el requisito aproximadamente a la mitad. La diarizacion de pyannote anade consumo adicional de memoria.
- GPU recomendadas: no especificadas por el autor. Para `large-v3` en `float16` se recomienda una GPU con al menos 10-12 GB de VRAM (RTX 3080/4080/4090, A100, H100). En CPU el script funciona con `int8`, con latencia mucho mayor.
- GPU de consumo: si cabe en GPUs de consumo con suficiente VRAM (RTX 3090, 4090); en GPUs con 8 GB o menos conviene usar `medium` o cuantizacion `int8`.
- Opciones de despliegue: el script usa WhisperX directamente; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este flujo.
- Latencia y throughput: no disponibles. El script usa `batch_size=16` en CUDA y 4 en CPU, pero no publica tiempos medidos.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo propio comparable; su funcionalidad depende de Whisper (`large-v3`), WhisperX y pyannote, cuyas comparativas deben consultarse en sus respectivas fichas y publicaciones.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es un script de orquestacion. No debe citarse como un modelo entrenado por MBeline.
- La diarizacion esta forzada a exactamente dos hablantes (`min_speakers=2`, `max_speakers=2`); fallara o producira etiquetas incorrectas con mas o menos participantes.
- Las etiquetas "Matthias" y "Marie" son fijas y heuristica la asignacion (primer hablante detectado = Matthias); requiere revision manual y posible uso de `--swap`.
- Solo soporta neerlandes (`language="nl"` fijado); no es multilingue.
- Requiere aceptar los terminos de pyannote en Hugging Face y disponer de un token de lectura; sin ello la diarizacion no funciona.
- Depende de `whisperx`, `ffmpeg` y Python 3.10+, con posibles roturas por cambios de API en dependencias externas.
- Licencia no disponible: no puede confirmarse el uso comercial del repositorio ni de los modelos de terceros que invoca (Whisper, pyannote), cuyas licencias deben verificarse por separado.
- Riesgo de alucinacion y errores de transcripcion inherente a Whisper, especialmente con audio ruidoso, acentos marcados o solapamiento de hablantes.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad para este pipeline concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MBeline/Speech-to-text-dutch
- WhisperX (repositorio): https://github.com/m-bain/whisperX
- pyannote speaker-diarization-3.1: https://huggingface.co/pyannote/speaker-diarization-3.1
- pyannote segmentation-3.0: https://huggingface.co/pyannote/segmentation-3.0
- Whisper (OpenAI): https://github.com/openai/whisper
- Referencia sobre entrenamiento ASR para neerlandes con Corpus Gesproken: enlace no verificable en la busqueda web proporcionada
