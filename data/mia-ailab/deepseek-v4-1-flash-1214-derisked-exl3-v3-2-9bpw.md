# Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw es una cuantización EXL3 de 2,9 bits por peso (bpw) del modelo multimodal DeepSeek-V4.1-Flash-1214-DERISKED-FP8, publicada por Mia-AiLab. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 106.379 millones de parámetros totales, capacidad de entrada imagen-texto y soporte para inglés y chino, distribuido bajo licencia MIT.

La cuantización emplea ExLlamaV3 (v1.7.1, codebook `mul1`, calibración coherente de 4K `cal_v3.1`) y está dimensionada específicamente para 2× NVIDIA DGX Spark con 256 GB de memoria unificada, con las tablas Engram (embeddings FP8 sin cuantizar, ~189 GiB) mantenidas externamente en SSD. El resultado ocupa 199 GiB en RAM para los pesos principales (41 shards, 2,92 bpw de media) y reporta una fidelidad de 97,12 % de acuerdo Top-1 y una KL de 0,01042 nats frente a los pesos fuente.

Su relevancia radica en que permite ejecutar un modelo MoE de más de 100 mil millones de parámetros con capacidades multimodales y de tool calling en hardware de estación de trabajo con memoria unificada, manteniendo una degradación muy baja respecto al modelo original en dominios como generación de código, matemáticas y llamadas a herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA dispersa (sparse attention), DSpark MTP drafter y torre de visión |
| Parámetros totales | 106.379.293.010 (~106,4 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (evaluación realizada hasta 4.096 tokens) |
| Tipos de cuantización | EXL3 `mul1` a 2,9 bpw (media 2,92 bpw); expertos MoE a 3,0/2,5 bpw, atención densa MLA y expertos compartidos a 5,0 bpw, indexadores sensibles y `lm_head` a 6,0 bpw, drafter MTP a 4,0 bpw, torre de visión en BF16 sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención MLA (Multi-head Latent Attention) dispersa, que incluye indexadores sensibles (`indexer.wq_b`) y un drafter MTP (Multi-Token Prediction) de 3 capas denominado DSpark, utilizado para decodificación especulativa. La torre de visión consta de 32 bloques más un aligner, mantenida en BF16 sin cuantizar para preservar las capacidades multimodales. El modelo incorpora además tablas Engram en las capas 1 y siguientes, que son embeddings FP8 de gran tamaño (~189 GiB) y que en esta cuantización se mantienen externas en SSD mediante mmap.

La cuantización se realizó con ExLlamaV3 v1.7.1 usando el codebook `mul1` y una calibración coherente de 4K (`cal_v3.1`). La receta de bitrate es diferencial por componente: los expertos MoE enrutados de las capas 0–17 y 26–39 se cuantizan a 3,0 bpw, los de las capas intermedias 18–25 a 2,5 bpw, la atención MLA densa y los expertos compartidos a 5,0 bpw, los indexadores sensibles y el `lm_head` a 6,0 bpw, y el drafter MTP a 4,0 bpw. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y matemáticas (evaluado en el dominio Mathematics con KL de 0,00383).
- Generación y edición de código, incluido agentic coding (KL de 0,00370 en Code Generation y 0,01724 en Code Editing).
- Soporte de tool calling y function calling, tanto en llamadas únicas como paralelas (Top-1 de 99,01 % en Parallel Tool Calls).
- Razonamiento multi-paso con herramientas (Multi-Step Tools, KL de 0,01683).
- Capacidad de abstención en llamadas a herramientas (Tool Abstention, Top-1 de 96,04 %).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con torre de visión de 32 bloques en BF16.
- Decodificación especulativa mediante el drafter DSpark MTP de 3 capas.
- Atención dispersa para contexto largo (evaluado hasta 4.096 tokens con KL de 0,00609 en posiciones 2.049–4.096).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 4K tokens evaluados y mantiene un Top-1 del 96,34 % en chat general y 95,35 % en chat multi-turno, adecuado para diálogos largos con historial.
- Generación de código en producción: soporta tool calling y agentic coding con Top-1 del 98,36 %, integrable en pipelines de CI/CD para generación y edición de código con verificación mediante herramientas.
- Asistentes de razonamiento matemático: el dominio Mathematics reporta KL de 0,00383 y PPL de 1,8761, útil para resolución de problemas paso a paso con baja degradación respecto al modelo original.
- Agentes autónomos con múltiples herramientas: las llamadas paralelas (Top-1 99,01 %) y multi-paso (Top-1 95,08 %) permiten orquestar agentes que invocan varias funciones en paralelo, con capacidad de abstenerse cuando no procede llamar a una herramienta.
- Análisis de documentos e imágenes: al ser un modelo imagen-texto con torre de visión en BF16, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción de información y resúmenes.
- Despliegue en estación de trabajo con memoria unificada: dimensionado para 2× DGX Spark (256 GB), permite servir el modelo en local para entornos con requisitos de privacidad, manteniendo las tablas Engram en SSD externo.
- Evaluación y experimentación en investigación: la fidelidad reportada (97,12 % Top-1, KL 0,01042) permite usar esta cuantización como aproximación fiel al modelo FP8 original en experimentos de bajo presupuesto de memoria.

## Benchmarks y rendimiento

Evaluación teacher-forced de vocabulario completo (129.280) frente a los pesos fuente FP8, sobre 123 conversaciones multi-dominio retenidas (268.575 tokens totales, 128.774 tokens de asistente puntuados, `max_len=4096`, `stride=4`):

| Métrica | EXL3 v3 2,9 bpw (INT8) | EXL3 v3 2,9 bpw (FP16) |
|---|---:|---:|
| KL global vs fuente (nats) | 0,01042 | 0,01007 |
| Acuerdo Top-1 global | 97,12 % | 97,17 % |
| PPL cuantizada (fuente 2,3278) | 2,3160 (−0,51 %) | 2,3172 (−0,46 %) |
| KL contexto largo (pos 2049–4096) | 0,00609 (97,23 % Top-1) | 0,00582 (97,29 % Top-1) |
| Tamaño de pesos en RAM | 199 GiB (41 shards, 2,92 bpw) | 199 GiB (41 shards, 2,92 bpw) |

Resultados por dominio (INT8 / FP16 KL y Top-1):

| Dominio | Tokens | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 |
|---|---:|---:|---:|---:|---:|
| Code Generation | 22.724 | 0,00370 | 0,00353 | 97,89 % | 97,99 % |
| Mathematics | 25.883 | 0,00383 | 0,00371 | 98,23 % | 98,30 % |
| Parallel Tool Calls | 6.797 | 0,00623 | 0,00712 | 99,01 % | 99,00 % |
| Single Tool Calls | 5.610 | 0,00800 | 0,00714 | 98,70 % | 98,59 % |
| Tool Abstention | 18.475 | 0,01369 | 0,01382 | 96,04 % | 96,12 % |
| General Chat | 10.943 | 0,01373 | 0,01387 | 96,34 % | 96,27 % |
| Short Chat | 6.690 | 0,01422 | 0,01457 | 96,17 % | 96,17 % |
| Agentic Coding | 5.602 | 0,01526 | 0,01466 | 98,36 % | 98,43 % |
| Multi-Step Tools | 14.387 | 0,01683 | 0,01619 | 95,08 % | 95,09 % |
| Code Editing | 2.703 | 0,01724 | 0,01310 | 99,00 % | 98,67 % |
| Multi-Turn Chat | 8.960 | 0,02219 | 0,01979 | 95,35 % | 95,61 % |

Fidelidad por rango de posición (atención dispersa y contexto largo):

| Rango de posición | Tokens | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 |
|---|---:|---:|---:|---:|---:|
| 1–512 | 17.389 | 0,01993 | 0,01814 | 96,30 % | 96,38 % |
| 513–2.048 | 61.754 | 0,01122 | 0,01121 | 97,27 % | 97,29 % |
| 2.049–4.096 | 49.631 | 0,00609 | 0,00582 | 97,23 % | 97,29 % |

## Requisitos de hardware

- VRAM/RAM estimada: 199 GiB para los pesos principales (41 shards, 2,92 bpw) en memoria, más ~189 GiB de tablas Engram FP8 externas en SSD accedidas por mmap.
- Hardware objetivo: 2× NVIDIA DGX Spark (256 GB de memoria unificada) con tablas Engram en SSD externo.
- Alternativa de menor huella: la variante 2,5 bpw de la misma serie (172 GiB) está dimensionada para 2× RTX PRO 6000.
- No cabe en GPU de consumo individual (RTX 4090, etc.) por el tamaño de los pesos y las tablas Engram.
- Opciones de despliegue: ExLlamaV3 (librería nativa `exllamav3`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw (este) | 106,4 B (MoE) | no disponible (evaluado a 4K) | KL 0,01042 vs fuente, Top-1 97,12 % | MIT | Hugging Face (Mia-AiLab) |
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw | 106,4 B (MoE) | no disponible | KL 0,01488, Top-1 96,37 % | MIT | Hugging Face (Mia-AiLab) |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | 106,4 B (MoE) | no disponible | Referencia (pesos fuente FP8) | MIT (según modelo base) | Hugging Face (Blackfrost-Research) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 106,4 B (MoE) | no disponible | Modelo original | MIT (según modelo base) | Hugging Face (deepseek-ai) |

## Limitaciones y advertencias

- Requiere las tablas Engram externas (shards 47 y 48 del modelo FP8 original, ~189 GiB) en SSD accesible por mmap; sin ellas el modelo no funciona correctamente.
- La cuantización introduce una degradación pequeña pero medible: KL de 0,01042 nats y Top-1 de 97,12 % frente a los pesos fuente, con mayor deriva en Multi-Turn Chat (KL 0,02219) y Multi-Step Tools (KL 0,01683).
- Solo se declaran idiomas inglés y chino; el rendimiento en otros idiomas no está evaluado.
- La evaluación se limita a 4.096 tokens de longitud; el comportamiento más allá de ese contexto no está verificado.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo original.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos fuente FP8.
- El despliegue está orientado a ExLlamaV3; no hay confirmación de compatibilidad con otros runtimes de inferencia.
- El tamaño de 199 GiB más las tablas Engram externas exige hardware de gama alta con memoria unificada o múltiples GPU, lo que restringe su uso en entornos de consumo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 2,5 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
