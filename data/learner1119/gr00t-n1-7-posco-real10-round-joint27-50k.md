# learner1119/gr00t-n1.7-posco-real10-round-joint27-50k

## Resumen

gr00t-n1.7-posco-real10-round-joint27-50k es un ajuste fino de la politica (policy) GR00T N1.7, concretamente sobre el checkpoint nvidia/GR00T-N1.7-3B, publicado por el usuario learner1119 en Hugging Face. No se trata de un modelo de lenguaje generalista, sino de una politica de robotica de una sola tarea entrenada para el control de un brazo y una mano roboticos en una operacion concreta de manipulacion: trasladar un cuenco redondo (round saggar) con el brazo y la mano izquierdos hasta la bandeja izquierda.

El modelo se ha entrenado sobre datos de teleoperacion reales de un entorno FFW SH5 (POSCO, 12-09), a partir de los episodios redondos del dataset learner1119/261209-POSCO-merge-10fps-sim-text a 10 fps, excluyendo 8 episodios reservados para validacion. La accion se representa como objetivos articulares absolutos de 27 dimensiones (7 del brazo de trabajo + 20 de la mano de trabajo), con un horizonte de accion de 30 pasos.

Su relevancia es la de un artefacto de investigacion en robotica: demuestra el flujo de trabajo de ajuste fino de GR00T N1.7 sobre datos de teleoperacion reales con el VLM congelado, y sirve como referencia reproducible (semilla 42, 50.000 pasos, checkpoints cada 10.000) para quien quiera replicar o adaptar politicas de manipulacion con este stack. No esta pensado para uso general ni para despliegue en produccion fuera del entorno para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (politica robotica basada en VLM, ajuste fino de nvidia/GR00T-N1.7-3B) |
| Parametros totales | no disponible (el checkpoint base se denomina 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Entrada de estado / accion | joint27: 7 articulaciones del brazo de trabajo + 20 de la mano de trabajo, objetivos articulares absolutos |
| Horizonte de accion | 30 |
| Camaras | cabeza + muneca de trabajo |
| Tasa de datos | 10 fps |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Learning rate | 1e-4 |
| Batch size | 32 |
| VLM | congelado (frozen) |
| Semilla | 42 |
| Hardware de entrenamiento | 1x NVIDIA B200 |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo parte de nvidia/GR00T-N1.7-3B, una politica de robotica construida sobre un modelo vision-lenguaje de gran tamano. En este ajuste fino el VLM permanece congelado y solo se entrenan las cabezas de accion, de modo que el modelo aprende a mapear las observaciones (imagenes de la camara de cabeza y de la muneca de trabajo, mas el estado articular) a secuencias de objetivos articulares absolutos de 27 dimensiones con un horizonte de 30 pasos.

El entrenamiento se realizo sobre los episodios correspondientes a la tarea del cuenco redondo del dataset learner1119/261209-POSCO-merge-10fps-sim-text, muestreado a 10 fps, excluyendo 8 episodios (uno de cada diez de la tarea) que se reservaron para seleccionar el checkpoint en funcion del error de accion. Se empleo la configuracion gr00t_ffw_sh5_posco_task_joint27_h30_config.py junto con un fichero modality.json colocado en el directorio meta/ del dataset. El ajuste se ejecuto durante 50.000 pasos con learning rate 1e-4, batch 32 y semilla 42 sobre una unica GPU NVIDIA B200. No se detalla en la informacion disponible el numero de tokens ni la composicion completa del dataset, ni si hubo etapas de RLHF o DPO (poco probables en una politica de robotica de este tipo).

## Capacidades

- Control de manipulacion robotica de una sola tarea: trasladar un cuenco redondo con el brazo y la mano izquierdos hasta la bandeja izquierda.
- Generacion de acciones como objetivos articulares absolutos de 27 dimensiones (7 del brazo + 20 de la mano).
- Prediccion de secuencias de accion con horizonte de 30 pasos.
- Percepcion visual multimodal a partir de dos camaras: cabeza y muneca de trabajo.
- Condicionamiento por estado articular (joint state) ademas de la observacion visual.
- Ajuste fino reproducible sobre el checkpoint base GR00T N1.7 con VLM congelado.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso generico ni capacidades multilingues; no es un modelo de proposito general.

## Casos de uso

- Investigacion en manipulacion robotica: sirve como punto de partida reproducible (configuracion, semilla y checkpoints documentados) para estudiar el ajuste fino de GR00T N1.7 sobre datos de teleoperacion reales.
- Automatizacion de una celda de pick-and-place concreta: el modelo puede integrarse en el lazo de control de un brazo y una mano para ejecutar la tarea de traslado del cuenco a la bandeja, siempre dentro del entorno FFW SH5 para el que fue entrenado.
- Transferencia de politicas con VLM congelado: util para evaluar cuanto rendimiento se obtiene entrenando solo las cabezas de accion sobre un backbone vision-lenguaje preentrenado.
- Benchmark interno de error de accion: los checkpoints intermedios (cada 10.000 pasos) permiten analizar la curva de aprendizaje y comparar estrategias de seleccion de checkpoint por error de accion.
- Generacion de datos sinteticos o aumentados: la politica puede emplearse como generador de trayectorias articulares de referencia para aumentar el dataset de la tarea.
- Docencia y formacion en robotica de aprendizaje: ejemplo completo de pipeline (dataset, modality.json, configuracion de entrenamiento y pesos en safetensors) para cursos o talleres sobre imitacion y politicas VLA.
- Reproduccion de experimentos: permite replicar el ajuste con los mismos hiperparametros (lr 1e-4, batch 32, 50.000 pasos, semilla 42) y verificar resultados en hardware equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que se reservaron 8 episodios para elegir el checkpoint por error de accion, pero no se proporcionan los valores numericos de dicho error ni comparaciones con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,6 GB en safetensors, por lo que se necesita al menos ese orden de magnitud de memoria para cargar los pesos completos, mas el coste de las activaciones y de las dos entradas de camara.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia se recomienda hardware de centro de datos (B200, H100, A100) por el tamano del backbone VLM.
- Cabe en GPU de consumo: no disponible; no se documenta una version cuantizada ni requisitos reducidos, por lo que no puede confirmarse su ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: no disponible en la informacion proporcionada; al ser una politica de robotica, el despliegue requeriria el stack de inferencia de GR00T N1.7 y la integracion con el controlador del robot.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-real10-round-joint27-50k | no disponible (base 3B) | no disponible | Politica de una tarea (manipulacion) | no disponible | Hugging Face (learner1119) |
| nvidia/GR00T-N1.7-3B | 3B (segun denominacion) | no disponible | Politica generalista VLA | no disponible en la informacion | Hugging Face (NVIDIA) |
| Alternativas de politica VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el checkpoint base del que deriva; no se dispone de datos de rendimiento de terceros para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta el traslado del cuenco redondo con el brazo y la mano izquierdos; no generaliza a otras tareas ni objetos.
- Entrenado en un entorno concreto (FFW SH5, POSCO, 12-09): cualquier cambio de camaras, iluminacion, posicion de la bandeja o del robot puede degradar el comportamiento.
- Requiere exactamente la interfaz de estado/accion joint27 (7 articulaciones del brazo + 20 de la mano) y las dos camaras (cabeza y muneca de trabajo); no es adaptable a otras configuraciones sin reentrenamiento.
- Riesgo de sobreajuste a los datos de teleoperacion: con 50.000 pasos sobre un dataset limitado y 8 episodios de validacion, la politica puede fallar ante variaciones no vistas.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas y capacidades de lenguaje no disponibles: no es un modelo de texto y no debe evaluarse como tal.
- Sin datos publicados de benchmarks, tasas de exito ni latencia: no hay evidencia cuantitativa de robustez en produccion.
- Sesgos conocidos: no documentados; en robotica de imitacion es habitual que la politica herede los sesgos de las demostraciones (trayectorias, velocidades y posiciones concretas del operador).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-real10-round-joint27-50k
- Checkpoint base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
