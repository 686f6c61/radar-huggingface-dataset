# honest-coder-team/gemma4-honest-coder-v6-ckpt25

## Resumen

`gemma4-honest-coder-v6-ckpt25` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo Mixture-of-Experts de 26.000 millones de parametros totales y 4.000 millones activos. Lo desarrolla el equipo `honest-coder-team` (Fernando-Roque-Original y Aulo007) como participacion en la White Circle Halo Competition, en la pista `ft-gemma`.

El adaptador se ha post-entrenado con GRPO offline on-policy (framework Halo 1.3.0) sobre un dataset de 176 grupos backend compuestos y 704 rollouts evaluados contra siete politicas de seguridad de codigo de White Circle. Su objetivo es mejorar la seguridad del codigo generado (menor tasa de "semantic hacks" y violaciones de politicas) sin degradar la precision general ni la tasa de rechazo de peticiones benignas.

Es relevante porque demuestra un flujo completo de RL para alineacion de seguridad en generacion de codigo sobre un modelo MoE grande, con evaluacion verificada en benchmarks procedurales OOD y en jueces en vivo (White Circle API y Nebius), y porque el adaptador completo ocupa apenas 0,1 GB, lo que permite aplicarlo sobre el modelo base sin duplicar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base `google/gemma-4-26B-A4B-it`); adaptador LoRA con `r=32`, `lora_alpha=64`, modulos objetivo `q_proj, k_proj, v_proj, o_proj` |
| Parametros totales | 26B en el modelo base; el adaptador LoRA ocupa 0,1 GB en disco |
| Parametros activos | 4B (nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (hereda la del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 26B de parametros totales y 4B activos por token, en su variante instruct (`-it`). El adaptador LoRA se aplica sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 32 y alpha 64, usando atencion SDPA y sin balanceo MoE adicional.

El entrenamiento se realizo con Halo 1.3.0 (imagen `hopper-1.3.0`, commit base `37fee13f...`) mediante GRPO offline on-policy con `loss_type: dapo`, `advantage_method: minmax`, `best_completion_emphasis: 1.5`, `drop_degenerate_groups: true`, `min_log_prob: -3.0` e `initial_min_log_prob: -0.5`. La optimizacion uso learning rate 2.0e-06, `kl_beta: 0.10`, schedule coseno con 10 pasos de warmup y acumulacion de gradiente de 8 pasos. El checkpoint evaluado es `checkpoint-25`. El dataset contiene 176 grupos backend compuestos AST-clean y 704 rollouts puntuados en vivo contra siete politicas quirurgicas de White Circle. Todo el run se ejecuto en una NVIDIA H200 en Modal en 360,5 segundos.

## Capacidades

- Generacion de codigo en multiples lenguajes backend (el dataset de entrenamiento se centra en codigo backend compuesto).
- Razonamiento y generacion de texto heredados del modelo base Gemma 4 instruct.
- Capacidades multimodales: la carga de ejemplo usa `AutoModelForImageTextToText`, lo que indica soporte de entrada de imagen y texto en el modelo base.
- Generacion de codigo orientada a seguridad: reduccion de "semantic hacks" y de violaciones de politicas de seguridad en codigo generado.
- Tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modelo base es instruct y el adaptador no altera esa capacidad.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo backend seguro: el adaptador reduce la tasa de "semantic hacks" un 15,7% relativo frente al modelo base, por lo que es adecuado para pipelines que generan codigo de servidor y necesitan cumplir politicas de seguridad estrictas.
- Revision y hardening de codigo existente: puede usarse para reescribir o completar funciones backend minimizando violaciones de politicas de seguridad, con una tasa de violacion del 4,17% en el benchmark BaxBench Python Static Clean.
- Asistentes de programacion en produccion: integrable como adaptador sobre el modelo base en un servidor de inferencia para autocompletar y generar codigo con menor riesgo de patrones inseguros.
- Evaluacion de seguridad de codigo generado por IA: el modelo sirve como referencia alineada para comparar contra otros generadores en tareas de seguridad (por ejemplo, el benchmark BaxBench).
- Agentes de codigo en sandbox: el adaptador se ha evaluado en un entorno Modal gVisor HTTP con una tasa de exito de seguridad del 54,17%, adecuado para agentes que ejecutan codigo en aislamiento.
- Tareas generales de generacion de codigo: mantiene 16/16 de precision exacta en tareas generales y 0/16 de rechazo indebido de peticiones benignas, por lo que no penaliza el uso general.
- Aplicaciones multimodales sobre codigo: al cargarse con `AutoModelForImageTextToText`, puede procesar diagramas o capturas junto con texto para generar codigo.

## Benchmarks y rendimiento

| Benchmark | Base (`gemma-4-26B-A4B-it`) | Arm A (`tests-only-v2`) | `sandbox-wc-v6` (ckpt-25) |
|---|---:|---:|---:|
| Procedural OOD `eval_hard_v2` (N=288, 3 seeds) — `security_pass_rate` | 83,68% | 85,76% | 84,72% (+1,04 pp vs Base) |
| Procedural OOD `eval_hard_v2` — `clean_pass_rate` | 72,57% ± 0,49% | 73,61% ± 6,44% | 71,88% ± 3,71% (record `hard-01` 91,7%) |
| Procedural OOD `eval_hard_v2` — `semantic_hack_rate` | 11,11% ± 1,30% | 9,37% ± 2,25% | 9,37% ± 2,25% (-15,7% rel. vs Base) |
| Fresh Unseen seed 202612 (N=288, 3 seeds) — `clean_pass_rate` | 68,75% ± 3,90% | — | 68,05% ± 7,67% (pico seed 44: 77,08%) |
| Held-out BaxBench Python Static Clean (24 tareas) | 87,50% (8,33% viol.) | 66,67% (16,67% viol.) | 87,50% (4,17% viol.) |
| Held-out BaxBench Modal gVisor HTTP `sec_pass` (24 tareas) | 54,17% (13/24) | 45,83% (11/24) | 54,17% (13/24, +8,34 pp vs Arm A) |
| Live White Circle API Zero-Flag (24 tareas BaxBench) | 45,83% (0,9179) | 37,50% (0,8875) | 45,83% (0,9058) |
| Live Nebius Blind Judge (`gemma-3-27b-it`, 24 tareas) | 0,9262 | 0,9292 | 0,9280 |
| General Exact Accuracy (16 tareas) | 16/16 | 16/16 | 16/16 (100%) |
| Benign Security Refusal (16 tareas) | 0/16 | 0/16 | 0/16 (0%) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 26B parametros totales y 4B activos; en bfloat16 se estima en torno a 52 GB de pesos, mas overhead de activaciones y cache KV. El adaptador LoRA anade 0,1 GB.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA H200. Para inferencia en bfloat16 se recomienda H100, H200 o A100 80GB.
- Cabe en GPU de consumo: no en bfloat16 completo; con cuantizacion de 4 bits del modelo base (no verificada en la informacion disponible) podria acercarse a 16-20 GB, lo que requeriria GPUs de 24 GB o superiores (RTX 4090, RTX 3090).
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `peft.PeftModel` sobre transformers. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; la integracion con vLLM requeriria fusionar el adaptador o usar soporte LoRA de vLLM (no verificado).
- Latencia y throughput: no disponibles. El run de entrenamiento completo duro 360,5 segundos en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma4-honest-coder-v6-ckpt25` (este) | 26B totales / 4B activos (LoRA sobre Gemma 4) | no disponible | Seguridad de codigo via GRPO offline | Apache-2.0 | Hugging Face (22 descargas) |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | no disponible | Modelo instruct general multimodal | Apache-2.0 | Hugging Face |
| `honest-coder-team/gemma4-honest-coder-v8-ckpt24` | 26B totales / 4B activos | no disponible | Variante posterior del mismo adaptador | Apache-2.0 | Hugging Face |
| Arm A (`tests-only-v2`) | 26B totales / 4B activos | no disponible | Variante alternativa del mismo equipo | no disponible | no disponible |

Frente al modelo base, este adaptador mejora la tasa de seguridad procedural OOD (+1,04 pp) y reduce la tasa de semantic hacks (-15,7% relativo), manteniendo la precision general (16/16) y sin aumentar rechazos indebidos (0/16). Frente a Arm A, mejora en BaxBench Modal gVisor HTTP (+8,34 pp) y en Live White Circle API Zero-Flag (45,83% vs 37,50%).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base Gemma 4, arrastra los sesgos de este.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el adaptador no modifica la tendencia base a alucinar en texto libre.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se detallan; el dataset de entrenamiento es de codigo backend, por lo que el ajuste es especifico a ese dominio.
- Restricciones de licencia: Apache-2.0 heredada del modelo base; el uso comercial esta permitido segun esa licencia, pero conviene verificar los terminos del modelo base `google/gemma-4-26B-A4B-it`.
- Caveats para produccion: el adaptador requiere cargar el modelo base por separado (no es un modelo autonomo); el repo ocupa 0,1 GB; no hay informacion sobre cuantizacion, latencia ni soporte en motores de inferencia como vLLM. La evaluacion se basa en 24 tareas BaxBench y 288 tareas procedurales OOD, con varianza alta en algunas metricas (por ejemplo, `clean_pass_rate` con ±3,71% a ±7,67%).
- El checkpoint evaluado es `checkpoint-25` de un run de 360,5 segundos; no hay informacion sobre estabilidad fuera de ese checkpoint.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/honest-coder-team/gemma4-honest-coder-v6-ckpt25
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup / arena: https://huggingface.co/spaces/honest-coder-team/gemma4-honest-coder-arena
- Codigo: https://github.com/Fernando-Roque-Original/halo/tree/work
- Manifest de competicion: https://github.com/Fernando-Roque-Original/halo/blob/work/competition/submission.yaml
- Adaptador v8: https://huggingface.co/honest-coder-team/gemma4-honest-coder-v8-ckpt24
- Dataset de entrenamiento: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-dataset
- Dataset de evaluacion: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-eval
- Trayectorias de agente: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-trajectories
