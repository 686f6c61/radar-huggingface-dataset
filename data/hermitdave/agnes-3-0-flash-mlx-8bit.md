# hermitdave/Agnes-3.0-Flash-MLX-8bit

## Resumen

Agnes-3.0-Flash es un modelo de lenguaje de 33B parámetros (32.205.067.008 según los safetensors) desarrollado por Agnes-AI, publicado bajo licencia Apache-2.0. Se trata de un transformer híbrido que combina 54 capas recurrentes con Gated DeltaNet y 18 capas de atención global, una arquitectura pensada para reducir el coste computacional del contexto largo manteniendo capacidad de atención completa en puntos estratégicos de la red. Soporta una ventana de contexto de 262.144 tokens y un modo de razonamiento (thinking) activable desde la plantilla de chat.

La ficha que nos ocupa no es el modelo original, sino una conversión a MLX en cuantización afín de 8 bits (group size 64, ~8,50 bits por peso) realizada por el usuario hermitdave, que además injerta la torre de visión de Qwen3.8 y una cabeza MTP (multi-token prediction) nativa de Agnes cuantizada a 4 bits. El resultado es un paquete de ~37,8 GB en 8 shards, orientado a inferencia en Apple Silicon mediante mlx-lm u oMLX, con decodificación especulativa integrada que acelera la generación.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo de 33B con contexto de 256K en hardware de consumo Apple (el autor reporta 21,7 tok/s en un M3 Max de 64 GB); por otro, demuestra una metodología de injerto de cabezas MTP y torres de visión entre arquitecturas compatibles (Qwen3.5/Qwen3.8), útil para quien quiera replicar el proceso. Los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 54 capas recurrentes Gated DeltaNet + 18 capas de atención global; GQA 6:1 (24 q / 4 kv, dim 256); RoPE de 3 ejes; conv causal kernel 4 |
| Parámetros totales | 32.205.067.008 (~33B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Afín de 8 bits, group size 64 (~8,50 bits/peso); cabeza MTP en 4 bits afín (group size 64); pesos en fp16 para serialización |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, repo de ~35,5 GB |
| Tamaño oculto | 5120 |
| Tamaño intermedio | 17408 (nativo Agnes); 19456 en cabeza MTP (padding desde 17408) |
| Modo thinking | Sí, activable/desactivable vía plantilla de chat original |

## Arquitectura y entrenamiento

La arquitectura es un híbrido de atención: 54 capas usan Gated DeltaNet (atención lineal recurrente con compuertas), lo que reduce el coste de memoria y cómputo a contexto largo, mientras que 18 capas mantienen atención global completa para preservar capacidad de recuperación exacta. Emplea GQA con ratio 6:1 (24 cabezas de query, 4 de key/value, dimensión 256), RoPE de tres ejes y un kernel convolucional causal de tamaño 4. El tamaño oculto es 5120 y el intermedio 17408.

La conversión de hermitdave transforma el formato original de Agnes al estándar de Qwen3.5: pliega la FFN paralela en el MLP principal mediante concatenación (intermediate_size 19456), renombra `delta_attn` a `linear_attn` y `global_attn` a `self_attn`, convierte RMSNorm centrado en uno al formato estándar y castea bf16 a fp16 por compatibilidad de serialización. Sobre esa base injerta la cabeza MTP nativa de Agnes (FFN con padding de 17408 a 19456 mediante zero-pad, matemáticamente idéntico) cuantizada a 4 bits, y 333 tensores de la torre de visión de Qwen3.8, byte-idénticos a los originales de Agnes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con modo thinking activable o desactivable desde la plantilla de chat.
- Decodificación especulativa mediante cabeza MTP: 2,46 tokens por ciclo y 85,7 % de tasa de aceptación según el autor.
- Procesamiento de visión: torre de imagen injertada de Qwen3.8 (333 tensores), habilitable con `vlm_mtp_enabled` en oMLX.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o bases de código completas en una sola pasada sobre un Mac con 64 GB de memoria unificada, sin necesidad de GPU dedicada.
- Asistente conversacional privado en Apple Silicon: la cuantización de 8 bits y el soporte de mlx-lm permiten desplegar un chatbot multi-turno en un portátil, manteniendo los datos en el dispositivo.
- Análisis de imágenes con texto: gracias a la torre de visión injertada, se pueden construir flujos de descripción de capturas, extracción de datos de documentos escaneados o respuesta a preguntas sobre imágenes, activando `vlm_mtp_enabled` en oMLX.
- Generación acelerada por MTP en producción de baja latencia: la decodificación especulativa con 85,7 % de aceptación y 1,44× de speedup frente a la versión sin MTP hace viable servir el modelo en entornos donde el throughput por usuario importa, como demos interactivas.
- Prototipado de investigación en arquitecturas híbridas: el paquete sirve para estudiar el comportamiento de Gated DeltaNet frente a atención global y para reproducir la metodología de injerto de cabezas MTP y torres de visión entre modelos compatibles.
- Traducción y generación bilingüe inglés-chino: aunque el soporte multilingüe es limitado, el par en/zh está declarado y cubre casos de localización de documentación técnica o atención al cliente en esos idiomas.
- Evaluación comparativa en hardware de consumo: útil para benchmarks de contexto largo en Mac Studio o MacBook Pro, midiendo degradación de calidad a 128K y 256K tokens sin infraestructura de datacenter.

## Benchmarks y rendimiento

El autor solo publica métricas de throughput en un M3 Max de 64 GB con oMLX y temperatura 0, no resultados de calidad (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Sin MTP | Con MTP | Mejora |
|---|---|---|---|
| Throughput | 15,0 tok/s | 21,7 tok/s | 1,44× |
| Tasa de aceptación | — | 85,7 % | — |
| Tokens por ciclo | — | 2,46 | — |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~37,8 GB para los pesos en 8 bits; añadir overhead de KV cache para contexto largo (crece de forma aproximadamente lineal con la longitud, mitigado por las capas Gated DeltaNet).
- Hardware objetivo: Apple Silicon con memoria unificada. El autor valida en M3 Max de 64 GB; un equipo de 48 GB queda muy justo y uno de 32 GB no es viable.
- GPU NVIDIA: no es el objetivo de esta conversión (formato MLX); para CUDA habría que usar el modelo base original o una conversión GGUF/safetensors estándar.
- Cabe en GPU de consumo: no en el sentido habitual (RTX 4090 de 24 GB no admite los 37,8 GB); sí en Mac con 64 GB o más.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX (colocando el modelo en `~/.omlx/models/hermitdave/` y activando `mtp_enabled` y `vlm_mtp_enabled`).
- Latencia y throughput: 21,7 tok/s con MTP en M3 Max 64 GB, según el autor; no hay datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización de esta ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.0-Flash (MLX 8-bit, esta ficha) | ~33B | 262.144 | 8 bits afín + MTP 4 bits | Apache-2.0 | Hugging Face (hermitdave) |
| Agnes-3.0-Flash (base, Agnes-AI) | ~33B | 262.144 | bf16 original | Apache-2.0 | Hugging Face (Agnes-AI) |
| Qwen3.8 (referencia de compatibilidad) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de Agnes-3.0-Flash con alternativas de la misma categoría; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de esas interfaces.
- La cabeza MTP está cuantizada a 4 bits, lo que puede introducir degradación en la calidad de los tokens especulativos; la tasa de aceptación del 85,7 % se midió solo en M3 Max con temperatura 0.
- El injerto de la torre de visión de Qwen3.8 y el padding de la FFN MTP son modificaciones no oficiales: aunque el autor afirma identidad matemática, no hay validación independiente de calidad.
- Riesgo de alucinación inherente a modelos de 33B, no cuantificado en la información disponible; el modo thinking puede aumentar la latencia sin garantía de mejora en tareas simples.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Agnes-AI/Agnes-3.0-Flash y de los componentes injertados de Qwen3.8 antes de redistribuir.
- Solo 59 descargas y 1 like en el momento de la consulta: ecosistema pequeño, poca validación comunitaria.
- El contexto de 262.144 tokens exige memoria adicional para la KV cache; en equipos de 64 GB puede ser necesario limitar la longitud efectiva o usar cuantización de caché.
- La conversión está atada al ecosistema MLX; no es portable directamente a vLLM, TGI o llama.cpp sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Agnes-3.0-Flash-MLX-8bit
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Herramienta de conversión (Hermes Agent, Nous Research): https://hermes-agent.nousresearch.com
- Librería de inferencia mlx-lm: no disponible en la información proporcionada
- Repositorio oMLX: no disponible en la información proporcionada
