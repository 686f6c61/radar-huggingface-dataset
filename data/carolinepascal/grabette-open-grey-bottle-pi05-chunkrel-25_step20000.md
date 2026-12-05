# CarolinePascal/grabette-open-grey-bottle-pi05-chunkrel-25_step20000

## Resumen

Grabette open grey bottle pi05 chunkrel-25 step20000 es un modelo de vision-lenguaje-accion (VLA) derivado de π₀.₅ (Pi05) de Physical Intelligence y adaptado a LeRobot, el framework de aprendizaje por imitacion de Hugging Face. Se trata de un fine-tuning del checkpoint base `lerobot/pi05_base` sobre un conjunto de datos propio del autor (`local/open-grey-bottle_act_graspproj_480x360`) para ejecutar una unica tarea robotica: abrir una botella gris. El resultado es una politica de control motor que consume dos vistas de camara y el estado del robot, y emite un vector de accion de 16 dimensiones.

El modelo no es un LLM ni un asistente conversacional: es una politica de robot entrenada con aprendizaje por imitacion (behavior cloning) sobre 99 episodios y 25 118 fotogramas a 30 FPS. Su relevancia es practica: demuestra el flujo completo de LeRobot para especializar un VLA preentrenado en una tarea concreta con hardware de consumo y un dataset pequeno, y sirve como referencia reproducible para quien quiera replicar el pipeline.

Con 4 143 404 816 parametros (unos 4,1 mil millones) en formato safetensors y licencia Apache 2.0, el checkpoint es usable comercialmente, aunque su utilidad queda acotada a la tarea y al robot `grabette` con los que fue entrenado. No se han publicado resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), implementacion LeRobot/OpenPI |
| Parametros totales | 4 143 404 816 (4,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje natural documentada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | grabette |
| Camaras | left_cam0, right_cam0 (3x360x480 cada una) |
| Entrada de estado | observation.state, shape (4,) |
| Salida de accion | action, shape (16,) |
| Dataset de entrenamiento | local/open-grey-bottle_act_graspproj_480x360 (99 episodios, 25 118 fotogramas, 30 FPS) |
| Tarea | "open the grey bottle" |
| Pasos de entrenamiento | 20 000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.1 |
| Tamano del repo | 489,7 GB |
| Descargas | 28 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅ de Physical Intelligence, un VLA disenado para generalizacion en entornos abiertos que evoluciona π₀. La implementacion concreta es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La politica recibe dos imagenes de camara a 360x480 y un vector de estado de 4 dimensiones, y produce un vector de accion de 16 dimensiones, tipico de un controlador de brazo robotico con pinza. No se detalla en la informacion disponible la composicion interna (backbone de vision, transformer de lenguaje, cabeza de acciones) ni el mecanismo exacto de difusion o regresion de acciones.

El entrenamiento es un fine-tuning supervisado del checkpoint `lerobot/pi05_base` sobre un dataset propio de 99 episodios y 25 118 fotogramas grabados a 30 FPS, con una unica instruccion de tarea. Se usaron 20 000 pasos con batch size 16, AdamW y learning rate 2,5e-05, semilla 1000, sobre LeRobot 0.6.1. No se documenta uso de RLHF, DPO ni tecnicas de refuerzo; es aprendizaje por imitacion puro. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset mas alla de la tarea.

## Capacidades

- Control motor de robot: genera acciones de 16 dimensiones a partir de observaciones visuales y de estado, adecuado para tareas de manipulacion con pinza.
- Percepcion visual multi-camara: procesa simultaneamente dos vistas (left_cam0 y right_cam0) a 360x480.
- Ejecucion de una tarea especifica: abrir una botella gris ("open the grey bottle").
- Aprendizaje por imitacion: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Integracion con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- Tool calling / function calling: no aplica (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): vision si; thinking mode y audio no disponibles.

## Casos de uso

- Automatizacion de una tarea de manipulacion concreta: el modelo ejecuta "abrir la botella gris" sobre el robot `grabette`; sirve como politica lista para desplegar en ese robot y esa tarea sin reentrenar.
- Base para fine-tuning de tareas similares: al partir de `lerobot/pi05_base` y estar entrenado con el pipeline de LeRobot, se puede usar como punto de partida para otras tareas de apertura o agarre con el mismo robot.
- Reproduccion de un pipeline de aprendizaje por imitacion: util para quien quiera replicar el flujo completo (grabacion, entrenamiento, rollout) con un dataset pequeno de 99 episodios.
- Docencia y formacion en robotica: ejemplo real de VLA especializado con hiperparametros documentados (20 000 pasos, batch 16, lr 2,5e-05) para explicar behavior cloning en LeRobot.
- Pruebas de integracion de hardware: sirve para validar la calibracion de camaras y del robot `grabette` antes de entrenar tareas propias.
- Benchmark interno de referencia: como linea base para comparar nuevas politicas entrenadas sobre el mismo dataset y robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota explicita de que aun no se han proporcionado resultados para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4,1 mil millones de parametros, una estimacion orientativa en fp16 seria de unos 8-9 GB de pesos, mas el coste de las activaciones y del procesamiento de dos imagenes de 360x480; en cuantizacion de 8 bits podria reducirse a unos 4-5 GB, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que funcione en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090), pero no se confirma en la informacion.
- Cabe en consumer GPU: probablemente si por tamano de parametros, pero no confirmado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion en robot, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (pi05 grabette) | 4,1 mil millones | no disponible | Abrir botella gris en robot grabette | apache-2.0 | Hugging Face, 28 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base preentrenado | no disponible en la informacion | Hugging Face |
| π₀.₅ original (Physical Intelligence) | no disponible | no disponible | VLA de generalizacion en entornos abiertos | no disponible en la informacion | OpenPI (open source) |

No se dispone de datos de rendimiento comparables (benchmarks, tasas de exito) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea ("open the grey bottle") y un unico tipo de robot (`grabette`); no generaliza a otras tareas sin reentrenamiento.
- Entrenado con solo 99 episodios y 25 118 fotogramas; la robustez ante variaciones de posicion, iluminacion o distractores no esta documentada.
- No se han publicado resultados de evaluacion; la tasa de exito real es desconocida.
- Requiere que las camaras y sus nombres coincidan exactamente con los usados en entrenamiento (left_cam0, right_cam0) y con la configuracion de 360x480.
- No es un modelo de lenguaje: no tiene capacidades conversacionales, de codigo ni de razonamiento simbolico; los campos de idiomas y contexto no aplican.
- Riesgo de sobreajuste al dataset pequeno y a las condiciones de grabacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` y la implementacion OpenPI pueden tener condiciones propias que conviene revisar.
- El repo ocupa 489,7 GB, lo que implica requisitos de almacenamiento considerables para su descarga y uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarolinePascal/grabette-open-grey-bottle-pi05-chunkrel-25_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/local/open-grey-bottle_act_graspproj_480x360
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/open-grey-bottle_act_graspproj_480x360
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
