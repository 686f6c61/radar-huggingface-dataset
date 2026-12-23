# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-round-joint27-50k` es un checkpoint de politica de robot (policy) derivado del modelo fundacional de robotica GR00T N1.7 de NVIDIA, publicado por el usuario `learner1119`. Se trata de un ajuste fino de una tarea unica ("one-task policy") entrenado para ejecutar una tarea concreta: depositar con el brazo y la mano izquierdos un "round saggar" (un tipo de bandeja refractaria) sobre la bandeja izquierda, dentro de un entorno simulado con Isaac Sim PhysX e Isaac Lab.

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo de 3.000 millones de parametros con backbone VLM congelado durante el ajuste fino. La accion se define en el espacio articular `joint27` (7 articulaciones del brazo operativo y 20 de la mano) con objetivos articulares absolutos y un horizonte de accion de 30 pasos. El entrenamiento se realizo durante 50.000 pasos con un learning rate de 1e-4, batch de 32 y semilla 42, en una GPU NVIDIA B200.

El interes de este checkpoint es principalmente como ejemplo de flujo de trabajo de ajuste fino de politicas de robotica con datos sinteticos aumentados por dominio aleatorio (domain randomization) y ejecucion fisica en Isaac Sim. No es un modelo de proposito general: su utilidad esta restringida a la tarea y al espacio de estados/acciones con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone VLM congelado + cabeza de politica; modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros totales | 3B (modelo base; no se detalla el numero exacto de parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/accion | joint27: 7 articulaciones del brazo operativo + 20 de la mano, objetivos absolutos |
| Horizonte de accion | 30 |
| Tamano del repositorio | 42,9 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre GR00T N1.7 de NVIDIA, un modelo fundacional de robotica con un backbone VLM que permanece congelado durante el ajuste fino. La cabeza de politica se entrena con el config `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y el `modality.json` correspondiente, usando un horizonte de accion de 30 y objetivos articulares absolutos en el espacio `joint27`.

Los datos de entrenamiento provienen del conjunto `MP_Isaac_DR_GRP v6`: episodios de la version MP v6 ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 1,0 s, con banda lejana y banda cercana al agarre), donde la etiqueta es el comando ejecutado. Se emplean los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y el objeto recogido en el marco del brazo. Los mismos comandos se ejecutan de nuevo en Isaac Sim PhysX (de donde se toman estados y poses de objetos) y se renderizan en Isaac Lab con domain randomization. La accion es identica a la de los datos MuJoCo v6. Se incluyen los episodios redondos de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de validacion. Las camaras utilizadas son la de cabeza y la de la muneca operativa, con renderizado de domain randomization de Isaac.

El ajuste fino se realizo con seed 42, 50.000 pasos, checkpoint cada 10.000 pasos, learning rate 1e-4 y batch 32, sobre una NVIDIA B200. No se especifica si hubo etapas de RLHF, DPO u otro tipo de optimizacion posterior.

## Capacidades

- Politica de robot de tarea unica: genera comandos articulares absolutos en el espacio `joint27` (7 articulaciones del brazo + 20 de la mano) para depositar un round saggar sobre la bandeja izquierda.
- Control de brazo y mano izquierdos coordinados en un unico espacio de accion.
- Inferencia condicionada por vision: utiliza las camaras de cabeza y de muneca operativa (renderizado de Isaac DR).
- Prediccion con horizonte de accion de 30 pasos.
- Ejecucion en simulacion fisica (Isaac Sim PhysX) y renderizado en Isaac Lab.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes o multilingue; el modelo esta especializado en control robotico.
- No se documenta soporte de modo de pensamiento (thinking), vision general ni audio.

## Casos de uso

- Evaluacion de politicas de manipulacion en simulacion: ejecutar el checkpoint en Isaac Sim PhysX sobre los layouts v6 para medir la tasa de exito de la tarea de depositar el round saggar en la bandeja izquierda antes de transferir a un robot real.
- Generacion de datos sinteticos aumentados: usar la politica junto con domain randomization de Isaac Lab para producir trayectorias adicionales que amplien el conjunto de entrenamiento de otros modelos.
- Estudio de robustez frente a perturbaciones: la banda gaussiana de trayectoria (sigma 0,15 rad, escala 1,0 s) permite analizar como responde la politica ante desviaciones respecto a la trayectoria planificada en banda lejana y cercana al agarre.
- Validacion de configuraciones de entrenamiento: el checkpoint sirve como referencia reproducible (seed 42, 50.000 pasos, lr 1e-4, batch 32) para comparar variantes de ajuste fino de GR00T N1.7 en tareas de manipulacion con brazo y mano.
- Integracion en pipelines de robotica industrial simulada: desplegar la politica en un gemelo digital de una celda con bandejas y saggars para probar secuencias de recogida y colocacion con el brazo izquierdo.
- Investigacion en espacios de accion articulares: el uso de `joint27` con objetivos absolutos permite comparar este enfoque frente a espacios cartesianos o de efector final en tareas de agarre y colocacion.
- Benchmark interno de modelos fundacionales de robotica: comparar el rendimiento de GR00T N1.7 ajustado con datos MP_Isaac_DR_GRP v6 frente a otras politicas en los 10 layouts reales reservados por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 42,9 GB en safetensors, lo que sugiere pesos en precision alta del modelo base de 3B junto con artefactos de entrenamiento; no se detalla el desglose.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200. No se indican GPUs recomendadas para inferencia.
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros). El contexto de ejecucion indicado es Isaac Sim PhysX / Isaac Lab.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-round-joint27-50k` | 3B (base) | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible | no disponible | Hugging Face (modelo base citado) |
| Otras politicas de robotica de tarea unica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Modelo de tarea unica: solo esta entrenado para depositar el round saggar con el brazo y la mano izquierdos sobre la bandeja izquierda; no generaliza a otras tareas sin reentrenamiento.
- Espacio de accion rigido: asume el espacio `joint27` (7 + 20 articulaciones) con objetivos absolutos; no es compatible con robots o morfologias distintas sin adaptacion.
- Dependencia de simulacion: los datos y la evaluacion se realizan en Isaac Sim PhysX / Isaac Lab; el rendimiento en hardware real no se documenta.
- Licencia no disponible: no se especifica la licencia del checkpoint ni la del modelo base en la informacion proporcionada, lo que impide confirmar condiciones de uso comercial.
- Sin datos de benchmarks: no hay metricas publicadas de tasa de exito, latencia ni robustez.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Idiomas no disponibles: al ser un modelo de control robotico, no aplica soporte multilingue, pero no se documenta nada al respecto.
- Riesgo de sobreajuste a los layouts v6: el entrenamiento usa layouts concretos (`layout_real_v6.json`) y solo se reservan 10 layouts reales por tarea como validacion.
- Sin informacion sobre cuantizacion ni despliegue en GPU de consumo: el tamano del repositorio (42,9 GB) y la ausencia de detalles de cuantizacion dificultan estimar requisitos de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-round-joint27-50k
- Modelo base citado: `nvidia/GR00T-N1.7-3B` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
