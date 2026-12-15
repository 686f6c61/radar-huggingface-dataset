# dryson/zet-1

## Resumen

zet-1 es un ajuste fino (fine-tune) del modelo `MinimaLabs/KLM-1.6-Chat` desarrollado por el usuario dryson, especializado en revision de codigo Python. Dado un fragmento de codigo, el modelo esta entrenado para explicar que defectos contiene y mostrar a continuacion una implementacion corregida. Se distribuye bajo licencia Apache-2.0 y esta pensado como un checkpoint experimental, no como un modelo de produccion.

El modelo base tiene 98,9 millones de parametros y emplea una arquitectura hibrida Gated DeltaNet-2 + atencion, que requiere cargar el codigo remoto (`trust_remote_code=True`). El fine-tune se realizo sobre un subconjunto equilibrado del dataset `dryson/zet-1-data`, que empareja codigo incorrecto con su version corregida y explicaciones bilingues; solo se usaron los campos de explicacion en ingles.

Su relevancia es limitada pero ilustrativa: demuestra un flujo completo de ajuste fino de un modelo pequeno con arquitectura no estandar en una unica GPU T4 de 16 GB, y sirve como referencia para entender los riesgos de sobreajuste con corpus muy reducidos (141 ejemplos, 30 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet-2 + atencion (familia KLM) |
| Parametros totales | 98.975.308 (~98,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona fp16/fp32 en entrenamiento) |
| Idiomas soportados | Ingles (unico idioma de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda del base `MinimaLabs/KLM-1.6-Chat` una arquitectura hibrida que combina capas Gated DeltaNet-2 (una variante de atencion lineal con estado recurrente) con capas de atencion clasica. Esta combinacion busca reducir el coste cuadratico de la atencion en secuencias largas manteniendo capacidad de recuperacion de informacion. La implementacion requiere `trust_remote_code=True` y el archivo `modeling_klm.py` incluido en el repositorio.

El ajuste fino se realizo en una unica NVIDIA T4 de 16 GB, con pesos en fp32, autocast en fp16 con GradScaler, AdamW a learning rate 1e-5, batch size 1, longitud maxima de secuencia de 256 tokens y 30 pasos sobre 141 ejemplos tras filtrar por longitud. La perdida de entrenamiento evoluciono de 0,63 a 0,44 y finalmente a 0,03. El autor documenta que una ejecucion mas larga (70 pasos, LR 2e-5) sobreajusto gravemente y produjo codigo degenerado, por lo que se selecciono el checkpoint de 30 pasos. Cada ejemplo se formateo con la plantilla de chat del modelo con `enable_thinking=False`, con un mensaje de sistema que define al modelo como revisor preciso de codigo Python, y se enmascararon los tokens del prompt en la perdida. No se documenta uso de RLHF ni DPO.

## Capacidades

- Revision de codigo Python: identifica defectos concretos en un fragmento y propone una version corregida.
- Generacion de explicaciones en ingles sobre el defecto detectado, seguidas del codigo corregido.
- Conversacion multi-turno mediante la plantilla de chat del modelo base.
- Modo de razonamiento desactivado por defecto (`enable_thinking=False` en la plantilla de chat).
- Capacidad multilingue limitada: solo ingles en el ajuste fino, aunque el dataset fuente contiene explicaciones bilingues.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Revision automatizada de pull requests en Python: el modelo puede analizar el diff o el fragmento propuesto y devolver una explicacion del defecto junto con el codigo corregido, integrandose en un bot de revision que comente en el PR.
- Deteccion de errores tipicos en principiantes: patrones como modificar una lista mientras se itera (el ejemplo de la model card elimina pares con `pop` dentro de un bucle) son el tipo de defecto sobre el que se entreno el modelo.
- Generacion de material didactico: producir pares "codigo con error + explicacion + codigo corregido" para cursos de Python, aprovechando que el formato de salida del modelo ya sigue esa estructura.
- Prototipado de pipelines de evaluacion de codigo: sirve como baseline ligero (menos de 100 M de parametros) para comparar con modelos mayores en tareas de revision estatica.
- Experimentacion con arquitecturas hibridas: util para investigadores que quieran probar el flujo de carga y ajuste de los modelos KLM con `trust_remote_code` en hardware modesto.
- Filtrado previo en pipelines de formacion: como primera pasada de bajo coste para marcar fragmentos sospechosos antes de enviarlos a un revisor humano o a un modelo mayor.

## Benchmarks y rendimiento

Evaluado con `lm-evaluation-harness` (0.4.14.dev0) en una unica NVIDIA T4, en 0-shot. Tareas core con 100 ejemplos por tarea y `acc_norm`; tareas expandidas con 50 ejemplos por tarea. Precision fp16 salvo `redmask-coder-merged`, cargado en 4-bit NF4.

### Tareas core (n=100, acc_norm)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-coder-merged | 0,80 | 0,68 | 0,84 |

### Tareas expandidas (n=50)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| zet-1.1-flash | 0,72 | 0,50 | 0,56 | 0,44 | 11,66 |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-coder-merged | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |

No se ejecutaron TerminalBench ni DeepSWE (requieren Docker y un endpoint externo, no disponibles en el entorno de evaluacion). Tampoco se ejecutaron GSM8K ni HumanEval en esta pasada.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~99 M de parametros, en fp16 ocupa aproximadamente 0,2 GB de pesos; en fp32, unos 0,4 GB. La VRAM total depende del contexto y del overhead de la implementacion custom, pero cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090, etc.) es mas que suficiente; el propio autor entreno en una NVIDIA T4 de 16 GB.
- Cabe en GPU consumer y en CPU: si, con margen amplio.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la arquitectura hibrida custom puede no estar soportada por esos motores sin adaptaciones.
- Latencia y throughput estimados: no disponibles. El repo ocupa 0,4 GB.

## Comparativa con modelos similares

La model card incluye comparativas contra otros modelos del mismo autor en el dataset `dryson/model-benchmarks`. No se dispone de comparativas frente a modelos externos de la misma categoria (revision de codigo Python en el rango de ~100 M de parametros).

| Modelo | Parametros | Enfoque | ARC-e | HellaSwag | PIQA | Licencia |
|---|---|---|---|---|---|---|
| zet-1 | ~98,9 M | Revision de codigo Python | 0,61 | 0,50 | 0,68 | Apache-2.0 |
| zet-1-granite-v4 | no disponible | Fine-tune sobre base Granite | 0,77 | 0,58 | 0,73 | no disponible |
| zet-1.1-flash | no disponible | Fine-tune variante flash | 0,78 | 0,65 | 0,73 | no disponible |
| redmask-coder-merged | no disponible | Coder fusionado | 0,80 | 0,68 | 0,84 | no disponible |

En los benchmarks disponibles, zet-1 queda por debajo de las otras variantes del autor en todas las tareas core, lo que es coherente con su condicion de checkpoint experimental con sobreajuste.

## Limitaciones y advertencias

- Sobreajuste severo: entrenado con solo ~141 ejemplos durante 30 pasos; el modelo puede mezclar con confianza explicaciones de ejemplos distintos.
- Es mejor reconociendo el estilo de una revision de codigo que produciendo codigo correcto de forma fiable.
- Diversidad semantica limitada: el corpus se construyo a partir de diez patrones curados expandidos parametricamente.
- Solo Python y solo ingles en el ajuste fino.
- Los ejemplos de ciberseguridad del dataset fuente son unicamente defensivos.
- Para continuar el entrenamiento es necesario parchear `AttnResSources` en `modeling_klm.py`, porque la implementacion original usa escrituras in-place en buffers que rompen el autograd; el parche esta en `train_klm_manual.py` del repositorio del dataset.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del modelo.
- Licencia Apache-2.0 heredada del base: permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en produccion.
- Riesgo de alucinacion en explicaciones y en el codigo corregido generado; conviene validar la salida con tests o revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data
- Resultados de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
