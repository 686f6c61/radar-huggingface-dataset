# gzmo/Nemotron-3.5-Bolt-E4B-Edge-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B-Edge-GGUF es una publicación de pesos cuantizados en GGUF derivada del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (revisión `45cdd367821cb229f1484dfa665954f738f710dc`). El autor del repositorio Hugging Face es el usuario `gzmo`, que ha realizado un post-entrenamiento (GRPO por olas y destilación on-policy, OPD) y una cuantización de precisión mixta orientada a inferencia en el borde con `llama.cpp`, es decir, despliegue en GPU de 4-8 GiB de VRAM con bajo consumo energético.

El punto fuerte de la release es la combinación de tres técnicas: cuantización mixta con matriz de importancia (`--imatrix`), descarga de los embeddings por capa de Gemma-4 (`per_layer_token_embd`, una simple búsqueda por ID de token) a la RAM del host mediante `-ot "per_layer_token_embd=CPU"`, y decodificación especulativa con un drafter DFlash cuantizado a `Q8_0` de 381 MB. Según la model card, esta configuración permite servir el modelo en una GPU de borde de 4 GiB con una ventana de 8.192 tokens, logrando `1,98×` más `passes/kJ` verificados y `3,16×` de throughput de decodificación frente a la misma configuración sin drafter.

La release incluye asimismo un checkpoint intermedio de la segunda fase de entrenamiento (`Bolt-E4B-Phase2Tier2OPD`) que mejora en `+7,0 pp` la retención de contexto largo (RULER/NoLiMa 16K) y en `+0,87 pp` LiveCodeBench v5/v6 sobre el checkpoint de la ola 2 de RL, a costa de ligeras pérdidas en matemáticas. El modelo está etiquetado únicamente en inglés y se distribuye bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings por capa tipo Gemma-4 (`per_layer_token_embd`); decodificacion especulativa con drafter DFlash |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 y 16.384 tokens evaluados en la model card |
| Tipos de cuantizacion | GGUF con receta mixta e `--imatrix`: variantes `AttnQ8-FFNQ4K`, `AttnPLEQ8-FFNQ5K` (atención, PLE y `token_embd` en `Q8_0`; `ffn_down` en `Q5_K`/`Q6_K`; `ffn_gate/up` en `Q4_K`/`Q5_K`), drafter `DFlash-Q8_0` |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (etiqueta de licencia: `other`) |
| Formato de pesos | GGUF (`llama.cpp`) |

Archivos incluidos en el repositorio (tamano total del repo: 19,2 GB):

