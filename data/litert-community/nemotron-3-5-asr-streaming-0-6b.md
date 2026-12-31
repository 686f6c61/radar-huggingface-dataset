# litert-community/nemotron-3.5-asr-streaming-0.6b

## Resumen

Nemotron 3.5 ASR Streaming 0.6B para LiteRT es una conversion cuantizada del modelo de reconocimiento automatico del habla en streaming desarrollado por NVIDIA (`nvidia/nemotron-3.5-asr-streaming-0.6b`), empaquetada por la comunidad litert-community en formato TFLite para ejecutarse en CPU, GPU y NPU de dispositivos Android y equipos de escritorio. El modelo transcribe voz a texto en 32 locales de idioma y entrega resultados de forma incremental, procesando el audio en fragmentos de 320 ms conforme llega la senal.

La variante incluida en este repositorio utiliza un encoder con pesos de 8 bits, lo que reduce el tamano y acelera la inferencia a costa de un ligero aumento de la tasa de error: sobre 647 grabaciones en ingles, la tasa de palabras erroneas es del 11,3 % frente al 10,9 % de la version anterior. En una Mac M4 Max, 9,6 segundos de audio en ingles se transcriben en 423 ms (frente a 800 ms con los archivos CPU previos); en un Snapdragon Galaxy S26, en 557 ms (frente a 838 ms).

Su relevancia radica en que permite ejecutar un modelo ASR de calidad de produccion de forma completamente local y en tiempo real sobre hardware movil, sin depender de la nube, con licencia OpenMDW-1.1 y una integracion directa mediante la API C de LiteRT. La arquitectura es un reconocedor de tipo RNNT con encoder conformer compacto, decoder y joint network, orientado a streaming de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) con encoder conformer compacto, decoder y joint network |
| Parametros totales | 0,6B (aproximadamente, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento en streaming por chunks de 320 ms de audio) |
| Tipos de cuantizacion | INT8 en encoder (variante compacta); FP16 disponible como alternativa (`nemotron_asr_conformer_f16_cpu.tflite`); decoder en INT8 (`decoder_i8`) |
| Idiomas soportados | 32 locales: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | TFLite (`.tflite`), con tokenizer.json y processor_config.json adicionales |

## Arquitectura y entrenamiento

El modelo es un reconocedor de voz de tipo RNNT (Recurrent Neural Network Transducer), compuesto por un encoder conformer compacto, un decoder y una joint network, segun los archivos distribuidos (`nemotron_asr_conformer_compact.tflite`, `nemotron_asr_decoder_i8.tflite`, `nemotron_asr_mel.tflite`, `nemotron_asr_pre.tflite`). El pipeline completo parte del audio PCM de 16 kHz mono, pasa por una etapa de extraccion de caracteristicas mel (`mel`), un preprocesador (`pre`), el encoder conformer y finalmente el decoder/joint que emite tokens de texto de forma incremental.

El procesamiento es en streaming: el modelo consume el audio en fragmentos de 320 ms y emite piezas de texto que pueden corresponder a partes de palabras, que deben concatenarse sin espacios. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada. La version de NVIDIA admite un parametro `--language` con claves de `prompt_dictionary` (por ejemplo `en-US`, `es-ES`, `fr-FR`, `de-DE`, `ja-JP`, `ru-RU`) o el valor `auto` para dejar la eleccion al modelo. NVIDIA indica que ocho idiomas adicionales requieren fine-tuning previo: griego, hebreo, leton, lituano, maltes, noruego nynorsk, esloveno y tailandes.

## Capacidades

