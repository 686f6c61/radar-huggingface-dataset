# Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120

## Resumen

Qwen4-35B-A3B-WV-v6.4-16GB-SM120 es una cuantización vectorial de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema propietario Weave (WV-v6.5). El objetivo del checkpoint es empaquetar un modelo MoE multimodal de gran tamano (56,82B parametros totales, incluyendo una tabla de embeddings N-gram de 20,5B y una torre de vision de 27 bloques) en un espacio de pesos de aproximadamente 14,04 GiB, de modo que quepa al 100% en la VRAM de una GPU de consumo de 16 GB conservando margen para la cache KV.

La relevancia tecnica del checkpoint reside en su estrategia de cuantizacion por componentes: el nucleo MoE enrutado (40 capas, 256 expertos, 32,21B) se comprime a una media de 2,883 bpw mediante codecs vectoriales desacoplados GU/DN y una SVD Rank-8 sobre el `down_proj`, mientras que el nucleo denso, la torre de vision y la cabeza MTP se mantienen en precisiones mas altas (4,375-8,5 bpw). La tabla PLE de 20,5B se mantiene fuera de la GPU, en SSD o RAM del host mediante mmap, con lo que no consume VRAM.

El autor marca este checkpoint como superseded por una version WV-v6.6 (2,87 bpw) y lo conserva por reproducibilidad de benchmarks. La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 49,7 GB en total (incluyendo los distintos ficheros de pesos y la tabla PLE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con torre de vision ViT (27 bloques) y capa MTP nativa; cuantizacion vectorial Weave WV-v6.5 |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE N-gram, 32,21B de MoE enrutado y 0,51B de embed_tokens) |
| Parametros activos | no disponible (MoE con 256 expertos por capa y Top-32 enrutado; el numero de parametros activos por token no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por componente: GU 2,582 bpw / DN 3,485 bpw (media 2,883 bpw) en MoE; WV6_4B38 (4,375 bpw) en GDN in_proj; SWZ8_G32 (8,5 bpw) en out_proj, QSA, SharedExp, lm_head, ViT y embed_tokens; BF16 en mHC, routers, norms e indexers; PLE en q4_0 (4,5 bpw) con upgrade a q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo GGUF-tagged; pesos repackados en `.safetensors` para `wv-serve`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 40 capas y 256 expertos enrutados por capa, complementado por un nucleo denso compuesto por 30 capas GDN (Gated DeltaNet) y 10 capas QSA (atención con estado cuantico, segun la nomenclatura del autor), mas SharedExp y lm_head. Incorpora una torre de vision de 27 bloques ViT con merger, una capa MTP (Multi-Token Prediction) nativa y una tabla PLE (Per-Layer Embedding) de n-gramas de 20,5B parametros repartida en 128 shards. El checkpoint cuantizado no entrena el modelo desde cero: aplica un pipeline PTQ multi-etapa cerrado sobre los pesos del profesor en BF16.

El proceso de cuantizacion combina geometria ortogonal exacta (FWHT-2048 y FWHT-512 con RandSign SplitMix32), permutacion de canales Pure-Act-Snake, GPTQ con metricas de Mahalanobis, reweighting de kernel estacionario de Mercer, cirugia de router con datos held-out, asignacion Knapsack por ganancia marginal y una etapa final de co-destilacion global E2E `Arm B3 v3-STE` sobre 1,00 epoca (524K tokens sin fuga) contra logits Top-128 del profesor puro BF16. Segun la model card, esta ultima etapa reduce el KLD ciego de 0,11848 a 0,10781 y mejora la perplejidad del estudiante por debajo de la del profesor (8,0243 frente a 8,2908). El gap de verificacion tras repack en disco es de 1,80e-06 KLD.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline `conversational` declarado en los tags.
- Razonamiento matemático y resolucion de problemas (la model card reporta 28/30 en AIME 2025 para el checkpoint sucesor WV-v6.6, no para este).
- Generacion y comprension de codigo, con evaluacion reportada en HumanEval y MBPP-Test.
- Capacidades multimodales de vision: la torre ViT se mantiene en 8,5 bpw y la model card confirma un smoke test VQA con 100 tokens visuales, logits finitos y respuestas coherentes.
- Soporte de decodificacion especulativa nativa mediante la capa MTP incluida en el checkpoint.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere integracion con APIs estilo OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el checkpoint esta disenado para caber al 100% en 14,04 GiB de VRAM con margen para cache KV, lo que permite ejecutar un MoE de 56,82B en tarjetas como RTX 4080, RTX 4090 o similares sin offloading de pesos activos.
- Asistente conversacional de contexto largo: la combinacion de pesos residentes en GPU y PLE en SSD o RAM del host permite mantener ventanas de contexto extensas sin penalizar la VRAM, adecuado para chat multi-turno y analisis de documentos.
- Procesamiento de documentos con vision: la torre ViT en 8,5 bpw permite tareas de VQA, extraccion de informacion de imagenes y OCR asistido dentro del mismo presupuesto de VRAM.
- Generacion de codigo en pipelines de CI/CD: el modelo conserva capacidades de codigo evaluadas en HumanEval y MBPP, y su formato safetensors con `wv-serve` facilita el despliegue en servidores con GPU unica.
- Razonamiento matematico asistido: util para tutoria, verificacion de derivaciones y resolucion de problemas tipo competicion, con la salvedad de que las cifras AIME publicadas corresponden al checkpoint v6.6.
- Investigacion en cuantizacion: el checkpoint incluye tablas de KLD ciego por dominio (WikiText-2, C4, matematicas, codigo) que lo convierten en referencia reproducible para comparar esquemas de cuantizacion como NVFP4, UD-Q3_K_XL o UD-IQ2_S.
- Hosts de bajos recursos: la colocacion de PLE en SSD con `O_DIRECT` y anillo LRU de menos de 1 GiB permite ejecutar el modelo en maquinas con poca RAM, a costa de un overhead de TPS del 1-3%.

## Benchmarks y rendimiento

La model card reporta evaluacion ciega contra logits puros BF16 del profesor sobre 49.120 tokens en 4 dominios (WikiText-2 Test, C4-Val, GSM8K/MATH-500, HumanEval/MBPP-Test):

| Modelo / cuantizacion | VRAM | KLD combinado | Top-1 | WT2 KLD | C4 KLD | Math KLD | Code KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,4% (truncado en la fuente) | — | — | — | — |

Validacion ciega interna del proceso (All_Val_32768, 16 x 2048 tokens):

| Etapa | KLD ciego | PPL estudiante | PPL profesor BF16 | Delta PPL | Top-1 |
|---|---:|---:|---:|---:|---:|
| WV-v6.5 PTQ (BEFORE_ARM_B3) | 0,11848 | 8,3803 | 8,2908 | +0,0895 | 86,09% |
| Post full-40L Arm B3 v3-STE | 0,10781 | 8,0243 | 8,2908 | -0,2665 | 86,61% |

## Requisitos de hardware

- VRAM estimada: 14,04 GiB de pesos residentes en GPU (13,96 GiB medidos en la tabla de benchmarks), disenado para caber en 16 GB con margen para cache KV.
- PLE (20,5B, 10,73 GiB en q4_0): fuera de la GPU; en `wv-serve` v1.5.11+ se transmite desde RAM UVA fijada (0,00 GiB VRAM) o se mantiene en SSD/NVMe con `O_DIRECT` y anillo LRU de menos de 1 GiB.
- embed_tokens (0,50 GiB): en GPU o en CPU UVA con `--embed-in-ram` (0,00 GiB VRAM).
- GPU recomendadas: tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 5070 Ti, A4000 Ada, L4); con 18-24 GB se puede usar la variante WV-v6.5-Ultra con PLE en Q8_0.
- Cabe en GPU de consumo: si, en cualquier modelo con 16 GB o mas.
- Opciones de despliegue: `wv-serve` (v1.5.11+ para PLE en host UVA; v1.5.12 para el checkpoint sucesor); el tag `endpoints_compatible` sugiere compatibilidad con APIs OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: overhead de TPS del 1-3% con PLE en SSD; en HDD con `avail_ram_gib >= 24` (q4_0) o `>= 36` (q8_0) se recomienda precargar PLE en RAM para evitar stalls de 40-80 ms/token. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM | KLD combinado | Top-1 | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| WV-v6.5-16GB (este checkpoint) | 56,82B totales | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,4% | apache-2.0 | safetensors |
| WV-v6.5-Ultra (mismo autor) | 56,82B totales | 18,49 GiB | 0,05069 | 91,95% | apache-2.0 | safetensors |
| UD-Q3_K_XL | 56,82B totales | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | apache-2.0 (heredada) | GGUF |
| UD-IQ2_S | 56,82B totales | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | apache-2.0 (heredada) | GGUF |
| RadixArk NVFP4 | 56,82B totales | 25,32 GiB | 0,07762 | 90,24% | no disponible | no disponible |

