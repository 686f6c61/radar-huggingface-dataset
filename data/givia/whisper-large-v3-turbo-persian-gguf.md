# givia/whisper-large-v3-turbo-persian-gguf

## Resumen

Whisper large-v3-turbo Persian GGUF es una versión cuantizada en formato GGUF del modelo de reconocimiento automático del habla (ASR) `givia/whisper-large-v3-turbo-persian`, un ajuste fino de Whisper large-v3-turbo especializado en persa (farsi). Lo publica el usuario givia y está pensado para su uso con el motor transcribe.cpp, una implementación en C++ derivada del ecosistema whisper.cpp. El modelo resuelve la transcripción de audio en persa iraní con una calidad cercana a la del modelo original en transformers, pero con un consumo de memoria mucho menor gracias a la cuantización.

La relevancia actual del modelo radica en que ofrece un ASR especializado en un idioma con poca cobertura en los modelos generalistas, empaquetado en ficheros de entre 536 MB (Q4_K_M) y 1,6 GB (F16), lo que permite ejecutarlo en CPU de escritorio a unas 8 veces la velocidad del tiempo real según el autor. La versión v6 (diciembre de 2026) mejora la segmentación para cortar en límites de frase, manteniendo la precisión de la v5.

El modelo base tiene 808,9 millones de parámetros y deriva de la arquitectura transformer encoder-decoder de Whisper large-v3-turbo. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución. El repositorio ocupa 17,5 GB e incluye varias cuantizaciones y revisiones históricas (v3, v4, v5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.904.208 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s por defecto en Whisper) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Persa (fa); solo se ha probado persa iraní |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (para transcribe.cpp); el modelo base en transformers está disponible por separado |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder con atención estándar, entrenado originalmente por OpenAI para ASR multilingüe. El ajuste fino persa parte de ese checkpoint y se ha especializado en persa iraní. Los datos de entrenamiento, según la model card, incluyen material con licencia CC-BY: FLEURS (Google, CC-BY-4.0), YODAS2 (ESPnet/CMU, CC-BY-3.0) y vídeos y subtítulos de 96 canales de YouTube con licencia Creative Commons, con horas de audio detalladas por canal. No se especifica el número total de tokens ni si hubo RLHF o DPO.

La innovación principal de esta publicación no está en el entrenamiento sino en el empaquetado: la conversión a GGUF mediante `convert-whisper.py` y la cuantización con `transcribe-quantize` de transcribe.cpp. La versión v6 corrige la segmentación para que los segmentos empiecen y terminen en límites de frase (en pausas entre frases), frente a la v5, que a menudo cortaba a mitad de frase o agrupaba varias. La precisión se mantiene igual que en la v5.

## Capacidades

- Reconocimiento automático del habla (ASR) en persa iraní, con salida de texto y marcas de tiempo a nivel de segmento (no de palabra).
- Transcripción de audio de hasta 30 segundos por ventana, con decodificación por ventanas sucesivas.
- Segmentación en límites de frase en la versión v6, útil para subtitulado y para procesar audio largo.
- Detección automática de idioma opcional (aunque se recomienda forzar `-l fa` para evitar errores en clips cortos o ruidosos).
- Ejecución en CPU y GPU (soporte CUDA en transcribe.cpp mediante `-DTRANSCRIBE_CUDA=ON`).
- Salida en texto plano y en JSONL por lotes (`--batch-jsonl`), con campo `segments`.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción; es un modelo ASR puro.

## Casos de uso

- Subtitulado de vídeo en persa: el modelo genera segmentos cortados en límites de frase con marcas de tiempo, lo que facilita la creación de subtítulos SRT para contenido de YouTube o archivos audiovisuales en persa.
- Transcripción de podcasts: el autor evalúa un pódcast persa de 70 minutos no visto, con un WER medio de 12,1–12,5 % en las cuantizaciones, adecuado para generar transcripciones legibles de episodios largos.
- Archivo y documentación de medios: digitalización de entrevistas, conferencias o material histórico en persa con un pipeline local en CPU, sin depender de servicios en la nube.
- Atención al cliente y análisis de llamadas: transcripción de grabaciones de soporte en persa para su posterior análisis de sentimiento o extracción de temas, ejecutable en servidores sin GPU.
- Investigación lingüística y corpus: generación de transcripciones para estudios de lingüística computacional en persa, con la ventaja de que el modelo es abierto y reproducible.
- Despliegue en dispositivos con recursos limitados: la cuantización Q4_K_M (536 MB) permite ejecutar ASR en portátiles o mini-PC sin GPU, a unas 8 veces la velocidad del tiempo real en CPU de escritorio según el autor.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor) sobre subconjuntos fijos de test, según la model card:

