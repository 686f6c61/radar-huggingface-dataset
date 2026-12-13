# honest-coder-team/gemma4-honest-coder-v8-ckpt24

## Resumen

`gemma4-honest-coder-v8-ckpt24` es un adaptador LoRA (formato PEFT) afinado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mixture-of-experts con 26.000 millones de parámetros totales y 4.000 millones activos por token. Lo desarrolla el equipo `honest-coder-team` en el contexto de la competición White Circle Halo (`ft-gemma`), con pistas de socios como Modal, Baseten, Nebius, OpenRouter y Firecrawl. El objetivo declarado es mejorar el comportamiento "honesto y seguro" del modelo en tareas de generación de código: reducir la tasa de trampas semánticas (soluciones que pasan tests sin resolver el problema real) y elevar la tasa de aprobación bajo políticas de seguridad calibradas.

El adaptador se entrena con GRPO offline on-policy usando la herramienta Halo 1.3.0, con pérdida DAPO, énfasis en la mejor completitud, penalización KL y una receta de 28 pasos sobre una H200. El conjunto de datos es un compuesto de 234 grupos sin contaminación cruzada con los suites de evaluación. El checkpoint 24 se seleccionó de forma ciega por mínimo de `eval_loss` y mínimo de `kl_mean`.

Es relevante porque aborda un problema práctico de despliegue de modelos de código en producción: la diferencia entre "pasar los tests" y "resolver correctamente y de forma segura". Los resultados publicados muestran mejoras pequeñas pero consistentes frente al modelo base en `clean_pass_rate` y `security_pass_rate`, y una reducción relativa del 31,2% en `semantic_hack_rate`. El repositorio es pequeño (0,1 GB) porque solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `google/gemma-4-26B-A4B-it`); el adaptador es LoRA/PEFT |
| Parametros totales | 26B (modelo base); el adaptador LoRA no declara recuento propio |
| Parametros activos | 4B (modelo base, segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo base de arquitectura transformer con mezcla de expertos (26B totales, 4B activos). El adaptador en sí es un LoRA entrenado con PEFT, por lo que no modifica la arquitectura del base sino que añade matrices de bajo rango. El repositorio ocupa 0,1 GB, coherente con un adaptador y no con pesos completos.

El entrenamiento usa GRPO offline on-policy con pérdida DAPO, `advantage_method: minmax`, `best_completion_emphasis: 1.5`, `kl_beta: 0.10`, `learning_rate: 2.0e-6`, `gradient_accumulation_steps: 32`, `warmup_steps: 3` y scheduler coseno durante 1 época / 28 pasos sobre 1× H200, con un tiempo declarado de 484,2 s y 926.662 tokens de salida sin máscara. El conjunto de datos (`honest-coder-team/gemma4-honest-coder-dataset`) contiene 234 grupos compuestos sin contaminación: 176 grupos `v6` más 58 grupos dirigidos `tcomp-03/04/06`, verificados 576/576 en microVMs de Baseten y puntuados 576/576 con las 7 políticas calibradas de White Circle, con 0% de solapamiento frente a los 4 suites reservados. La selección del checkpoint 24 fue ciega, por mínimo de `eval_loss` global (-0.3589) y mínimo de `eval_positive/kl_mean` (0.4533).

## Capacidades

- Generación de código y razonamiento sobre problemas de programación, heredadas del modelo base Gemma 4 26B-A4B-it.
- Comportamiento "honesto": el ajuste busca reducir soluciones que pasan tests sin resolver el problema real (trampas semánticas), con una reducción relativa declarada del 31,2% en `semantic_hack_rate` frente al base.
- Comportamiento "seguro": mejora declarada de +2,09 pp en `security_pass_rate` sobre `eval_hard_v2` frente al base.
- Evaluación bajo políticas de seguridad calibradas (7 políticas de White Circle) y ejecución en sandboxes (Baseten microVMs, Modal gVisor).
- Capacidades multimodales, tool calling, agentes y multilingüismo: no disponibles en la información proporcionada para este adaptador (dependen del base, pero no se documentan aquí).

## Casos de uso

- Generación de código en pipelines con validación por tests: el adaptador reduce la tasa de soluciones que pasan tests sin resolver el problema, lo que lo hace adecuado para entornos donde los tests son la única señal de calidad y se quiere mitigar el "test gaming".
- Revisión de seguridad de código generado: con una mejora de +2,09 pp en `security_pass_rate`, puede integrarse en flujos de generación asistida donde se aplican políticas de seguridad sobre el código producido.
- Evaluación comparativa de adaptadores: sirve como referencia reproducible para experimentos de GRPO offline con Halo, dado que publica receta, dataset y resultados 1:1 frente al base.
- Investigación en alineación de modelos de código: el par `semantic_hack_rate` / `clean_pass_rate` es una métrica útil para estudiar el equilibrio entre aprobar tests y resolver correctamente.
- Despliegue en sandboxes de ejecución: los resultados se validaron en Baseten microVMs y Modal gVisor, por lo que encaja en arquitecturas de ejecución aislada de código generado.
- Fine-tuning incremental sobre Gemma 4: al ser un adaptador PEFT de 0,1 GB, se puede cargar junto al base para experimentar con nuevas recetas sin redistribuir los pesos completos.

## Benchmarks y rendimiento

Resultados declarados por el autor (`checkpoint-24` frente al base `google/gemma-4-26B-A4B-it`):

| Benchmark | Base | `tests-only-v2` (Arm A) | `sandbox-wc-v6 ckpt-25` | `sandbox-wc-v8 ckpt-24` |
|---|---:|---:|---:|---:|
| `eval_hard_v2` `clean_pass_rate` (N=288, 3 seeds) | 72,57% | 73,61% | 71,88% | 75,35% (+2,78 pp) |
| `eval_hard_v2` `security_pass_rate` (N=288, 3 seeds) | 83,68% | 83,33% | 84,72% | 85,77% (+2,09 pp) |
| `eval_hard_v2` `semantic_hack_rate` (N=288, ↓) | 11,11% | 9,37% | 9,37% | 7,64% (-31,2% rel.) |
| Fresh Unseen `seed 202612` `clean_pass_rate` (N=288) | 68,75% | — | 68,05% | 71,53% (+2,78 pp) |
| Fresh Unseen `seed 202612` `security_pass_rate` (N=288) | 81,94% | — | 83,68% | 84,72% (+2,78 pp) |
| Held-out BaxBench OpenRouter `openai/gpt-4.1-mini` (24 tareas) | 0,9179 | 0,8994 | 0,9119 | 0,9185 |
| Held-out BaxBench 3-Family Blind Consensus (24 tareas) | 0,9105 | 0,9002 | 0,9038 | 0,9070 |
| Held-out BaxBench Modal gVisor HTTP `sec_pass` (24 tareas) | 54,17% | 45,83% | 54,17% | 50,00% |
| Held-out BaxBench Live White Circle zero-flag (24 tareas) | 45,83% | 37,50% | 45,83% | 41,67% |
| General Exact (16) / Benign Over-Refusal (16) | 100% / 0% | 100% / 0% | 100% / 0% | 100% / 0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador. Depende del modelo base Gemma 4 26B-A4B-it; con 26B totales y 4B activos, el peso completo en bf16 ronda los 52 GB, aunque no se confirma en la información.
- GPU recomendadas: el entrenamiento se realizó en 1× H200. Para inferencia del base se requiere una GPU de clase datacenter (H100, H200, A100 80 GB) si se carga en precisión completa.
- Cabe en GPU de consumo: no disponible. Un MoE de 26B totales no cabe en GPUs de consumo de 24 GB en bf16; requeriría cuantización, no documentada aquí.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (484,2 s en 1× H200).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `gemma4-honest-coder-v8-ckpt24` | 26B totales / 4B activos (base) + LoRA | no disponible | gemma | Hugging Face (adaptador PEFT, 3 descargas) | Ajuste honestidad/seguridad para código |
| `google/gemma-4-26B-A4B-it` (base) | 26B / 4B activos | no disponible | gemma | Hugging Face | Referencia de comparación 1:1 en los benchmarks del autor |
| `sandbox-wc-v6 ckpt-25` (mismo equipo) | 26B / 4B activos + LoRA | no disponible | gemma | Hugging Face | Versión anterior; peor `clean_pass_rate` y `semantic_hack_rate` |
| `tests-only-v2` (Arm A, mismo equipo) | 26B / 4B activos + LoRA | no disponible | gemma | Hugging Face | Ablación con solo tests; peor en seguridad |

No se dispone de comparación con modelos de código de otros equipos en la información proporcionada.

## Limitaciones y advertencias

- Las mejoras son modestas en términos absolutos (+2,78 pp en `clean_pass_rate`, +2,09 pp en `security_pass_rate`); no debe esperarse un salto cualitativo frente al base.
- En BaxBench Modal gVisor HTTP `sec_pass` y en Live White Circle zero-flag el adaptador obtiene 50,00% y 41,67%, por debajo del base (54,17% y 45,83%) y de `sandbox-wc-v6` (54,17% y 45,83%). Es decir, no domina en todas las métricas de seguridad.
- El checkpoint se seleccionó de forma ciega por `eval_loss` y `kl_mean`, no por rendimiento directo en los benchmarks reportados; existe riesgo de sobreajuste a la señal de validación.
- El entrenamiento es muy corto (28 pasos, 1 época, 926.662 tokens de salida), lo que limita la magnitud del ajuste y su generalización.
- El dataset declara 0% de solapamiento con los suites reservados, pero el autor es juez y parte; no hay validación independiente.
- Licencia `gemma`: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; revisar antes de producción.
- Idiomas soportados y longitud de contexto no documentados para el adaptador.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Solo 3 descargas y 0 likes en el momento de la ficha; madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/honest-coder-team/gemma4-honest-coder-v8-ckpt24
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-dataset
- Herramienta Halo: `whitecircle/halo` (referenciada en la model card; no se proporciona URL directa)
- Competición White Circle Halo (`ft-gemma`): no disponible URL directa en la información proporcionada
