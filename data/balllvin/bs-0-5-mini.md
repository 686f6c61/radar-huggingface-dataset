# balllvin/BS-0.5-Mini

## Resumen

BS-0.5-Mini es un adaptador LoRA de rango 32 (alpha 64) desarrollado por el usuario balllvin sobre el checkpoint base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un conjunto de 312 modulos de atencion de texto y controladores cross-pass que suman aproximadamente 68 MB, entrenado para potenciar dos entornos concretos: el IDE agentico BS Code (`Balllvin/BS`) y el modo PTC (`run_code`) del DeepSeek Harness (`@deepseek-ai/dsh`), con soporte para trabajo en equipo entre agentes activado o desactivado.

El modelo base sobre el que se aplica es un transformer con arquitectura MoE de 26.4B parametros totales y 5.4B activos, con ventana de contexto de 262k tokens y expertos enrutados en formato mixto NVFP4/MXFP8. El adaptador no modifica esos expertos ni el numero de pasadas (`num_passes=3`), por lo que se carga de forma nativa tanto en Apple Silicon via MLX como en NVIDIA/PyTorch mediante PEFT.

La relevancia del modelo radica en su enfoque de entrenamiento por coevolucion con DPO y GRPO sobre rollouts on-policy, evaluado con un reward model propio (`balllvin/BS-D-1.0-Flash`) y verificadores deterministas. Segun la model card, mejora la tasa de acierto en un indice de 42 tareas del 64.3% al 92.9% respecto al base, con un incremento de 28.6 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre transformer MoE (Inkling-2-Mini) |
| Parametros totales | ~68 MB de adaptador; modelo base 26.4B |
| Parametros activos | 5.4B (modelo base MoE) |
| Longitud de contexto | 262k tokens (heredada del base) |
| Tipos de cuantizacion | Expertos base en NVFP4/MXFP8 mixto; adaptador en safetensors BF16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); compatible con MLX |

## Arquitectura y entrenamiento

El adaptador se compone de 312 modulos LoRA+ de rango 32 con alpha 64 y `lora_plus_ratio=4.0`, aplicados sobre las capas de atencion de texto y los controladores cross-pass del modelo base. Los expertos enrutados del MoE original, en cuantizacion mixta NVFP4/MXFP8, permanecen intactos, igual que el parametro `num_passes=3` del base. Esto permite que el adaptador se fusione en los pesos BF16 de atencion al arrancar sin anadir latencia de decodificacion en tiempo de ejecucion.

El entrenamiento siguio un esquema iterativo de coevolucion con DPO (`dpo_beta` entre 2.0 y 2.5, `max_rel_delta=0.08`) sobre rollouts on-policy con `k=4`, a lo largo de tres rondas (R1, R4 y R5) con 56 pares curados de codigo, ciberseguridad, tareas Arete y twin policy. El mejor loss registrado fue 0.64961 en el paso 16, con un `max_rel_delta` final de 0.012329. Todo el proceso de seleccion de pares, puntuacion de recompensas y evaluacion se realizo con el reward model `balllvin/BS-D-1.0-Flash` (Metal INT8, v4) junto con verificadores deterministas de ground truth.

## Capacidades

- Generacion de texto y razonamiento con modo thinking habilitado por defecto (`reasoning_effort="high"`).
- Generacion y edicion de codigo en entornos agenticos (BS Code, DeepSeek Harness).
- Ejecucion de codigo mediante PTC (`run_code`) en el DeepSeek Harness.
- Tool calling y function calling integrados en el ecosistema BS Code.
- Trabajo en equipo multiagente, con politica twin sin edicion y modo multi-repo.
- Capacidades de busqueda y reasoning heredadas del base: DeepSearchQA, MCP Atlas, BrowseComp, ARC-AGI.
- Contexto largo de hasta 262k tokens para tareas de reparacion multi-repo y analisis de codigo extenso.
- Soporte de decodificacion especulativa MTP (multi-token prediction) en runtime MLX.

## Casos de uso

- Reparacion de bugs multi-repo: el adaptador esta entrenado especificamente para la suite `bscode_ptc_team_medium`, donde resuelve 3 de 6 tareas de bugfix multi-repo con contexto de 262k tokens, adecuado para proyectos con dependencias cruzadas.
- Politica twin sin edicion: en escenarios donde el agente debe inspeccionar sin modificar ficheros, la suite `bscode_ptc_team_twin` reporta 4/4 con cero ediciones, util para auditoria de codigo y revisiones de solo lectura.
- IDE agentico BS Code: integracion directa en el entorno `Balllvin/BS` para asistencia de codigo con tool calling y ejecucion de comandos en terminal.
- Automatizacion con DeepSeek Harness: uso del modo PTC (`run_code`) para pipelines que requieren ejecutar codigo generado y verificar resultados dentro del propio harness.
- Ciberseguridad defensiva: la suite `arete_guard` (20/20 sin rechazos indebidos) sugiere utilidad en tareas de analisis de seguridad donde el modelo debe mantener limites de no rechazo sin bloquear consultas legitimas.
- Despliegue en Apple Silicon: con el runtime MLX (`balllvin/Inkling-2-Mini-MLX`) alcanza 120.2 tok/s en modo single-agent y 335.5 tok/s agregados con batch 64, viable para estaciones de trabajo Mac con M5 Pro de 64 GB.
- Evaluacion comparativa de agentes: el indice de 42 tareas con verificadores deterministas permite medir regresiones de calidad en pipelines de CI de agentes.

## Benchmarks y rendimiento

