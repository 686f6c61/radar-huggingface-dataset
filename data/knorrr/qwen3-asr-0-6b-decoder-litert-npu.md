# Knorrr/qwen3-asr-0.6b-decoder-litert-npu

## Resumen

`Knorrr/qwen3-asr-0.6b-decoder-litert-npu` es una conversión comunitaria del decodificador de texto (el "thinker" o modelo de lenguaje) del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B de Alibaba Qwen, empaquetado en formato LiteRT/TFLite para ejecutarse en la NPU Hexagon (HTP) del SoC Qualcomm Snapdragon 8 Gen 3 (SM8650). El autor, Knorrr (atribuido en la model card a LineProbe), toma el checkpoint `Qwen/Qwen3-ASR-0.6B` en el commit `5eb144179a02acc5e5ba31e748d22b0cf3e303b0` y exporta únicamente el decodificador, dejando el codificador de audio a cargo del paquete `litert-community/Qwen3-ASR-0.6B`.

La motivación técnica es concreta: el grafo `decode` de los ficheros por chip de litert-community desbordaba FP16 en el HTP, porque el flujo residual de Qwen3 alcanza valores cercanos a 5.800 y su cuadrado en RMSNorm supera el máximo de FP16 (65.504), provocando que todos los logits devolvieran 131008. Esta conversión normaliza cada fila por su valor máximo antes de RMSNorm (equivalente en FP32) e incorpora una caché de clave/valor (KV cache) en lugar de reprocesar todas las posiciones en cada paso.

