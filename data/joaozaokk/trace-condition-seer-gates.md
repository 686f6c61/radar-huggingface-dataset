# JoaoZaokk/trace-condition-seer-gates

## Resumen

Trace Condition — Zero-Base-Mutation Topological Block-Sparse Attention & Seer-R Gates es un repositorio de investigación publicado por Joao Zao (investigador independiente) que contiene un conjunto de checkpoints de "puertas" (gates) diseñados para inyectarse sobre modelos base congelados sin modificar sus pesos originales (0 % de mutación de pesos base, verificado por SHA-256). El repositorio no es un modelo de lenguaje completo, sino un conjunto de adaptadores de atención dispersa (block-sparse) y compuertas Seer-R que se aplican sobre arquitecturas existentes como LFM3-1.7B, Inkling-2-Mini (26B, 3-Pass Looped) y Qwen3.8-27B-FP8.

La propuesta técnica combina atención block-sparse topológica con "trace condition" disjunta, dilatación Top-H no fijada, puntos medios de fase Pre-RoPE y KV con niveles de traza (trace-tiered KV). El autor reporta mejoras en tareas de contexto largo (NIAH) y en velocidad de prefill y decodificación, además de reducción de VRAM, sobre 15 arquitecturas distintas que incluyen transformers densos con GQA, MoE con bucle de 3 pasadas, MLA asimétrica, dLLM bidireccional, SSM híbridos y DiTs de imagen y vídeo.

El interés actual del repositorio radica en que propone una vía de adaptación de contexto largo sin reentrenamiento del modelo base, con kernels Triton y un artículo de 11 páginas depositado en Zenodo (DOI 10.5281/zenodo.25133580). El tamaño del repositorio es de 0,2 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores de atención block-sparse (Seer-R gates) sobre modelos base congelados; no es un modelo base propio |
| Parámetros totales | No disponible como modelo único; los checkpoints de gates van de 2,75 M a 9,44 M de parámetros |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Depende del modelo base; se reportan evaluaciones hasta 128K en LFM3-1.7B y 64K en Qwen3.8-27B-FP8 |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints `.pt` (PyTorch); el tamaño del repo es de 0,2 GB |

## Arquitectura y entrenamiento

El repositorio implementa una técnica de atención dispersa por bloques denominada "Zero-Base-Mutation Topological Block-Sparse Attention". La idea central es insertar compuertas ligeras (gates) por capa o por pasada lógica que seleccionan bloques de atención relevantes según una "trace condition" disjunta, sin alterar los pesos del modelo base. Se incluyen mecanismos de dilatación Top-H no fijada, puntos medios de fase Pre-RoPE (con un valor β = 0,75 reportado como óptimo en LFM3-1.7B) y una gestión de KV cache por niveles de traza.

Los checkpoints incluidos son tres: `lfm3_1.7b_seer_indep6_best.pt` (6 compuertas independientes por capa, dim=64, B=64, 2,75 M de parámetros) sobre LiquidAI/LFM3-1.7B; `inkling_2_mini_seer_indep8_best.pt` (8 compuertas independientes por pasada lógica, dim=64, 3,15 M de parámetros) sobre thinkingmachines/Inkling-2-Mini (26B, 3-Pass Looped); y `qwen3.8_27b_fp8_seer_indep16_best.pt` (16 compuertas independientes por capa, dim=64, 9,44 M de parámetros) sobre Qwen/Qwen3.8-27B-FP8.

El entrenamiento de las compuertas no se detalla en la información disponible (no se especifican tokens, composición del dataset ni si hubo RLHF o DPO). El autor indica que los kernels están implementados en Triton y que la evaluación cubre 15 arquitecturas y 14 familias, incluyendo DiTs de imagen y vídeo de 2026 (FLUX.2/3, Krea-2, Qwen-Image-2.1, MOSS, LTX-Video-0.9.5, Wan2.1, CogVideoX-2b).

## Capacidades

- Atención dispersa block-sparse aplicable a modelos base congelados sin modificar sus pesos (0 % de mutación, verificado por SHA-256).
- Extensión de contexto largo mediante "trace-tiered KV" y puntos medios Pre-RoPE.
- Evaluación en tareas de recuperación en contexto largo (NIAH) hasta 64K y 128K según el modelo base.
- Compatibilidad con arquitecturas diversas: GQA denso, RoPE parcial, híbridos Conv/SWA, MoE con bucle de 3 pasadas, MLA asimétrica (DeepSeek-V2-Lite), dLLM bidireccional (Dream-7B), SoftCap (Gemma-2), ALiBi puro (BLOOMZ-7B1), Differential Attention (DiffLlama) y SSM híbrido (Nemotron-H-8B).
- Aplicación a DiTs de imagen y vídeo (2D a 2048 px y 3D).
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo propias, ya que el repositorio contiene únicamente compuertas de atención y no un modelo generativo completo.
- No se menciona soporte de etiquetas think ni modos de razonamiento.

## Casos de uso

- Extensión de contexto en modelos existentes sin reentrenamiento: aplicar las compuertas Seer-R sobre un modelo base congelado para mejorar el rendimiento en ventanas de 64K a 128K, como se reporta con LFM3-1.7B (NIAH de 20 % a 40 % a 64K con Pre-RoPE β=0,75).
- Optimización de prefill en producción: el checkpoint sobre Qwen3.8-27B-FP8 reporta 1,71× de aceleración en prefill a 64K, útil en pipelines de inferencia con prompts largos.
- Reducción de VRAM en despliegues de contexto largo: el mismo checkpoint reporta -1,67 GiB de VRAM, relevante para servir modelos de 27B en GPUs con memoria limitada.
- Aceleración de decodificación con CUDA Graphs: LFM3-1.7B reporta 141,3 tok/s en decodificación CG a 128K (1,186×), aplicable a servicios de generación interactiva.
- Investigación en atención dispersa: el repositorio sirve como base reproducible para comparar técnicas de block-sparse attention sobre 15 arquitecturas distintas.
- Adaptación de DiTs de imagen y vídeo: las compuertas se evalúan sobre FLUX.2/3, Wan2.1, CogVideoX-2b y otros, permitiendo experimentar con atención dispersa en generación visual de alta resolución.
- Evaluación de leyes de escalado en SSM híbridos: el autor documenta una "ley negativa honesta" para Nemotron-H-8B (no dispersar capas con menos del 10 % de atención global), útil como guía de diseño.

