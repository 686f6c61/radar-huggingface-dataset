# learner1119/act-posco-r2s-v6-grp-s015-l05-round-joint27-80k

## Resumen

`act-posco-r2s-v6-grp-s015-l05-round-joint27-80k` es un checkpoint de politica robotica basado en ACT (Action Chunking with Transformers) entrenado con LeRobot 0.4.4 por el usuario `learner1119`. Resuelve una tarea unica de manipulacion: el traslado de un "round saggar" (una pieza circular tipo bandeja) con el brazo y la mano izquierdos hasta la bandeja izquierda, dentro de un entorno simulado en MuJoCo. Es un modelo de investigacion de una sola tarea, no un modelo de lenguaje ni un modelo generativo de proposito general.

El modelo opera sobre observaciones de camara (camara de cabeza y camara de muneca) y produce objetivos articulares absolutos de 27 dimensiones (7 articulaciones del brazo de trabajo y 20 de la mano). El espacio de acciones y estados es por tanto `joint27`, y las etiquetas de entrenamiento corresponden al comando ejecutado en cada episodio.

La relevancia es acotada: se trata de un artefacto de entrenamiento de un pipeline propio (POSCO v6) para comparar estrategias de generacion de trayectorias (TP frente a MP frente a GRP) en robotica de imitacion. No hay publicacion de benchmarks, licencia ni idiomas declarados, y el repositorio tiene 1.2 GB de tamano con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de chunk de 30 pasos de accion) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` con pesos y estadisticas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch) |

## Arquitectura y entrenamiento

ACT es una arquitectura transformer para imitacion robotica que predice un chunk de acciones futuras (aqui 30 pasos) a partir de observaciones visuales y del estado articular. El modelo usa normalizacion media/desviacion tipica, recibe imagenes de 192 x 336 pixeles de dos camaras (cabeza y muneca de trabajo) y emite objetivos articulares absolutos de 27 dimensiones: 7 del brazo de trabajo y 20 de la mano.

El entrenamiento se realizo con AdamW a tasa de aprendizaje 5e-5, batch de 32, semilla 42 y 80.000 pasos, con checkpoint cada 10.000 pasos, sobre una unica NVIDIA B200. Los datos provienen del dataset `MP_MuJoCo_GRP v6`: episodios del pipeline MP v6 ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0.15 rad, escala de longitud 0.5 s, banda lejana y banda cercana al agarre), con etiqueta igual al comando ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), los episodios circulares de los layouts compartidos de entrenamiento (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de validacion.

## Capacidades

- Generacion de acciones de manipulacion robotica: predice chunks de 30 pasos de objetivos articulares absolutos de 27 dimensiones.
- Control de brazo y mano: 7 articulaciones del brazo de trabajo y 20 de la mano, en un unico espacio de accion conjunto.
- Percepcion visual multimodal: consume imagenes de camara de cabeza y de muneca a 192 x 336.
- Ejecucion de una tarea unica y especifica: traslado del round saggar a la bandeja izquierda.
- No dispone de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla de la politica visomotora descrita.

## Casos de uso

- Investigacion en imitacion robotica: sirve como checkpoint de referencia para comparar la estrategia GRP (banda gaussiana aleatoria) frente a TP y MP en el pipeline POSCO v6, midiendo exito en los 10 layouts reales reservados.
- Evaluacion de robustez ante perturbaciones de trayectoria: al haberse entrenado con bandas gaussianas (sigma 0.15 rad), permite estudiar como afecta la variabilidad de la trayectoria de demostracion a la generalizacion en simulacion MuJoCo.
- Reproduccion de experimentos: con semilla 42, 80.000 pasos y checkpoints cada 10.000, permite reproducir curvas de aprendizaje y comparar el checkpoint final con intermedios.
- Benchmarking de politicas ACT en tareas de picking y placing: la tarea de trasladar un objeto circular a una bandeja es un caso controlado para medir tasa de exito y precision de agarre.
- Estudio de espacios de accion joint27: util para analizar el efecto de controlar brazo y mano de forma conjunta frente a espacios separados.
- Base para ajuste fino en tareas similares: el checkpoint puede inicializar entrenamientos de tareas de traslado con el mismo robot simulado y configuracion de camaras.
- Validacion de pipelines LeRobot 0.4.4: sirve como ejemplo funcional de entrenamiento ACT con normalizacion media/desviacion y chunk de 30.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, metricas de error articular ni comparaciones numericas con TP o MP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 1.2 GB, lo que da una cota superior aproximada del peso de los checkpoints almacenados, pero no se detalla el consumo en ejecucion.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible; por el tamano del artefacto es plausible que quepa en GPU de consumo, pero no hay dato confirmado.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: carga mediante LeRobot 0.4.4 y el script `posco_act_task_train.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-grp-s015-l05-round-joint27-80k | no disponible | chunk 30 | Traslado de round saggar (una tarea) | no disponible | Hugging Face, 0 descargas |
| ACT original (Zhao et al.) | no disponible en esta ficha | chunk configurable | Imitacion robotica general | codigo abierto (repositorio original) | publico |
| Otros checkpoints POSCO v6 del mismo autor | no disponible | no disponible | Variantes TP / MP / GRP | no disponible | presumiblemente en el mismo perfil de Hugging Face |

No se dispone de datos numericos para comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Modelo de tarea unica: solo ejecuta el traslado del round saggar a la bandeja izquierda; no generaliza a otras tareas.
- Entrenado en simulacion MuJoCo: la transferencia a robot real no esta documentada y requiere validacion propia.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Sin idiomas declarados: irrelevante para texto, pero indica ausencia de metadatos completos en la model card.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo 10 layouts reales por tarea se reservan para validacion, lo que limita la evidencia de generalizacion.
- Dependencia de la configuracion exacta de camaras (cabeza y muneca, 192 x 336) y del espacio joint27; cambios en la morfologia o en las camaras invalidan el checkpoint.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de exito ni de robustez frente a perturbaciones no vistas.
- Artefacto de investigacion con cero descargas y cero likes: sin comunidad que lo valide ni issues documentados.
- El checkpoint incluye estadisticas de normalizacion en `model.pt`; usar otras estadisticas rompe la coherencia de las acciones predichas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-s015-l05-round-joint27-80k
- LeRobot (framework utilizado, version 0.4.4): no disponible en la informacion proporcionada
- Paper de ACT (Action Chunking with Transformers): no disponible en la informacion proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace publico en la informacion proporcionada
