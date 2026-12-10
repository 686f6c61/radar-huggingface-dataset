# Grawnch/Qwen4-35B-A3B-3.96bpw-Weave

## Resumen

Qwen4-35B-A3B-3.96bpw-Weave es una cuantización vectorial de alta fidelidad del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Grawnch bajo el códec propietario Weave WV-v6.5. No es un modelo nuevo entrenado desde cero, sino un artefacto de compresión que reduce el peso del modelo base (56,82 mil millones de parámetros totales, incluyendo una tabla de embeddings N-gram de 20,5 mil millones, una torre de visión de 27 bloques y una capa MTP nativa) hasta 18,55 GiB de pesos residentes en GPU, lo que permite ejecutarlo íntegramente en VRAM de consumo de 24 GB o más.

El objetivo declarado es conseguir que la totalidad de los pesos activos quepan en una GPU consumer con margen holgado para la caché KV, manteniendo una divergencia mínima respecto a los logits del modelo original en precisión BF16. Según la model card, la validación ciega sobre 49.120 tokens en cuatro dominios (WikiText-2, C4, matemáticas y código) arroja un KLD combinado de 0,05069 y una tasa de acuerdo top-1 del 91,95 %, cifras que el autor compara favorablemente con cuantizaciones GGUF de referencia como UD-Q3_K_XL o IQ2_S.

