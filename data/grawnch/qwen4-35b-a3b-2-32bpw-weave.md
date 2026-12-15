# Grawnch/Qwen4-35B-A3B-2.32bpw-Weave

## Resumen

Qwen4-35B-A3B-2.32bpw-Weave es una cuantizacion vectorial de muy baja precision (2,317 bits por peso en los expertos enrutados) del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema propio Weave WV-v6.6. El objetivo declarado es conseguir que un modelo de 56,82B parametros totales (de los cuales 20,5B corresponden a una tabla PLE de embeddings por capa y 27 bloques de vision tower) quepa integramente en los 12 GB de VRAM de una GPU de consumo, con 11,04 GiB para el nucleo de texto y 11,90 GiB incluyendo vision y MTP.

La relevancia de esta ficha radica en que demuestra una via distinta a las cuantizaciones escalar habituales (IQ2_XXS, EXL3, IQ2_S): en lugar de cuantizar pesos de forma independiente, aplica cuantizacion vectorial con codebooks VQ4096/VQ8 combinada con SVD-8 sobre los expertos, y mantiene el nucleo denso y la torre de vision en formatos SWZ8/SWZ4 de mayor precision. Segun la evaluacion del autor, esto reduce la divergencia KL frente al profesor BF16 un 11,2% respecto a Unsloth UD-IQ2_XXS con el mismo presupuesto de VRAM.

