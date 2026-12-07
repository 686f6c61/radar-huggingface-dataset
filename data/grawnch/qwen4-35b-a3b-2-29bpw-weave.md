# Grawnch/Qwen4-35B-A3B-2.29bpw-Weave

## Resumen

Qwen4-35B-A3B-2.29bpw-Weave es una cuantizacion vectorial de alta fidelidad del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Grawnch bajo el codec propietario Weave WV-v6.5. El objetivo es claro: comprimir un modelo MoE multimodal de 56,82 mil millones de parametros totales (con torre de vision y tabla de embeddings N-gram por capa) hasta que sus pesos activos residan por completo en una GPU de consumo con 12 GB de VRAM (11,78 GiB de pesos), manteniendo una calidad medida frente al profesor en precision BF16.

La pieza tecnica central es la separacion entre pesos activos residentes en GPU y la tabla PLE N-gram de 20,5 mil millones de parametros, que se mantiene en SSD o RAM mediante mmap y no consume VRAM. El modelo base es un MoE con 40 capas y 256 expertos, torre de vision de 27 bloques y una capa MTP nativa, lo que lo situa en la categoria de modelos multimodales con razonamiento y decodificacion especulativa.

Es relevante ahora porque demuestra que un modelo de casi 57 mil millones de parametros puede desplegarse en hardware de gama media mediante cuantizacion vectorial agresiva (2,292 bits por peso en promedio en la parte enrutada), con una validacion ciega documentada y comparativas directas contra cuantizaciones GGUF convencionales como UD-IQ2_XXS o UD-Q3_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (40 capas, 256 expertos) con torre de vision ViT de 27 bloques, capa MTP nativa y modulos GDN/QSA |
| Parametros totales | 56,82 mil millones (incluye 20,5 mil millones de tabla PLE N-gram) |
| Parametros activos | 32,21 mil millones en la parte MoE enrutada; 35B nominales segun el nombre del modelo |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave WV-v6.5: VQ8_4COSET, VQ8 GU, VQ4096 DN, WV6_4B38, SWZ8_G32, ple_q4_0, ple_q8_0, BF16 en routers/norms/mHC |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo GGUF-tagged, pesos repackados en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados, complementado con modulos GDN (30 capas) y QSA (10 capas), una torre de vision de 27 bloques ViT con merger, y una capa MTP (multi-token prediction) nativa para decodificacion especulativa. La tabla PLE (Per-Layer Embedding N-gram) aporta 20,5 mil millones de parametros adicionales distribuidos en 128 shards.

La cuantizacion Weave WV-v6.5 combina varias tecnicas: geometria ortogonal exacta con transformadas FWHT-2048 y FWHT-512, permutacion de canales Pure-Act-Snake, Hessianos Dual-Gram, GPTQ con distancia de Mahalanobis, y una etapa final de co-destilacion STE (straight-through estimator) sobre 524.000 tokens sin fuga de datos contra logits Top-128 del profesor en BF16 puro. La validacion ciega reportada muestra un KLD de 0,18384 y un acuerdo Top-1 del 82,41% tras la etapa de co-destilacion, con una brecha de repack de 0,00e+00 entre la version en memoria y la recargada desde disco.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo de razonamiento extendido (evaluado en AIME 2025 con esfuerzo xhigh).
- Capacidades multimodales: procesamiento de vision mediante torre ViT de 27 bloques con verificacion de humo VQA superada.
- Generacion de codigo: evaluado en HumanEval y MBPP-Test con KLD de 0,0339 en la variante Ultra.
- Razonamiento matematico: evaluado en GSM8K-Test y MATH-500.
- Decodificacion especulativa nativa mediante capa MTP de 1 nivel.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona etiquetas think en el contexto del modelo base.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 12 GB: el modelo cabe integramente en VRAM (11,78 GiB de pesos activos) manteniendo la tabla PLE en SSD mediante O_DIRECT, lo que permite ejecutar un MoE de 56,82B en hardware de consumo como RTX 4070 Ti o RTX 3060 de 12 GB.
- Razonamiento matematico en produccion: la evaluacion en AIME 2025 con esfuerzo xhigh y los KLD bajos en GSM8K-Test y MATH-500 lo hacen adecuado para asistentes de resolucion de problemas matematicos donde se requiere precision y no solo fluidez.
- Generacion de codigo asistida: con KLD de 0,0339 en HumanEval/MBPP en la variante Ultra, es viable para autocompletado y generacion de funciones en entornos de desarrollo con GPU limitada.
- Analisis de documentos con imagenes: la torre de vision de 27 bloques permite VQA y descripcion de imagenes, util para extraccion de informacion de capturas, diagramas o formularios escaneados.
- Servicio de inferencia con vLLM o runtime propio: la model card menciona wv-serve con wv_runtime v1.5.9 y batching continuo (B=30) en RTX PRO 6000 Blackwell, lo que indica soporte para despliegue en servidor.
- Prototipado e investigacion en cuantizacion: el modelo sirve como referencia reproducible de tecnicas de cuantizacion vectorial (VQ8_4COSET, VQ4096, STE co-distilacion) para investigadores que estudien compresion extrema de MoE.
- Evaluacion comparativa de cuantizaciones: al publicar KLD y acuerdo Top-1 contra el profesor BF16 en cuatro dominios, permite comparar directamente con UD-IQ2_XXS, UD-Q3_K_XL o RadixArk NVFP4 en tareas de matemáticas y codigo.