La relevancia actual del artefacto radica en su enfoque híbrido: combina cuantización vectorial con códecs de 4,375 bits por peso en las proyecciones del MoE enrutado, cuantización escalar de 8,5 bits en el núcleo denso y la torre de visión, y una tabla N-gram de 20,27 GiB que se mantiene en SSD o RAM del host mediante acceso directo O_DIRECT, sin ocupar VRAM. Requiere el runtime propietario `wv-serve` (versión 1.5.11 o superior) y está orientado a GPUs con arquitectura sm120.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con capas GDN (30), QSA (10), SharedExp, torre de visión ViT de 27 bloques y capa MTP nativa de 1 capa |
| Parámetros totales | 56,82 mil millones (incluye 20,5 mil millones de tabla PLE N-gram, 32,21 mil millones de MoE enrutado y 0,51 mil millones de embed_tokens) |
| Parámetros activos | 35B-A3B según el nombre del modelo base; el MoE enrutado tiene 40 capas × 256 expertos (32,21 mil millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | WV6_4B38 (4,375 bits) en down_proj y gate_up del MoE; SWZ8_G32 (8,5 bits) en núcleo denso, visión y embed_tokens; ple_q8_0 (8,5 bits) y ple_q4_0 (4 bits) para la tabla PLE; BF16 en mHC, routers, norms e indexers; media ponderada 3,959 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors repackeados (no GGUF); requiere runtime `wv-serve` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina 30 capas GDN (probablemente atención lineal o de estado recurrente), 10 capas QSA, una capa de expertos compartidos y un MoE enrutado de 40 capas con 256 expertos por capa. Incluye además una torre de visión de 27 bloques ViT con merger, una capa MTP (multi-token prediction) nativa para decodificación especulativa y una tabla de embeddings N-gram Per-Layer (PLE) de 20,5 mil millones de parámetros que actúa como memoria asociativa externa.

La cuantización Weave WV-v6.5 no reentrena el modelo desde cero, sino que aplica un pipeline de post-training quantization (PTQ) en varias etapas. Destaca el uso de transformadas FWHT-2048 y FWHT-512 con permutación de canales RandSign y Pure-Act-Snake, hessianos Dual-Gram, reweighting de kernel estacionario de Mercer, GPTQ con distancia de Mahalanobis, SVD Rank-8 rotado en dominio sobre down_proj (Top-32) y una co-destilación global end-to-end de una sola etapa (`Arm B3 v3-STE`) sobre 524.000 tokens sin fuga, con LoRA de rango 32 en proyecciones QSA/GDN y rango 64 en lm_head. El resultado declarado es un gap de repackeo de 0,00e+00 entre la verificación en memoria y la recarga desde disco.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de visión: la torre ViT de 27 bloques se conserva a 8,5 bits con un coseno end-to-end de 0,99965 respecto a BF16, y la model card reporta una prueba de humo VQA superada.
- Razonamiento matemático y generación de código, evaluados en los dominios GSM8K/MATH-500 y HumanEval/MBPP del conjunto de validación ciega.
- Predicción multi-token (MTP) nativa de una capa, cuantizada de forma independiente, que habilita decodificación especulativa.
- Tabla PLE N-gram de 20,5 mil millones de parámetros como memoria asociativa externa, con precisión q8_0 o q4_0 y residencia en SSD/RAM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de 24 GB: el artefacto permite ejecutar un modelo de 56,82 mil millones de parámetros totales en una única RTX 4090 o similar con 18,55 GiB de pesos en VRAM, dejando entre 4 y 5 GiB para caché KV y contexto.
- Asistente multimodal con visión en estación de trabajo: la torre ViT conservada a 8,5 bits permite procesar imágenes y responder preguntas visuales (VQA) sin cargar el modelo completo en BF16, que requeriría más de 100 GiB.
- Generación de código en pipelines de CI/CD: el dominio de código muestra un KLD de 0,0339 en la variante Ultra, el más bajo de los cuatro dominios evaluados, lo que lo hace adecuado para autocompletado y revisión de código donde la fidelidad respecto al modelo original es crítica.
- Razonamiento matemático asistido: con KLD de 0,0505 en el dominio matemático, puede emplearse en tutores o verificadores de pasos intermedios, aunque con mayor degradación que en código.
- Servicio de inferencia con presupuesto de VRAM ajustado: la variante 16GB (13,96 GiB) permite desplegar en GPUs de 16 GB con PLE en q4_0, a costa de un KLD de 0,10353, aproximadamente el doble que la variante Ultra.
- Investigación en cuantización: el pipeline documentado (FWHT, GPTQ Mahalanobis, SVD rotado, co-destilación STE) sirve como referencia reproducible para estudiar el impacto de cada etapa en la divergencia de logits.
- Evaluación comparativa de códecs: los datos de validación ciega sobre 49.120 tokens permiten comparar Weave frente a GGUF IQ2/IQ3 en términos de KLD, acuerdo top-1 y PPL, útil para decidir qué formato usar en producción.

## Benchmarks y rendimiento

Los datos de la model card provienen de validación ciega contra logits puros en BF16 del modelo original, no de benchmarks estándar de tarea (MMLU, HumanEval, GSM8K con exactitud). Se presentan como divergencia de distribución y acuerdo top-1.

| Modelo / cuantización | VRAM | KLD combinado | Top-1 | KLD WT2 | KLD C4 | KLD matemáticas | KLD código |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24 % | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54 % / 91,77 % | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95 % | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94 % / 87,77 % | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67 % / 88,48 % | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,90 GiB | 0,16706 / 0,16606 | 84,94 % / 85,02 % | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14 % / 85,26 % | 0,2335 | 0,1572 | 0,1405 | 0,1160 / — |

Además, la validación interna sobre `All_Val_32768` (16 × 2048 tokens disjuntos de WT2-Test y C4-Val) reporta para la variante PTQ un KLD de 0,05365 y PPL de 8,3069 frente a 8,2908 del profesor BF16, y tras la co-destilación Arm B3 un KLD de 0,05187 y PPL de 8,0916, con acuerdo top-1 del 90,57 %. No se han publicado resultados de benchmarks estándar de tarea (MMLU, HumanEval, GSM8K con exactitud) en la información disponible.

## Requisitos de hardware

- VRAM para la variante Ultra: 18,55 GiB de pesos en GPU, más caché KV; recomendable GPU de 24 GB o más (RTX 4090, RTX 5090, A100 40 GB, H100).
- VRAM para la variante 16GB: 13,96 GiB de pesos; cabe en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, A4000) con margen reducido para contexto.
- VRAM para la variante 12GB: 11,70 GiB de pesos; cabe en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) con contexto limitado.
- La tabla PLE (20,27 GiB en q8_0 o aproximadamente 10,1 GiB en q4_0) reside por defecto en SSD/NVMe mediante O_DIRECT, con una caché LRU en RAM de hasta 1 GiB y 0,00 GiB de VRAM; en hosts con al menos 36 GiB de RAM libre (q8_0) o 24 GiB (q4_0) puede precargarse en RAM para evitar latencias de búsqueda de 40-80 ms por token.
- El autor reporta una sobrecarga de throughput de entre el 1 % y el 3 % por el streaming de PLE desde SSD.
- Opciones de despliegue: exclusivamente el runtime propietario `wv-serve` versión 1.5.11 o superior; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Arquitectura de GPU objetivo: sm120 (Blackwell o posterior según la nomenclatura del autor); no se confirma compatibilidad con arquitecturas anteriores.
- Latencia y throughput absolutos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM | KLD combinado | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| WV-v6.5-Ultra (este artefacto) | 56,82B totales (35B-A3B activos) | No disponible | 18,49 GiB | 0,05069 | Apache 2.0 | Safetensors + wv-serve |
| UD-Q3_K_XL | Mismo modelo base | No disponible | 18,87 GiB | 0,04952-0,05116 | Apache 2.0 | GGUF |
| RadixArk NVFP4 | Mismo modelo base | No disponible | 25,32 GiB | 0,07762 | Apache 2.0 | NVFP4 |
| UD-IQ2_S | Mismo modelo base | No disponible | 13,90 GiB | 0,11346-0,11390 | Apache 2.0 | GGUF |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría. Frente a UD-Q3_K_XL, la variante Ultra ofrece un KLD ligeramente inferior en código y C4 pero superior en matemáticas, con menor VRAM; frente a las variantes IQ2, la mejora en KLD es aproximadamente del 55 % con un coste de VRAM de 4-5 GiB adicionales.

