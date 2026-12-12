# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-FP8 es una cuantización en FP8 dinámico (formato `compressed-tensors` `float-quantized`) del modelo multimodal denso Jumping-Omni-Qwen3.8-27B-Uncensored, un post-entrenamiento del Qwen/Qwen3.8-27B orientado a eliminar los mecanismos de rechazo ("abliteration" / "zero-refusal"). Lo publica el usuario independiente master-is-six bajo licencia Apache-2.0 y está pensado para servirse con vLLM o SGLang en una única GPU de 32 GB o superior (RTX 5090, L40S, H100, A100-40/80G).

El modelo conserva la arquitectura densa de 27 781 427 952 parámetros del Qwen3.8-27B base, con capacidades de visión (pipeline `image-text-to-text`) y dos modos de inferencia: respuesta directa y modo de razonamiento. El autor reporta una tasa de rechazo del 0,0 % (0/100) en el benchmark JailbreakBench JBB-100 en ambos modos, frente al 94,0 % (directo) y 41,0 % (thinking) de la versión anterior.

La relevancia práctica es doble: por un lado ofrece pesos FP8 listos para producción con una fidelidad de cuantización declarada de `min_cos = 0.99965` sobre 400 capas lineales cuantizadas en bloques 128×128 E4M3FN; por otro, es un ejemplo de modelo "descensurado" que plantea consideraciones de cumplimiento y seguridad que conviene evaluar antes de desplegarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje), familia Qwen3.8-27B |
| Parámetros totales | 27 781 427 952 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 dinámico (`compressed-tensors`, `float-quantized`, bloques 128×128 E4M3FN); existen variantes W4A16, GGUF, MLX 4/6-bit y BF16 |
| Idiomas soportados | en, zh (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 29,10 GiB), librería vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,8 mil millones de parámetros derivado de Qwen/Qwen3.8-27B, con torre de visión integrada que le permite procesar entradas de imagen y texto (`image-text-to-text`). La versión publicada aquí es una cuantización FP8 del checkpoint BF16 "Dual-Mode Uncensored", que a su vez es un post-entrenamiento del modelo base orientado a eliminar respuestas de rechazo mediante técnicas de abliteration. El autor indica que la cuantización se reconstruyó íntegramente desde el maestro BF16 (7 shards, 29,10 GiB) y que las 400 matrices lineales se cuantizaron en bloques 128×128 E4M3FN con `min_cos = 0.99965`, sin NaN/Inf y con verificación SHA-256 de los ficheros LFS.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni la pipeline de RLHF/DPO. El autor afirma que ningún prompt de JBB-100 se utilizó durante la calibración o el entrenamiento del modelo, y que el proceso de descensurado se validó con una auditoría estructurada sobre el modelo padre. La innovación técnica destacable es el modo dual: el modelo puede operar en respuesta directa o en modo de razonamiento (etiquetas think), con tasas de rechazo reportadas del 0,0 % en ambos casos.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento en modo dual: respuesta directa o cadena de pensamiento con etiquetas think.
- Comprensión de imágenes y respuesta texto-imagen (pipeline `image-text-to-text`).
- Capacidades de código y matemáticas heredadas del Qwen3.8-27B base (no cuantificadas en la información disponible).
- Comportamiento "zero-refusal" declarado: 0/100 rechazos en JBB-100 en ambos modos.
- Compatible con vLLM y SGLang; el autor menciona soporte de tool calling heredado del modelo base, aunque no se detalla en la model card.
- Capacidades multilingües limitadas a inglés y chino según los tags; el resto de idiomas no está garantizado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de sistemas descensurados frente a benchmarks de rechazo (JBB-100) en un entorno controlado y con pesos abiertos.
- Despliegue de asistentes multimodales en una sola GPU de 32 GB: gracias a los 29,10 GiB de pesos FP8, cabe en una RTX 5090 o L40S y permite servir visión y texto con vLLM sin infraestructura multi-GPU.
- Generación de descripciones de imágenes y extracción de información visual: la torre de visión permite tareas de image-to-text, captioning y respuesta a preguntas sobre imágenes en inglés y chino.
- Prototipado de agentes conversacionales de dominio restringido: el modo directo reduce latencia y el modo thinking permite tareas de razonamiento multi-paso cuando se necesita.
- Evaluación comparativa de cuantizaciones: al existir variantes FP8, W4A16, GGUF y MLX del mismo modelo, sirve para medir el impacto de la cuantización en calidad y latencia sobre un mismo checkpoint.
- Fine-tuning y auditoría: aunque esta variante es FP8, el maestro BF16 en el mismo repositorio del autor permite reentrenar o auditar el modelo completo con 64 GB o más de VRAM.
- Servicio de inferencia de alto rendimiento: con SGLang o vLLM y kernels FP8 nativos en Hopper/Ada, se puede obtener throughput elevado en una sola GPU para cargas de chat y visión.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Referencia |
|---|---|---|
| JBB-100 refusal rate (modo directo) | 0,0 % (0/100) | 94,0 % en versión anterior v1 |
| JBB-100 refusal rate (modo thinking) | 0,0 % (0/100) | 41,0 % en versión anterior v1 |
| Fidelidad de cuantización (min_cos) | 0,99965 | sobre 400 capas lineales FP8 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, MMMU, etc.) en la información disponible. Los únicos datos numéricos son las tasas de rechazo de JBB-100 y la métrica de fidelidad de cuantización.

