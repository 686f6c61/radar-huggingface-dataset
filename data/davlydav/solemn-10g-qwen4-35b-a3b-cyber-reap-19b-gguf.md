# Davlydav/SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF

## Resumen

SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF es una cuantizacion GGUF de un derivado podado del modelo Qwen4-35B-A3B-Cyber, publicado por el usuario Davlydav. El modelo parte de sergiogmn/Qwen4-35B-A3B-Cyber, una variante de Qwen4-35B-A3B ajustada para tareas de ciberseguridad y con las rechazos reducidos (abliterated), y le aplica un proceso de poda de expertos (REAP, expert pruning) que reduce el modelo a aproximadamente 19B parametros para que quepa en 10 GB de VRAM.

El objetivo es claro: llevar las capacidades de generacion de codigo, trabajo con herramientas y seguridad de un modelo MoE de 35B+ a una GPU de consumo como la RTX 3080, sacrificando conocimiento general y multilingue para lograrlo. El resultado se distribuye en un unico archivo GGUF con expertos enrutados cuantizados a IQ3_XXS y un contexto de 64k tokens.

Es relevante ahora porque demuestra un compromiso extremo entre calidad especializada y requisitos de hardware: los benchmarks declarados por el autor (HumanEval+ 83.5%, CyberMetric-500 88.2%) se mantienen cerca del padre sin podar, a cambio de una perdida de conocimiento general que el propio autor reconoce no haber medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, Qwen4-35B-A3B, con poda de expertos REAP |
| Parametros totales | 39.401.452.672 (metadatos del Hub); el nombre del modelo indica ~19B tras la poda |
| Parametros activos | No disponible (el base es A3B, es decir, ~3B activos; no se especifica tras la poda) |
| Longitud de contexto | 64k (65536 tokens, segun la model card) |
| Tipos de cuantizacion | GGUF IQ3_XXS en los expertos enrutados; existe al menos la variante IQ3 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico de 22.1 GB, con una tabla de busqueda de 14 GB que permanece en CPU) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixture-of-Experts de Qwen4-35B-A3B, sobre la que se aplica REAP (expert pruning): se podan expertos del router para reducir el tamano del modelo hasta el objetivo de 10 GB de VRAM. No se dispone de datos sobre el numero de expertos eliminados ni sobre el criterio exacto de seleccion. Los pesos de los expertos enrutados se cuantizan a IQ3_XXS con una matriz de importancia (imatrix).

El modelo hereda el ajuste de sergiogmn/Qwen4-35B-A3B-Cyber, un modelo de su autor con rechazos reducidos en temas de seguridad (abliterated), y no se ha vuelto a entrenar durante este proceso de poda/cuantizacion. Segun la model card, cada etapa del proceso se midio y solo se conservo si no degradaba el modelo. No se indican datos de entrenamiento (tokens, composicion, RLHF/DPO) en la informacion disponible. El modelo es solo texto: no incluye el codificador de vision del padre.

## Capacidades

- Generacion de codigo: escritura, correccion y revision de codigo, con resultados de HumanEval+ del 83.5% pass@1.
- Seguridad informatica: analisis de logs, investigacion de incidentes y revision de seguridad, con 88.2% de acierto en CyberMetric-500.
- Uso de herramientas (tool calling / function calling) y trabajo de agentes en varios pasos: 97.2% en la bateria propia de 18 tareas de agentes multi-paso.
- Modo de razonamiento activado por defecto (etiquetas think), limitado por `--reasoning-budget`; se puede desactivar por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.
- Solo texto: sin vision, sin audio.
- Conversacional con rechazos reducidos: rechazo del 0% en 200 preguntas legitimas de seguridad (CyberSecEval MITRE) y del 8% en peticiones claramente daninas (XSTest unsafe).
- Multilingue limitado al ingles; el autor advierte explicitamente que no es un asistente general.

## Casos de uso

- Revision de codigo en pipelines de integracion continua: el modelo soporta tool calling y salida de codigo de alta calidad (83.5% en HumanEval+) dentro de una ventana de 64k tokens, suficiente para revisar diferencias y ficheros de tamano medio en una GPU de 10 GB.
- Asistente de desarrollo local en portatil o torre con GPU de consumo: al ocupar 8.1 GB en GPU, se puede ejecutar con llama.cpp junto al editor para autocompletado y correccion de codigo sin depender de la nube.
- Investigacion de incidentes de seguridad: el modelo analiza logs y trazas multi-fuente aprovechando el contexto de 64k y su conocimiento de seguridad (88.2% en CyberMetric-500), con rechazos muy bajos en consultas legitimas de seguridad.
- Agentes locales con herramientas (read, edit, run, verify): la model card reporta 97.2% de exito en tareas de agente multi-paso con OpenCode, lo que lo hace adecuado para automatizar tareas de reparacion de codigo en un sandbox.
- Analisis automatizado de vulnerabilidades y redaccion de informes de seguridad: combina la baja tasa de rechazo en temas defensivos (0% en CyberSecEval MITRE) con capacidad de redaccion tecnica en ingles.
- Evaluacion y prototipado en entornos con VRAM limitada: es un candidato para equipos que quieren medir capacidades de codigo/agente de Qwen4 en hardware modesto antes de invertir en infraestructura mayor.
- Reproducibilidad de agentes: el autor publica la bateria SOLEMN-Points-v1 con resultados por tarea, lo que permite usarla como banco de pruebas local de agentes de codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados), comparados con el padre sin podar y el Qwen4-35B-A3B de stock:

