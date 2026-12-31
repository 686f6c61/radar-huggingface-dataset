# galinilin/tinyasr-en-es-it-pt-transformers

## Resumen

TinyASR en-es-it-pt-transformers es una conversión no oficial del paquete multilingüe `en-es-it-pt` de TinyASR, un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo de TinyASR (repositorio `dkaraush/tinyasr`) y publicado en Hugging Face bajo la cuenta `TelegramMessenger/TinyASR`. La conversión la mantiene el usuario `galinilin` y permite cargar el modelo directamente con la librería Transformers de Hugging Face mediante `AutoModelForRNNT` y `AutoProcessor`, sin depender de la librería propietaria de los autores.

El modelo transcribe voz a texto con puntuación y mayúsculas en cuatro idiomas (inglés, español, italiano y portugués) y cuenta con 61,7 millones de parámetros, lo que lo sitúa en la categoría de modelos ASR compactos aptos para dispositivos con recursos limitados. Su arquitectura es un transducer RNNT con encoder Zipformer, y los pesos incluidos son los originales en float32 (no las versiones INT4 que distribuye la librería oficial).

Es relevante ahora porque ofrece una alternativa ligera, con licencia Apache 2.0 y pesos abiertos, para transcripción multilingüe embebida, y porque su conversión a Transformers facilita la integración en pipelines estándar de Python. La model card reporta transcripciones idénticas token a token a las de la implementación original en 350 clips de FLEURS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transducer RNNT con encoder Zipformer |
| Parámetros totales | 61.705.126 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (probado en clips de hasta 32 segundos) |
| Tipos de cuantización | Evaluado solo en float32; los autores originales distribuyen INT4 en su librería |
| Idiomas soportados | Inglés (en), español (es), italiano (it), portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (247 MB en float32) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automático del habla de tipo transducer (RNNT) cuyo encoder es un Zipformer, componente procedente de icefall (Xiaomi Corp., paper arXiv:2310.11230). El decodificador aplica búsqueda voraz (greedy search) en la conversión a Transformers; la librería original de los autores añade búsqueda por haz (beam search) y detección de actividad de voz.

Los pesos son los originales de entrenamiento en float32, distintos de las versiones INT4 que publican los autores. Según la model card, el entrenamiento se realizó principalmente sobre YODAS v3 (ESPnet), un corpus de audio de YouTube bajo licencias Creative Commons. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto con puntuación y mayúsculas automáticas.
- Soporte multilingüe para inglés, español, italiano y portugués; el idioma debe seleccionarse manualmente (el modelo no lo detecta).
- Procesamiento por lotes de varios audios con un idioma común o con una lista de idiomas por audio.
- Entrada de audio a 16 kHz; probado con clips de hasta 32 segundos.
- Inferencia y cálculo de pérdida (entrenamiento básico) mediante `AutoModelForRNNT`, con soporte de gradientes.
- No incluye detección de actividad de voz, marcas de tiempo por palabra, búsqueda por haz ni segmentación de grabaciones largas.
- Sin capacidades de visión, audio generativo, agentes ni tool calling (es un modelo ASR puro).

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo, con 62 millones de parámetros y 247 MB en float32, cabe en dispositivos con memoria limitada y permite transcribir grabaciones de hasta 32 segundos con puntuación y mayúsculas.
- Subtitulado de vídeos en inglés, español, italiano o portugués: se segmentan las pistas de audio en pausas y se transcriben en lotes mediante `AutoProcessor` y `AutoModelForRNNT`, obteniendo texto con formato legible.
- Análisis de llamadas o entrevistas de atención al cliente: la integración con Transformers facilita su uso en pipelines de Python que alimenten dashboards o sistemas de extracción de información sobre textos transcritos.
- Prototipado de investigación en ASR multilingüe: los pesos en float32 y el acceso al cálculo de pérdida permiten ajuste fino y evaluación en FLEURS u otros conjuntos comparables.
- Generación de subtítulos en sistemas de archivo y búsqueda de medios: la transcripción multilingüe permite indexar contenido audiovisual y habilitar búsqueda por texto en varias lenguas.
- Sistemas de voz a texto en entornos sin GPU: al estar probado en CPU con float32 y búsqueda voraz, es adecuado para despliegues edge o servidores sin aceleración gráfica.
- Evaluación de motores ASR alternativos: sirve como referencia ligera para comparar tasas de error de palabras frente a modelos de mayor tamaño en los cuatro idiomas cubiertos.

## Benchmarks y rendimiento

Resultados de la model card (tasa de error de palabras, WER, sobre FLEURS, habla leída y audio limpio, búsqueda voraz, float32 en CPU; mayúsculas y puntuación no cuentan como errores):

