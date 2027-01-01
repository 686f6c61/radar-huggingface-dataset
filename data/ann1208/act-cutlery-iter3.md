# ann1208/act-cutlery-iter3

## Resumen

`ann1208/act-cutlery-iter3` es una política robótica basada en ACT (Action Chunking with Transformers) entrenada dentro de la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación: la colocación de cubiertos (cutlery arrangement) sobre una mesa, ejecutada con un brazo robótico Franka en el simulador Isaac Sim. Lo publica el usuario ann1208 como proyecto de curso de Physical AI, con 51.673.736 parámetros totales y un repositorio de 0,2 GB en formato safetensors.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un checkpoint de política de imitación entrenado con 65.000 pasos, batch de 8 y un horizonte de predicción de 100 acciones por chunk. Su valor práctico para desarrolladores e investigadores está en servir como referencia reproducible de extremo a extremo: dataset propio, entrenamiento con LeRobot y script de evaluación con una tasa de éxito reportada del 56 % (28 de 50 episodios, semilla 42). Es útil como baseline de imitación en robótica y como plantilla para replicar pipelines ACT en tareas de pick-and-place doméstico.

No cuenta con licencia declarada, no incluye datos de idiomas y no está pensado para inferencia en GPU convencional mediante runtimes de LLM (vLLM, llama.cpp, Ollama), sino dentro del stack de LeRobot con el entorno de simulación correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 100 pasos por chunk) |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizar publicados) |
| Idiomas soportados | no aplica (política robótica, sin salida en lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo implementa la política ACT de LeRobot (`--policy.type=act`), una arquitectura transformer de imitación que mapea observaciones (típicamente imagen de cámara más estado de las articulaciones) a chunks de 100 acciones consecutivas del manipulador. Esta formulación, conocida como action chunking, reduce el error de acumulación a largo plazo y permite generar trayectorias temporales coherentes sin necesidad de planificación explícita.

El entrenamiento se realizó durante 65.000 pasos con batch de 8 sobre el dataset `ann1208/cutlery-r3-merged`, compuesto por demostraciones de la tarea de colocación de cubiertos recogidas, según los tags, en Isaac Sim con un robot Franka. No se reporta en la información proporcionada el número de tokens (concepto no aplicable en robótica), la composición detallada del dataset, ni el uso de RLHF o DPO; se trata de aprendizaje por imitación supervisada a partir de trayectorias. No se documentan innovaciones técnicas adicionales al ACT estándar.

La evaluación se ejecutó con el script `eval/cutlery_arrangement_eval.py` en 50 episodios con semilla 42, obteniendo un 56 % de éxito (28 de los 50 episodios).

## Capacidades

- Predicción de chunks de acción de 100 pasos para control de un brazo robótico Franka en tarea de colocación de cubiertos.
- Ejecución de la política dentro del framework LeRobot mediante `scripts/rollout.py --policy_type=lerobot-act`.
- Integración con entornos de simulación tipo Isaac Sim, dado el origen de los datos.
- Imitación de demostraciones recogidas en un dataset propio (`ann1208/cutlery-r3-merged`).
- No soporta generación de texto, codigo, matematicas ni vision más allá de las entradas de observación que el pipeline tooth de ACT procese.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de LLM.
- Capacidades multilingües: no aplica; el modelo no produce lenguaje natural.
- Capacidades especiales: no disponibles (no se documenta thinking mode, audio ni visión fuera de la propia pipeline de ACT).

## Casos de uso

- Replicación académica de pipelines ACT: sirve como checkpoint de referencia para estudiantes que quieran reproducir un proyecto de Physical AI con LeRobot, dataset propio y evaluación en Isaac Sim, comprobando la tasa de éxito del 56 % con la semilla 42.
- Baseline de imitación en robótica doméstica: permite comparar nuevas políticas de manipulación en una tarea realista de colocación de cubiertos contra un modelo ya entrenado con 65.000 pasos y chunk de 100 acciones.
- Integración en pipelines de rollout automatizado: el script `scripts/rollout.py` puede lanzarse desde un entorno simulado para evaluar deformación de trayectorias o sensibilidad a perturbaciones sobre el brazo Franka.
- Estudio de chunking de acciones: investigadores pueden analizar cómo el horizonte de 100 pasos afecta a la estabilidad de la política y compararlo con configuraciones más cortas o más largas.
- Generación de datasets sintéticos previos al despliegue real: el modelo puede ejecutarse en Isaac Sim para producir trayectorias iniciales que luego se filtren antes del entrenamiento de otra política en hardware físico.
- Docencia en robótica de manipulación: usar el checkpoint como ejemplo de separación entre política (ACT), dataset (`cutlery-r3-merged`) y entorno (Franka + Isaac Sim) en una misma unidad didáctica.

## Benchmarks y rendimiento

La siguiente tabla recoge el único resultado reportado en la model card (evaluación sobre 50 episodios con semilla 42):

| Tarea | Metrica | Valor |
|---|---|---|
| Cutlery arrangement (Isaac Sim) | Tasa de exito | 56 % (28/50) |
| Cutlery arrangement (Isaac Sim) | Episodios evaluados | 50 |
| Cutlery arrangement (Isaac Sim) | Semilla | 42 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de una política robótica que no ejecuta tareas de texto o código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,67 M de parámetros en safetensors (repo de 0,2 GB), la huella de pesos es reducida (del orden de 200 MB en fp32), pero el consumo real lo domina el simulador Isaac Sim y el renderizado de cámaras, no la política.
- GPU recomendadas: no especificadas en la información; Isaac Sim requiere GPUs con soporte RTX (p. ej. RTX 3060 en adelante) según la documentación del simulador, aunque el fabricante no aparece en la búsqueda.
- Cabe en GPU de consumo: previsiblemente sí en lo que respecta a la política (por tamaño de pesos), pero la factibilidad depende de la GPU y el entorno de simulación, no solo de la VRAM del modelo.
- Opciones de despliegue: LeRobot (`scripts/rollout.py --policy_type=lerobot-act --policy_checkpoint_path=<carpeta>`) con Isaac Sim como entorno de ejecución. No se reporta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se ha facilitado información sobre políticas comparables en la información disponible, por lo que la comparación con otros checkpoints ACT de tareas análogas queda pendiente de fuentes adicionales.

| Modelo | Parametros | Contexto/horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ann1208/act-cutlery-iter3 | 51.673.736 | chunk de 100 acciones (documentado) | 56 % en cutlery arrangement (28/50) | no disponible | Hugging Face (lerobot) |
| Alternativas ACT en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas en tareas de pick-and-place domestico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni los términos de redistribución hasta que el autor publique una licencia explícita.
- Rendimiento moderado: 56 % de éxito en 50 episodios con semilla 42 supone casi un fallo de cada dos intentos, insuficiente para despliegue sin supervisión.
- Evaluación limitada: no se reportan desviaciones estándar, número de episodios por configuración ni comparación con baselines; los 28/50 episodios son una única medición con una sola semilla.
- Dependencia del simulador: la política está entrenada sobre datos recogidos en Isaac Sim y evaluada en ese entorno; puede sufrir caída de rendimiento por sim-to-real gap al trasladarse a un Franka físico.
- Tarea acotada: solo cubre colocación de cubiertos sobre la configuración de mesa del dataset `cutlery-r3-merged`; no hay evidencia de generalización a otros objetos o disposiciones.
- Riesgo de alucinación en sentido literal no aplica, porque el modelo no genera texto, pero sí puede producir trayectorias plausibles sintácticamente y erróneas físicamente (colisiones, caídas de objetos).
- Sin datos de idiomas ni soporte de texto: no debe integrarse en canalizaciones conversacionales.
- Sin cuantizaciones publicadas ni métricas de latencia o throughput, lo que complica la planificación de despliegue en producción.
- El repositorio ocupa 0,2 GB y solo contiene pesos safetensors; no se documenta si se incluyen normalizadores, configuración de cámara ni el dataset embebido.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ann1208/act-cutlery-iter3
- Dataset asociado: https://huggingface.co/datasets/ann1208/cutlery-r3-merged
- LeRobot (librería): no disponible en la búsqueda (referenciada como `lerobot` en los metadatos del Hub)
- Repositorio del curso mencionado en la model card (`scripts/rollout.py`): no disponible en la búsqueda
- Script de evaluación (`eval/cutlery_arrangement_eval.py`): referenciado en la model card, sin URL proporcionada
- Paper de ACT: no disponible en la búsqueda
- Isaac Sim: referenciado en los tags, sin URL proporcionada
