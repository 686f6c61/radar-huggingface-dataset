# moonbox-dev/nemotron-3.5-asr-streaming-0.6b-ONNX

## Resumen

Nemotron 3.5 ASR Streaming 0.6B ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) Nemotron 3.5 ASR Streaming 0.6B de NVIDIA, realizada por el usuario moonbox-dev para su uso en dispositivos con ONNX Runtime (CPU, CUDA y DirectML). El modelo original es un FastConformer cache-aware con decodificador RNN-T, disenado para transcripción de voz en streaming con latencia configurable mediante el parámetro de look-ahead.

El problema que resuelve es la transcripción de voz a texto en tiempo real y en dispositivo, con soporte para más de 40 idiomas (con prompt de idioma o detección automática), puntuación y mayúsculas. Su relevancia radica en que ofrece una alternativa ligera (0,6B parámetros) y portable mediante ONNX Runtime, lo que facilita su despliegue en entornos sin PyTorch y en hardware variado, incluyendo CPU y aceleración DirectML en Windows.

La exportación incluye dos precisiones: fp16 e int8, cada una en su propia carpeta con los grafos ONNX (encoder, decoder, joint), el tokenizador, los filtros mel y un script `pipeline.py` en Python que implementa la extracción de características, la máscara de atención y la decodificación greedy RNN-T.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware con decodificador RNN-T (LSTM) |
| Parámetros totales | 0,6B (según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming, no de texto) |
| Tipos de cuantización | fp16, int8 |
| Idiomas soportados | más de 40 idiomas (con prompt de idioma o detección automática) |
| Licencia | openmdw-1.1 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, joint.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, un encoder de tipo Conformer con mecanismos de atención cache-aware que permiten el procesamiento en streaming por chunks. El decodificador es una red de predicción LSTM (RNN-T) que genera tokens de forma autorregresiva. El modelo conjunto (joint) proyecta las salidas del encoder y del decodificador a un vocabulario de 13.088 tokens, donde el último corresponde al token blank.

La exportación a ONNX consta de tres grafos: `encoder.onnx` recibe características log-mel (128 dimensiones, 100 frames por segundo), una máscara de atención chunked-limited y un `prompt_id` de idioma, produciendo `encoder_out` a 12,5 frames por segundo con dimensión 640; `decoder.onnx` implementa la LSTM de predicción con estados `h` y `c` de dimensión 640; y `joint.onnx` calcula los logits sobre el vocabulario. El look-ahead controla la latencia: 0, 3, 6 o 13 frames del encoder, equivalentes a chunks de 80, 320, 560 o 1120 ms, con valor por defecto de 3 (320 ms). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en streaming con latencia configurable (80 a 1120 ms según look-ahead).
- Transcripción de audio de 16 kHz mono a texto.
- Soporte de más de 40 idiomas mediante prompt de idioma o detección automática.
- Puntuación y mayúsculas en la salida.
- Decodificación greedy RNN-T implementada en `pipeline.py` con numpy.
- Ejecución en ONNX Runtime con backend CPU, CUDA o DirectML.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling (es un modelo exclusivamente ASR).

## Casos de uso

- Transcripción en tiempo real en dispositivos: el modelo puede integrarse en aplicaciones de dictado o subtitulado en directo gracias a su modo streaming con latencia configurable de 80 a 1120 ms y su tamaño reducido (0,6B parámetros).
- Subtitulado automático de vídeo y audio: con soporte de más de 40 idiomas y salida con puntuación y mayúsculas, es adecuado para generar subtítulos en pipelines de procesamiento de medios.
- Asistentes de voz en el borde: la exportación ONNX con backend CPU o DirectML permite desplegar transcripción en dispositivos sin GPU dedicada, como portátiles o equipos industriales.
- Análisis de llamadas y reuniones: la transcripción multilingüe con detección automática de idioma facilita el procesamiento de grabaciones en entornos corporativos.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en aplicaciones de escritorio o web mediante ONNX Runtime.
- Procesamiento por lotes en CPU: la versión int8 (618,5 MB el encoder) permite transcripción de archivos en servidores sin GPU con un RTF de 0,086 en CUDA según la benchmark del autor.
- Integración en pipelines de CI/CD para pruebas de calidad de audio: el script `pipeline.py` y los grafos ONNX permiten automatizar la verificación de transcripciones en entornos de integración.

## Benchmarks y rendimiento

El autor de la exportación publica resultados en su propio conjunto de evaluación (400 enunciados de LibriSpeech test-clean de los 40 hablantes, más 200 enunciados de AISHELL-1 para modelos que soportan chino):

| Precisión | WER | CER | Transcripciones idénticas (LibriSpeech / AISHELL-1) | RTF (CUDA) |
|---|---|---|---|---|
| fp16 | 3,25 % | 7,74 % | 364/400 y 182/200 | 0,043 |
| int8 | 3,18 % | 7,98 % | 327/400 y 148/200 | 0,086 |
| Original PyTorch | 3,28 % | 7,57 % | referencia | no disponible |

No se han publicado resultados de benchmarks estándar adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp16 (encoder 1,23 GB + decoder 30,7 MB + joint 16,8 MB) y aproximadamente 670 MB en int8 (encoder 618,5 MB + decoder 40,6 MB + joint 8,5 MB).
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime CUDA o DirectML; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño reducido (menos de 1,5 GB en fp16), es viable en GPUs de consumo con al menos 2 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) con el script `pipeline.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR).
- Latencia y throughput estimados: RTF de 0,043 en fp16 y 0,086 en int8 con CUDA según la benchmark del autor; latencia de chunk configurable entre 80 y 1120 ms según look-ahead.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 ASR Streaming 0.6B ONNX (este) | 0,6B | más de 40 | ONNX (fp16, int8) | openmdw-1.1 | Hugging Face (moonbox-dev) |
| Nemotron 3.5 ASR Streaming 0.6B (original) | 0,6B | más de 40 | PyTorch | openmdw-1.1 | Hugging Face (nvidia) |
| Alternativas ASR de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; al ser un modelo ASR, el riesgo se manifiesta como errores de transcripción (WER/CER) en lugar de alucinación generativa.
- Limitaciones de contexto o idioma: aunque soporta más de 40 idiomas, el rendimiento puede variar según el idioma y el prompt seleccionado; no se detallan métricas por idioma.
- Restricciones de licencia: licencia openmdw-1.1; es necesario revisar los términos en https://openmdw.ai/license/1-1/ para uso comercial.
- Caveats para producción: la exportación es realizada por un tercero (moonbox-dev) y no por NVIDIA; la benchmark se limita a LibriSpeech y AISHELL-1; el modelo está diseñado para audio de 16 kHz mono; la decodificación es greedy (no beam search) en el script incluido; el rendimiento en int8 muestra menor fidelidad de transcripción (327/400 idénticas frente a 364/400 en fp16).

## Enlaces

- Hugging Face (exportación ONNX): https://huggingface.co/moonbox-dev/nemotron-3.5-asr-streaming-0.6b-ONNX
- Modelo base original: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Paper referenciado (arxiv:2312.17279): https://arxiv.org/abs/2312.17279
- Paper referenciado (arxiv:2305.05084): https://arxiv.org/abs/2305.05084