La comparativa se limita a variantes de cuantizacion del mismo modelo base Qwen4-35B-A3B, ya que no se han proporcionado datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Checkpoint marcado como superseded por el propio autor: se recomienda WV-v6.6 (2,87 bpw) por su menor KLD (0,09248 / 0,09123) y mayor Top-1 (89,44%). Este checkpoint se conserva solo por reproducibilidad historica.
- Calidad inferior a las variantes de mayor VRAM: el KLD combinado de 0,10353 frente a 0,05069 de WV-v6.5-Ultra implica una perdida notable de fidelidad respecto al modelo BF16.
- Dependencia de `wv-serve`: el formato safetensors repackado y el esquema PLE requieren el runtime especifico del autor; no hay evidencia de compatibilidad con llama.cpp, vLLM u Ollama.
- Rendimiento dependiente del almacenamiento: con PLE en HDD se producen stalls de 40-80 ms/token; en hosts con poca RAM hay que mantener la tabla estrictamente en disco.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de lenguaje de este tamano; el KLD medido en matematicas (0,0505 en la variante Ultra) sugiere degradacion superior en dominios de razonamiento.
- Idiomas soportados no documentados; no se puede garantizar comportamiento multilingue mas alla del ingles sin validacion adicional.
- Longitud de contexto no especificada; el margen de KV-cache en 16 GB es limitado aunque el autor lo describe como "generoso".
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse por separado.
- Los resultados de AIME 2025 (28/30) citados en el aviso de supersesion corresponden al checkpoint WV-v6.6, no a este.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120
- Checkpoint sucesor recomendado: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.87bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo del esquema Weave: no disponible en la informacion proporcionada.
