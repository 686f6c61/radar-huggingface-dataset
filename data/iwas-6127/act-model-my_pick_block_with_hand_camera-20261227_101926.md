# Iwas-6127/act-model-my_pick_block_with_hand_camera-20261227_101926

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion publicado en 2023 (arXiv:2304.13705) que predice secuencias cortas de acciones (action chunks) en lugar de un paso individual, lo que reduce el sesgo de composicion y mejora la tasa de exito en tareas de manipulacion. Esta ficha corresponde a una politica concreta entrenada con LeRobot 0.6.2 por el usuario Iwas-6127 sobre un robot `so_follower` con una unica camara de mano (`handcamera`).

El modelo resuelve una tarea muy acotada: recoger bloques de color ("My pick task for color blocks with only hand camera"). Se entreno durante 20.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-05 sobre un dataset de 30 episodios y 6.750 fotogramas a 15 FPS. Con 51.668.614 parametros y un repositorio de 0,2 GB en formato safetensors, es un modelo pequeno orientado a inferencia en tiempo real en hardware de robotica de bajo coste.

Su relevancia es practica: ejemplifica el flujo completo de LeRobot (grabacion de datos, entrenamiento de politica ACT, publicacion en el Hub y despliegue con `lerobot-rollout`) y sirve como referencia reproducible para quien quiera entrenar su propia politica de picking con una sola camara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de accion |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica de control basada en observaciones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precision completa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer de imitacion que, a partir de una observacion (estado del robot y una imagen de camara), predice un chunk de multiples acciones futuras en lugar de una sola accion. Esta formulacion mitiga el problema de la prediccion de acciones individuales, donde pequenos errores se acumulan paso a paso. En esta politica concreta las entradas son `observation.state` con forma (6,) y la imagen `observation.images.handcamera` con forma (3, 480, 640); la salida es `action` con forma (6,), correspondiente a los grados de libertad del robot `so_follower`.

El entrenamiento se realizo con LeRobot 0.6.2 sobre el dataset `Iwas-6127/my_pick_block_with_hand_camera_20261227_094904`: 30 episodios, 6.750 fotogramas a 15 FPS y la tarea "My pick task for color blocks with only hand camera". La configuracion fue de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni tecnicas adicionales de refuerzo; el metodo es puramente de aprendizaje por imitacion a partir de datos de teleoperacion.

## Capacidades

- Generacion de comandos de accion de 6 dimensiones para el robot `so_follower` a partir de la observacion actual.
- Control de manipulacion con una unica camara de mano (`handcamera`, 480x640 en RGB) y el vector de estado del robot.
- Prediccion de chunks de accion, que reduce la frecuencia efectiva de inferencia necesaria para el control.
- Aprendizaje por imitacion a partir de datos de teleoperacion; la politica queda especializada en la tarea de picking de bloques de color.
- Integracion nativa con LeRobot: carga y ejecucion mediante `lerobot-rollout` y reentrenamiento con `lerobot-train`.
- No soporta tool calling, agentes multi-paso, razonamiento simbolico, matematicas, vision general ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Picking de bloques de color en blanda de laboratorio: la politica ejecuta la tarea para la que fue entrenada sobre `so_follower` con el vector de estado y la imagen de la camara de mano; es util como base reproducible para comparar tecnicas de imitacion.
- Punto de partida para fine-tuning en una tarea propia: reentrenando con `lerobot-train --policy.type=act` sobre un dataset nuevo se obtiene una politica equivalente adaptada a objetos o condiciones distintas.
- Recogida con robots SO-100/SO-101 de bajo coste: el modelo cabe en el formato safetensors de 0,2 GB y puede ejecutarse en el ordenador que acompana al brazo sin GPU de datacenter.
- Prototipado de controlled de verdadera around the hand-camera: sirve para validar si una unica camara en la muneca es suficiente para una tarea de agarre y, si no, decidir donde anadir vision.
- Validacion del pipeline LeRobot de extremo a extremo: desde la grabacion de 30 episodios hasta el despliegue con `lerobot-rollout --duration=60`, util para formar equipos en el flujo de trabajo.
- Benchmark interno de tasas de exito en picking: reproducible en 20.000 pasos y semilla fija (1000), sirviendo como linea base antes de probar variantes de arquitectura o datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion sobre robot real; la seccion de evaluacion esta vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 51,7 millones de parametros y pesos en safetensors (repositorio de 0,2 GB), la huella en memoria es reducida; en el orden de unos cientos de MB incluyendo el activations de la imagen 480x640, pero no se ha publicado una medicion oficial.
- GPU recomendadas: no disponibles en la documentacion. La guia de entrenamiento de LeRobot usa `--policy.device=cuda`; para inferencia de una politica de este tamano una GPU consumer es suficiente.
- Cabe en GPU consumer: si, por el tamano de parametros (51,7 M) y el peso del repositorio (0,2 GB); no se especifica un modelo concreto.
- Opciones de despliegue: LeRobot con `lerobot-rollout` (estrategia `base`) y `lerobot-train` para reentrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de robotica.
- Latencia y throughput estimados: no disponibles. La frecuencia de los datos de entrenamiento es de 15 FPS y la camara del comando de rollout se configura a 30 FPS, pero no se reportan latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (esta politica, Iwas-6127) | 51.668.614 | no aplica | sin evaluacion publicada | apache-2.0 | Hugging Face Hub, libreria LeRobot |
| ACT original (arXiv:2304.13705) | no disponible en la informacion | no aplica | tasas de exito altas en el paper, sin cifras disponibles aqui | no disponible | paper en arXiv |
| Alternativas de imitacion en LeRobot (p. ej. diffusion policy, pi0) | no disponible | no aplica | no disponible | no disponible | LeRobot |

No se dispone de datos suficientes en la informacion proporcionada para hacer una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en la tarea "My pick task for color blocks with only hand camera"; fuera de ese dominio no se garantiza ningun comportamiento.
- Sin resultados de evaluacion en robot real: no hay tasa de exito medida, por lo que no debe asumirse un rendimiento en produccion.
- Depende de la camara de mano y del vector de estado de 6 dimensiones del `so_follower`; cambiar la camara, la resolucion o el robot invalida la politica.
- Dataset pequeno (30 episodios, 6.750 fotogramas, 15 FPS), lo que limita la generalizacion a variaciones de posicion, iluminacion, objetos o distractores.
- Riesgo de alucinacion no aplica como en modelos de lenguaje, pero si existe el riesgo de acciones erroneas o inseguras derivadas de la imitacion de datos imperfectos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento enlazado.
- El aviso de la model card sobre la evaluacion vacia es un caveat importante: antes de usar en produccion hay que ejecutar trials reales y medir la tasa de exito.
- No es un modelo de lenguaje: no tiene capacidades de conversacion, codigo, matematicas, tool calling ni multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iwas-6127/act-model-my_pick_block_with_hand_camera-20261227_101926
- Dataset de entrenamiento: https://huggingface.co/datasets/Iwas-6127/my_pick_block_with_hand_camera_20261227_094904
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Iwas-6127/my_pick_block_with_hand_camera_20261227_094904
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de aprendizaje por imitacion: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
