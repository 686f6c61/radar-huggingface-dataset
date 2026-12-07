# Grawnch/Qwen4-35B-A3B-2.88bpw-Weave

## Resumen

Qwen4-35B-A3B-2.88bpw-Weave es una cuantizacion vectorial de alta fidelidad del modelo multimodal Qwen4-35B-A3B (Qwen), publicada por el usuario Grawnch bajo el codec propietario Weave WV-v6.5. El objetivo declarado es conseguir que los pesos activos del modelo (14,04 GiB) quepan de forma 100% residente en una GPU de consumo con 16 GB de VRAM, manteniendo un contexto largo y margen para la cache KV. Se trata, por tanto, de una version comprimida orientada a despliegue local, no de un modelo nuevo.

El modelo base es un Mixture-of-Experts multimodal con 56,82B parametros totales (incluyendo una tabla de embeddings N-gram PLE de 20,5B, una torre de vision de 27 bloques y una capa MTP nativa) y 32,21B de parametros en el bloque MoE enrutado. La cuantizacion combina codecs VQ4096/VQ8, 4B38, SWZ8_G32 y BF16 selectivo segun el componente, y aplica un proceso de post-entrenamiento cuantizado (PTQ) en multiples etapas seguido de una co-destilacion STE global contra logits del profesor en BF16 puro.