| Fichero | Tamano | FLEURS | YouTube | YODAS2 | Neyshekar | Media | Podcast |
|---|---|---|---|---|---|---|---|
| Modelo transformers (referencia) | 1,6 GB | 6,9 | 14,0 | 23,0 | 6,3 | 12,6 | 12,2 |
| F16.gguf | 1,6 GB | 6,6 | 14,3 | 23,0 | 6,2 | 12,5 | 12,2 |
| Q8_0.gguf | 886 MB | 6,6 | 14,4 | 22,9 | 6,2 | 12,5 | 12,1 |
| Q6_K.gguf | 693 MB | 6,6 | 14,3 | 23,2 | 6,3 | 12,6 | 12,3 |
| Q5_K_M.gguf | 620 MB | 6,6 | 14,4 | 22,9 | 6,3 | 12,5 | 12,2 |
| Q4_K_M.gguf | 536 MB | 6,9 | 14,3 | 23,2 | 6,2 | 12,7 | 12,5 |

La cuantización apenas degrada la precisión: todas las variantes quedan dentro de 0,2 puntos de WER medio respecto a F16, por lo que Q4_K_M es una opción por defecto razonable. Los ficheros igualan al modelo en transformers (dentro de 0,1 puntos de WER medio). En audio no hablado (153 clips de música, aplausos y silencio), los ficheros v6 Q8_0 y Q4_K_M escribieron palabras en 2 clips, frente a 4 en la v5.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de fichero, Q4_K_M (536 MB) requiere menos de 1 GB de memoria, y F16 (1,6 GB) alrededor de 2 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para transcribe.cpp; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben holgadamente en GPUs de consumo con 4 GB o más.
- Despliegue: transcribe.cpp (con `-DTRANSCRIBE_CUDA=ON` para NVIDIA); el modelo base en transformers para uso con la librería transformers; el autor menciona también whisper.cpp/FFmpeg GGML en la model card principal.
- Latencia y throughput: en CPU, Q4_K_M transcribe aproximadamente 8 veces más rápido que el tiempo real en un procesador de escritorio. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-persian-gguf (este) | 808,9 M | No disponible | Persa (fa) | CC-BY-4.0 | GGUF |
| whisper-large-v3-turbo (OpenAI) | 809 M | No disponible | Multilingüe | MIT | Safetensors, GGML, etc. |
| whisper-large-v3 (OpenAI) | 1.550 M | No disponible | Multilingüe | MIT | Safetensors, GGML, etc. |
| givia/whisper-large-v3-turbo-persian (base) | 808,9 M | No disponible | Persa (fa) | CC-BY-4.0 | Safetensors |

Frente a Whisper large-v3-turbo original, este modelo está especializado en persa y ofrece una precisión superior en ese idioma (WER medio de 12,5–12,7 % en los conjuntos evaluados), a costa de perder cobertura multilingüe. Frente a whisper-large-v3, tiene menos parámetros (809 M frente a 1.550 M) y está optimizado para velocidad, pero no hay datos comparativos de WER entre ambos en la información disponible.

## Limitaciones y advertencias

- El habla ruidosa, solapada o muy rápida es más difícil de transcribir.
- Los nombres raros y el vocabulario literario o técnico concentran la mayoría de los errores.
- Largos fragmentos de música pueden producir alguna palabra suelta.
- Las marcas de tiempo son a nivel de frase, no de palabra.
- Los números se escriben de forma inconsistente, en dígitos o en palabras.
- Solo se ha probado persa iraní; no hay garantías para otras variedades del persa.
- La salida `text` de transcribe.cpp puede repetir texto al reanudar la decodificación dentro de una ventana; deben usarse los segmentos, no la línea `text` unida.
- Si la grabación sale sin puntuación y en segmentos largos, puede hacer falta un prompt corto en persa con puntuación (o decodificación greedy `-bs 1 -bo 1` en whisper.cpp).
- La licencia CC-BY-4.0 exige atribución; es compatible con uso comercial siempre que se cumpla esa condición.
- Riesgo de alucinación en audio no hablado: aunque bajo en la v6 (2 de 153 clips), no es nulo.

## Enlaces

- Hugging Face: https://huggingface.co/givia/whisper-large-v3-turbo-persian-gguf
- Modelo base: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- FLEURS (Google): no disponible como enlace directo en la información proporcionada
- YODAS2 (ESPnet/CMU): no disponible como enlace directo en la información proporcionada