- Reconocimiento automatico del habla (ASR) en streaming con latencia de chunk de 320 ms de audio.
- Transcripcion en 32 locales de idioma, con seleccion explicita de idioma o deteccion automatica (`--language auto`).
- Ejecucion local en CPU, GPU y NPU mediante LiteRT, incluida integracion nativa en Android (arm64) con la API C de LiteRT.
- Modo de inferencia por lotes: acepta varias grabaciones y devuelve una linea por archivo.
- Alternativa de mayor precision con el encoder FP16 (`nemotron_asr_conformer_f16_cpu.tflite`) a cambio de mayor coste computacional.
- API Python (`Transcriber.stream`) que acepta arrays unidimensionales de floats entre -1 y 1 a 16 kHz o iteradores que los generan conforme llega el audio.
- Ejecucion multi-hilo configurable en el encoder (`--threads`).
- Salida intermedia en `out.jsonl` con IDs de token, frames del encoder y tiempos por etapa (`mel_ms`, `pre_ms`, `conf_ms`, `dec_ms`, `chunk_ms`) para diagnostico de latencia.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones Android: el modelo se integra con la API C de LiteRT y produce texto conforme el usuario habla, con 557 ms para 9,6 segundos de audio en un Snapdragon Galaxy S26. Es adecuado para dictado por voz, notas de voz y subtitulado instantaneo en dispositivos moviles.
- Subtitulado y transcripcion offline en escritorio: en una Mac M4 Max transcribe 9,6 segundos de audio en 423 ms, lo que permite procesar grabaciones locales sin subir audio a la nube, relevante para entornos con requisitos de privacidad.
- Asistentes de voz embebidos y automocion: el consumo en streaming por chunks de 320 ms y la ejecucion en NPU/GPU lo hacen apto para dispositivos con recursos limitados que necesitan reconocimiento continuo.
- Procesamiento por lotes de archivos WAV: el script `transcribe.py` acepta varias grabaciones y devuelve una linea por archivo, util para pipelines de transcripcion masiva de audios de 16 kHz mono PCM.
- Atencion al cliente por voz en local: permite transcribir conversaciones multi-turno en 32 idiomas sin exponer el audio a terceros, con seleccion de idioma por locale (`es-ES`, `en-US`, etc.).
- Investigacion en ASR en el borde (edge): el repositorio expone metricas por etapa (`mel_ms`, `pre_ms`, `conf_ms`, `dec_ms`) y permite comparar rendimiento entre encoders INT8 y FP16 en diferentes hilos de CPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de palabras erroneas (WER), 647 grabaciones en ingles, encoder INT8 | 11,3 % |
| Tasa de palabras erroneas (WER), version anterior, encoder previo | 10,9 % |
| Latencia de transcripcion, Mac M4 Max, 9,6 s de audio en ingles | 423 ms (frente a 800 ms de los archivos CPU previos) |
| Latencia de transcripcion, Snapdragon Galaxy S26, 9,6 s de audio en ingles | 557 ms (frente a 838 ms) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los datos anteriores son las unicas metricas proporcionadas por el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo tiene 0,6B de parametros y se distribuye en archivos TFLite cuantizados a INT8/FP16, por lo que la huella en memoria es reducida (el repo completo ocupa 6,7 GB, pero la inferencia usa un subconjunto de archivos).
- GPU recomendadas: no se especifican GPU de escritorio; el modelo esta orientado a CPU, GPU y NPU de dispositivos moviles Android.
- Compatibilidad con GPU de consumo: si, cabe en equipos de consumo con CPU moderna (se ha medido en Mac M4 Max) y en telefonos Android (Snapdragon Galaxy S26), sin requerir GPU dedicada.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`), API C de LiteRT para Android arm64, Python 3.11 o superior, y el runner nativo `nemotron_stream_runner.cc` con el script `build_android.sh`; requiere Android NDK r29 para compilacion nativa.
- Latencia y throughput estimados: 423 ms para 9,6 s de audio en Mac M4 Max (CPU, 1 o 4 hilos, el mas rapido) y 557 ms en Snapdragon Galaxy S26; el modelo procesa audio en chunks de 320 ms.
- Requisitos adicionales: audio de entrada en WAV de 16 kHz mono con muestras PCM de 16 bits; se recomienda `ffmpeg` para convertir otros formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron 3.5 ASR Streaming 0.6B (LiteRT, este repo) | 0,6B | Streaming, chunks de 320 ms | OpenMDW-1.1 | Hugging Face (litert-community) |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (original NVIDIA) | 0,6B | Streaming | OpenMDW-1.1 (segun modelo base) | Hugging Face (nvidia) |
| Version CPU previa del mismo repositorio LiteRT | 0,6B | Streaming | OpenMDW-1.1 | Hugging Face (litert-community) |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 del encoder incrementa la tasa de palabras erroneas hasta el 11,3 % frente al 10,9 % de la version anterior en ingles; para mayor precision debe usarse el encoder FP16.
- Ocho idiomas listados en los tags requieren fine-tuning previo segun NVIDIA: griego, hebreo, leton, lituano, maltes, noruego nynorsk, esloveno y tailandes.
- La salida en streaming puede dividir palabras en piezas; es necesario concatenar sin anadir espacios, lo que exige post-procesado cuidadoso.
- El modelo requiere audio de 16 kHz mono PCM 16 bits; otro formato necesita conversion previa.
- El estado de la instancia `Transcriber` debe reiniciarse entre llamadas y no se admite concurrencia sobre la misma instancia.
- La licencia es OpenMDW-1.1 (etiquetada como `other`), por lo que deben revisarse los terminos del archivo `LICENSE` antes de uso comercial.
- No se proporcionan datos sobre sesgos, dominios de entrenamiento ni robustez ante ruido en la informacion disponible.
- Es un modelo de ASR (no un LLM): no realiza generacion de texto general, razonamiento ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/nemotron-3.5-asr-streaming-0.6b
- Modelo base NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- LiteRT (Google): https://ai.google.dev/edge/litert