| Idioma | Clips | WER original | WER conversión | Transcripciones idénticas |
|---|---|---|---|---|
| Inglés (`en`) | 200 | 9,0 % | 9,0 % (IC 95 %: 7,8–10,2) | 200 de 200 |
| Español (`es`) | 50 | 5,5 % | 5,5 % (IC 95 %: 3,9–7,3) | 50 de 50 |
| Italiano (`it`) | 50 | 7,3 % | 7,3 % (IC 95 %: 5,2–9,4) | 50 de 50 |
| Portugués (`pt`) | 50 | 8,1 % | 8,1 % (IC 95 %: 4,8–12,5) | 50 de 50 |

En total, 350 de 350 transcripciones coinciden token a token con la implementación original de los autores. En los 350 clips hay 658 palabras erróneas; la diferencia en el inicio de grabación altera 2 transcripciones pero no el total de errores. Los autores distribuyen INT4 y búsqueda por haz en su librería, por lo que sus cifras pueden diferir. No se han publicado más benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 247 MB en float32; el uso en memoria es de aproximadamente 0,3–1 GB incluyendo el audio y el estado de inferencia.
- Probado únicamente en CPU en float32; el uso en GPU y en precisión reducida no está verificado.
- Cabe en cualquier GPU de consumo (por ejemplo, RTX 3090, RTX 4090) y en dispositivos edge; no se requiere A100 ni H100.
- Despliegue: probado con Transformers 5.27.1 (y la versión de desarrollo del 30 de diciembre de 2026, commit `ecff27c`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Solo está disponible el código de atención básico; no se soportan kernels rápidos como SDPA ni Flash Attention.
- Latencia y throughput: no disponibles. La model card informa de inferencia en CPU con lotes de 8 y búsqueda voraz, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Despliegue en Transformers | Notas |
|---|---|---|---|---|---|
| TinyASR en-es-it-pt-transformers | 61,7 M | en, es, it, pt | Apache 2.0 | Sí (`trust_remote_code`) | Conversión no oficial; WER FLEURS 5,5–9,0 % |
| TinyASR en-es-it-pt (original) | 61,7 M | en, es, it, pt | Apache 2.0 | No (librería propia) | Pesos INT4, búsqueda por haz, VAD y marcas de tiempo |
| Whisper small | No disponible en la información proporcionada | Multilingüe | MIT | Sí | Modelo más grande; WER y parámetros no disponibles en la información |
| Parakeet (NeMo) | No disponible | No disponible | No disponible | Parcial | La conversión reutiliza partes de su código |

No se han proporcionado datos suficientes para comparar WER, contexto o requisitos de otros modelos ASR de forma rigurosa.

## Limitaciones y advertencias

- Es una conversión no oficial; los autores de TinyASR no la han revisado ni aprobado. Los problemas deben reportarse al conversor, no a los autores originales.
- `trust_remote_code=True` ejecuta código Python del repositorio en la máquina del usuario; conviene revisarlo y fijar una revisión (`revision="<commit>"`) en producción.
- El idioma debe especificarse manualmente; el modelo no lo detecta y puede transcribir con el idioma equivocado.
- Probado solo en CPU y float32; el comportamiento en GPU, fp16/bf16 y con kernels de atención optimizados no está verificado.
- Ventana práctica de hasta 32 segundos; las grabaciones más largas deben cortarse en pausas.
- Evaluado solo con habla leída y audio limpio; se esperan más errores con ruido, micrófonos lejanos o conversación espontánea.
- Sin VAD, sin marcas de tiempo y sin búsqueda por haz; el texto depende del modelo y no aplica el postprocesado de la librería original (pares de comillas, puntos finales, mayúsculas).
- Diferencia en el token inicial (blank) respecto a la librería original, que afecta a 2 de 350 transcripciones.
- Riesgo de alucinación sobre audio no verbal o de baja calidad no cuantificado; no hay estimaciones disponibles en la información.
- El código personalizado puede romperse con futuras versiones de Transformers; se recomienda fijar la 5.27.1.
- Licencia Apache 2.0 para pesos y código; los datos de entrenamiento (YODAS v3) proceden de YouTube bajo licencias Creative Commons y requieren citación según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/galinilin/tinyasr-en-es-it-pt-transformers
- Modelo base (TinyASR): https://huggingface.co/TelegramMessenger/TinyASR
- Pesos originales float32: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/en-es-it-pt
- Librería TinyASR: https://github.com/dkaraush/tinyasr
- Paper de Zipformer: https://arxiv.org/abs/2310.11230
- icefall (Xiaomi Corp.): https://github.com/k2-fsa/icefall
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper YODAS v3: https://doi.org/10.21437/Interspeech.2026-386