| Archivo | Tamano | Rol recomendado |
|---|---:|---|
| `Nemotron-3.5-Bolt-E4B-grpo-wave-v4-AttnQ8-FFNQ4K-imatrix.gguf` | 4,8 GB | Edge primario (3,72 GiB VRAM con PLE en CPU; 88,17 % IFEval) |
| `Nemotron-3.5-Bolt-E4B-DFlash-Q8_0.gguf` | 381 MB | Drafter especulativo (`1,98×` passes/kJ en borde, `3,16×` tok/s) |
| `Bolt-E4B-Phase2Tier2OPD-AttnPLEQ8-FFNQ5K-imatrix.gguf` | 6,88 GB (6,41 GiB) | Checkpoint de hard-gate de fase 2 (+7,0 pp RULER 16K) |
| `Nemotron-3.5-Bolt-E4B-AttnPLEQ8-FFNQ5K-imatrix.gguf` | 6,5 GB | Hermano de alta fidelidad (GPUs de 8-16 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de NVIDIA perteneciente a la familia Nemotron-3.5-Bolt-E4B, con aproximadamente 7,46 mil millones de par\u00e1metros seg\u00fan los metadatos del Hub. La model card menciona componentes propios de la arquitectura Gemma-4, en concreto los embeddings por capa (`per_layer_token_embd`), que el autor descarga a RAM del host porque se resuelven mediante b\u00fasqueda directa por ID de token y no requieren c\u00f3mputo en GPU. Sobre los pesos BF16 originales, el autor aplica cuantizaci\u00f3n mixta guiada por matriz de importancia (`--imatrix`), manteniendo atenci\u00f3n, proyecciones PLE y `token_embd` en `Q8_0`, con capas FFN en `Q4_K` o `Q5_K` seg\u00fan la variante.

El post-entrenamiento se describe como GRPO desacoplado en dos olas con regularizaci\u00f3n KL de Schulman k3 no negativa (`kl_beta=0.04`), LoRA en BF16 (`r=16`, `alpha=32`) con 2 GPUs y 103 pasos de optimizador (KL medio de 0,022-0,032), realizado sobre tareas p\u00fablicas descontaminadas de c\u00f3digo, seguimiento de instrucciones verificable y uso de herramientas multi-turno. La segunda fase (`Bolt-E4B-Phase2Tier2OPD`) a\u00f1ade destilaci\u00f3n on-policy de nivel 2. Para la decodificaci\u00f3n especulativa se incluye un drafter DFlash cuantizado a `Q8_0`, activado con `--spec-type draft-dflash --spec-draft-n-max 7`.

## Capacidades

- Generaci\u00f3n de texto conversacional en ingl\u00e9s.
- Seguimiento de instrucciones estricto y laxo, evaluado con IFEval (88,17 % / 89,09 % en la variante Edge).
- Programaci\u00f3n y resoluci\u00f3n de problemas de c\u00f3digo: HumanEval 81,71 %, MBPP 73,54 % en la variante Edge.
- Uso de herramientas y llamadas a funciones, evaluado con BFCL v3 Simple (90,25 %).
- Razonamiento ag\u00e9ntico multi-turno en entornos Docker (puntuaci\u00f3n 0,6625 en 20×4 tareas).
- Razonamiento matem\u00e1tico: MATH-500 nivel 4-5 (41,60 % en la ola 2 de RL; 38,93 % en fase 2) y AIME 24/25 (23,33 % / 20,00 %).
- Retenci\u00f3n de contexto largo en 16K evaluada con RULER/NoLiMa (38,00 % en fase 2).
- Modo de razonamiento controlable mediante `--reasoning off --reasoning-budget 0` en `llama.cpp`.
- Decodificaci\u00f3n especulativa con drafter DFlash integrado.
- Multiling\u00fce: no, la model card solo declara `en`.

## Casos de uso

- Despliegue en equipos de borde con GPU de 4 GiB: gracias a la descarga del PLE a RAM del host, la variante Edge ocupa 3.72 GiB de VRAM con contexto de 8.192 tokens y 3.915 MiB con 16.384, lo que permite servir un modelo de 7,46 B par\u00e1metros en estaciones de trabajo modestas o port\u00e1tiles con GPU discreta.
- Asistentes de c\u00f3digo en local: con HumanEval del 81,71 % y MBPP del 73,54 %, puede completar y revisar c\u00f3digo sin salida a la nube, algo relevante en flujos con datos sensibles.
- Agentes de automatizaci\u00f3n de tareas con herramientas: el 90,25 % en BFCL v3 Simple y el 0,6625 en Docker agentic multi-turno lo hacen adecuado para orquestaci\u00f3n de acciones encadenadas con llamadas a funciones.
- Procesamiento de documentos largos hasta 16K tokens: el checkpoint de fase 2 alcanza el 38,00 % en RULER/NoLiMa 16K, lo que lo hace \u00fatil para resumen y preguntas sobre informes extensos, siempre que el ingl\u00e9s sea el idioma de trabajo.
- Servidores de inferencia con eficiencia energ\u00e9tica: la ganancia de `1,98×` en `passes/kJ` en una RTX A2000 Laptop y la reducci\u00f3n del 71,8 % de energ\u00eda en decodificaci\u00f3n sobre RTX 5070 Ti lo orientan a despliegues en los que el coste energ\u00e9tico importa, como nodos remotos o alimentados por bater\u00eda.
- Prototipado y evaluaci\u00f3n r\u00e1pida con `llama.cpp`: al publicarse en GGUF, puede cargarse directamente con el binario `llama.cpp` y compararse contra los checkpoints de referencia con los mismos pesos y prompting.
- Chat conversacional b\u00e1sico en ingl\u00e9s: el pipeline es `text-generation` y el modelo está etiquetado como conversacional, por lo que puede utilizarse como base para un asistente local de un solo idioma.

## Benchmarks y rendimiento

Resultados publicados en la model card (con `--reasoning off --reasoning-budget 0`):

| Benchmark | Full-Fidelity `AttnPLEQ8-FFNQ5K` (6,5 GB) | Edge `grpo-wave-v4` CPU-PLE (4,8 GB, 3,72 GiB VRAM) | Delta |
|---|---:|---:|---:|
| google/IFEval Strict (n=541) | 471/541 (87,06 %) | 477/541 (88,17 %) | +1,11 pp (`p = 0,263`) |
| google/IFEval Loose (n=541) | 477/541 (88,17 %) | 482/541 (89,09 %) | +0,92 pp (`p = 0,359`) |
| BFCL v3 Simple (n=400) | 359/400 (89,75 %) | 361/400 (90,25 %) | +0,50 pp (`p = 0,754`) |
| HumanEval (n=164) | 134/164 (81,71 %) | 134/164 (81,71 %) | 0,00 pp (`p = 1,000`) |
| MBPP (n=257) | 191/257 (74,32 %) | 189/257 (73,54 %) | -0,78 pp (`p = 0,824`) |
| Combined 3-Axis (n=821) | 684/821 (83,31 %) | 684/821 (83,31 %) | 0,00 pp (`p = 1,000`) |
| Multi-Turn Docker Agentic (20×4) | 0,6500 (52/80) | 0,6625 (53/80) | +0,0125 |
| Multi-Turn Agentic Sealed Held-Out (4×4) | 0,4375 (7/16) | 0,5000 (8/16) | +0,0625 |

Hard gate sin saturaci\u00f3n (`phase2_2x2_nvml_matrix_receipt`, n=912, RTX 5070 Ti NVML):

| Suite | n | Wave-2 RL (`AttnPLEQ8-FFNQ5K`) | Phase-2 OPD (`Bolt-E4B-Phase2Tier2OPD`) | Delta |
|---|---:|---:|---:|---:|
| MATH-500 L4-L5 | 262 | 41,60 % (109/262) | 38,93 % (102/262) | -2,67 pp |
| AIME 24/25 | 60 | 23,33 % (14/60) | 20,00 % (12/60) | -3,33 pp |
| LiveCodeBench v5/v6 | 342 | 2,05 % (7/342) | 2,92 % (10/342) | +0,87 pp |
| BigCodeBench-Hard | 148 | 0,00 % (0/148) | 0,00 % (0/148) | 0,00 pp |
| RULER / NoLiMa 16K | 100 | 31,00 % (31/100) | 38,00 % (38/100) | +7,00 pp |
| Combined Hard Gate | 912 | 17,65 % (161/912; 679,2 J) | 17,76 % (162/912; 679,3 J) | +0,11 pp |

Rendimiento de la decodificaci\u00f3n especulativa reportado por el autor:

| Plataforma | Configuraci\u00f3n | Resultado |
|---|---|---|
| RTX A2000 Laptop (8 GB), ABBA crossover | Drafter Q8_0 DFlash activado vs. desactivado | 1,98× passes/kJ verificados (5,78 vs. 2,92); 2,14× tiempo de pared m\u00e1s r\u00e1pido (24,96 s vs. 53,55 s; p95 3,20 s vs. 6,59 s); McNemar 0/1, p = 1,0 |
| RTX 5070 Ti, microbenchmark de decodificaci\u00f3n de 5.120 tokens | Drafter Q8_0 DFlash | 147,66 → 466,12 tok/s (3,157×); 6.388,4 J → 1.800,8 J (-71,8 %; 3,549× tokens/J) |

No se han publicado en la informaci\u00f3n disponible comparaciones frente a modelos externos (por ejemplo Llama, Qwen o Gemma) en estos suites.

## Requisitos de hardware

- VRAM estimada para la variante Edge con PLE en CPU: 3.807 MiB (3,72 GiB) con 8.192 tokens de contexto y 3.915 MiB con 16.384 tokens, seg\u00fan la model card. Requiere invocar `llama.cpp` con `-ot "per_layer_token_embd=CPU"` y KV cache `q8_0`.
- VRAM para la variante de alta fidelidad `AttnPLEQ8-FFNQ5K` (6,5 GB): entorno de 8-16 GiB de GPU, seg\u00fan la propia recomendaci\u00f3n.
- VRAM para el checkpoint de fase 2 OPD: 6,41 GiB.
- Drafter especulativo `DFlash-Q8_0`: 381 MB adicionales.
- GPU verificadas por el autor: RTX A2000 Laptop (8 GB) en borde y RTX 5070 Ti en estaci\u00f3n de trabajo. La variante Edge cabe en GPUs consumer de 4 GiB o superiores si se mantiene el PLE en RAM.
- Opciones de despliegue: `llama.cpp` es el runtime de referencia (formato GGUF, cuantizaci\u00f3n mixta con imatrix, offload selectivo de tensores `-ot`). No se mencionan en la informaci\u00f3n disponible otros runtimes como vLLM, Ollama o TGI.
- Latencia y throughput: 466,12 tok/s en decodificaci\u00f3n de un solo flujo sobre RTX 5070 Ti con drafter (frente a 147,66 tok/s sin \u00e9l); 24,96 s de tiempo de pared por tarea en el experimento ABBA con RTX A2000 Laptop (p95 de 3,20 s).
- Consumo: 679,2 J (ola 2) y 679,3 J (fase 2) en el hard gate de n=912 ejecutado en RTX 5070 Ti; 1.800,8 J frente a 6.388,4 J en el microbenchmark de decodificaci\u00f3n.

## Comparativa con modelos similares

No se han publicado en la informaci\u00f3n disponible comparaciones con modelos de terceros. S\u00ed pueden compararse entre s\u00ed las cuatro variantes incluidas en la release:

| Modelo / variante | Tama\u00f1o | Contexto evaluado | IFEval Strict | HumanEval | Uso previsto | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|---|
| `Nemotron-3.5-Bolt-E4B-grpo-wave-v4-AttnQ8-FFNQ4K-imatrix.gguf` | 4,8 GB | 8K / 16K (3,72 / 3,82 GiB VRAM) | 88,17 % | 81,71 % | Edge con 4 GiB | openmdw-1.1 | Hugging Face (gzmo) |
| `Nemotron-3.5-Bolt-E4B-AttnPLEQ8-FFNQ5K-imatrix.gguf` | 6,5 GB | 8K-16K (8-16 GiB GPU) | 87,06 % | 81,71 % | Alta fidelidad | openmdw-1.1 | Hugging Face (gzmo) |
| `Bolt-E4B-Phase2Tier2OPD-AttnPLEQ8-FFNQ5K-imatrix.gguf` | 6,88 GB (6,41 GiB) | 16K (RULER 38,00 %) | no disponible | no disponible | Hard gate fase 2 | openmdw-1.1 | Hugging Face (gzmo) |
| `Nemotron-3.5-Bolt-E4B-DFlash-Q8_0.gguf` | 381 MB | no aplica (drafter) | no aplica | no aplica | Decodificaci\u00f3n especulativa | openmdw-1.1 | Hugging Face (gzmo) |

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente `en`. El rendimiento fuera del ingl\u00e9s no est\u00e1 documentado y no debe asumirse.
- Los benchmarks est\u00e1n publicados por el propio autor de la cuantizaci\u00f3n y el post-entrenamiento; no se ha verificado su reproducibilidad de forma independiente.
- Algunos resultados son bajos en t\u00e9rminos absolutos: LiveCodeBench v5/v6 del 2,92 % en fase 2, BigCodeBench-Hard del 0,00 % en ambas variantes y AIME 24/25 del 20,00-23,33 %. No es un modelo adecuado para programaci\u00f3n competitiva o matem\u00e1ticas avanzadas sin asistencia adicional.
- RULER/NoLiMa 16K alcanza el 38,00 % en la mejor variante (fase 2), por lo que el contexto largo es limitado en la pr\u00e1ctica aunque la ventana nominal sea de 16K.
- El checkpoint de fase 2 OPD mejora el contexto largo y LiveCodeBench, pero retrocede en matem\u00e1ticas (MATH-500 -2,67 pp, AIME -3,33 pp) respecto a la ola 2 de RL; hay que elegir la variante seg\u00fan la tarea.
- La variante Edge con PLE en CPU requiere invocar `llama.cpp` con opciones concretas (`-ot "per_layer_token_embd=CPU"`); sin ellas, la huella de VRAM ser\u00e1 mayor.
- Licencia OpenMDW 1.1 (etiqueta de Hub `other`): deben revisarse las condiciones del texto de la licencia antes de uso comercial o redistribuci\u00f3n; la model card no detalla restricciones adicionales.
- Riesgo de alucinaci\u00f3n inherente a modelos generativos de 7,46 B par\u00e1metros; no hay documentaci\u00f3n sobre mitigaciones espec\u00edficas ni sobre calibraci\u00f3n de confianza.
- Sesgos conocidos: no disponible. La model card no informa de evaluaciones de sesgo, toxicidad o robustez frente a prompt injection.
- Entrenamiento: el autor declara que no se incluyen datos de entrenamiento en el repositorio y que se usaron tareas p\u00fablicas descontaminadas, pero no se detalla la composici\u00f3n del dataset ni su licencia m\u00e1s all\u00e1 del dataset de telemetr\u00eda `gzmo/sovereign-edge-nvml-telemetry`.
- Uso en producci\u00f3n: la decodificaci\u00f3n especulativa con drafter DFlash se debe validar en el hardware objetivo; las ganancias publicadas se midieron en RTX A2000 Laptop y RTX 5070 Ti.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gzmo/Nemotron-3.5-Bolt-E4B-Edge-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de telemetr\u00eda declarado: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Imagen del repositorio: https://huggingface.co/gzmo/GZ-Nemotron-Bolt-E4B-GGUF/resolve/main/og-bolt.png
- Papers, blogs, repositorios de c\u00f3digo o demos adicionales: no disponibles en la informaci\u00f3n proporcionada.