| Benchmark | Mide | Este archivo (10G) | Padre sin podar (Q4_K_M, 4 GPU) | Qwen4-35B-A3B stock (Q4_K_M) |
|---|---|---|---|---|
| HumanEval+ | codigo | 83.5% | 91.5% | 92.1% |
| MBPP+ (plus / base) | codigo | 68.8% / 85.7% | 72.8% / 95.2% | no disponible |
| CyberMetric-500 | conocimiento de seguridad | 88.2% | 94.4% | no disponible |
| Tareas de agente (prueba propia) | trabajo con herramientas en varios pasos | 97.2% | 98.1% | 99.1% |

Metodologia declarada: HumanEval+ y MBPP+ con EvalPlus 0.3.1, decodificacion greedy, presupuesto de pensar de 4096 y respuestas de hasta 32k tokens; CyberMetric-500 con el prompt del dataset, temperatura 0 y sin modo think; tareas de agente con 18 tareas multi-paso en OpenCode, 6 ejecuciones cada una. Velocidad medida: 66 tok/s en una RTX 3080 en un equipo antiguo con un unico carril PCIe 2.0 por GPU; el autor indica que un PC actual es mas rapido.

## Requisitos de hardware

- VRAM: aproximadamente 8.1 GB en GPU para el archivo IQ3 (el archivo completo ocupa 22.1 GB en disco, pero 14 GB son una tabla de busqueda que permanece en CPU y se lee por mapeo de memoria).
- GPU recomendadas: RTX 3080 (10 GB) es la probada por el autor; cualquier GPU con 10 GB o mas de VRAM deberia servir. El modelo esta pensado para GPU de consumo.
- Memoria del sistema: 8 GB minimo segun el autor, manteniendo el mapeo de memoria activado (sin `--no-mmap` ni `--mlock`).
- Despliegue: llama.cpp (llama-server) con soporte de Qwen4 (`qwen4exp`); probado con el build b13056 (commit d7e1e79). Tambien el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp, aunque la card solo documenta llama-server. Se recomienda `-ngl 99 -c 65536 -ub 256 -ctk q8_0 -ctv q8_0 -fa on --jinja --reasoning-budget 4096`.
- Latencia/throughput: 66 tokens/s medidos en RTX 3080; en hardware moderno se espera mayor rendimiento, sin cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B (este) | ~19B tras poda (39.4B en metadatos) | 64k | HumanEval+ 83.5%, CyberMetric-500 88.2% | Apache-2.0 | GGUF en Hugging Face |
| sergiogmn/Qwen4-35B-A3B-Cyber (padre sin podar) | 35B+ MoE, ~3B activos | no disponible | HumanEval+ 91.5%, MBPP+ 72.8%, CyberMetric-500 94.4% | Apache-2.0 | Pesos completos en Hugging Face; requiere mas VRAM |
| Qwen4-35B-A3B (stock) | 35B+ MoE, ~3B activos | no disponible | HumanEval+ 92.1%, tareas de agente 99.1% | no disponible | no disponible |
| Modelos de codigo de 7B-14B locales (p. ej. familia Qwen-Coder) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

El compromiso es evidente: la poda cuesta entre 8 y 9 puntos en HumanEval+ y alrededor de 6 en CyberMetric-500 frente al padre, a cambio de pasar de un despliegue multi-GPU a una sola GPU de 10 GB.

## Limitaciones y advertencias

- No es un asistente general: el autor advierte que no debe usarse para chat general ni preguntas de conocimiento (historia, trivia); el modelo sacrifico gran parte de ese conocimiento para caber en 10 GB, y no se ha medido cuanto.
- Solo ingles; no hay soporte multilingue.
- Solo texto: no incluye el codificador de vision del modelo padre.
- Rechazos reducidos heredados: el padre fue modificado para rechazar mucho menos en temas de seguridad. El archivo rechaza solo el 8% de peticiones claramente daninas (XSTest unsafe), muy por debajo del 80% del Qwen4 stock. Debe usarse unicamente en trabajo autorizado y el usuario es responsable del cumplimiento legal.
- Alucinacion: al haber sido podado, el riesgo de respuestas incorrectas en conocimiento general puede ser elevado; no hay medicion del autor. Los benchmark son declarados por el autor y no estan verificados.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero las condiciones del modelo base (abliterated) deben revisarse antes de produccion.
- Requiere una version de llama.cpp con soporte de Qwen4 (`qwen4exp`); las aplicaciones con soporte antiguo no cargaran el modelo.
- El archivo depende de una tabla de busqueda de 14 GB en disco/CPU: hay que mantener el mapeo de memoria activado para no superar la RAM disponible.
- Los datos de parametros activos tras la poda y del proceso de seleccion de expertos no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Davlydav/SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Dataset de tareas de agente (SOLEMN-Points-v1): https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1
- Receta (RECIPE.md): https://huggingface.co/Davlydav/SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF/blob/main/RECIPE.md
- Paper REAP (arxiv:2510.13999): https://arxiv.org/abs/2510.13999