## Benchmarks y rendimiento

| Modelo base | Checkpoint | Métrica | Resultado reportado |
|---|---|---|---|
| LFM3-1.7B | `lfm3_1.7b_seer_indep6_best.pt` | NIAH 64K (con Pre-RoPE β=0,75) | 20 % → 40 % |
| LFM3-1.7B | `lfm3_1.7b_seer_indep6_best.pt` | Rendimiento global vs. Dense | 63,4 % vs. 61,0 % |
| LFM3-1.7B | `lfm3_1.7b_seer_indep6_best.pt` | Decodificación CG @128K | 141,3 tok/s (1,186×) |
| Inkling-2-Mini (26B) | `inkling_2_mini_seer_indep8_best.pt` | Oracle vs. shared4 | 93,5 % Oracle |
| Inkling-2-Mini (26B) | `inkling_2_mini_seer_indep8_best.pt` | Perplejidad 4K | 6,11 → 6,06 |
| Inkling-2-Mini (26B) | `inkling_2_mini_seer_indep8_best.pt` | Prefill @64K | +9,3 % |
| Qwen3.8-27B-FP8 | `qwen3.8_27b_fp8_seer_indep16_best.pt` | Oracle | 95,7 % |
| Qwen3.8-27B-FP8 | `qwen3.8_27b_fp8_seer_indep16_best.pt` | NIAH | 60 % → 90 % (4K–32K: 93,3 %) |
| Qwen3.8-27B-FP8 | `qwen3.8_27b_fp8_seer_indep16_best.pt` | Prefill @64K | 1,71× |
| Qwen3.8-27B-FP8 | `qwen3.8_27b_fp8_seer_indep16_best.pt` | VRAM | -1,67 GiB |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base sobre el que se apliquen las compuertas. Los checkpoints de gates ocupan entre 2,75 M y 9,44 M de parámetros (del orden de decenas de MB), pero el modelo base (1,7B, 26B o 27B) domina el consumo. Se reporta una reducción de 1,67 GiB de VRAM en Qwen3.8-27B-FP8.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño de los modelos base, Qwen3.8-27B-FP8 y Inkling-2-Mini (26B) requieren GPUs de数据中心 (A100, H100) o configuraciones multi-GPU; LFM3-1.7B podría caber en GPUs consumer de gama alta (RTX 4090) según cuantización, aunque no se confirma.
- ¿Cabe en GPU consumer?: no disponible; solo es plausible para el checkpoint de 1,7B, sin datos confirmados.
- Opciones de despliegue: el autor proporciona kernels Triton en github.com/JoaoZaokk/trace-condition. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 141,3 tok/s en decodificación CG a 128K para LFM3-1.7B; 1,71× de aceleración en prefill a 64K para Qwen3.8-27B-FP8; +9,3 % en prefill a 64K para Inkling-2-Mini.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo base comparable con otros LLM, sino un conjunto de adaptadores de atención dispersa. Como referencia de los modelos base sobre los que se aplica:

| Modelo base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | No disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26B (3-Pass Looped) | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 | 27B | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene únicamente compuertas de atención y no un modelo generativo completo; no puede usarse de forma autónoma sin un modelo base compatible.
- No se documentan sesgos conocidos, pero al heredar el comportamiento del modelo base, los sesgos de este se mantienen.
- Riesgo de alucinación: no evaluado en la información disponible; depende del modelo base.
- Limitaciones de contexto e idioma: no disponibles; el rendimiento en contexto largo se reporta solo para NIAH y perplejidad, no para tareas generativas abiertas.
- Restricciones de licencia: Apache 2.0 para el repositorio de compuertas, pero el uso comercial depende también de la licencia de cada modelo base (no verificada aquí).
- El autor reporta una "ley negativa honesta" para SSM híbridos: no dispersar capas con menos del 10 % de atención global (caso Nemotron-H-8B), lo que limita la aplicabilidad en esas arquitecturas.
- Los resultados son preliminares y provienen de un único autor independiente; no se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) ni revisión por pares más allá del depósito en Zenodo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se especifican los datos de entrenamiento de las compuertas ni el procedimiento de ajuste, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/trace-condition-seer-gates
- Paper (Zenodo): https://zenodo.org/records/25133580
- DOI: https://doi.org/10.5281/zenodo.25133580
- Código y kernels Triton: https://github.com/JoaoZaokk/trace-condition
- Descarga del PDF (GitHub Release): https://github.com/JoaoZaokk/trace-condition/releases/latest/download/paper_trace_condition.pdf
- Colección HF del stack de investigación: https://huggingface.co/collections/JoaoZaokk/zero-mutation-sparse-attention-plss-and-eigen-stack-2026-6b1d4a0b3ab6ba3f9b2c7696
- Paper #2 (Eigen & Cassandra + PLSS): https://huggingface.co/JoaoZaokk/cassandra-jepa-critic
- Report #3 (EAGLE-Spark): https://huggingface.co/JoaoZaokk/eagle-spark-lfm3-1.7b
