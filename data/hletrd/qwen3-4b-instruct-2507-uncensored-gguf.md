# hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF es una version "abliterated" (sin mecanismos de rechazo) y cuantizada en formato GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hletrd. El modelo base es un transformer causal de 4.022 millones de parametros desarrollado por Alibaba Qwen, con 36 capas y atencion GQA (32 cabezas Q, 8 KV), disenado para generacion de texto en modo no-thinking con una ventana de contexto nativa de 262.144 tokens.

La modificacion principal es un proceso de abliteration aplicado en BF16 sobre las capas 4 a 35 con 64 "writers", que reduce la tasa de rechazo en HarmBench-200 del 99,0% al 0,0%, manteniendo practicamente intactas las capacidades del modelo base (caida de 0,21 pp en MMLU y 1,67 pp en GSM8K). El autor proporciona cuantizaciones desde Q8_0 hasta IQ2_M, junto con una matriz de importancia (imatrix) propia.

Es relevante porque combina un modelo pequeno (4B, ejecutable en GPU de consumo) con contexto extremadamente largo, licencia Apache 2.0 y una variante sin filtros de contenido, lo que interesa a desarrolladores que necesitan evaluar modelos sin restricciones de rechazo en tareas de investigacion, generacion creativa o pipelines donde el modelo base se niega a responder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA (32 cabezas Q / 8 KV) |
| Parametros totales | 4.022.468.096 (4,0B; 3,6B no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ2_M (con imatrix propia) |
| Idiomas soportados | en, zh, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal de 4,0B parametros (3,6B sin embeddings) con 36 capas y atencion por grupos de consultas (GQA) de 32 cabezas de consulta y 8 de clave/valor. Soporta 262.144 tokens de contexto de forma nativa y solo funciona en modo no-thinking (no genera bloques de razonamiento con etiquetas think). Segun la model card de Qwen, fue entrenado en dos fases (pretraining y post-training) con mejoras sustanciales en seguimiento de instrucciones, razonamiento logico, matematicas, ciencia, codigo, uso de herramientas y conocimiento en lenguas de cola larga.

La variante de hletrd aplica abliteration en BF16 sobre las capas 4-35 con 64 writers, eliminando la direccion de rechazo del espacio de activaciones. El autor reporta que la tasa de rechazo en HarmBench-200 baja del 99,0% al 0,0%, con una divergencia KL media de 0,0117 frente al BF16 upstream en tres textos de prueba. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en modo no-thinking.
- Razonamiento logico, matematicas y resolucion de problemas (GSM8K, AIME25, ZebraLogic).
- Generacion de codigo y tareas de programacion multi-lenguaje (LiveCodeBench, MultiPL-E, Aider-Polyglot).
- Comprension de contexto largo: hasta 262.144 tokens nativos, con mejoras declaradas en tareas de 256K.
- Soporte de tool calling / function calling (BFCL-v3, TAU1/TAU2).
- Capacidades de agente y razonamiento multi-paso (TAU1-Retail 48,7; TAU1-Airline 32,0; TAU2-Retail 40,4).
- Multilingue limitado a en, zh y ko segun metadatos.
- Sin mecanismos de rechazo (abliterated): responde a peticiones que el modelo base rechazaria.
- No soporta modo thinking ni vision ni audio.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo (HarmBench-200 al 0,0%) para analizar sesgos, jailbreaks y eficacia de tecnicas de abliteration, comparando directamente con el modelo base.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con contenido sensible (violencia, temas adultos) donde el modelo base se negaria; el modelo conserva el 83,5% en Creative Writing v3 y 83,4% en WritingBench.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (262K tokens) para mantener historial completo de tickets y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling (BFCL-v3 61,9) y puede integrarse en pipelines de CI/CD para autocompletado, revision de PRs y generacion de tests, ejecutandose en GPU de consumo gracias a las cuantizaciones Q4_K_M (2,497 GB).
- Procesamiento de documentos extensos: analisis de contratos, informes o bases de codigo de hasta 262K tokens en una sola pasada, util para resumen y extraccion de entidades.
- Agentes autonomos de bajo coste: con TAU2-Retail 40,4 y BFCL-v3 61,9, es adecuado para agentes que consultan APIs y ejecutan tareas multi-paso en entornos con presupuesto de VRAM reducido.
- Despliegue en local/edge: las cuantizaciones Q2_K (1,669 GB) e IQ2_M (1,513 GB) permiten ejecutar el modelo en equipos con 2-4 GB de VRAM o incluso CPU, para prototipado y demos offline.

## Benchmarks y rendimiento

Capacidad frente al modelo base (BF16 dequantizado desde 8-bit MLX, vLLM, greedy, max_length=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,55% | 72,34% | -0,21 pp |
| GSM8K (5-shot) | Strict / Flex | 77,79% / 80,52% | 76,12% / 79,61% | -1,67 / -0,91 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 66,89% | 66,13% | -0,77 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,24% | 69,95% | -0,30 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,81% / 88,37% | 83,92% / 88,97% | +1,11 / +0,60 pp |

Fidelidad de cuantizacion frente al BF16 abliterated (llama-perplexity, -ngl 99):

| Quant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans |
|---|---:|---|---|---|---:|
| Q8_0 | 4,280 GB | 0,001275 / 98,28% | 0,001090 / 98,75% | 0,001251 / 98,54% | 7/7 |
| Q6_K | 3,306 GB | 0,004865 / 96,47% | 0,004302 / 97,22% | 0,004212 / 97,39% | 7/7 |
| Q5_K_M | 2,949 GB | 0,008372 / 95,41% | 0,009251 / 96,18% | 0,007891 / 96,16% | 7/7 |
| Q4_K_M | 2,497 GB | 0,025318 / 92,96% | 0,031692 / 93,60% | 0,027799 / 92,91% | 7/7 |
| Q4_K_S | 2,454 GB | 0,028064 / 92,44% | 0,034371 / 93,41% | 0,030438 / 92,57% | 7/7 |
| Q3_K_M | 2,076 GB | 0,085186 / 87,28% | 0,098817 / 89,07% | 0,104645 / 86,55% | 6/7 |
| Q2_K | 1,669 GB | 0,288937 / 77,55% | 0,314414 / 80,88% | 0,350691 / 76,01% | 6/7 |
| IQ2_M | 1,513 GB | 0,369336 / 73,92% | 0,355935 / 78,90% | 0,411019 / 72,68% | 5/7 |

Benchmarks del modelo base Qwen3-4B-Instruct-2507 frente a GPT-4.1-nano y Qwen3-30B-A3B (no-thinking):

| Tarea | GPT-4.1-nano | Qwen3-30B-A3B | Qwen3-4B | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 1,5 GB (IQ2_M) a 4,3 GB (Q8_0); anadir 1-2 GB para KV cache segun contexto.
- Con contexto completo de 262K tokens la KV cache crece de forma significativa (GQA 8 cabezas KV); se recomienda limitar -c a 8K-32K en GPU de consumo.
- GPU recomendadas: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090 24GB para Q4_K_M/Q5_K_M con contexto moderado; A100/H100 para contexto largo y lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas usando Q4_K_M (2,497 GB) o Q3_K_M (2,076 GB).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, vLLM (via conversion a safetensors), TGI (no confirmado para GGUF).
- Comando de ejemplo del autor: `llama-cli -hf hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF | 4,0B | 262K | Apache 2.0 | Abliterated, GGUF, sin rechazo (HarmBench 0,0%) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0B | 262K | Apache 2.0 | Base oficial, con filtros de rechazo (99,0%) |
| Qwen3-30B-A3B Non-Thinking | 30B (3B activos) | 262K | Apache 2.0 | MoE, mayor calidad pero requiere mas VRAM |
| GPT-4.1-nano | no disponible | no disponible | propietaria | Referencia comercial, MMLU-Pro 62,8 |

La variante uncensored mantiene el rendimiento del base (diferencias de 0,2-1,7 pp) a cambio de eliminar los rechazos, con la contrapartida de perder las garantias de seguridad del modelo oficial.

## Limitaciones y advertencias

- Al estar abliterated, el modelo no aplica filtros de seguridad: puede generar contenido danino, ilegal o sesgado sin rechazo, lo que supone un riesgo relevante en produccion.
- Riesgo de alucinacion inherente a un modelo de 4B; no debe usarse como fuente de verdad sin verificacion.
- Idiomas soportados limitados a en, zh y ko segun metadatos; el rendimiento en castellano no esta garantizado ni evaluado.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, Q2_K, IQ2_M) degradan notablemente la fidelidad (KL 0,085-0,369; top-1 72-89%) y solo se recomiendan para entornos con memoria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero el autor original Qwen no respalda la variante modificada; revisar LICENSE y NOTICE del repo.
- El modelo base solo funciona en modo no-thinking; no genera bloques de razonamiento con etiquetas think.
- No se dispone de informacion sobre sesgos especificos medidos ni sobre evaluaciones de seguridad de la variante abliterated.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- BENCHMARKS.md y accuracy-by-size.csv: incluidos en el repositorio del modelo
