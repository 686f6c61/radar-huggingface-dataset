# mkhi238/nemotron-3.5-lightning-formulation-grpo

## Resumen

Nemotron-3.5-Lightning-Formulation-GRPO es un ajuste fino del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, publicado por el usuario mkhi238 para la competición White Circle Halo (pista `ft-nemotron`). El modelo está especializado en la formulación automática de problemas de optimización: recibe un enunciado verbal con datos numéricos y devuelve variables, función objetivo y restricciones, más código ejecutable con `scipy.optimize.milp` (HiGHS) o `ortools.sat.python.cp_model` (CP-SAT).

La relevancia del ajuste es notable: el modelo base obtiene un 0,1 % en la media ponderada All-6 de benchmarks MILP porque confunde la API de `scipy.optimize.linprog` con la de `milp`. Tras SFT y GRPO offline, el modelo alcanza un 41,9 % en la media ponderada 3-Hard y un 61,8 % en All-6 ponderada, superando en 32,3 puntos porcentuales al modelo base incluso cuando a este se le proporciona una pista explícita de la API correcta.

El entrenamiento se realizó con el framework Halo (`whitehalo==1.3.0`) sobre 8 GPUs H200 en HuggingFace Jobs. El checkpoint publicado corresponde a la etapa GRPO v4 (step-51), que es el que mejor rinde en la evaluación estándar 1-to-1 MILP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nemotron, tag `nemotron_h`) |
| Parametros totales | 31.577.940.288 (~31,6 B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un transformer de NVIDIA del que la informacion disponible no detalla la arquitectura interna (el tag `nemotron_h` sugiere la familia Nemotron H, pero no se confirma). El ajuste se realizo en dos etapas con el framework Halo sobre 8 GPUs H200.

La etapa 1 (SFT v4, step-75) consistio en un ajuste supervisado completo sobre el dataset `2026-12-12-sft-v4-cot-paired`: 12.113 filas de entrenamiento, de las cuales 9.871 son problemas sinteticos MILP/CP verificados por reglas (incluyendo 1.445 problemas emparejados MILP+CP) y 2.242 filas limpias de `OptMATH-Train`. El 100 % de las filas incluye `reasoning_content` del asistente y se garantizo cero solapamiento con benchmarks (Jaccard de palabras < 0,45). La etapa 2 (Offline GRPO v4, step-51) aplico GRPO offline agnostico de paradigma con `kl_beta=0.05` sobre 426 grupos de rollouts de recompensa mixta verificados por solver, extraidos de 600 prompts sin fuga de datos (2.745 de 4.800 rollouts con recompensa exacta 1.0), puntuados en un sandbox bubblewrap con lista blanca de AST endurecida. Se realizo ademas una ablacion GRPO v5 con `kl_beta=0.10` sobre 462 grupos de prompts de eleccion abierta (200 enteros puros, 200 LP continuos, 200 mixtos), que alcanzo 31,3 % en IndustryOR y 53,3 % en Mamo-Complex (+13,8 pp sobre SFT), aunque los pesos oficiales publicados son los de GRPO v4.

El formato de salida es fijo: traza de razonamiento con etiquetas think, formulacion markdown con encabezados `**Variables**`, `**Objective**` y `**Constraints**`, seguida de `<PARADIGM>MILP</PARADIGM>` o `<PARADIGM>CP</PARADIGM>` y un bloque `<MODEL>def solve(question): ...</MODEL>` con codigo ejecutable.

## Capacidades

- Formulacion automatica de problemas de optimizacion MILP y CP a partir de enunciados verbales con datos numericos.
- Generacion de codigo ejecutable con `scipy.optimize.milp` (HiGHS) y `ortools.sat.python.cp_model` (CP-SAT).
- Razonamiento multi-paso con traza explicita (etiquetas think) antes de la formulacion.
- Seleccion de paradigma (MILP o CP) mediante etiqueta explicita en la salida.
- Verificacion por solver: el codigo generado es directamente ejecutable y puntuable por un solver.
- Capacidades multilingues limitadas al ingles (`en`).
- No se documentan capacidades de tool calling, vision, audio ni agentes.

## Casos de uso

- Traduccion de enunciados de investigacion operativa a modelos MILP: el modelo recibe un problema verbal con coeficientes y devuelve la formulacion completa y el codigo `scipy.optimize.milp` listo para ejecutar, lo que acelera la prototipacion de modelos en entornos academicos e industriales.
- Generacion de modelos CP-SAT para problemas de scheduling y asignacion: cuando el problema encaja mejor en programacion por restricciones, el modelo emite `<PARADIGM>CP</PARADIGM>` y codigo con `ortools.sat.python.cp_model`, adecuado para planificacion de turnos o rutas.
- Asistente docente de optimizacion: el modelo explica la formulacion paso a paso con variables, objetivo y restricciones, util para generar material didactico o corregir ejercicios con retroalimentacion estructurada.
- Automatizacion de pipelines de evaluacion de benchmarks MILP: al producir codigo verificable por solver, puede integrarse en pipelines que puntuan formulaciones automaticamente (el propio autor lo usa con sandbox bubblewrap y lista blanca AST).
- Preprocesado en herramientas de decision empresarial: conversion de descripciones de negocio (presupuestos, restricciones de capacidad) en modelos ejecutables que alimentan solvers HiGHS o CP-SAT en produccion.
- Investigacion en RL para razonamiento: el checkpoint y los datasets de GRPO v4 y v5 publicados por el autor sirven como referencia para estudiar el efecto de `kl_beta` y del diseno de recompensas en tareas de formulacion.
- Generacion de problemas sinteticos de entrenamiento: la capacidad de producir formulaciones emparejadas MILP+CP puede usarse para aumentar datasets de investigacion operativa.

## Benchmarks y rendimiento

Resultados sobre 1.383 problemas MILP publicos con CoT greedy, segun la model card:

| Benchmark | Nemotron base | Base (+pista API) | SFT | Offline GRPO | GRPO vs base con pista |
|---|---:|---:|---:|---:|---:|
| IndustryOR (99) | 0,0 % (0/99) | 13,1 % (13/99) | 30,3 % (30/99) | 29,3 % (29/99) | +16,2 pp |
| Mamo-Complex (210) | 0,0 % (0/210) | 13,3 % (28/210) | 39,5 % (83/210) | 51,4 % (108/210) | +38,1 pp (+11,9 vs SFT) |
| OptMATH-Bench (128) | 0,8 % (1/128) | 0,8 % (1/128) | 24,0 % (30/125, 3u) | 35,9 % (46/128) | +35,1 pp (+11,9 vs SFT) |
| 3-Hard weighted avg (437) | 0,2 % (1/437) | 9,6 % (42/437) | 32,9 % (143/434, 3u) | 41,9 % (183/437) | +32,3 pp (+9,0 vs SFT) |
| 3-Hard unweighted avg | 0,3 % | 9,1 % | 31,3 % | 38,9 % | +29,8 pp (+7,6 vs SFT) |
| LogiOR (76) | 0,0 % (0/75, 1u) | 7,9 % (6/76) | 18,4 % (14/76) | 24,0 % (18/75, 1u) | +16,1 pp (+5,6 vs SFT) |
| Mamo-EasyLP (642) | 0,0 % (0/642) | 45,6 % (293/642) | 84,0 % (539/642) | 79,0 % (507/642) | +33,4 pp |
| NL4Opt (228) | 0,0 % (0/228) | 50,0 % (114/228) | 75,9 % (173/228) | 64,0 % (146/228) | +14,0 pp |
| All-6 weighted avg (1.383) | 0,1 % (1/1.382) | 32,9 % (455/1.383) | 63,0 % (869/1.380, 3u) | 61,8 % (854/1.382, 1u) | +28,9 pp |
| All-6 unweighted avg | 0,1 % | 21,8 % | 45,3 % | 47,3 % | +25,5 pp (+2,0 vs SFT) |

Ablacion GRPO v5 (open-choice, `kl_beta=0.10`, step-55): 31,3 % en IndustryOR, 53,3 % en Mamo-Complex y 41,7 % en 3-Hard weighted avg sobre prompts de eleccion abierta.

## Requisitos de hardware

- El repositorio ocupa 63,2 GB en safetensors BF16, por lo que la inferencia en BF16 requiere del orden de 64 GB de VRAM mas overhead de activaciones y KV cache.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en BF16; seria necesaria cuantizacion, no documentada por el autor.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, H200 (el autor entreno con 8x H200 en HuggingFace Jobs).
- Opciones de despliegue: no se documentan en la model card; al ser pesos safetensors de un modelo base NVIDIA, son aplicables las herramientas habituales para la familia Nemotron (vLLM, TGI, llama.cpp/Ollama si existe conversion GGUF del modelo base, no confirmada para este ajuste).
- Latencia y throughput: no disponibles. El modelo base consume una media de 31.993 caracteres de razonamiento por problema, lo que implica generaciones largas y baja latencia efectiva por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 3-Hard weighted avg | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Nemotron-3.5-Lightning-Formulation-GRPO (este) | ~31,6 B | no disponible | 41,9 % | apache-2.0 | Hugging Face |
| Nemotron-3.5-Lightning-30B-A3B base | ~31,6 B | no disponible | 0,2 % (9,6 % con pista API) | apache-2.0 | Hugging Face (NVIDIA) |
| Nemotron SFT v4 (etapa intermedia) | ~31,6 B | no disponible | 32,9 % | apache-2.0 | No publicada como checkpoint independiente |
| Otros modelos de formulacion MILP | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El uso de `kl_beta=0.05` en GRPO produce mejoras fuertes en MILP dificiles (+11,9 pp en Mamo-Complex y OptMATH, +5,6 pp en LogiOR) pero una caida moderada en benchmarks de LP faciles frente a SFT: Mamo-EasyLP -5,0 pp y NL4Opt -11,9 pp.
- La evaluacion publica en la imagen estandar de Halo cubre MILP via `scipy.optimize.milp`; la evaluacion CP publica (`dcp_bench_open`) requiere Docker y no se puntua en la imagen estandar, por lo que el rendimiento en CP no esta validado publicamente.
- No se han ejecutado benchmarks de regresion de capacidades generales fuera de la formulacion de optimizacion; se desconoce el impacto del ajuste en tareas generales.
- El modelo solo declara soporte de ingles.
- Riesgo de alucinacion en la formulacion: el codigo generado puede ser sintacticamente valido pero modelar incorrectamente el problema; el propio autor lo verifica con solver y sandbox, lo que sugiere que la validacion automatica es necesaria en produccion.
- Generaciones muy largas (media de 31.993 caracteres de razonamiento en el modelo base) que pueden agotar limites de tokens; el modelo base alcanzo el corte de 12k tokens en 735 de 1.383 problemas.
- Licencia apache-2.0 permisiva para uso comercial, pero el modelo base NVIDIA puede tener terminos adicionales que conviene revisar.
- Publicado con 0 descargas y 0 likes en el momento de la consulta; es un checkpoint de competicion sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkhi238/nemotron-3.5-lightning-formulation-grpo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Framework Halo: https://github.com/whitecircle/halo
- Config SFT v4: `src/posttraining/sft/nemotron/nemotron-3.5-lightning-formulation.yaml` (en el repositorio del autor)
- Config GRPO v4: `src/posttraining/grpo/nemotron/nemotron-3.5-lightning-offline-grpo.yaml` (en el repositorio del autor)
- Dataset GRPO v5 open-choice: `grpo_v5_open/` (en el repositorio del autor)
- Trabajo de entrenamiento HF: `mkhi238/6b1ed795cc12545d6566de06`
- Trabajo de evaluacion HF: `mkhi238/6b1eda4383f78225c4a2de0f`