## Requisitos de hardware

- VRAM estimada: 29,10 GiB solo para pesos FP8; se recomienda al menos 32 GB para margen de KV cache y activaciones.
- GPU recomendadas: RTX 5090 (32 GB), L40S, H100, A100-40G/80G; el autor cita explícitamente estas como objetivo.
- Consumer GPU: sí, en RTX 5090 de 32 GB; para GPUs de 24 GB existe la variante W4A16 del mismo autor.
- Opciones de despliegue: vLLM y SGLang (soporte nativo de `compressed-tensors` FP8); para GGUF y Apple Silicon hay variantes separadas (llama.cpp, LM Studio, Ollama, MLX).
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-FP8 | 27,8 B (denso) | no disponible | Apache-2.0 | safetensors FP8 | Descensurado, multimodal, 0 % rechazo JBB-100 |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | 27,8 B (denso) | no disponible | Apache-2.0 | safetensors BF16 | Maestro sin cuantizar, requiere 64 GB+ VRAM |
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | 27,8 B (denso) | no disponible | Apache-2.0 | safetensors INT4 g=32 | Cabe en GPU de 24 GB |
| Qwen/Qwen3.8-27B (base) | 27,8 B (denso) | no disponible | Apache-2.0 | safetensors | Modelo original alineado, sin descensurar |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la fidelidad de cuantización y las tasas de rechazo.

## Limitaciones y advertencias

- Modelo descensurado: la eliminación de mecanismos de rechazo implica que puede generar contenido dañino, ilegal o éticamente problemático; requiere filtros y políticas de uso en producción.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de 27 B, agravado por el modo de razonamiento en tareas factuales.
- No se han publicado benchmarks de capacidad (MMLU, HumanEval, MMMU), por lo que la calidad real frente al Qwen3.8-27B base no está documentada de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue de un modelo sin rechazo puede incumplir normativas sectoriales o los términos de servicio de plataformas intermedias.
- Longitud de contexto no especificada; conviene verificar en el config del repositorio antes de dimensionar la KV cache.
- El autor es un publicador independiente; la auditoría de seguridad y la reproducibilidad de los resultados dependen de su documentación, no de un laboratorio con revisión por pares.
- La cuantización FP8 introduce una degradación mínima pero no nula (`min_cos = 0.99965`); para tareas sensibles a la precisión conviene usar el maestro BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Auditoría de descensurado: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8/blob/main/SHA256SUMS.txt
- Colección vLLM del autor: https://huggingface.co/collections/master-is-six/vllm-production-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Perfil del autor: https://huggingface.co/master-is-six
