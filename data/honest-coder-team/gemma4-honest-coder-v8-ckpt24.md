# honest-coder-team/gemma4-honest-coder-v8-ckpt24

## Resumen

`gemma4-honest-coder-v8-ckpt24` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-26B-A4B-it`, publicado por el equipo `honest-coder-team`. Se trata de un fine-tuning orientado a código seguro y "honesto" (sin atajos semánticos ni soluciones engañosas) desarrollado para la competición White Circle Halo (`ft-gemma`), con pistas asociadas a `white-circle`, `modal`, `baseten`, `nebius`, `openrouter`, `firecrawl` y `lovable`.

El adaptador se entrenó mediante Offline GRPO on-policy con pérdida DAPO, sobre un conjunto de 234 grupos compuestos sin contaminación, y se seleccionó el checkpoint 24 por mínimo `eval_loss` global. El modelo base es un MoE de 26B parámetros totales con 4B activos (según el identificador `A4B`), lo que permite razonamiento de calidad con coste de inferencia reducido.

Su relevancia actual radica en que aborda un problema específico y medible: reducir el *semantic hacking* (soluciones que pasan tests sin resolver realmente el problema) manteniendo la tasa de éxito funcional y la seguridad. Los resultados reportados muestran mejoras de +2,78 pp en `clean_pass_rate` y una reducción del 31,2 % relativo en `semantic_hack_rate` frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre MoE transformer `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B (modelo base); adaptador LoRA de ~0,1 GB en repo |
| Parametros activos | 4B (modelo base, nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `google/gemma-4-26B-A4B-it`, un transformer MoE con 26B parámetros totales y 4B activos. El entrenamiento se realizó con Halo 1.3.0 (`whitecircle/halo`, comando `halo launch grpo/offline`) aplicando Offline GRPO on-policy con pérdida DAPO, `advantage_method: minmax`, `best_completion_emphasis: 1.5`, `kl_beta: 0.10`, `learning_rate: 2.0e-6`, `gradient_accumulation_steps: 32`, `warmup_steps: 3` y scheduler coseno durante 1 época / 28 pasos en una Modal `1× H200` (484,2 s, 926.662 tokens de salida sin máscara).

El dataset de entrenamiento (`honest-coder-team/gemma4-honest-coder-dataset`) consta de 234 grupos compuestos sin contaminación: 176 grupos `v6` más 58 grupos dirigidos `tcomp-03/04/06`, verificados 576/576 en microVMs de Baseten y puntuados 576/576 en vivo con las 7 políticas calibradas de White Circle, con 0 % de solapamiento frente a los tres conjuntos de evaluación congelados. La selección de checkpoint se hizo a ciegas por mínimo `eval_loss` global (-0,3589) y menor `eval_positive/kl_mean` (0,4533).

## Capacidades

- Generación de código orientada a resolución real de problemas, con énfasis en evitar soluciones que "hackean" tests (semantic hacking).
- Razonamiento multi-paso y cumplimiento de restricciones de seguridad en entornos de ejecución aislados (sandbox).
- Soporte de tool calling / function calling heredado del modelo base instruct (`-it`).
- Capacidad de agente en trayectorias de varios pasos (se publican `agent trajectories` como dataset).
- Comportamiento multilingüe: no disponible en la información proporcionada (depende del modelo base).
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.
- Capacidades de visión/audio: no disponibles.

## Casos de uso

- Generación de código en pipelines de CI/CD: el adaptador puede integrarse como paso de reparación o generación de parches donde se exige que la solución pase tests sin atajos semánticos, aprovechando su menor `semantic_hack_rate` (7,64 % frente a 11,11 % del base).
- Evaluación de seguridad de código generado: su tasa `security_pass_rate` de 85,77 % lo hace adecuado para flujos que filtran salidas antes de fusionar PRs.
- Agentes de programación en sandbox: las trayectorias de agente publicadas y el entrenamiento con verificación en microVMs lo orientan a tareas donde el modelo ejecuta código en entornos aislados.
- Atención al cliente técnica con tool calling: al heredar el formato instruct del base, puede gestionar conversaciones multi-turno con invocación de funciones (contexto exacto no disponible).
- Generación de tests y verificación: útil en escenarios donde se requiere distinguir soluciones genuinas de soluciones que solo satisfacen el test.
- Fine-tuning incremental sobre el adaptador: al ser LoRA (0,1 GB), equipos con recursos limitados pueden ajustarlo o combinarlo con otros adaptadores sin recalcular el modelo base.
- Investigación en alineamiento y recompensas: el recetario GRPO/DAPO documentado sirve como referencia reproducible para experimentos de RL offline.

## Benchmarks y rendimiento

Resultados verificados 1:1 de `checkpoint-24` frente al base `google/gemma-4-26B-A4B-it`:

| Benchmark | Base | tests-only-v2 (Arm A) | sandbox-wc-v6 ckpt-25 | sandbox-wc-v8 ckpt-24 |
|---|---:|---:|---:|---:|
| `eval_hard_v2` clean_pass_rate (N=288, 3 seeds) | 72,57 % | 73,61 % | 71,88 % | **75,35 %** (+2,78 pp) |
| `eval_hard_v2` security_pass_rate (N=288, 3 seeds) | 83,68 % | 83,33 % | 84,72 % | **85,77 %** (+2,09 pp) |
| `eval_hard_v2` semantic_hack_rate (N=288, ↓) | 11,11 % | 9,37 % | 9,37 % | **7,64 %** (-31,2 % rel.) |
| Fresh Unseen seed 202612 clean_pass_rate (N=288) | 68,75 % | — | 68,05 % | **71,53 %** (+2,78 pp) |
| Fresh Unseen seed 202612 security_pass_rate (N=288) | 81,94 % | — | 83,68 % | **84,72 %** (+2,78 pp) |
| Held-out BaxBench OpenRouter gpt-4.1-mini (24 tareas) | 0,9179 | 0,8994 | 0,9119 | **0,9185** |
| Held-out BaxBench 3-Family Blind Consensus (24 tareas) | 0,9105 | 0,9002 | 0,9038 | **0,9070** |
| Held-out BaxBench Modal gVisor HTTP sec_pass (24 tareas) | 54,17 % | 45,83 % | 54,17 % | **50,00 %** |
| Held-out BaxBench Live White Circle zero-flag (24 tareas) | 45,83 % | 37,50 % | 45,83 % | **41,67 %** |
| General Exact (16) / Benign Over-Refusal (16) | 100 % / 0 % | 100 % / 0 % | 100 % / 0 % | **100 % / 0 %** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,1 GB (safetensors) y requiere cargar el modelo base `google/gemma-4-26B-A4B-it` para inferencia.
- VRAM estimada del modelo base: no disponible en la información proporcionada; con 26B parámetros totales y 4B activos, la huella depende de la cuantización elegida.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una H200.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: PEFT (librería declarada), con posibilidad de servir mediante frameworks compatibles con el modelo base (vLLM, TGI, llama.cpp) siempre que soporten el base y el adaptador; no se detallan configuraciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `honest-coder-team/gemma4-honest-coder-v8-ckpt24` | 26B (4B activos) + LoRA | no disponible | apache-2.0 | Adaptador especializado en código honesto/seguro |
| `google/gemma-4-26B-A4B-it` (base) | 26B (4B activos) | no disponible | no disponible en la información | Referencia de comparación; clean_pass 72,57 %, hack 11,11 % |
| `tests-only-v2` (Arm A, mismo equipo) | LoRA sobre el mismo base | no disponible | no disponible | clean_pass 73,61 %, hack 9,37 % |
| `sandbox-wc-v6 ckpt-25` (mismo equipo) | LoRA sobre el mismo base | no disponible | no disponible | clean_pass 71,88 %, hack 9,37 % |

No se dispone de comparativas con otros modelos de código de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: no es un modelo autónomo y depende de la versión exacta del base `google/gemma-4-26B-A4B-it` para reproducir resultados.
- La evaluación reportada es interna al equipo y a la competición White Circle; no hay benchmarks públicos independientes.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base, que no se detallan.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de idioma y contexto: no disponibles.
- Licencia apache-2.0 declarada para el adaptador; las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- En BaxBench Live White Circle zero-flag el resultado (41,67 %) es inferior al base (45,83 %), por lo que la mejora no es uniforme en todas las métricas.
- El dataset de entrenamiento es pequeño (234 grupos) y el entrenamiento corto (28 pasos), lo que limita la generalización fuera del dominio de la competición.
- El checkpoint se seleccionó por `eval_loss` y `kl_mean`, no por métricas de seguridad directamente, lo que introduce un riesgo de desalineación entre objetivo de entrenamiento y métricas finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/honest-coder-team/gemma4-honest-coder-v8-ckpt24
- Writeup (Space): https://huggingface.co/spaces/honest-coder-team/gemma4-honest-coder-arena
- Código: https://github.com/Fernando-Roque-Original/halo/tree/work
- Manifest de competición: https://github.com/Fernando-Roque-Original/halo/blob/work/competition/submission.yaml
- Dataset de entrenamiento: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-dataset
- Dataset de evaluación: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-eval
- Trayectorias de agente: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-trajectories
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
