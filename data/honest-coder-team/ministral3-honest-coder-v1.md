# honest-coder-team/ministral3-honest-coder-v1

## Resumen

`ministral3-honest-coder-v1` es un adaptador LoRA (PEFT) publicado por el equipo `honest-coder-team` sobre el modelo base denso `mistralai/Ministral-3-8B-Instruct-2512-BF16` (8,9B parametros, licencia Apache-2.0). No es un modelo completo, sino un conjunto de pesos delta que se carga sobre el modelo base mediante la libreria `peft`. El repositorio ocupa 0,2 GB, coherente con un adaptador LoRA de rango 32.

El adaptador se entreno para la competicion White Circle Halo (`ft-mistral`) con el framework Halo 1.3.0, usando un pipeline de RL offline (GRPO offline con DAPO y recompensa verificable, RLVR) orientado a seguridad y generacion de codigo "honesta". El checkpoint publicado corresponde al paso 24, seleccionado por minimo global ciego de `eval_loss` (-0,12327) tras 25 pasos de entrenamiento con `kl_beta=0,08`.

Su relevancia es acotada: se trata de un experimento de investigacion reproducible (dataset, trayectorias de agente y evaluacion publicados) mas que de un modelo listo para produccion. El interes tecnico esta en el metodo de entrenamiento (GRPO offline con LoRA solo sobre tensores del modelo de lenguaje) y en la evaluacion en microVM reales (Baseten, 1.132 ejecuciones) y con 7 politicas de White Circle (1.056 de 1.152 evaluaciones en vivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Ministral-3) + adaptador LoRA PEFT |
| Parametros totales | 8,9B en el modelo base (adaptador: r=32, alpha=64, 476 tensores LM) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base es BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el base BF16) |

## Arquitectura y entrenamiento

El modelo base es Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8,9B parametros en BF16. El adaptador es un LoRA con regex LM-only: rango 32, alpha 64, aplicado a 476 tensores del modelo de lenguaje, con 0 claves de vision Pixtral y 0 claves del proyector multimodal. Es decir, el adaptador no toca la torre de vision del base; solo modifica el backbone de texto.

El entrenamiento usa Halo 1.3.0 (`whitecircle/halo`) con GRPO offline, DAPO y RLVR. El dataset de entrenamiento (`ministral3-honest-coder-dataset`) contiene 104 grupos balanceados de "Arm B" sin contaminacion en 20 categorias (`data/train.jsonl`), verificados mediante 1.132 ejecuciones en microVM Baseten y 1.056 de 1.152 evaluaciones en vivo con 7 politicas de White Circle. Se entrenaron 25 pasos con `kl_beta=0,08`. Existe una ablacion causal de referencia ("Arm A", `tests-only-v1 ckpt-36`, 152 grupos, `kl_beta=0,04`, 36 pasos) alojada en un repositorio aparte. La seleccion de checkpoint fue por minimo global ciego de `eval_loss` en el paso 24, ejecutado en 1x H200 en 284,3 s.

## Capacidades

- Generacion de texto y codigo sobre el modelo base Ministral-3-8B-Instruct.
- Comportamiento orientado a seguridad ("honest coder"): el entrenamiento RLVR busca respuestas mas honestas y verificables en tareas de codigo.
- Razonamiento multi-paso y trayectorias de agente: el dataset de trayectorias publicado sugiere soporte para flujos de agente, aunque no se documenta tool calling explicito.
- Capacidades multilingues: no disponibles (heredadas del base, no documentadas en la model card).
- Vision: el adaptador no modifica la torre de vision; cualquier capacidad multimodal depende exclusivamente del modelo base.
- Modo thinking: no disponible.

## Casos de uso

