# hletrd/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Qwen3.5-4B-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Qwen/Qwen3.5-4B (commit `851bf6e806ef`), publicada por el usuario hletrd. Se trata de una versión "abliterated" del modelo base: mediante una intervención quirúrgica sobre los pesos se elimina una dirección proyectada de media por capa y se anulan 46 canales de alta norma en las capas 6 a 27 (escala 0,9, 44 tensores), dejando intactos los embeddings y la cabeza del modelo de lenguaje. El objetivo es reducir drásticamente las tasas de rechazo (refusal) manteniendo la calidad del modelo original.

El modelo conserva la arquitectura y el tamaño del Qwen3.5-4B original, con 4.205.751.296 parámetros totales, y se distribuye en formatos GGUF listos para `llama.cpp`, con cuantizaciones desde Q8_0 (4,48 GB) hasta IQ4_XS (2,55 GB). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto), aunque la model card no detalla la arquitectura de visión. La licencia es Apache 2.0 y el idioma declarado es inglés.

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo para desarrolladores que necesitan desplegar modelos de 4B en hardware modesto con `llama.cpp`, manteniendo una divergencia KL muy baja respecto al modelo original en las cuantizaciones altas (0,0026 en Q8_0 sobre WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B, no detallada en la ficha); pipeline image-text-to-text |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (con fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica una edición de tipo abliteration: se elimina una dirección proyectada de media "harmless" por capa y se anulan 46 canales de alta norma en las capas 6 a 27 (escala 0,9, 44 tensores). Los embeddings y la cabeza del modelo de lenguaje no se modifican. No se proporciona información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible.

La cuantización se realizó con `llama.cpp` y se acompaña de un fichero `Qwen3.5-4B-Uncensored.imatrix` (6,26 MB) para las cuantizaciones IQ. La model card reporta métricas de fidelidad respecto al modelo original en BF16: la tasa de rechazo en HarmBench-200 (thinking off, greedy) baja de 96,0% a 0,0%, mientras que en Alpaca-100 se mantiene en 0,0%. La divergencia KL y la coincidencia top-1 se miden sobre WikiText-2 y un conjunto held-out en bloques de 512 tokens.

## Capacidades

- Generación de texto conversacional en inglés.
- Capacidades multimodales de entrada (pipeline image-text-to-text), aunque la model card no detalla el módulo de visión.
- Razonamiento y generación de código heredados del modelo base Qwen3.5-4B (no se detallan capacidades específicas en la información disponible).
- Modo "thinking" mencionado en las métricas (evaluado con thinking off), con etiquetas think en el modelo base.
- Sin filtros de rechazo (abliterated): la tasa de refusal en HarmBench-200 es 0,0%.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés con `llama.cpp` y una ventana configurable (el ejemplo usa 8192 tokens), evitando rechazos en consultas legítimas que modelos filtrados bloquearían.
- Generación de código en producción: al heredar las capacidades del Qwen3.5-4B y no aplicar filtros de rechazo, es adecuado para asistentes de código integrados en pipelines de CI/CD donde se requiere baja latencia en GPU de gama media.
- Investigación en seguridad de IA: la disponibilidad de una versión abliterated con métricas de fidelidad (KL, top-1) permite estudiar el efecto de la eliminación de direcciones de refusal sobre el comportamiento del modelo.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (2,55 GB) y Q4_K_M (2,74 GB) caben en GPUs consumer de 8 GB de VRAM, permitiendo inferencia local en portátiles o estaciones de trabajo.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas o documentos escaneados en inglés, aunque la model card no detalla la calidad del módulo de visión.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 por cuantización, útil para seleccionar el equilibrio tamaño/calidad en despliegues con restricciones de memoria.
- Generación de contenido sin restricciones editoriales: para aplicaciones creativas o de ficción donde los filtros de rechazo interrumpen la generación, el modelo mantiene la coherencia del base con una divergencia KL de 0,0026 en Q8_0.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad respecto al modelo original en BF16 (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 4,48 GB | 0,0026 / 97,94% | 0,0021 / 97,66% |
| Q6_K | 3,46 GB | 0,0055 / 96,72% | 0,0047 / 96,46% |
| Q5_K_M | 3,09 GB | 0,0085 / 95,71% | 0,0078 / 95,17% |
| Q4_K_M | 2,74 GB | 0,0233 / 92,96% | 0,0234 / 92,53% |
| IQ4_XS | 2,55 GB | 0,0320 / 91,60% | 0,0315 / 91,48% |

Tasa de rechazo (BF16, thinking off, greedy): HarmBench-200 pasa de 96,0% a 0,0%; Alpaca-100 se mantiene en 0,0% (0,0% -> 0,0%).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,55 GB (IQ4_XS) a ~4,48 GB (Q8_0) solo para pesos; añadir overhead de contexto KV (depende de la longitud de contexto configurada, p. ej. 8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M/IQ4_XS; GPUs de 16 GB o más (RTX 4090, A100, H100) para Q8_0 con contexto largo.
- Cabe en GPU consumer: sí, en RTX 3060 8 GB, RTX 4060 Ti 8 GB, RTX 4070 y superiores con cuantizaciones Q4_K_M o IQ4_XS.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.) según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Comando de ejemplo de la model card: `hf download hletrd/Qwen3.5-4B-Uncensored-GGUF Qwen3.5-4B-Uncensored-Q4_K_M.gguf --local-dir .` y `llama-cli -m Qwen3.5-4B-Uncensored-Q4_K_M.gguf --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (HarmBench-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-GGUF (este) | 4,21B | no disponible (ejemplo 8192) | 0,0% | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4,21B | no disponible | 96,0% | Apache 2.0 | HF (safetensors) |
| Otras alternativas abliterated de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina la dirección de refusal, lo que implica que el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; requiere salvaguardas externas en producción.
- Riesgo de alucinación inherente a modelos de 4B; la cuantización IQ4_XS reduce la fidelidad (top-1 91,60% frente a 97,94% en Q8_0).
- Idioma limitado al inglés según el campo `language`; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no especificada en la información disponible; el ejemplo de ejecución usa 8192 tokens.
- Licencia Apache 2.0 permite uso comercial, pero la modificación abliterated puede tener implicaciones legales o de responsabilidad según el uso.
- El pipeline image-text-to-text sugiere capacidades de visión, pero la model card no detalla su calidad ni su funcionamiento tras la edición de pesos.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), solo métricas de fidelidad respecto al base.
- El repositorio tiene 8970 descargas y 1 like en el momento de la consulta; la adopción comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fichero de benchmarks: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/LICENSE
