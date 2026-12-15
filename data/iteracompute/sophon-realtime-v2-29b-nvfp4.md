# IteraCompute/Sophon-Realtime-v2-29B-NVFP4

## Resumen

Sophon-Realtime-v2-29B-NVFP4 es una cuantización en precisión mixta NVFP4 (W4A16) del modelo adventists-ai/Sophon-Realtime-v2-29B, publicada por IteraCompute. El modelo original es un agente de voz full-duplex de 29B parámetros que combina un "Thinker" de razonamiento híbrido Gated DeltaNet + Attention (27B), un sintetizador de voz "Talker" en tiempo real, una torre de audio de 24 capas y un codificador de visión de 27 bloques, con soporte de razonamiento mientras habla ("thinks while it talks").

La relevancia de esta versión radica en la reducción de huella de memoria: el Thinker pasa de 50,82 GiB en BF16 a 18,26 GiB (-64,1%) y el paquete completo de 56,08 GiB a 23,51 GiB (-58,1%), lo que permite desplegar el agente completo en una sola GPU de 32 GB (RTX 5090) o 40-48 GB (A100/L40S). La cuantización emplea NVFP4 E2M1 con group_size=16, escalas por bloque FP8-E4M3 y escalas globales co-fusionadas, manteniendo en BF16 nativo todos los subsistemas acústicos, de visión y recurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + Attention (Thinker, 64 capas) + Talker + Audio Tower (24 capas) + Vision Encoder (27 bloques) |
| Parametros totales | 29B (modelo base); Thinker 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, group_size=16, escalas FP8-E4M3); subsistemas acústicos/visión/recurrentes en BF16 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), ONNX, vLLM |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida denominada DuplexJevHybridForConditionalGeneration: un Thinker de 64 capas que combina Gated DeltaNet (estado recurrente con parámetros de decaimiento y convolución: in_proj_a, in_proj_b, A_log, dt_bias, conv1d) con atención estándar, junto a un Talker de síntesis de voz en streaming, una torre de audio de 24 capas para ASR y un codificador de visión de 27 bloques. El pipeline es audio-to-audio con capacidad full-duplex.

La cuantización NVFP4 afecta a 400 matrices lineales densas del Thinker (gate_proj/up_proj, q_proj/k_proj/v_proj, in_proj_qkv/in_proj_z) con escalas globales co-fusionadas bit a bit, logrando un SQNR medio de 20,461 dB (mínimo 20,43 dB, RMSE ≈ 9,48%). Se preservan en BF16 nativo el Talker completo (3,59 GiB + 0,64 GiB del tokenizador de voz), los adaptadores de identidad (0,16 GiB), las 391 capas audio_tower.*, el multi_modal_projector.*, el vision/visual.safetensors completo (0,86 GiB, 333 tensores), los 48 parámetros recurrentes de Gated DeltaNet, embed_tokens y lm_head. Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de voz full-duplex con razonamiento concurrente ("thinks while it talks")
- Speech-to-speech en tiempo real con baja latencia de streaming
- Razonamiento multi-paso integrado en la conversación
- Comprensión de audio (ASR vía Audio Tower de 24 capas)
- Capacidades de visión (codificador de 27 bloques, modo audio+visión)
- Soporte multilingüe: inglés, chino, japonés, coreano, alemán, francés y español
- Identidad de voz personalizable mediante adaptadores de identidad
- Integración con vLLM para despliegue de alto rendimiento
- Soporte de tool calling / function calling: no disponible en la información proporcionada
- Soporte de agentes: orientado a voice-agent en tiempo real

## Casos de uso

- Atención al cliente por voz en tiempo real: el modelo gestiona conversaciones full-duplex con razonamiento concurrente, permitiendo respuestas naturales mientras procesa la intención del usuario, con soporte multilingüe en siete idiomas.
- Agentes de voz para call centers: el despliegue en una sola RTX 5090 de 32 GB reduce costes de infraestructura frente a los 80 GB H100 requeridos por la versión BF16.
- Asistentes de escritorio con interfaz de voz: integrable en aplicaciones tipo IteraBot Desktop que requieren síntesis de voz de baja latencia y razonamiento en el mismo modelo.
- Sistemas de accesibilidad con entrada de audio y visión: el modo audio+visión permite describir escenas o leer texto capturado por cámara mientras se mantiene una conversación hablada.
- Análisis de llamadas y transcripción con razonamiento: la torre de audio ASR combinada con el Thinker permite transcribir y razonar sobre el contenido en una sola pasada.
- Prototipado de agentes conversacionales en investigación: la licencia Apache-2.0 y los pesos abiertos permiten experimentación sin restricciones comerciales.
- Despliegue edge en estaciones de trabajo con GPU Blackwell: la cuantización NVFP4 está optimizada para RTX 5090 y arquitecturas Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (pesos Thinker) | 20,461 dB |
| SQNR mínimo | 20,43 dB |
| RMSE | ≈ 9,48% |
| Reducción Thinker | 50,82 GiB → 18,26 GiB (-64,1%) |
| Reducción bundle completo | 56,08 GiB → 23,51 GiB (-58,1%) |

## Requisitos de hardware

- VRAM para inferencia: 18,26 GiB (Thinker cuantizado) / 23,51 GiB (bundle completo con Talker, Audio Tower y Vision Encoder en BF16)
- GPU recomendadas: 1× RTX 5090 (32 GB), A100 40 GB, L40S 40-48 GB
- Versión BF16 original: requiere 1× H100 80 GB (56,08 GiB)
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) gracias a la cuantización NVFP4; no en GPUs de 24 GB
- Opciones de despliegue: vLLM (librería principal), formato ONNX disponible, compressed-tensors
- Latencia y throughput estimados: no disponible

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-v2-29B-NVFP4 | 29B | no disponible | NVFP4 W4A16 | Apache-2.0 | Hugging Face (IteraCompute) |
| Sophon-Realtime-v2-29B (BF16) | 29B | no disponible | BF16 | Apache-2.0 | Hugging Face (adventists-ai) |
| Sophon-Realtime-v2-29B-MXFP4 | 29B | no disponible | MXFP4 | Apache-2.0 | Hugging Face (IteraCompute) |

La alternativa MXFP4 del mismo autor es el gemelo de cuantización para arquitecturas que prefieren microscaling MXFP4 en lugar de NVFP4. La versión BF16 del modelo base requiere 80 GB de VRAM. No se dispone de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de voz multilingüe, es probable que herede sesgos acústicos y de idioma del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; el razonamiento concurrente en tiempo real puede incrementar el riesgo en respuestas habladas.
- Limitaciones de contexto: la longitud de contexto no está documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones significativas, pero se recomienda verificar los términos del modelo base.
- Caveat de cuantización: la cuantización NVFP4 solo es compatible con GPUs Blackwell (RTX 5090) y arquitecturas con soporte NVFP4; en GPUs Ampere/Hopper puede requerir fallback o no funcionar de forma nativa.
- Fidelidad: el SQNR de 20,46 dB y RMSE del 9,48% implican una pérdida de precisión no despreciable en el Thinker; para tareas de razonamiento crítico conviene validar frente a la versión BF16.
- El modelo tiene 1 descarga y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Sophon-Realtime-v2-29B-NVFP4
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Gemelo MXFP4: https://huggingface.co/IteraCompute/Sophon-Realtime-v2-29B-MXFP4
- Colección NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