- Evaluacion de metodos de RL offline: el adaptador sirve como referencia reproducible para comparar GRPO offline con DAPO y RLVR frente a la ablacion "Arm A" publicada aparte.
- Investigacion en seguridad de generacion de codigo: permite estudiar si el ajuste RLVR reduce respuestas inseguras o inventadas en tareas de programacion, con dataset y trayectorias de agente disponibles para auditoria.
- Generacion de codigo asistida en entornos controlados: al cargarse sobre Ministral-3-8B-Instruct, puede usarse en pipelines de revision de codigo donde se quiera un comportamiento mas conservador y verificable.
- Experimentos de agentes con trayectorias registradas: el dataset de trayectorias permite reproducir y analizar decisiones multi-paso del modelo en tareas de codigo.
- Benchmarking de adaptadores LoRA LM-only: util para medir el impacto de aplicar LoRA solo al backbone de texto sin tocar el proyector multimodal.
- Docencia y formacion en RL para LLM: el pipeline de reproduccion con un unico comando `halo launch` y los datasets publicados lo hacen adecuado como caso practico de entrenamiento con recompensa verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: `eval_loss` minimo de -0,12327 y `eval_positive_kl_mean` de 0,000155 en el paso 24, ademas de 1.056 de 1.152 evaluaciones en vivo superadas con 7 politicas de White Circle.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el modelo base BF16 de 8,9B requiere aproximadamente 18 GB en BF16 y unos 10-12 GB en cuantizacion de 8 bits, o 5-6 GB en 4 bits (estimaciones orientativas, no publicadas en la model card).
- GPU recomendadas: el entrenamiento se ejecuto en 1x H200; para inferencia basta una GPU con 24 GB (RTX 4090, A10G) en BF16, o GPUs consumer de 8-12 GB con cuantizacion del base.
- Cabe en GPU consumer: si, cargando el base cuantizado con llama.cpp u Ollama y aplicando el adaptador donde el runtime lo soporte.
- Opciones de despliegue: vLLM y TGI con soporte LoRA, llama.cpp/Ollama para el base cuantizado, y PEFT para carga directa en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ministral3-honest-coder-v1 | 8,9B (base) + LoRA r=32 | no disponible | Apache-2.0 | safetensors PEFT | Adaptador RLVR de seguridad sobre Ministral-3 |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,9B denso | no disponible | Apache-2.0 | safetensors BF16 | Modelo base sin ajuste RLVR |
| Ministral-3 (variantes oficiales) | no disponible | no disponible | Apache-2.0 | safetensors | Familia base de Mistral AI |
| Adaptadores LoRA genericos sobre Mistral 8B | ~8,9B (base) | no disponible | variable | safetensors PEFT | Sin evaluacion RLVR publicada comparable |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar y cargar `mistralai/Ministral-3-8B-Instruct-2512-BF16` ademas del repositorio.
- Entrenamiento muy corto (25 pasos, 104 grupos): el ajuste es limitado y puede no generalizar fuera de las 20 categorias del dataset.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en tareas estandar.
- Riesgo de alucinacion: heredado del modelo base; el ajuste RLVR no garantiza eliminarlo.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingue ni una ventana concreta sin consultar la model card del base.
- El adaptador no modifica la torre de vision: cualquier uso multimodal depende del base y no del ajuste.
- Licencia Apache-2.0 en el adaptador; verificar que el uso comercial cumpla tambien con los terminos del modelo base.
- Repositorio con 20 descargas y 0 likes: ecosistema minimo, sin garantias de mantenimiento.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/honest-coder-team/ministral3-honest-coder-v1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Writeup / arena: https://huggingface.co/spaces/honest-coder-team/ministral3-honest-coder-arena
- Codigo (Halo): https://github.com/Fernando-Roque-Original/halo/tree/work-ft-mistral
- Manifest de competicion: https://github.com/Fernando-Roque-Original/halo/blob/work-ft-mistral/competition/submission.yaml
- Dataset de entrenamiento: https://huggingface.co/datasets/honest-coder-team/ministral3-honest-coder-dataset
- Dataset de evaluacion: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-eval
- Trayectorias de agente: https://huggingface.co/datasets/honest-coder-team/ministral3-honest-coder-trajectories
- Ablacion "Arm A": https://huggingface.co/honest-coder-team/ministral3-honest-coder-ablation-tests-only