## Limitaciones y advertencias

- El artefacto depende de un runtime propietario (`wv-serve`) no estándar; no es compatible con ecosistemas como llama.cpp, Ollama, vLLM o TGI, lo que limita su portabilidad y aumenta el riesgo de dependencia de un único mantenedor.
- La arquitectura objetivo es sm120; no se confirma funcionamiento en GPUs Ampere, Ada Lovelace ni Turing.
- El rendimiento depende críticamente del almacenamiento: con HDD en lugar de SSD/NVMe, la tabla PLE introduce latencias de 40-80 ms por token.
- La tabla PLE de 20,27 GiB debe mantenerse en disco o en RAM; intentar fijarla en VRAM es inviable, y en hosts con poca RAM hay riesgo de swapping.
- El autor reporta sobrecoste de throughput del 1-3 % por el streaming de PLE, pero no se publican cifras absolutas de latencia ni de tokens por segundo.
- Los benchmarks presentados son de divergencia de logits (KLD, acuerdo top-1, PPL), no de exactitud en tareas; no hay datos de MMLU, HumanEval o GSM8K con métricas estándar.
- La variante 16GB duplica aproximadamente el KLD de la Ultra (0,10353 frente a 0,05069), por lo que el ahorro de VRAM tiene un coste claro en fidelidad.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; se heredan del modelo base Qwen4-35B-A3B, sobre el que no se aportan análisis.
- Idiomas soportados: no disponibles; no se confirma el multilingüismo del modelo base en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el runtime `wv-serve` puede tener condiciones propias no especificadas en la model card.
- El repositorio tiene 136 descargas y 0 likes en el momento de la consulta, con un único autor y sin validación independiente de terceros; los datos de calidad provienen exclusivamente del publicador.

## Enlaces

- [Hugging Face: Grawnch/Qwen4-35B-A3B-3.96bpw-Weave](https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.96bpw-Weave)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
