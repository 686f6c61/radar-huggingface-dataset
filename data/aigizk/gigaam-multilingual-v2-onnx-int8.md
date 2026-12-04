# AigizK/GigaAM-Multilingual-v2-ONNX-INT8

## Resumen

GigaAM Multilingual v2 ONNX INT8 es una exportación cuantizada del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, desarrollado originalmente por el equipo ai-sage (Sber). Esta versión, publicada por el usuario AigizK, convierte el checkpoint original basado en RNN-T a formato ONNX con cuantización INT8 dinámica por canal, con el objetivo de permitir inferencia en CPU sin necesidad de GPU ni de PyTorch.

El modelo resuelve el problema de la transcripción multilingüe de audio en entornos con recursos limitados: al ejecutarse íntegramente en CPU mediante ONNX Runtime, puede desplegarse en servidores sin aceleradores, portátiles o dispositivos edge. Cubre 22 idiomas, con especial énfasis en lenguas túrquicas y eslavas (ruso, kazajo, kirguís, uzbeko, bashkir, tártaro, azerí, turcomano, entre otras) además de inglés, francés, español, alemán, italiano, neerlandés, polaco, portugués, rumano, georgiano y armenio.

La relevancia de esta exportación radica en su empaquetado práctico: incluye un script `transcribe.py` autoejecutable con `uv`, soporte de VAD (Silero) para audio largo, marcas de tiempo a nivel de palabra, dos modos de salida (texto crudo y texto con puntuación y mayúsculas) y verificación de integridad mediante SHA256SUMS. El bundle completo pesa aproximadamente 770 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder Transformer + decoder RNN-T), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 20 segundos por pasada; audio largo mediante Silero VAD |
| Tipos de cuantizacion | INT8 dinamica por canal (U8/U8) en matrices del encoder; decoder RNN-T en FP32 |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (22 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (rnnt_encoder.onnx, rnnt_encoder.onnx.data, decoder RNN-T, rnnt_advance_timestamps.onnx opcional) |

## Arquitectura y entrenamiento

El modelo base GigaAM Multilingual v2 emplea una arquitectura RNN-T (Recurrent Neural Network Transducer), un esquema clasico en ASR que combina un encoder acustico con un predictor y una red conjunta para emitir tokens de forma alineada. El encoder procesa ventanas de audio de hasta 20 segundos en contexto completo; para grabaciones mas largas, el script de esta exportación segmenta la señal con Silero VAD y aplica el mismo grafo a cada fragmento, propagando los offsets a las marcas de tiempo.

La exportación a ONNX aplica cuantización dinámica INT8 por canal (U8/U8) exclusivamente a las multiplicaciones de matrices de pesos constantes del encoder, mientras que el decoder RNN-T permanece en FP32. Esta decisión preserva la precisión de la decodificación autoregresiva y reduce el coste computacional del encoder, que es la parte dominante. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o ajuste fino supervisado en la model card proporcionada.

## Capacidades

- Transcripción de voz a texto en 22 idiomas, con foco en lenguas túrquicas (bashkir, kazajo, kirguís, uzbeko, tártaro, azerí, turcomano) y eslavas (ruso, bielorruso, polaco).
- Dos modos de salida: `raw` (texto sin puntuación ni mayúsculas) y `e2e` (texto formateado con puntuación y capitalización).
- Detección automática de idioma mediante `--language auto`, o forzado de idioma con código ISO.
- Marcas de tiempo a nivel de palabra y de segmento mediante `--timestamps`, con salida JSON estructurada.
- Procesamiento de audio largo mediante segmentación con Silero VAD, manteniendo coherencia temporal.
- Soporte de múltiples formatos de entrada a través de FFmpeg: OGG/Opus, MP3, WAV, FLAC, M4A y vídeo con pista de audio.
- Ejecución íntegra en CPU con ONNX Runtime, sin GPU, sin PyTorch y sin token de Hugging Face.
- Control del número de hilos de CPU mediante `--threads`.
- Integración personalizada posible pasando las salidas `head_outputs` y `encoded_len` del encoder a las entradas `projected` y `lengths` del decoder de timestamps.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso o lenguas de Asia Central: el modelo puede procesar grabaciones largas segmentándolas con Silero VAD y devolver texto con puntuación y marcas de tiempo por palabra, lo que facilita la generación de actas y la búsqueda dentro del audio.
- Subtitulado automático de vídeo: la salida JSON con tiempos de inicio y fin por palabra permite generar ficheros de subtítulos sincronizados; el soporte de vídeo con FFmpeg simplifica el pipeline.
- Atención al cliente en centros de contacto multilingües: al ejecutarse en CPU, puede desplegarse en servidores sin GPU para transcribir llamadas en ruso, kazajo, uzbeko o español, reduciendo costes de infraestructura.
- Archivado y búsqueda de contenido audiovisual: la transcripción con timestamps posibilita indexar bibliotecas de audio y habilitar búsqueda por texto en emisiones de radio o podcasts en las lenguas cubiertas.
- Aplicaciones de accesibilidad: generación de transcripciones en tiempo casi real en dispositivos de gama baja o portátiles sin GPU, útil para personas con discapacidad auditiva en entornos con lenguas minoritarias.
- Investigación lingüística en lenguas túrquicas: el modelo cubre bashkir, tártaro, kirguís, kazajo, uzbeko, azerí y turcomano, lo que lo hace útil para corpus orales de lenguas con pocos recursos.
- Despliegue en edge o entornos air-gapped: el bundle ONNX funciona sin conexión tras la descarga inicial, sin dependencias de PyTorch ni de servicios en la nube, adecuado para entornos con requisitos de privacidad estrictos.
- Preprocesamiento para pipelines de NLP: la transcripción con puntuación (`e2e`) sirve como entrada limpia para sistemas posteriores de resumen, traducción o análisis de sentimiento.

## Benchmarks y rendimiento

Evaluación completa en Bashkir Common Voice Scripted Speech 25.0 Test (ScienceBrick), 14.572 clips, idioma forzado a bashkir, inferencia de un clip a la vez en ONNX Runtime CPU:

| Salida | WER normalizado |
|---|---:|
| Raw | 3,20 % |
| E2E | 3,76 % |

El WER se calcula tras normalizar puntuación y mayúsculas. No se han publicado en la información disponible resultados de benchmarks para el resto de idiomas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- Tamaño en disco: aproximadamente 770 MiB para los pesos; el decoder de timestamps opcional añade unos 22 MiB.
- GPU recomendadas: no aplica (diseñado para CPU). Puede ejecutarse en GPU mediante ONNX Runtime con provider CUDA, pero no es el objetivo de esta exportación.
- Cabe en cualquier equipo consumer: portátiles, mini-PC y servidores sin acelerador; el requisito principal es memoria RAM suficiente para cargar el grafo (del orden de 1-2 GB incluyendo runtime).
- Opciones de despliegue: ONNX Runtime (CPU), script `transcribe.py` con `uv`, integración personalizada en Python con onnxruntime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a ASR.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo procesa segmentos de hasta 20 segundos por pasada y permite ajustar el número de hilos con `--threads`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto audio | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 ONNX INT8 (este) | RNN-T, ONNX INT8 | 22 (foco túrquico/eslavo) | 20 s por segmento + VAD | MIT | ONNX |
| Whisper large-v3 | Transformer encoder-decoder | ~99 | 30 s por ventana | MIT | PyTorch, GGUF, ONNX |
| Whisper small | Transformer encoder-decoder | ~99 | 30 s por ventana | MIT | PyTorch, GGUF, ONNX |
| Vosk (modelos pequeños) | Kaldi/RNN | variable | variable | Apache 2.0 | Kaldi/ONNX |

No se dispone de datos de benchmarks comparativos directos entre este modelo y las alternativas en la información proporcionada. La comparativa se limita a características estructurales.

## Limitaciones y advertencias

- El WER solo está validado en bashkir; el rendimiento en el resto de los 22 idiomas no está documentado en la información disponible.
- La ventana de contexto por pasada es de 20 segundos; audios más largos dependen de la segmentación por VAD, lo que puede introducir errores en los límites de segmento.
- Las marcas de tiempo a nivel de palabra son aproximadas (spans de emisión RNN-T), no alineaciones forzadas exactas.
- La cuantización INT8 puede degradar ligeramente la precisión frente al checkpoint original en FP32; no se proporcionan métricas comparativas entre ambas versiones.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- El modelo no realiza diarización de hablantes ni detección de eventos de audio.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base original y de los datos de entrenamiento subyacentes.
- El autor de la exportación es un usuario individual (AigizK), no el equipo original de ai-sage; la reproducibilidad depende de los ficheros SHA256SUMS incluidos.
- La fecha de creación indicada (2026-11-29) es posterior a la fecha actual en el momento de redacción; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AigizK/GigaAM-Multilingual-v2-ONNX-INT8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Checkpoint original (rnnt): https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8
- Script de transcripción: https://huggingface.co/AigizK/GigaAM-Multilingual-v2-ONNX-INT8/resolve/main/transcribe.py
- Verificación de integridad: https://huggingface.co/AigizK/GigaAM-Multilingual-v2-ONNX-INT8/blob/main/SHA256SUMS
- Resultados de evaluación: https://huggingface.co/AigizK/GigaAM-Multilingual-v2-ONNX-INT8/blob/main/evaluation.json
- Licencia: https://huggingface.co/AigizK/GigaAM-Multilingual-v2-ONNX-INT8/blob/main/LICENSE
- ONNX Runtime: https://onnxruntime.ai/
- Silero VAD: https://github.com/snakers4/silero-vad
- FFmpeg: https://ffmpeg.org/download.html
- uv (Astral): https://docs.astral.sh/uv/getting-started/installation/
