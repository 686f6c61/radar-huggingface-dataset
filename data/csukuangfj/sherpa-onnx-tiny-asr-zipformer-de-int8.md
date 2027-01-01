# csukuangfj/sherpa-onnx-tiny-asr-zipformer-de-int8

## Resumen

csukuangfj/sherpa-onnx-tiny-asr-zipformer-de-int8 es un paquete de modelos ONNX para reconocimiento automático del habla (ASR) en alemán, derivado del checkpoint bilingüe francés-alemán de TelegramMessenger/TinyASR. Lo publica csukuangfj, mantenedor del proyecto sherpa-onnx (k2-fsa), y su propósito es ofrecer un sistema ASR compacto y cuantizado a INT8 listo para inferencia nativa con sherpa-onnx.

El modelo sigue una arquitectura Zipformer (encoder, decoder recurrente y joiner, típica de los sistemas transducer de k2-fsa), exportada desde el checkpoint original en safetensors FP32 mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. El encoder y el joiner se cuantizan a INT8 con la cuantización dinámica de ONNX Runtime, mientras que el decoder recurrente se mantiene en FP32.

Su relevancia ahora es práctica: el repositorio ocupa solo 0,1 GB, se distribuye con licencia Apache 2.0 y permite ASR en alemán en dispositivos con recursos limitados (CPU, móvil, embebido) sin depender de frameworks pesados. Todas las especificaciones de arquitectura y rendimiento no documentadas en la model card se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer: encoder, decoder recurrente y joiner) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de ONNX Runtime) en encoder y joiner; decoder en FP32 |
| Idiomas soportados | alemán (de); el checkpoint de origen es bilingüe fr-de |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.int8.onnx`); checkpoint de origen en safetensors |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer, la arquitectura de encoder que k2-fsa utiliza en la familia sherpa-onnx para ASR en streaming y offline. El paquete contiene tres grafos ONNX: el encoder y el joiner cuantizados a INT8 mediante cuantización dinámica de ONNX Runtime, y el decoder recurrente mantenido en FP32. La exportación se realiza con `scripts/tiny_asr/export_onnx.py`, que además convierte el `tokens.json` del upstream en `tokens.txt`.

El punto de partida es el checkpoint `fr-de/model.dequantized.safetensors` de TelegramMessenger/TinyASR (SHA-256 `19893e6e4377780f2636779680c6eedee512498f2fb7038c7a78d9e093e5c70b`). La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Reconocimiento automático del habla en alemán a partir de audio PCM de 16 bits.
- Inferencia nativa mediante sherpa-onnx, con soporte de TinyASR Zipformer introducido en el PR 4641 del repositorio.
- Exportación ONNX compatible con ONNX Runtime, lo que facilita el despliegue en CPU y dispositivos embebidos.
- Decoder recurrente en FP32 combinado con encoder y joiner INT8, pensado para reducir el tamaño del paquete (0,1 GB) manteniendo la precisión del estado recurrente.
- Soporte de tool calling, agentes, visión, audio generativo o modo de razonamiento: no disponible (es un modelo ASR puro).

## Casos de uso

- Transcripción de audio en alemán en dispositivos embebidos: el paquete ONNX de 0,1 GB con encoder y joiner INT8 puede ejecutarse con sherpa-onnx en CPU sin GPU, adecuado para raspberry o sistemas de borde.
- Subtitulado y transcripción offline en aplicaciones de escritorio: al no requerir servicio en la nube, permite procesar grabaciones localmente con sherpa-onnx y el decoder FP32.
- Integración en asistentes de voz en alemán: el formato transducer con encoder, decoder y joiner es el estándar de sherpa-onnx para streaming, lo que facilita la decodificación incremental.
- Pipelines de datos y etiquetado automático: transcripción de corpus de audio en alemán (por ejemplo, grabaciones FLEURS de prueba) para generar transcripciones preliminares que luego se revisan.
- Evaluación y prototipado de ASR en investigación: el paquete permite reproducir inferencia con el checkpoint TinyASR sin manipular safetensors ni frameworks de entrenamiento.
- Aplicaciones de accesibilidad: dictado y transcripción en alemán en dispositivos de bajo consumo donde no cabe un modelo ASR de mayor tamaño.
- Despliegue multiplataforma con ONNX Runtime: al ser grafos ONNX, se puede integrar en C++, Python, Android o iOS a través de sherpa-onnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona audio de prueba procedente de Google FLEURS (`10004059102127011984.wav`, CC BY 4.0) para validar la conversión a PCM de 16 bits, pero no incluye métricas como WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el paquete INT8 está pensado para ejecutarse en CPU.
- GPU recomendadas: no disponibles; el uso previsto es sherpa-onnx en CPU.
- Cabe en GPU consumer: sí, por tamaño (0,1 GB), aunque no se documenta el rendimiento en GPU.
- Opciones de despliegue: sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); ONNX Runtime para los grafos `encoder.int8.onnx`, `decoder.onnx` y `joiner.int8.onnx`.
- Latencia y throughput estimados: no disponibles.
- Combinación de ficheros recomendada por el autor: `decoder.onnx` (FP32) con `encoder.int8.onnx` y `joiner.int8.onnx`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-de-int8 | Zipformer ONNX INT8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| TelegramMessenger/TinyASR (fr-de) | Zipformer safetensors | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos sherpa-onnx Zipformer | Zipformer ONNX | no disponible | no disponible | no disponible | Apache 2.0 (según repositorio) | Hugging Face / GitHub |

No se dispone de datos de benchmarks ni de parámetros que permitan una comparación cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Es un modelo ASR puro: no genera texto libre, no razona ni soporta tool calling.
- Solo está etiquetado para alemán (`language: de`), aunque proviene de un checkpoint bilingüe fr-de; el rendimiento en francés no está documentado en esta tarjeta.
- Riesgo de alucinación y errores de transcripción: no se han publicado métricas WER que permitan acotarlo.
- Dependencia de una versión de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); versiones anteriores no cargarán estos modelos.
- El decoder debe mantenerse en FP32; mezclar cuantizaciones distintas puede degradar la precisión.
- Licencia Apache 2.0 en el paquete, pero la tarjeta remite a la licencia del modelo upstream (`LICENSE` de TelegramMessenger/TinyASR), que no se detalla en la información disponible; conviene verificar antes de uso comercial.
- Sesgos conocidos: no disponibles.
- El audio de entrada debe convertirse a PCM de 16 bits según la tarjeta; no se documentan otras restricciones de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-de-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen (fr-de dequantized): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/fr-de/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/de_de/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
