# csukuangfj/sherpa-onnx-tiny-asr-zipformer-de-int8

## Resumen

TinyASR Zipformer (de) es un paquete de modelos ONNX para reconocimiento automático del habla (ASR) en alemán, exportado por csukuangfj desde el checkpoint desquantizado francés-alemán de TelegramMessenger/TinyASR. El modelo base es un Zipformer, una arquitectura de tipo transformer con atención lineal y capas recurrentes, optimizado para transcripción de voz en Streaming y offline. El repositorio publica los componentes encoder, decoder y joiner en formato ONNX cuantizado a INT8 para su uso con el runtime sherpa-onnx.

El modelo resuelve la transcripción de audio en alemán en entornos de baja latencia y recursos limitados, empaquetándose en un repositorio de apenas 0,1 GB. Es relevante porque ofrece una ruta de despliegue práctica (sherpa-onnx) con soporte nativo de TinyASR Zipformer a través del pull request 4641 del repositorio k2-fsa/sherpa-onnx, y porque mantiene el decoder recurrente en FP32 mientras cuantiza encoder y joiner, reduciendo el coste manteniendo estabilidad numérica.

No se dispone de información sobre el número exacto de parámetros ni la longitud de contexto de audio en la documentación proporcionada; el etiquetado indica únicamente el idioma alemán (`de`) y la tarea `automatic-speech-recognition`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder-decoder-joiner, ASR transducer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (ONNX Runtime dynamic quantization) en encoder y joiner; decoder en FP32 |
| Idiomas soportados | alemán (de) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.int8.onnx`), `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un Zipformer transducer típico de ASR: un encoder que procesa las características acústicas, un decoder recurrente que modela el histórico de tokens y un joiner que combina ambos para predecir el siguiente token. Los pesos provienen del checkpoint desquantizado `fr-de/model.dequantized.safetensors` de TelegramMessenger/TinyASR (SHA-256 `19893e6e4377780f2636779680c6eedee512498f2fb7038c7a78d9e093e5c70b`), y la exportación se realiza con `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que convierte los grafos FP32 a INT8 mediante cuantización dinámica de ONNX Runtime y transforma `tokens.json` en `tokens.txt`.

No se proporcionan detalles sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF/DPO o ajuste fino supervisado. Tampoco se describe innovación técnica adicional más allá de la propia arquitectura Zipformer y del esquema de cuantización selectiva (decoder en FP32).

## Capacidades

- Reconocimiento automático del habla en alemán, en modo offline y streaming según el uso con sherpa-onnx.
- Salida de transcripciones a nivel de token mediante el transducer encoder-decoder-joiner.
- Inferencia eficiente con modelos ONNX cuantizados a INT8 en encoder y joiner.
- Compatibilidad con builds de sherpa-onnx que incluyan soporte TinyASR Zipformer (PR 4641).
- Conversión de audio a PCM de 16 bits documentada para pruebas con muestras de Google FLEURS (de_de).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni multilingüismo distinto del alemán.

## Casos de uso

- Transcripción de audio en alemán en dispositivos con recursos limitados: el paquete compacto (0,1 GB) y la cuantización INT8 permiten ejecutar ASR local en CPU o GPU de gama baja mediante sherpa-onnx.
- Subtitulado y transcripción de reuniones en alemán: el transducer con decoder recurrente puede transcribir audio de forma continua, apto para pipelines de streaming compatibles con sherpa-onnx.
- Integración en aplicaciones de escritorio o móviles con sherpa-onnx: al proporcionar los tres grafos ONNX y el vocabulario (`tokens.txt`), se puede enlazar directamente en el runtime nativo de sherpa-onnx sin dependencias de framework pesado.
- Servicios de atención al cliente con voz en alemán: el modelo puede transcribir consultas de usuarios en tiempo real y alimentar sistemas de comprensión posteriores.
- Archivado y búsqueda de grabaciones en alemán: transcripción offline por lotes para indexar audio histórico con sherpa-onnx como motor de ASR.
- Evaluación y prototipado de ASR alemán: útil como baseline reproducible dado el checkpoint público y los scripts de exportación referenciados.
- Investigación en cuantización ONNX para ASR: comparación de precisión FP32 frente a INT8 con encoder y joiner cuantizados y decoder en FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; por tamaño y formato ONNX INT8, es plausible su ejecución en CPU y en GPU de gama baja mediante sherpa-onnx.
- Cabe en GPU consumer: no se confirma en la documentación; el tamaño del paquete sugiere que sí es viable en hardware consumer, pero no hay datos oficiales.
- Opciones de despliegue: sherpa-onnx es la vía documentada, con build que incluya soporte TinyASR Zipformer (PR 4641). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-de-int8 | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (repositorio público) |
| TelegramMessenger/TinyASR (checkpoint fr-de) | no disponible | no disponible | no disponible | GPL-3.0 (según el paquete) | Hugging Face |
| Otras variantes sherpa-onnx Zipformer | no disponible | no disponible | no disponible | variable | Hugging Face / k2-fsa |

No se dispone de datos suficientes en la información proporcionada para comparar métricas de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para alemán (`de`); no hay evidencia de soporte multilingüe más allá del checkpoint fr-de subyacente.
- La licencia GPL-3.0 implica obligaciones copyleft para uso comercial y redistribución; es un caveat importante en producción.
- Requiere una build de sherpa-onnx con soporte TinyASR Zipformer (PR 4641); versiones anteriores no son compatibles.
- Es imprescindible respetar la combinación `decoder.onnx` (FP32) con `encoder.int8.onnx` y `joiner.int8.onnx`; el decoder recurrente no está cuantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recién publicado y sin validación comunitaria amplia.
- No hay datos publicados de sesgos, tasas de alucinación, WER ni benchmarks; el rendimiento real debe validarse en el caso de uso concreto.
- La documentación menciona pruebas con audio de Google FLEURS (CC BY 4.0); el uso de ese dataset está sujeto a su propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-de-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint desquantizado fr-de: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/fr-de/model.dequantized.safetensors
- Directorio de checkpoints TinyASR: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Pull request de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS (de_de): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