El modelo base es un transformer MoE con atencion QSA, capas GDN, torre de vision multimodal, un drafter DFlash2 SWZ4 para decodificacion especulativa y una capa MTP (multi-token prediction) de diciembre. La model card no detalla la longitud de contexto nativa del base; las evaluaciones se ejecutan con ventanas de 128k y 180k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4) con atencion QSA, capas GDN, torre de vision de 27 bloques, capa MTP y drafter DFlash2 |
| Parametros totales | 56,82B (incluye tabla PLE de 20,5B) |
| Parametros activos | No disponible (el sufijo A3B del base sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | No disponible como spec del modelo; evaluado con ventanas de 128k y 180k tokens |
| Tipos de cuantizacion | Cuantizacion vectorial Weave WV-v6.6: VQ4096/VQ8 + SVD-8 en MoE enrutado (2,317 bpw); SWZ8 en nucleo denso, embeddings y vision; SWZ4 en drafter; PLE en Q4_0 (4,5 bpw) o Q8_0 (8,5 bpw) |
| Idiomas soportados | No disponible (evaluado en zh, ja, de, es, fr, rust, c++, ts/js/sql/go y json) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards; incluye ple_q4_0.safetensors y ple_q8_0.safetensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen4-35B-A3B, no un entrenamiento nuevo. La arquitectura subyacente combina bloques MoE con expertos enrutados (cuantizados a 2,317 bpw mediante cuantizacion vectorial VQ4096/VQ8 mas SVD-8, ocupando 8,69 GiB) y un nucleo denso con atencion QSA y cabezas en SWZ8 mas capas GDN en formato 4B38 (2,35 GiB). Se incluye una torre de vision de 27 bloques en SWZ8 (8,5 bpw, 0,56 GiB), una capa MTP de 1 capa en VQ4096/VQ8 + SWZ8 (0,29 GiB) y un drafter DFlash2 en SWZ4 con b_draft=8 (0,19 GiB) para decodificacion especulativa.

La innovacion tecnica principal es el esquema Weave WV-v6.6: cuantizacion vectorial con codebooks de 4096 entradas en lugar de cuantizacion escalar por bloque, lo que reduce la divergencia KL frente al profesor BF16 a igual presupuesto de bits. La tabla PLE de 20,5B parametros se mantiene fuera de la GPU (host RAM via UVA o SSD con O_DIRECT) en Q4_0 (10,73 GiB) o Q8_0 (20,27 GiB), de modo que no consume VRAM. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento matematico avanzado: 27/30 (90,00%) en MathArena/aime_2025 con reasoning_effort="xhigh" y 180k de contexto.
- Razonamiento multimodal y vision: la torre de vision SWZ8 permite VQA; se verifico una prueba de humo con 100 tokens visuales y salida coherente.
- Generacion de codigo en multiples lenguajes: evaluado en Rust, C++, TypeScript, SQL, JavaScript y Go.
- Soporte de JSON y tool calling: dominio json_toolcall evaluado en la auditoria OOD.
- Capacidades multilingues: evaluado en chino, japones, aleman, espanol y frances.
- Modo de razonamiento configurable mediante reasoning_effort (se uso "xhigh" en las evaluaciones).
- Decodificacion especulativa con drafter DFlash2 y capa MTP para acelerar la generacion.
- No se menciona soporte explicito de agentes multi-paso ni de audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico y resolucion de problemas: con 27/30 en AIME 2025 y contexto de hasta 180k tokens, el modelo es adecuado para problemas que requieren cadenas de razonamiento largas y verificacion, ejecutandose en una GPU de 12 GB.
- Asistente de codigo en local: la evaluacion OOD en Rust, C++, TypeScript, SQL y Go muestra que mantiene calidad aceptable (KLD 0,23 en 2,32 bpw) para autocompletado y generacion de funciones en un puesto de desarrollo con GPU de consumo.
- Generacion de llamadas a herramientas y JSON estructurado: el dominio json_toolcall evaluado y el pipeline text-generation permiten integrarlo en flujos de function calling donde la salida debe ser JSON valido.
- Atencion al cliente multilingue: el soporte evaluado en zh, ja, de, es y fr permite desplegar un chatbot multi-turno en varios idiomas sin salir de una unica GPU de 12 GB.
- Analisis de imagenes y VQA: la torre de vision de 27 bloques en SWZ8 (0,56 GiB) habilita preguntas y respuestas sobre imagenes, con la opcion --no-vision para liberar VRAM si no se necesita.
- Despliegue en estaciones de trabajo con RAM limitada: la tabla PLE en Q4_0 (10,73 GiB) o Q8_0 (20,27 GiB) puede residir en host RAM o en SSD con O_DIRECT, lo que permite servir el modelo en maquinas de 16-32 GB de RAM.
- Evaluacion e investigacion de cuantizacion: el repo incluye logits de referencia BF16 y scripts de evaluacion, util para comparar esquemas de cuantizacion vectorial frente a escalar.

## Benchmarks y rendimiento

Evaluacion ciega en 4 dominios (49.120 tokens puntuados) frente a logits BF16 del profesor:

| Modelo / tier | VRAM | KLD | Top-1 | wt2_test | c4_val | math | code |
|---|---:|---:|---:|---:|---:|---:|---:|
| Strata Compact (Q8_0) | 11,88 GiB | 0,32955 | 80,14% | 0,4787 | 0,2722 | 0,2472 | 0,2281 |
| EXL3 2,17bpw | 10,68 GiB | 0,21803 | 82,65% | 0,2836 | 0,1979 | 0,1868 | 0,1582 |
| ISTA IQ2_S (Q8_0) | 13,31 GiB | 0,19549 | 84,38% | 0,2389 | 0,1677 | 0,1617 | 0,1980 |
| Unsloth UD-IQ2_XXS (IQ4_NL) | 11,90 GiB | 0,16706 | 84,94% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| Unsloth UD-IQ2_XXS (Q8_0) | 11,90 GiB | 0,16606 | 85,02% | 0,2206 | 0,1533 | 0,1328 | 0,1158 |
| Weave 2,32bpw (Q4_0) | 11,90 GiB | 0,14894 | 86,39% | 0,1942 | 0,1329 | 0,1301 | 0,1094 |
| Weave 2,32bpw (Q8_0) | 11,90 GiB | 0,14742 | 86,49% | 0,1928 | 0,1323 | 0,1280 | 0,1061 |

Auditoria OOD multilingue, codigo y JSON (32.744 tokens):

| Modelo / tier | OOD KLD | Top-1 | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3,95bpw (Q8_0) | 0,06917 | 91,19% | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| Weave 2,87bpw (Q8_0) | 0,17400 | 86,46% | 0,3419 | 0,1812 | 0,1175 | 0,0739 | 0,0415 | 0,1128 |
| Weave 2,32bpw (Q4_0) | 0,23252 | 84,03% | 0,4148 | 0,2953 | 0,1516 | 0,0931 | 0,0612 | 0,1339 |

MathArena/aime_2025 (30 problemas, xhigh, B=30, q8 Paged KV, DFlash2 + MTP):

| Modelo / tier | Score | Precision | AIME I | AIME II | Tokens medios / max | Wall (B=30) | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weave 3,95bpw (128k) | 29/30 | 96,67% | 14/15 | 15/15 | 13.246 / 130.048 | 12m 19s | 537,6 |
| Weave 2,87bpw (128k) | 28/30 | 93,33% | 14/15 | 14/15 | 15.874 / 117.926 | 19m 35s | no disponible |
| Weave 2,32bpw (Q4_0) | 27/30 | 90,00% | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM de inferencia: 11,04 GiB para el nucleo de texto; 11,90 GiB con vision y MTP; 10,53 GiB en configuracion de 40 capas. Cabe en una GPU de 12 GB.
- GPU recomendadas: cualquier GPU consumer con 12 GB o mas (el tag sm120 apunta a arquitectura Blackwell, RTX 50 series); el autor no detalla modelos concretos de datacenter.
- Host RAM: 16-32 GB con PLE en Q4_0 (10,73 GiB); 32 GB o mas con PLE en Q8_0 (20,27 GiB). Alternativa en SSD/NVMe con O_DIRECT y un anillo LRU de <= 1 GiB en RAM, con un coste declarado de 1-3% en TPS.
- Opciones de despliegue: runtime propio wv-serve (wv_runtime v1.5.12) con Paged KV en q8, batching continuo B=30, DFlash2 SWZ4 b_draft=8 y capa MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 537,6 tok/s en la evaluacion AIME 2025 con Weave 3,95bpw y B=30; no hay cifras de throughput para el tier 2,32bpw.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM | KLD (4 dominios) | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Weave 2,32bpw (Q8_0) | 56,82B (20,5B PLE) | 11,90 GiB | 0,14742 | 86,49% | Apache-2.0 |
| Unsloth UD-IQ2_XXS (Q8_0) | mismo base | 11,90 GiB | 0,16606 | 85,02% | Apache-2.0 (base) |
| ISTA IQ2_S (Q8_0) | mismo base | 13,31 GiB | 0,19549 | 84,38% | Apache-2.0 (base) |
| EXL3 2,17bpw | mismo base | 10,68 GiB | 0,21803 | 82,65% | Apache-2.0 (base) |
| Strata Compact (Q8_0) | mismo base | 11,88 GiB | 0,32955 | 80,14% | Apache-2.0 (base) |

Todas las alternativas son cuantizaciones del mismo checkpoint Qwen4-35B-A3B; la comparativa mide fidelidad al profesor BF16 a presupuestos de VRAM equivalentes, no capacidad absoluta del modelo.

## Limitaciones y advertencias

- La evaluacion de calidad es comparativa frente al profesor BF16 del mismo modelo; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.
- El tier 2,32bpw degrada notablemente dominios no ingleses y codigo: el KLD OOD en chino sube a 0,4148 frente a 0,1200 en el tier 3,95bpw, y en json_toolcall a 0,1339 frente a 0,0753.
- La cuantizacion vectorial Weave WV-v6.6 es un esquema propio del autor; requiere el runtime wv-serve y no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama.
- La tabla PLE de 20,5B parametros debe residir en host RAM o SSD; el rendimiento depende de la velocidad de memoria y del almacenamiento, y el autor reporta un coste de 1-3% en TPS en modo SSD.
- Los parametros activos del MoE no se detallan en la model card, lo que dificulta estimar el coste computacional real por token.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base ni de la cuantizacion.
- La licencia Apache-2.0 se hereda del base, pero conviene verificar las condiciones del checkpoint original Qwen/Qwen4-35B-A3B antes de uso comercial.
- El modelo se publico en diciembre de 2026 y tiene 219 descargas y 1 like; el soporte de la comunidad y la validacion independiente son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.32bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logits de referencia BF16: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Logs de evaluacion AIME 2025 (relativos al repo): benchmarks/aime25_qwen4_v66_12gb_xhigh_b30_180k_v1512.json y benchmarks/aime25_qwen4_v66_12gb_xhigh_b30_v1512.json
- Grafica de calidad y velocidad: benchmarks/qwen4_card1_quality_all_competitors.png
