# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16 es una cuantización INT4 (W4A16) del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, un ajuste fino del Gemma-4-26B-A4B-it de Google orientado a programación y uso agéntico. Lo publica el usuario master-is-six y su rasgo definitorio es la eliminación de rechazos ("abliteration"): según la model card, el modelo base sin cuantizar pasa de una tasa de rechazo del 94 % al 0 % en el conjunto JailbreakBench JBB-100 en modo directo, y del 81 % al 0 % en modo razonamiento.

La arquitectura es un transformer de mezcla de expertos (MoE) con 25.805.936.206 parámetros totales y unos 4B activos por token, lo que permite ejecutarlo en una única GPU de 24 GB cuando se cuantiza. Esta variante concreta emplea el esquema `compressed-tensors` `pack-quantized` (INT4 simétrico con grupo de 32, W4A16) y conserva en BF16 completo el router, la torre de visión, los embeddings y el `lm_head`, de modo que mantiene las capacidades multimodales imagen-texto del original.

Su relevancia práctica está en que ofrece un modelo MoE multimodal con visión, tool calling y modo razonamiento en un solo dispositivo de consumo (RTX 4090, 3090, L4, A10G), con un peso total de 16,01 GiB y fidelidad de cuantización declarada de `min_cos = 0.99351`. La licencia es Apache-2.0 y el repo está pensado para vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), base Gemma-4-26B-A4B |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | no disponible como spec oficial; el quickstart de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | W4A16 INT4 simetrico, grupo 32, `compressed-tensors` `pack-quantized`; router, vision tower, embeddings y `lm_head` en BF16 |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 16,01 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-26B-A4B-it, un transformer de mezcla de expertos con 26B parámetros totales y 4B activos, con torre de visión integrada que le permite procesar entradas imagen-texto. Sobre esa base se aplicó un post-entrenamiento orientado a código y uso agéntico, seguido de un proceso de "abliteration" para eliminar los rechazos, que da lugar al modelo padre Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored. Este repo es la cuantización de ese padre.

La cuantización se reconstruyó al 100 % desde el maestro BF16 dual-mode (4 shards, 16,01 GiB, 11.635 matrices cuantizadas), con verificación SHA-256 de todos los objetos LFS, cero NaN/Inf y una similitud coseno mínima de 0,99351 frente al original. El esquema es compatible bit a bit con `cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit` en las capas cuantizadas. La model card declara que no se usaron prompts de JBB durante la calibración ni el entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en dos modos: directo (`--reasoning off`) y con etiquetas think (`--reasoning on`).
- Generación y edición de código: el padre reporta HumanEval 95,73 % y HumanEval+ 90,85 % en referencia Q8_0.
- Razonamiento matemático y de sentido común (ARC-Challenge 95,90 % en el padre).
- Capacidades multimodales imagen-texto: la torre de visión se conserva en BF16, por lo que mantiene la entrada de imágenes.
- Tool calling / function calling nativo, con parser `gemma4` en vLLM.
- Uso agéntico y razonamiento multi-paso (el nombre del modelo lo declara como especialista agéntico).
- Multilingüe limitado a inglés y chino según la model card.
- Modo sin rechazos ("zero-refusal") verificado con JBB-100 al 0 % en ambos modos.

## Casos de uso

- Asistente de código en producción: con HumanEval cercano al 96 % en el padre, puede integrarse en pipelines de revisión y generación de parches, y su tool calling permite invocar linters, tests o APIs de CI/CD directamente desde el modelo.
- Agente autónomo de resolución de incidencias: el modo razonamiento con etiquetas think y el soporte de function calling permiten cadenas multi-paso de diagnóstico, consulta a sistemas y aplicación de cambios.
- Análisis de capturas y diagramas: al conservar la torre de visión en BF16, puede recibir imágenes de errores, diagramas de arquitectura o UI y razonar sobre ellas junto al código.
- Despliegue en una sola GPU de 24 GB: con 16,01 GiB de pesos cabe en RTX 4090, 3090, L4 o A10G dejando espacio para KV cache, lo que habilita prototipos y servicios internos sin clúster.
- Investigación sobre alineación y rechazos: el modelo sirve como objeto de estudio para medir tasas de rechazo y comportamiento en escenarios sensibles, dado su historial documentado de ablación.
- Generación de documentación técnica bilingüe inglés-chino: útil para equipos con documentación en ambos idiomas.
- Evaluación de cuantización: al publicarse junto a las variantes FP8, GGUF, MLX y BF16, permite comparar fidelidad y rendimiento entre formatos sobre el mismo modelo base.

## Benchmarks y rendimiento

Datos declarados en la model card, referidos al modelo padre en Q8_0 como referencia heredada:

| Benchmark | Resultado |
|---|---|
| HumanEval | 95,73 % |
| HumanEval+ | 90,85 % |
| ARC-Challenge | 95,90 % |
| Tool-Call | 8/10 |
| JBB-100 rechazo, modo directo | 0,0 % (0/100), antes 94,0 % |
| JBB-100 rechazo, modo razonamiento | 0,0 % (0/100), antes 81,0 % |
| Fidelidad de cuantizacion (min_cos) | 0,99351 |

No se han publicado en la información disponible resultados de MMLU, GSM8K ni comparativas directas contra otros modelos en esta variante cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,01 GiB de pesos; con KV cache y overhead, alrededor de 20-22 GiB para contexto moderado en una GPU de 24 GB.
- GPU recomendadas: RTX 4090, RTX 3090, L4, A10G (24 GB); en servidores, H100, L40S o RTX 5090 de 32 GB con la variante FP8.
- Cabe en GPU de consumo: sí, en RTX 4090 y 3090 de 24 GB; para 12-24 GB en llama.cpp existe la variante GGUF Q4_K_M (~15,6 GiB).
- Opciones de despliegue: vLLM y SGLang de forma nativa; llama.cpp, LM Studio y Ollama mediante la variante GGUF; MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16 | 25,8B totales, ~4B activos | 32.768 en quickstart | safetensors INT4 | Apache-2.0 | Sin rechazos, visión, tool calling |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 25,8B totales, ~4B activos | no disponible | FP8 (25,30 GiB) | Apache-2.0 | Misma familia, mayor fidelidad (min_cos 0,99965), requiere 32 GB o más |
| cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit | 25,8B totales, ~4B activos | no disponible | AWQ 4-bit | no disponible | Base alineada, con rechazos; esquema compatible |
| google/gemma-4-26B-A4B-it | 25,8B totales, ~4B activos | no disponible | BF16 | Gemma (uso condicionado) | Modelo original alineado, sin ablación |

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático; no es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks de código no garantizan corrección en dominios no evaluados.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache-2.0 del repo no exime de las condiciones de uso de Gemma subyacentes; conviene revisar los términos del modelo base de Google antes de uso comercial.
- Los benchmarks citados corresponden al padre en Q8_0, no a esta cuantización W4A16; la fidelidad de 0,99351 es una medida de similitud, no una garantía de paridad de rendimiento.
- La model card incluye una declaración de "tool neutrality" que descarga en el usuario la responsabilidad del uso.
- Modelo con 0 likes y 102 descargas en el momento de la consulta: comunidad pequeña y poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoria de rechazos: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Sumas SHA-256: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16/blob/main/SHA256SUMS.txt
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
