# jeff2air/DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw

## Resumen
DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw es una cuantización híbrida de 2,82 bits por peso (bpw) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `jeff2air` en Hugging Face. Se trata de un pack pre-empalmado de pesos en formato safetensors alineados a 4096 bytes para acceso `O_DIRECT`, con una columna vertebral (spine) sin pérdida en MXFP8/BF16 y expertos enrutados en una mezcla de MXFP4 nativo y trellises EXL3 MUL1.

El modelo está pensado para inferencia en 2× NVIDIA DGX Spark con paralelismo tensorial TP=2 sobre `sm_121a`, y requiere un motor específico (TensorFold-Surgical, `dsv41-tensorfold-a`) que sepa leer el fichero `surgical_tiers.json`; los cargadores EXL3 estándar no pueden cargar el layout mixto MXFP4+MUL1 directamente. Su relevancia radica en conseguir una calidad muy cercana a los pesos nativos (KLD medio de 0,015441 y 96,67 % de acuerdo top-1 sobre 246.855 posiciones evaluadas) con un tamaño residente de 98,50 GiB por réplica, lo que permite ejecutar un MoE de gran escala en hardware de escritorio de gama alta.

El repositorio ocupa 1,5 GB en disco, pero el pack completo desplegado ronda los 197 GiB, ya que omite las tablas Engram L1 y L14 (94,42 GiB) que deben descargarse del repositorio upstream. La licencia es MIT y los pesos son stock, sin ediciones de pesos ni componentes AGPL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41) con spine no enrutado de 40 capas y drafter MTP DSpark de 3 capas |
| Parametros totales | no disponible (el modelo base no detalla el recuento en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (32×32), MXFP4, EXL3 MUL1 (trellis w2+1b), BF16/F32, FP8+UE8M0 en tablas Engram; 2,82 bpw en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (46 shards alineados a 4096 B, O_DIRECT) |

## Arquitectura y entrenamiento
El modelo es una cuantización del MoE `DeepSeek-V4.1-Flash-1214` con una composición híbrida en tres bloques: una columna vertebral sin pérdida (embed, norm, head en BF16; 40 capas no enrutadas con CSA2, compresores, indexadores, `engram.wkv`, expertos compartidos, routers y mHC en MXFP8 32×32 más BF16/F32), un drafter MTP DSpark de 3 capas (`mtp.0..2` con 128 expertos MXFP4 por capa y cabezas Markov/confianza) y 40 capas de expertos enrutados en Stage-C C1-A. Dentro de los expertos enrutados, 1.520 expertos (incluidos 1.487 en L0..19 y 1 en L32) usan MXFP4 nativo sin pérdida, mientras que los 13.840 restantes usan trellises MUL1 de escalera Hessiana `w2+1b` re-empalmados canónicamente de bloques 4D `[2, kt, nt_half, words]` a 3D `[kt, 2*nt_half, words]`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de este pack es la combinación de una columna vertebral sin pérdida en MXFP8/BF16 con expertos en dos formatos (MXFP4 nativo y EXL3 MUL1) seleccionados por tier, más la separación de las tablas Engram L1/L14 a NVMe mediante `io_uring` y `O_DIRECT`, de modo que no consumen VRAM. El pack incluye además un fichero opcional `assets/ablit_piecrust_1214.bin` (41 KiB) con una base de subespacio de rechazo de rango 2, desactivada por defecto (`ABLIT_SCALE=0`).

## Capacidades
- Generación de texto y razonamiento en modo multimodal imagen-texto (pipeline `image-text-to-text`).
- Especialización medida en ocho dominios: código, matemáticas, agentes, contexto largo y conocimiento, entre otros.
- Soporte de agentes y razonamiento multi-paso mediante el drafter MTP DSpark y cabezas de confianza Markov.
- Capacidad de contexto largo (dominio "Long" evaluado con 16.758 posiciones).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Visión: el pipeline declarado es imagen-texto, pero no se detallan capacidades visuales concretas.

## Casos de uso
- Asistencia de código en producción: el pack obtiene un KLD de 0,00719 y un 97,50 % de acuerdo top-1 en el dominio Code sobre 162.118 posiciones, por lo que es adecuado para autocompletado y generación de parches en pipelines de CI/CD con degradación mínima frente a los pesos nativos.
- Razonamiento matemático en entornos de evaluación: con KLD de 0,01542 y 95,70 % de acuerdo top-1 en Math, sirve para resolver problemas de álgebra y cálculo en cuadernos interactivos o tutores automáticos.
- Agentes autónomos multi-paso: el dominio Agentic (16.356 posiciones) muestra un KLD de 0,01568 y 96,57 % de acuerdo, lo que permite orquestar agentes con llamadas a herramientas y planificación en bucle.
- Procesamiento de documentos largos: el dominio Long alcanza 96,13 % de acuerdo top-1, adecuado para resumen y extracción sobre contratos o informes extensos.
- Despliegue en estación de trabajo con 2× DGX Spark: el pack está calibrado para TP=2 sobre `sm_121a` con 98,50 GiB residentes por réplica, lo que permite servir un MoE de gran escala en hardware de escritorio.
- Servicio de preguntas y respuestas sobre conocimiento técnico: el dominio Knowledge obtiene 93,96 % de acuerdo top-1, útil para asistentes de documentación interna.
- Investigación en cuantización: el pack sirve como referencia reproducible para comparar estrategias MXFP4 frente a EXL3 MUL1 en la misma arquitectura, con scripts de splice incluidos (`splice/build_stage_c_pack.py`).

## Benchmarks y rendimiento
Panel KLD nativo-1214 sobre 246.855 posiciones puntuadas (pesos stock, `ABLIT_SCALE=0`):

| Pack | Routed bpw | Spine / Head | KLD Mean ↓ | KLD p99 ↓ | Top-1 Agree ↑ | PPL (nativo 1,5187) |
|---|---:|---|---:|---:|---:|---:|
| Stage-C C1-A (este repo) | 2,820 | Lossless MXFP8 / BF16 | 0,015441 | 0,2362 | 96,67 % | 1,5298 |
| Avifenesh 2.8 bpw (MIT) | 2,794 | EXL3 K4/K5 / K5 | 0,015813 | 0,2359 | 96,61 % | 1,5303 |
| sudoingx 2.8 bpw (Apache-2.0) | 2,800 | EXL3 K4 / K4 | 0,016767 | 0,2546 | 96,46 % | 1,5317 |
| Mia-AiLab v3 2.9 bpw (Apache-2.0) | 2,920 | EXL3 K4/K5 / K5 | 0,022457 | 0,3320 | 95,83 % | 1,5390 |
| TF-Surgical Stage-B (anterior) | 2,736 | Lossless MXFP8 / BF16 | 0,036054 | 0,6466 | 95,15 % | 1,5618 |

Desglose por dominio (246.855 posiciones):

| Dominio (posiciones) | Stage-B | Avifenesh 2.8 bpw | Stage-C C1-A | Delta vs Stage-B |
|---|---:|---:|---:|---:|
| Code (162.118) | 0,01309 (96,63 %) | 0,00730 (97,43 %) | 0,00719 (97,50 %) | -45,1 % |
| Math (9.064) | 0,02152 (95,01 %) | 0,01558 (95,84 %) | 0,01542 (95,70 %) | -28,4 % |
| Agentic (16.356) | 0,03231 (94,92 %) | 0,01660 (96,63 %) | 0,01568 (96,57 %) | -51,5 % |
| Long (16.758) | 0,05785 (93,91 %) | 0,02030 (96,35 %) | 0,01973 (96,13 %) | -65,9 % |
| Knowledge (14.063) | 0,06604 (92,46 %) | 0,03815 (93,79 %) | 0,03692 (93,96 %) | no disponible (truncado) |

No se han publicado resultados en la información disponible de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: 98,50 GiB residentes por réplica en TP=2 (embed+norm+head 1,23 GiB; spine no enrutado 3,86 GiB; drafter MTP 3,81 GiB; expertos enrutados 89,60 GiB). Las tablas Engram L1/L14 (94,42 GiB) residen en NVMe y no consumen VRAM.
- GPU recomendadas: 2× NVIDIA DGX Spark con `sm_121a` y TP=2, configuración para la que está calibrado el pack.
- Compatibilidad con GPU de consumo: no disponible; el pack está pensado para DGX Spark y no se documenta su funcionamiento en RTX 4090 u otras consumer.
- Opciones de despliegue: motor TensorFold-Surgical (`dsv41-tensorfold-a`, versión V1.54 del repositorio `dgx-spark-agentic-harness`). Los cargadores EXL3 estándar y las builds de TensorFold sin soporte para `surgical_tiers.json` no cargan el layout mixto MXFP4+MUL1. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Routed bpw | KLD Mean | Top-1 Agree | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Stage-C C1-A (este repo) | 2,820 | 0,015441 | 96,67 % | MIT | Hugging Face |
| Avifenesh 2.8 bpw | 2,794 | 0,015813 | 96,61 % | MIT | Hugging Face |
| sudoingx 2.8 bpw | 2,800 | 0,016767 | 96,46 % | Apache-2.0 | Hugging Face |
| Mia-AiLab v3 2.9 bpw | 2,920 | 0,022457 | 95,83 % | Apache-2.0 | Hugging Face |
| TF-Surgical Stage-B | 2,736 | 0,036054 | 95,15 % | no disponible | anterior al pack actual |

Todos ellos son cuantizaciones del mismo modelo base `DeepSeek-V4.1-Flash-1214`; no se dispone de comparativas con modelos de otros autores o arquitecturas distintas.

## Limitaciones y advertencias
- Requiere un motor específico: sin TensorFold-Surgical (`dsv41-tensorfold-a`) y sin leer `surgical_tiers.json`, el pack no carga.
- El repositorio en disco ocupa 1,5 GB, pero el pack completo ronda los 197 GiB; las tablas Engram L1 y L14 (94,42 GiB) deben descargarse aparte del commit `1589ebaad349c28fa53ee02584ff0b48c1728522` del repositorio upstream.
- Las cachés preparadas de TP=2 se omiten porque están atadas a TP=2, `sm_121a` y una versión concreta de TensorFold prepare; no son portables.
- El fichero `ablit_piecrust_1214.bin` es opcional y está desactivado por defecto; si se activa, procede de un modelo abliterado de terceros y puede alterar el comportamiento de rechazo.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia MIT en los pesos, sin componentes AGPL; el uso comercial está permitido por la licencia, pero la compatibilidad del motor companion debe verificarse por separado.
- La evaluación se limita a KLD y acuerdo top-1 sobre un panel de 246.855 posiciones; no hay benchmarks de tareas estándar ni mediciones de latencia.

## Enlaces
- Hugging Face: https://huggingface.co/jeff2air/DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor companion (TensorFold-Surgical, v1.54): https://github.com/jeff-defuser/dgx-spark-agentic-harness/tree/v1.54
- Directorio del motor `dsv41-tensorfold-a`: https://github.com/jeff-defuser/dgx-spark-agentic-harness/tree/v1.54/dsv41-tensorfold-a
- Pack de referencia Avifenesh: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo abliterado Piecrust: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
