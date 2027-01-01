# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv

## Resumen

sherpa-onnx-tiny-asr-zapformer-lv es una exportación a ONNX del checkpoint multilingüe letón-lituano de TinyASR (TelegramMessenger/TinyASR), preparada por csukuangfj para su uso con el runtime sherpa-onnx. El modelo realiza reconocimiento automático de voz (ASR) en letón (lv), con un footprint reducido pensado para inferencia en local y en dispositivos con recursos limitados.

La arquitectura subyacente es un reconocedor de tipo Zapformer (transductor encoder-decoder con joiner, esto es, un modelo CTC/transducer de streaming) exportado como tres grafos ONNX: encoder, decoder y joiner. El repositorio incluye versiones en FP32 y en int8 obtenidas mediante cuantización dinámica de ONNX Runtime, y pesa aproximadamente 0,5 GB en total.

Su relevancia radica en que permite desplegar ASR en letón sin depender de servicios en la nube, usando un runtime ligero (sherpa-onnx) y formatos cuantizados, algo poco habitual para una lengua de bajos recursos como el letón. La licencia del modelo subyacente es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transducer / encoder-decoder con joiner), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming ASR; la ventana depende del chunking en sherpa-onnx) |
| Tipos de cuantizacion | FP32 (grafo original) e int8 (cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | leton (lv); el checkpoint de origen cubre leton y lituano (lt-lv) |
| Licencia | Apache 2.0 (licencia del modelo subyacente) |
| Formato de pesos | ONNX (encoder, decoder y joiner; ficheros FP32 e int8), tokens.txt |

## Arquitectura y entrenamiento

El modelo es una exportación de inferencia, no un entrenamiento nuevo. Proviene del checkpoint `checkpoints/float32/lt-lv/model.safetensors` de TelegramMessenger/TinyASR (SHA-256 `49e5195f9ba771148849c0aba70f714f156507e1c71c6b9d652e7da55f80f117`). El script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx separa el modelo en encoder, decoder y joiner, y genera las variantes `*.int8.onnx` mediante cuantización dinámica de ONNX Runtime a partir de los grafos FP32. El fichero `tokens.json` original se convierte a `tokens.txt`.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La arquitectura Zapformer corresponde a un transductor (tipo RNN-T) con codificador y decodificador acoplados por un joiner, lo que habilita reconocimiento en streaming y decodificación incremental. No se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz en letón a partir de audio de entrada de 16 bits PCM (mono, con la frecuencia de muestreo esperada por sherpa-onnx).
- Decodificación en streaming mediante el joiner del transductor, apta para audio continuo.
- Inferencia local en CPU y en dispositivos embebidos gracias a los grafos ONNX e int8.
- Integración con el runtime sherpa-onnx (C++/Python y bindings asociados).
- No se documentan capacidades de traducción, diarización, puntuación automática, timestamps por palabra ni tool calling.

## Casos de uso

- Subtitulado y transcripción offline de audio en letón: se puede procesar audio grabado con el pipeline de sherpa-onnx sin conexión a servicios externos, usando los grafos int8 para reducir el consumo de memoria.
- Asistentes de voz en dispositivos embebidos: el tamaño reducido del modelo y la cuantización int8 permiten ejecutarlo en Raspberry Pi o móviles para comandos y dictado en letón.
- Transcripción de reuniones o entrevistas en letón: con decodificación en streaming del transductor, se puede ir generando texto conforme llega el audio.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de un corpus de audio letón para alimentar un índice de búsqueda textual.
- Atención al cliente en centros de llamadas letones: transcripción de llamadas para análisis de calidad y detección de palabras clave, con el modelo ejecutándose en la misma infraestructura que el resto del pipeline.
- Aplicaciones de accesibilidad: dictado por voz en letón en aplicaciones de escritorio o móvil, usando el modelo como componente local de ASR.
- Prototipado de pipelines ASR multilingües: combinado con los otros checkpoints de TinyASR exportados a sherpa-onnx para cubrir lenguas bálticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el audio de prueba usado para la conversión a 16 bits PCM procede de Google FLEURS (lv_lv, CC BY 4.0), pero no se aportan métricas de WER/CER ni comparativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 0,5 GB; las variantes int8 reducen el peso en memoria respecto a FP32. El tamaño exacto por grafo no está publicado.
- GPU recomendadas: no disponible. Al ser un modelo de ASR pequeño en ONNX, no requiere GPU; puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamano del repo (0,5 GB); no hay confirmación explícita de requisitos mínimos de VRAM.
- Opciones de despliegue: sherpa-onnx (runtime principal, con exportación mediante `scripts/tiny_asr/export_onnx.py`), ONNX Runtime (CPU/GPU) y cualquier backend compatible con grafos ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Parametros | Contexto |
|---|---|---|---|---|---|---|
| sherpa-onnx-tiny-asr-zapformer-lv | ASR transductor (Zapformer) | lv (origen lt-lv) | ONNX (FP32/int8) | Apache 2.0 | no disponible | no disponible |
| TelegramMessenger/TinyASR (lt-lv) | ASR transductor (Zapformer) | lt, lv | safetensors | no disponible | no disponible | no disponible |
| wav2vec2 / XLS-R (fine-tuned lv) | ASR encoder CTC | lv | safetensors/ONNX | MIT/Apache 2.0 según versión | 0,3B-1B | no disponible |
| Whisper (small/medium) | ASR encoder-decoder | multilingüe | safetensors/GGUF | MIT | 244M / 769M | 30 s de audio |

No hay datos de benchmarks ni de parámetros para el modelo de esta ficha, por lo que la comparación se limita a formato, licencia e idioma. Whisper y XLS-R son alternativas más generales pero con mayor footprint; esta exportación destaca por ser específica para letón y por estar lista para sherpa-onnx en int8.

## Limitaciones y advertencias

- Solo cubre letón (lv), aunque el checkpoint de origen se entrenó para letón y lituano; no se documenta el comportamiento en otros idiomas.
- No hay métricas publicadas de WER/CER, por lo que el riesgo de errores de transcripción es desconocido y debe evaluarse antes de usar en producción.
- Al ser una exportación cuantizada int8, la precisión puede degradarse ligeramente frente a la versión FP32; no se publican comparativas.
- No se documentan sesgos, pero un ASR entrenado en datasets limitados para una lengua de bajos recursos puede presentar sesgos de acento, dominio o registro.
- No hay soporte documentado de puntuación automática, timestamps ni separación de hablantes.
- La licencia del modelo derivado es Apache 2.0, pero la model card remite a la licencia del modelo de origen; conviene verificar las condiciones del checkpoint base de TelegramMessenger/TinyASR antes de uso comercial.
- El número de descargas es 0 y los likes 1, por lo que se trata de una exportación reciente (creada el 2026-12-29) sin validación amplia de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Checkpoint FP32 original: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/lt-lv/model.safetensors
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset de audio de prueba (Google FLEURS, lv_lv): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/lv_lv/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
