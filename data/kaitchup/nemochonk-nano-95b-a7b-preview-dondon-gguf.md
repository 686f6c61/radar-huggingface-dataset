# kaitchup/NemoChonk-Nano-95B-A7B-Preview-dondon-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-dondon-GGUF es un conjunto de cuantizaciones GGUF en precisión mixta del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicadas por el usuario kaitchup. El modelo base es un transformer MoE de 95.192.439.567 parámetros totales con 7B parámetros activos (denominación A7B), orientado a generación de texto y razonamiento. Esta publicación ofrece dos checkpoints de un solo archivo, Q3_K_S y Q2_K_S, diseñados para llama.cpp y kaiLLM.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de ~95B parámetros en GPUs de 36-44 GB de VRAM, manteniendo las capas sensibles (atención, expertos compartidos y embeddings) en alta precisión y mezclando tensores nativos MXFP4 con cuantización IQ3/IQ2 en los expertos enrutados. La model card reporta métricas de fidelidad (KL@10, EAR@10) frente al modelo oficial y resultados en GPQA Diamond.

El modelo se publica bajo la licencia mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub). No se especifican los idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la nomenclatura A7B y de la descripción de expertos enrutados; no se detalla en la model card) |
| Parametros totales | 95.192.439.567 |
| Parametros activos | 7B (según denominación A7B) |
| Longitud de contexto | Hasta 262.144 tokens (usado en la evaluación GPQA con 262k de contexto; el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantizacion | GGUF Q3_K_S y Q2_K_S en precisión mixta: capas sensibles en alta precisión, expertos enrutados con MXFP4 nativo mezclado con IQ3/IQ2 (28/56 MXFP4 en Q3_K_S, 13/56 en Q2_K_S) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (un solo archivo por checkpoint) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura del modelo base ni su proceso de entrenamiento. Los metadatos y la descripción indican que se trata de un modelo MoE con 95.192.439.567 parámetros totales y 7B activos, con 56 expertos enrutados, expertos compartidos, capas de atención y embeddings. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación técnica de esta publicación es la estrategia de cuantización en precisión mixta: se mantienen en alta precisión las capas de atención, los expertos compartidos y los embeddings, mientras que los expertos enrutados usan una mezcla de tensores MXFP4 nativos (con activaciones de 8 bits automáticas en Blackwell) y cuantización IQ3/IQ2. El embedding de tokens (1,61 GB) se fija en RAM del sistema en lugar de VRAM, lo que reduce el requisito de memoria de la GPU.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento en modo alto esfuerzo (reasoning_effort="high" usado en evaluación GPQA).
- Generación de código, incluyendo código 3D (evaluado en el dominio voxel-dev).
- Razonamiento de largo alcance sobre contexto largo (evaluado con 262k tokens).
- Soporte de tool calling y function calling mediante el parser mistral en kaiLLM.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Inferencia local de un modelo MoE de ~95B parámetros en una GPU de 44 GB: los checkpoints Q3_K_S (44,0 GB VRAM, 45,6 GB de descarga) y Q2_K_S (36,0 GB VRAM, 37,6 GB de descarga) permiten desplegar el modelo con llama-server o kaiLLM sin infraestructura multi-GPU.
- Generación de código en pipelines de desarrollo: el modelo base se evalúa en dominios de código y razonamiento largo (hc2-L, voxel-dev), y kaiLLM soporta tool calling con parser mistral, lo que facilita su integración en flujos de asistencia de código.
- Razonamiento científico y de preguntas complejas: la evaluación GPQA Diamond del checkpoint Q3_K_S alcanza 89,4% frente al 91,4% del modelo oficial, lo que lo hace adecuado para tareas de razonamiento con contexto extenso (262k tokens) en entornos con VRAM limitada.
- Atención al cliente automatizada: el modelo base usa una ventana de contexto de hasta 262.144 tokens, lo que permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos.
- Evaluación y experimentación con cuantización en precisión mixta: la publicación incluye métricas KL@10 y EAR@10 frente a otras cuantizaciones públicas, útil para investigadores que comparan estrategias de cuantización MXFP4/IQ.
- Ejecución en GPUs de gama alta para investigación: el checkpoint Q2_K_S cabe en 36,0 GB de VRAM, lo que permite ejecutarlo en GPUs de 40-48 GB con el embedding en RAM.
- Automatización con agentes: el soporte de auto tool choice en kaiLLM junto con contexto largo permite flujos de agentes de múltiples pasos.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente al modelo oficial y resultados en GPQA Diamond:

| Checkpoint | VRAM (GB) | hc2 KL@10 ↓ | hc2 EAR@10 ↑ | hc2-L EAR@10 ↑ | voxel-dev EAR@10 ↑ | GPQA Diamond ↑ |
|---|---:|---:|---:|---:|---:|---:|
| dondon Q3_K_S | 44,0 | 0,0125 | 96,43% | 96,40% | 97,19% | 89,4% |
| dondon Q2_K_S | 36,0 | 0,0344 | 93,89% | 93,87% | 95,33% | 88,9% |
| chimachima 29,5 GB | 29,5 | 0,0393 | 93,69% | 93,53% | 95,07% | 89,4% |
| unsloth UD-IQ2_XXS | 26,3 | 0,1499 | 87,03% | 86,72% | 91,19% | 84,3% |
| unsloth UD-Q2_K_XL | 37,8 | 0,0366 | 93,67% | 93,52% | 95,70% | no disponible |
| unsloth UD-IQ3_XXS | 40,8 | 0,0318 | 94,20% | 94,11% | 96,05% | 88,4% |
| ggml-org Q2_K | 43,4 | 0,0276 | 94,46% | 94,34% | 96,25% | no disponible |
| AtomicChat Q3_K_M | 47,2 | 0,0789 | 90,64% | 90,47% | 93,67% | 89,4% |
| ggml-org MXFP4 | 52,5 | 0,0040 | 97,85% | 97,78% | 98,40% | 90,4% |
| Mistral 5 Nano Preview (Official) | — | — | — | — | — | 91,4% |

La diferencia de GPQA Diamond respecto al oficial (± 1 SE): dondon Q3_K_S (-2,0 ± 1,6 pts), dondon Q2_K_S (-2,5 ± 2,3 pts), chimachima 29,5 GB (-2,0 ± 1,9 pts), ggml-org MXFP4 (-1,0 ± 1,8 pts), AtomicChat Q3_K_M (-2,0 ± 2,0 pts), unsloth UD-IQ3_XXS (-3,0 ± 1,7 pts), unsloth UD-IQ2_XXS (-7,1 ± 2,4 pts). La evaluación GPQA usa 198 preguntas, reasoning_effort="high" y 262k de contexto. Los GGUFs con tensores MXFP4 se midieron con activaciones de 8 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: 44,0 GB para Q3_K_S y 36,0 GB para Q2_K_S (pesos), excluyendo el embedding de tokens de 1,61 GB que se fija en RAM del sistema.
- GPU recomendadas: GPUs con al menos 48 GB de VRAM para Q3_K_S (A6000, L40S, A40) y al menos 40 GB para Q2_K_S; el soporte de activaciones de 8 bits automáticas en MXFP4 se asocia a Blackwell.
- Consumer GPU: no cabe en GPUs consumer de 24 GB (RTX 4090) ni de 32 GB; sería necesario offload parcial a CPU mediante llama.cpp.
- Opciones de despliegue: llama-server de llama.cpp (comando con `-ot token_embd.weight=CPU`), kaiLLM (con plugin GGUF para vLLM y parsers mistral de razonamiento y tool calling).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Cuantización | VRAM (GB) | hc2 KL@10 ↓ | hc2 EAR@10 ↑ | GPQA Diamond ↑ |
|---|---:|---:|---:|---:|
| dondon Q3_K_S | 44,0 | 0,0125 | 96,43% | 89,4% |
| dondon Q2_K_S | 36,0 | 0,0344 | 93,89% | 88,9% |
| chimachima 29,5 GB | 29,5 | 0,0393 | 93,69% | 89,4% |
| ggml-org MXFP4 | 52,5 | 0,0040 | 97,85% | 90,4% |
| unsloth UD-IQ3_XXS | 40,8 | 0,0318 | 94,20% | 88,4% |
| unsloth UD-IQ2_XXS | 26,3 | 0,1499 | 87,03% | 84,3% |
| AtomicChat Q3_K_M | 47,2 | 0,0789 | 90,64% | 89,4% |
| Mistral 5 Nano Preview (Official) | — | — | — | 91,4% |

Todas las alternativas son cuantizaciones GGUF del mismo modelo base; la comparativa se centra en el compromiso entre VRAM y fidelidad de cuantización.

## Limitaciones y advertencias

- La model card advierte explícitamente de probar el modelo antes de confiar en las métricas reportadas.
- La evaluación GPQA Diamond del Q3_K_S está 2,0 ± 1,6 puntos por debajo del modelo oficial y la del Q2_K_S, 2,5 ± 2,3 puntos por debajo.
- La cuantización a Q2/Q3 introduce pérdida de fidelidad frente al modelo original, especialmente en Q2_K_S (KL@10 de 0,0344 frente a 0,0125 en Q3_K_S).
- Los metadatos no especifican los idiomas soportados; no se puede confirmar el rendimiento multilingüe.
- La licencia mistral-5-ecosystem-open-weight-license (etiquetada como "other") no se detalla en la información proporcionada; deben revisarse los términos de uso comercial en el archivo LICENSE.md.
- El placeholder de contexto usado en el ejemplo de llama-server es de 32.768 tokens, aunque el modelo admite hasta 262.144 tokens en kaiLLM.
- No se dispone de información sobre sesgos, tasa de alucinación ni requisitos de VRAM para contexto completo.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/NemoChonk-Nano-95B-A7B-Preview-dondon-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint alternativo chimachima: https://huggingface.co/kaitchup/NemoChonk-Nano-95B-A7B-Preview-chimachima-kaiPTQ
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Guía de Mistral 5 en kaiLLM: https://github.com/the-kaitchup/kaiLLM/blob/main/docs/mistral5.md#serving-a-gguf
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Papers referenciados en los tags: arxiv:2605.02404, arxiv:2505.22988, arxiv:2406.11235