## Benchmarks y rendimiento

Validacion ciega sobre 49.120 tokens en cuatro dominios (WikiText-2 Test, C4-Val, GSM8K-Test/MATH-500, HumanEval/MBPP-Test), comparada contra logits del profesor Qwen4-35B-A3B en BF16 puro:

| Modelo / cuantizacion | VRAM | KLD combinado | Top-1 | KLD WT2 | KLD C4 | KLD matematicas | KLD codigo |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | no disponible | no disponible | no disponible | no disponible |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,48% | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,90 GiB | 0,16706 / 0,16606 | 84,94% / 85,02% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14% / 85,26% | 0,2335 | 0,1572 | 0,1405 | 0,1160 / 0,1134 |

Validacion ciega adicional sobre All_Val_32768 (16 x 2048 tokens disjuntos):

| Etapa | KLD ciego | PPL estudiante | PPL profesor BF16 | Delta PPL | Acuerdo Top-1 |
|---|---:|---:|---:|---:|---:|
| WV-v6.5 PTQ antes de co-destilacion | 0,21373 | 8,6466 | 8,2908 | +0,3558 | 80,99% |
| Post co-destilacion Arm B3 v3-STE | 0,18384 | 8,1156 | 8,2908 | -0,1751 | 82,41% |

Evaluacion AIME 2025 completa (30 problemas, modo xhigh) realizada mediante wv-serve en RTX PRO 6000 Blackwell con B=30; los resultados numericos de esa evaluacion no aparecen completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,78 GiB de pesos activos en GPU (variante 12 GB). La variante 16GB requiere 13,96 GiB y la Ultra 18,49 GiB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti 12 GB, RTX 4080, RTX 4090, A100, H100, RTX PRO 6000 Blackwell (usada en la validacion oficial).
- Cabe en GPU de consumo: si, en cualquier GPU con 12 GB o mas de VRAM, siempre que la tabla PLE se mantenga en SSD o RAM.
- Opciones de despliegue: wv-serve con wv_runtime v1.5.9 (runtime propio del autor); compatible con endpoints segun los tags. Soporte de llama.cpp, vLLM u Ollama no confirmado en la informacion disponible.
- Latencia y throughput: la model card reporta una sobrecarga de menos del 1-3% en TPS por el uso de PLE en SSD con O_DIRECT y un anillo LRU de hasta 1 GiB en RAM. En hosts con HDD se documentan paradas de busqueda de 40-80 ms por token si el PLE no se precarga en RAM. No se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | KLD combinado | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-2.29bpw-Weave (12GB) | 56,82B totales / 32,21B activos | no disponible | 11,70 GiB | 0,17299 | apache-2.0 | safetensors |
| UD-IQ2_XXS | 56,82B totales | no disponible | 11,90 GiB | 0,16706 | apache-2.0 | GGUF |
| UD-IQ2_S | 56,82B totales | no disponible | 13,90 GiB | 0,11390 | apache-2.0 | GGUF |
| RadixArk NVFP4 | 56,82B totales | no disponible | 25,32 GiB | 0,07762 | no disponible | no disponible |

La comparativa se limita a cuantizaciones del mismo modelo base. No se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,292 bits por peso en la parte enrutada introduce una perdida de calidad medible: KLD de 0,17299 y acuerdo Top-1 del 85,14% en la variante 12 GB, frente al 91,95% de la variante Ultra.
- La tabla PLE de 20,5 mil millones de parametros debe residir en SSD o RAM; en hosts con HDD se producen paradas de 40-80 ms por token si no se precarga en RAM, lo que degrada gravemente la latencia.
- El runtime wv-serve y el codec Weave son herramientas propietarias del autor; la compatibilidad con ecosistemas estandar (llama.cpp, vLLM, Ollama, TGI) no esta confirmada en la informacion disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perdida de fidelidad frente al profesor en dominios fuera de los evaluados (WT2, C4, matematicas, codigo) no esta medida.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- La licencia apache-2.0 permite uso comercial, pero las tecnicas de cuantizacion Weave y el runtime wv-serve pueden tener sus propias condiciones no especificadas en la model card.
- El modelo tiene 0 likes y 398 descargas en el momento de la consulta, lo que indica validacion comunitaria limitada.
- El repositorio ocupa 46,9 GB, lo que requiere espacio en disco considerable incluso si la inferencia usa solo 11,78 GiB de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.29bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion AIME 2025: https://huggingface.co/datasets/MathArena/aime_2025