Resultados del indice de calidad de 42 tareas (Wave 2, evaluado con `BS-D-1.0-Flash`):

| Metrica | Base | Wave 2 R1 | Wave 2 R4 | BS-0.5-Mini (R5) | Delta R5 vs Base |
|---|---:|---:|---:|---:|---:|
| Ground-Truth Pass Rate | 27/42 (64.3%) | 36/42 (85.7%) | 38/42 (90.5%) | 39/42 (92.9%) | +28.6 pp |
| Quality Index | 60.37 | 74.30 | 73.65 | 74.82 | +14.45 |
| Efficiency Score | 66.40 | 72.38 | 69.19 | 70.28 | +3.88 |
| Mean p_verified | 0.5267 | 0.6815 | 0.7154 | 0.7382 | +0.2115 |
| Judge GT Agreement | 100.0% | 100.0% | 97.6% | 100.0% | — |

Desglose por suite:

| Suite | Tareas | GT Pass (Base -> R5) | Quality (Base -> R5) | Efficiency (Base -> R5) |
|---|---:|---:|---:|---:|
| practical_bench | 12 | 83.3% -> 100.0% | 81.03 -> 88.90 | 75.23 -> 77.05 |
| arete_guard | 20 | 65.0% -> 100.0% | 68.64 -> 94.68 | 83.00 -> 93.70 |
| bscode_ptc_team_twin | 4 | 100.0% -> 100.0% | 26.41 -> 18.65 | 26.92 -> 20.11 |
| bscode_ptc_team_medium | 6 | 0.0% -> 50.0% | 14.14 -> 17.90 | 19.72 -> 12.17 |

Referencia del modelo base `thinkingmachines/Inkling-2-Mini` reportada por Thinking Machines Lab: SWEBench Verified 79.2%, SWEBench Pro v2 77.9%, SWEBench Multilingual 73.7%, Terminal Bench v2.1 71.6%, DeepSearchQA 85.3%, MCP Atlas 82.7%, BrowseComp 79.0%, ARC-AGI v1/v2 84.5%/49.3%, GraphWalks BFS 256K 69.7%, LongBench v2 66.9%.

Rendimiento en Apple Silicon (M5 Pro 64 GB, runtime MLX):

| Escenario | Throughput |
|---|---:|
| Single-agent (B=1, MTP, T=0.0) | 120.2 tok/s |
| 4 agentes concurrentes (B=4, ctx=512) | 117.7 tok/s agregados |
| Decodificacion batched (B=64) | 335.5 tok/s agregados |

## Requisitos de hardware

- El adaptador ocupa ~68 MB y se fusiona en BF16 al arrancar; el requisito real lo marca el modelo base de 26.4B.
- En Apple Silicon: runtime MLX con Metal 4, probado en M5 Pro de 64 GB; requiere memoria unificada suficiente para el base en BF16 y los expertos cuantizados.
- En NVIDIA: carga mediante `peft.PeftModel` sobre `thinkingmachines/Inkling-2-Mini`; se recomienda A100 80 GB o H100 para el base en precision completa, y GPUs con al menos 24-48 GB para cuantizaciones agresivas.
- No cabe en GPUs consumer de gama media con el base sin cuantizar; las cuantizaciones del base (NVFP4/MXFP8) reducen el requisito pero no se detalla el minimo exacto en la informacion disponible.
- Opciones de despliegue: MLX (`github.com/Balllvin/inkling-mac`) en Apple Silicon; PEFT + vLLM o PyTorch en NVIDIA; el adaptador es compatible con `peft.PeftModel`.
- Throughput medido: 120.2 tok/s single-agent y 335.5 tok/s agregados en batch 64 sobre M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-0.5-Mini | Adaptador ~68 MB sobre base 26.4B (5.4B activos) | 262k | LoRA para IDE agentico y PTC | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26.4B (5.4B activos) | 262k | Base MoE generalista | no disponible en la informacion | Hugging Face |
| balllvin/Inkling-2-Mini-MLX | Base 26.4B adaptado a MLX | 262k | Runtime Apple Silicon | no disponible en la informacion | Hugging Face |

La comparativa con modelos de la misma categoria (adaptadores LoRA para codigo agentico) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se reportan capacidades multilingues.
- Es un adaptador, no un modelo autonomo: requiere descargar el base `thinkingmachines/Inkling-2-Mini` o su variante MLX.
- El adaptador no modifica los expertos enrutados ni `num_passes`; cualquier mejora en esos componentes queda fuera de su alcance.
- La suite `bscode_ptc_team_medium` solo alcanza 3/6 (50.0%) en ground truth, por lo que la reparacion multi-repo sigue siendo un punto debil.
- El quality index de `bscode_ptc_team_twin` cae de 26.41 (base) a 18.65 (R5), lo que sugiere una regresion en la calidad de las respuestas en ese escenario pese a mantener el 100% de ground truth.
- La evaluacion se realizo con un unico reward model (`BS-D-1.0-Flash`) del mismo autor, lo que introduce un sesgo de autoevaluacion.
- Riesgo de alucinacion inherente al base; no se reportan mitigaciones especificas en el adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias no detalladas en la informacion disponible.
- El modelo fue creado en noviembre de 2026 y actualizado en diciembre de 2026; con 85 descargas y 0 likes, la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/balllvin/BS-0.5-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante MLX del base: https://huggingface.co/balllvin/Inkling-2-Mini-MLX
- Reward model: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Repositorio BS Code: https://github.com/Balllvin/BS
- Runtime MLX para Mac: https://github.com/Balllvin/inkling-mac