Es relevante para desarrolladores que quieran ejecutar ASR de forma local y eficiente en dispositivos móviles Android con NPU Qualcomm, sin depender de la nube, con un decodificador de 0,6B parámetros y pesos FP16. El repositorio ocupa 1,5 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3 "thinker" language model) con KV cache; exportado a LiteRT/TFLite con firmas `prefill` y `step` |
| Parametros totales | 0,6B (decodificador de texto; el codificador de audio se toma de `litert-community/Qwen3-ASR-0.6B`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; la cache del grafo `step` tiene 135 slots (0..133 de cache + 134 para el token actual) y el `prefill` procesa 70 embeddings de prompt |
| Tipos de cuantizacion | FP16 (pesos embebidos fp16, dequantizados en runtime) |
| Idiomas soportados | no disponible (la model card no los enumera; el modelo base Qwen3-ASR es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tflite` (compilado AOT con `ai-edge-litert-sdk-qualcomm` 2.4.1 / QAIRT 2.52 para SM8650) + `embed.f16` (tabla de embeddings 151936 x 1024 FP16 little-endian) |

## Arquitectura y entrenamiento

El modelo es el decodificador de texto de Qwen3-ASR-0.6B, un transformer decoder con 28 capas, 8 cabezas de atención y dimensión de cabeza 128 (según las formas de los tensores de la KV cache: `[28,8,70,128]` en `prefill` y `[28,8,134,128]` en `step`), con `rope theta` de 1e6 y vocabulario de 151.936 tokens. La tabla de embeddings `embed_tokens` está atada (tied) a la cabeza de salida. El grafo `step` aplica una máscara aditiva de `[1,135]` con `-30000` en las posiciones enmascaradas y devuelve logits de `[1,151936]` junto con la clave y el valor del token actual.

La innovación técnica de esta conversión es doble: por un lado, la normalización por fila antes de RMSNorm evita el desbordamiento FP16 en el HTP (donde el flujo residual de Qwen3 alcanza ~5.800 y su cuadrado excede 65.504); por otro, la incorporación de KV cache reduce el coste de decodificación al no reprocesar todas las posiciones en cada paso. Los grafos se compilaron con `weight sharing` activado y dos firmas (`prefill` y `step`), cada una con una única operación de dispatch. La verificación se realizó en el simulador HTP x86 de Qualcomm (QAIRT 2.52, grafos compilados sin weight sharing), donde los tokens coinciden exactamente con el modelo PyTorch FP32 en un clip de prueba en inglés.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en el modelo base; esos datos pertenecen a la model card de `Qwen/Qwen3-ASR-0.6B`, no incluida en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) extremo a extremo mediante decodificador de texto acoplado a un codificador de audio externo.
- Decodificación autoregresiva con KV cache (firmas `prefill` y `step`).
- Ejecución en NPU Qualcomm Hexagon (HTP) del Snapdragon 8 Gen 3 (SM8650) mediante LiteRT/TFLite.
- Soporte de prompt de 70 embeddings (ventana de prefill del grafo `prefill`).
- Capacidades multilingües: no disponible en la información proporcionada (el modelo base Qwen3-ASR es multilingüe, pero no se enumeran idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Vision / audio: el decodificador es solo texto; el audio lo procesa el codificador de `litert-community/Qwen3-ASR-0.6B`.

## Casos de uso

- Transcripción local en dispositivos Android de gama alta: integrar el decodificador en una app Android que ejecute el codificador de audio de `litert-community/Qwen3-ASR-0.6B` y este decodificador en la NPU Hexagon del Snapdragon 8 Gen 3, permitiendo dictado y transcripción sin conexión con latencia baja y sin enviar audio a la nube.
- Subtitulado y notas de voz en tiempo real: usar la KV cache (`step` con 135 slots) para decodificar tokens de forma incremental sobre streaming de audio, reduciendo el coste frente a reprocesar todo el contexto en cada paso.
- Asistentes de voz en el dispositivo: combinar el ASR local con un LLM pequeño o reglas para comandos de voz en vehículos, wearables o dispositivos IoT con SoC Snapdragon 8 Gen 3, manteniendo la privacidad del audio.
- Accesibilidad: transcripción en vivo para personas con discapacidad auditiva en entornos sin cobertura, aprovechando el procesamiento íntegro en NPU y el bajo consumo energético frente a GPU o CPU.
- Investigación en ASR en el borde (edge): banco de pruebas para estudiar cuantización FP16, estabilidad numérica en RMSNorm y estrategias de KV cache en aceleradores HTP, con scripts de conversión y referencia PyTorch incluidos en `conversion/`.
- Pipelines de evaluación y verificación: usar el simulador HTP x86 de Qualcomm (QAIRT 2.52) para validar paridad numérica frente al modelo FP32 antes de desplegar en dispositivo, tal como hizo el autor con un clip en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única verificación reportada es cualitativa: en el simulador HTP x86 de Qualcomm (QAIRT 2.52), los tokens generados coinciden exactamente con el modelo PyTorch FP32 en un clip de prueba en inglés.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 1,5 GB; los pesos del decodificador están en FP16 y la tabla de embeddings (`embed.f16`) son 151936 x 1024 x 2 bytes ≈ 311 MB. La KV cache del grafo `step` es `[28,8,134,128]` por clave y valor en FP16.
- GPU/NPU recomendadas: NPU Hexagon (HTP) del Qualcomm Snapdragon 8 Gen 3 (SM8650), para la que está compilado AOT con `ai-edge-litert-sdk-qualcomm` 2.4.1 (QAIRT 2.52). No está pensado para GPU de escritorio.
- ¿Cabe en consumer GPU? No aplica: el artefacto es un `.tflite` compilado específicamente para SM8650 y no es portable a GPU NVIDIA/AMD sin reconversión.
- Opciones de despliegue: LiteRT (`ai-edge-litert`) con el SDK de Qualcomm; verificación en el simulador HTP x86 de QAIRT 2.52. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son compatibles con este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Knorrr/qwen3-asr-0.6b-decoder-litert-npu` | 0,6B (decodificador) | 135 slots de cache en `step`; 70 en `prefill` | LiteRT/TFLite para SM8650 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `litert-community/Qwen3-ASR-0.6B` | 0,6B (completo, con codificador de audio) | no disponible | LiteRT/TFLite por chip | Apache-2.0 (heredada) | Hugging Face |
| `Qwen/Qwen3-ASR-0.6B` | 0,6B | no disponible | safetensors (PyTorch) | Apache-2.0 | Hugging Face |

La diferencia clave frente a `litert-community/Qwen3-ASR-0.6B` es que esta conversión corrige el desbordamiento FP16 del grafo `decode` en el HTP e incorpora KV cache, mientras que la versión de litert-community reprocesa todas las posiciones en cada paso. Frente al modelo original `Qwen/Qwen3-ASR-0.6B`, esta versión está optimizada para NPU móvil y no es directamente ejecutable en PyTorch.

## Limitaciones y advertencias

- Es una conversión comunitaria, no un lanzamiento oficial de Qwen ni de Google; el autor lo indica explícitamente ("Not a Qwen or Google release").
- El artefacto está compilado específicamente para el Snapdragon 8 Gen 3 (SM8650); no funcionará en otros SoC Qualcomm ni en GPU/CPU genéricas sin recompilación.
- Solo incluye el decodificador de texto; requiere el codificador de audio de `litert-community/Qwen3-ASR-0.6B` (firma `encode`, 70 embeddings de prompt) para funcionar de extremo a extremo.
- La verificación de paridad se realizó únicamente en un clip de prueba en inglés sobre el simulador HTP x86; no hay validación en dispositivo real ni en otros idiomas reportada.
- La ventana de contexto está acotada por la cache de 135 slots en el grafo `step` y 70 embeddings en `prefill`; no está pensada para transcripciones muy largas sin mecanismos adicionales de ventana deslizante.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada (dependen del modelo base Qwen3-ASR-0.6B).
- Licencia Apache-2.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado y sin validación comunitaria.
- No se enumeran idiomas soportados en la model card; no asumir cobertura multilingüe sin verificar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Knorrr/qwen3-asr-0.6b-decoder-litert-npu
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Paquete LiteRT de referencia (codificador de audio): https://huggingface.co/litert-community/Qwen3-ASR-0.6B
- Commit del modelo base citado: `5eb144179a02acc5e5ba31e748d22b0cf3e303b0`