La relevancia actual radica en que permite ejecutar un MoE multimodal de ~35B activos en hardware de consumo (RTX 4090, 4080, etc.) con una degradacion de perplejidad medida de -0,27 puntos respecto al profesor BF16 en la validacion ciega, y con un KLD combinado de 0,1035 en el conjunto de 4 dominios. El repositorio ocupa 49,3 GB e incluye los pesos repackados en safetensors, con la tabla PLE situada en SSD/CPU mmap para no consumir VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bloques GDN + QSA, torre de vision ViT de 27 bloques, capa MTP nativa) |
| Parametros totales | 56,82B (incluye PLE de 20,5B, torre de vision y MTP) |
| Parametros activos | 32,21B en el bloque MoE enrutado (40 capas x 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave WV-v6.5: VQ4096/VQ8, 4B38, SWZ8_G32, BF16 selectivo; variantes PLE-Q4_0 y PLE-Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (GGUF en tags) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas y 256 expertos enrutados, complementado por un nucleo denso compuesto por 30 capas GDN, 10 capas QSA, expertos compartidos y `lm_head`. Incluye una torre de vision de 27 bloques ViT con merger, una tabla de embeddings N-gram PLE de 20,5B parametros repartida en 128 shards, y una capa MTP (multi-token prediction) nativa de una capa. El bloque MoE se cuantiza con un esquema desacoplado GU/DN: las capas L00-L11 usan VQ4096/VQ8 en GU y VQ4096 en DN a 64h; L12-L23 a 64h; L24-L31 a 80h con 4B38/VQ4096; y L32-L39 a 128h con 4B38/VQ4096, resultando en 2,582 bpw en GU y 3,485 bpw en DN (media 2,883 bpw), mas una SVD Rank-8 Top-32 sobre `down_proj`.

El proceso de cuantizacion combina un PTQ multi-etapa en bucle cerrado (reweighting de kernel estacionario de Mercer, cirugia de router Kimi, asignacion Knapsack por ganancia marginal, GPTQ Mahalanobis, BM-SDP, WhH 8x5 sub-2-bit, MBCD2 sin sincronizacion y SVD Rank-8 rotada) con una co-destilacion STE global de una sola etapa sobre las 40 capas (`Arm B3 v3-STE`), que congela mHC, RMSNorm y PLE y entrena LoRA Rank-32 en todas las proyecciones QSA/GDN y Rank-64 en `lm_head` durante 1 epoca (524K tokens sin fuga) contra logits Top-128 del profesor BF16. El gap de repack verificacion in-memory vs on-disk es de 1,80e-06 KLD.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (evaluado en GSM8K-Test, MATH-500 y AIME 2025).
- Generacion de codigo (evaluado en HumanEval y MBPP-Test).
- Vision multimodal: la torre de vision se preserva a 8,5 bpw (SWZ8_G32) con coseno E2E de 0,99965 y smoke check VQA superado.
- Prediccion multi-token nativa via capa MTP.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no verificadas de forma independiente en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo de 16 GB: el objetivo principal de la cuantizacion es mantener los 14,04 GiB de pesos activos en VRAM con margen para cache KV, permitiendo ejecutar un MoE de ~35B activos en una RTX 4090 o similar sin offloading de pesos activos.
- Asistente de codigo en estacion de trabajo: con HumanEval/MBPP evaluados y KLD de 0,0668 en el dominio de codigo (variante 16GB), es adecuado para autocompletado y generacion en IDE con contexto largo.
- Razonamiento matematico asistido: los dominios GSM8K-Test y MATH-500 muestran KLD de 0,0949 en la variante 16GB y 0,0505 en la variante Ultra, suficiente para tutoria o resolucion de problemas paso a paso.
- Analisis de documentos con imagenes: la torre de vision a 8,5 bpw permite tareas VQA y extraccion de informacion de capturas, diagramas o formularios, con la tabla PLE en SSD para no consumir VRAM.
- Servicio de inferencia en servidor con multiples GPUs: la variante Ultra (18,49 GiB, PLE-Q8_0) ofrece mejor fidelidad (KLD 0,05069, Top-1 91,95%) y puede servirse con `wv-serve` o runtimes compatibles con endpoints.
- Experimentacion e investigacion en cuantizacion: el repositorio documenta con detalle el pipeline PTQ, los codecs y las metricas ciegas, siendo util como referencia reproducible para estudiar cuantizacion sub-3-bit en MoE multimodales.
- Prototipado de agentes multimodales en hardware modesto: la combinacion de vision, contexto largo y bajo footprint permite iterar en local antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

Validacion ciega sobre `All_Val_32768` (16 x 2048 tokens disjuntos de WT2-Test y C4-Val) contra logits del profesor BF16 puro:

| Etapa | KLD | PPL estudiante | PPL profesor BF16 | Delta PPL | Top-1 |
|---|---:|---:|---:|---:|---:|
| WV-v6.5 PTQ (antes de Arm B3) | 0,11848 | 8,3803 | 8,2908 | +0,0895 | 86,09% |
| Post Arm B3 v3-STE (repack final) | 0,10781 | 8,0243 | 8,2908 | -0,2665 | 86,61% |

Evaluacion ciega en 4 dominios (49.120 tokens puntuados) contra BF16 puro:

| Modelo / cuantizacion | VRAM | KLD combinado | Top-1 | WT2 KLD | C4 KLD | Math KLD | Code KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,48% | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,90 GiB | 0,16706 / 0,16606 | 84,94% / 85,02% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14% / 85,26% | 0,2335 | 0,1572 | 0,1405 | 0,1160 / 0,1134 |

Evaluacion AIME 2025 (MathArena, 30 problemas, `xhigh`) mediante `wv-serve` (wv_runtime v1.5.9, 1x RTX PRO 6000 Blackwell): los resultados se truncan en la model card y no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM de pesos: 14,04 GiB (variante 16GB con PLE-Q4_0) o 18,49 GiB (variante Ultra con PLE-Q8_0); la tabla PLE (10,73 GiB) reside en SSD/CPU mmap y no consume VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX PRO 6000 Blackwell (usada en la validacion AIME), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo de 16 GB con margen para cache KV; la variante 12GB (11,70 GiB) apunta a GPUs de 12 GB.
- Opciones de despliegue: `wv-serve` (wv_runtime v1.5.9, usado en las evaluaciones), runtimes compatibles con endpoints; otros backends como vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Almacenamiento: repositorio de 49,3 GB; se recomienda SSD/NVMe por el acceso O_DIRECT a la tabla PLE. En HDD se recomienda precargar PLE en RAM si hay >= 24 GiB (Q4_0) o >= 36 GiB (Q8_0) disponibles.
- Latencia/throughput: la model card indica < 1-3% de sobrecarga TPS por acceso a PLE en SSD y penalizaciones de 40-80 ms/token en HDD sin precarga; cifras absolutas de throughput no disponibles.

## Comparativa con modelos similares

| Modelo | VRAM | KLD combinado | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| WV-v6.5-16GB (este) | 13,96 GiB | 0,10353 | 88,67% | apache-2.0 | Hugging Face |
| WV-v6.5-Ultra (misma familia) | 18,49 GiB | 0,05069 | 91,95% | apache-2.0 | Hugging Face |
| UD-IQ2_S | 13,90 GiB | 0,11390 | 87,94% | no disponible | no disponible |
| UD-Q3_K_XL | 18,87 GiB | 0,05116 | 91,54% | no disponible | no disponible |
| RadixArk NVFP4 | 25,32 GiB | 0,07762 | 90,24% | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion sub-3-bit del bloque MoE: la fidelidad es buena pero no identica al BF16; el KLD combinado de la variante 16GB (0,1035) duplica el de la variante Ultra (0,0507).
- La tabla PLE en SSD introduce dependencia de almacenamiento rapido; en HDD sin precarga se documentan penalizaciones de 40-80 ms/token.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad; deben asumirse los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue mas alla de la del modelo base.
- Longitud de contexto no disponible en la informacion proporcionada.
- El codec Weave WV-v6.5 es propietario y requiere `wv-serve`/`wv_runtime`; la compatibilidad con otros backends no esta confirmada.
- La licencia apache-2.0 aplica segun la model card, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El repositorio tiene 421 descargas y 0 likes, con validacion limitada a la propia model card del autor; los resultados AIME 2025 estan truncados y no son verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.88bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark AIME 2025 (MathArena): https://huggingface.co/datasets/MathArena/aime_2025
