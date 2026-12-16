# ethanCSL/robotwin_open_laptop_lerobot_source_10_p04_smolvla

## Resumen

`ethanCSL/robotwin_open_laptop_lerobot_source_10_p04_smolvla` es un policy de robotica basado en SmolVLA, un modelo vision-language-action (VLA) compacto disenado para control de robots manipuladores con coste computacional reducido. Lo publica el usuario ethanCSL como fine-tuning del modelo base `lerobot/smolvla_base`, entrenado con la libreria LeRobot sobre un dataset propio de 10 episodios y 2044 frames a 30 FPS para tareas de apertura y elevacion de portatiles.

El modelo consume observaciones multimodales (estado articular de 6 dimensiones y tres camaras RGB de 256x256) y produce un vector de accion de 14 dimensiones, lo que lo hace adecuado para robots bimanuales tipo ALOHA. Su relevancia radica en que SmolVLA busca llevar politicas VLA a hardware de consumo, algo poco habitual en modelos de robotica de gran escala.

Con 450 millones de parametros y pesos en safetensors, el checkpoint ocupa 0,9 GB en el Hub y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje general: es un policy especializado en una tarea concreta de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), transformer multimodal con modulo de accion |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

Especificaciones adicionales del policy:

| Parametro | Valor |
|---|---|
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | aloha (bimanual) |
| Camaras | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada de estado | observation.state, shape (6,) |
| Entradas visuales | 3 imagenes de (3, 256, 256) |
| Salida de accion | action, shape (14,) |
| Libreria | lerobot 0.6.2 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que combina un codificador visual, un backbone de lenguaje preentrenado y un modulo de prediccion de acciones. El modelo base `lerobot/smolvla_base` se describe en el paper arXiv:2506.01844 como un VLA compacto con rendimiento competitivo a coste computacional reducido, pensado para desplegarse en hardware de consumo. El checkpoint aqui descrito es un fine-tuning de ese base sobre un dataset especifico de robotica.

El entrenamiento se realizo con LeRobot 0.6.2 durante 20000 pasos, con batch size 8, optimizador AdamW, learning rate 0.0001 y semilla 1000. El dataset `ethanCSL/robotwin_open_laptop_lerobot_source_10_p04` contiene 10 episodios y 2044 frames a 30 FPS, con tareas de apertura y elevacion de portatiles (instrucciones como "Fully open the the medium foldable silver laptop." o "Raise the black laptop with visible hinge lid with the right arm."). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ya que se trata de aprendizaje por imitacion supervisado sobre demostraciones.

## Capacidades

- Generacion de acciones de control para robots bimanuales tipo ALOHA a partir de observaciones visuales y de estado.
- Condicionamiento por instruccion en lenguaje natural en ingles (task prompts).
- Procesamiento de tres flujos visuales simultaneos (camara superior y dos camaras de muneca) a 256x256.
- Prediccion de vectores de accion de 14 dimensiones compatibles con el espacio de accion de ALOHA.
- Aprendizaje por imitacion: reproduce comportamientos demostrados en el dataset de entrenamiento.
- No dispone de modo de razonamiento explicito, tool calling, function calling ni capacidades de agente multi-paso.
- No dispone de capacidades de vision general (VQA, descripcion de imagenes) fuera del bucle de control.
- Capacidades multilingues: no disponibles; las instrucciones del dataset estan en ingles.

## Casos de uso

- Apertura automatizada de portatiles en lineas de montaje o entornos de prueba: el policy puede ejecutar la tarea "Fully open the the medium foldable silver laptop." sobre un robot ALOHA con las tres camaras configuradas, sustituyendo a un operario en tareas repetitivas de manipulacion.
- Elevacion de objetos con brazo izquierdo o derecho: las instrucciones del dataset incluyen "Raise the medium-sized silver laptop using the left arm." y "Lift the rectangular laptop with hinge open with the right arm.", lo que permite entrenar y desplegar politicas asimetricas por brazo.
- Investigacion en aprendizaje por imitacion: el checkpoint sirve como punto de partida para experimentos de fine-tuning con LeRobot sobre nuevos datasets de manipulacion, comparando el efecto de distintos hiperparametros o tamanos de dataset.
- Prototipado rapido de politicas VLA en hardware de consumo: con 450 millones de parametros y 0,9 GB de pesos, el modelo puede ejecutarse en GPUs de gama media, lo que facilita ciclos de iteracion cortos en laboratorio.
- Benchmarking de pipelines de robotica: al estar entrenado sobre un dataset pequeno y bien documentado (10 episodios, 2044 frames), es util como referencia para medir latencia, throughput y tasa de exito de un stack LeRobot completo.
- Educacion y formacion en robotica: el flujo `lerobot-rollout` con `--strategy.type=base` permite demostrar en aula como un policy VLA controla un robot real a partir de instrucciones en lenguaje natural.
- Evaluacion de generalizacion a variaciones de objeto: las diez instrucciones del dataset cubren portatiles de distintos colores y tamanos (silver, black, Toshiba), lo que permite estudiar la robustez del policy ante variaciones de apariencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia (comentada) y no reporta tasas de exito en tareas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (0,9 GB), la inferencia en precision completa requiere aproximadamente 1-2 GB de VRAM, y en cuantizacion de 8 o 4 bits podria reducirse por debajo de 1 GB.
- GPU recomendadas: no especificadas en la informacion; por tamano, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y con GPUs de datacenter como A100 o H100 si se requiere mayor throughput.
- Cabe en GPU de consumo: si, dado el tamano de 450 millones de parametros.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), y en general el ecosistema LeRobot 0.6.2; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un policy de robotica.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del numero de camaras y de la frecuencia de control del robot (el dataset se grabo a 30 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ethanCSL/robotwin_open_laptop_lerobot_source_10_p04_smolvla | 450.046.176 | no disponible | no disponible | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible (modelo base) | apache-2.0 (segun repo base) | Hugging Face |
| Otros policies VLA de robotica (p. ej. OpenVLA, pi0) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye datos de otros policies VLA comparables. No se dispone de cifras de rendimiento para ninguno de ellos en este contexto.

## Limitaciones y advertencias

- Entrenado sobre un dataset muy pequeno (10 episodios, 2044 frames), por lo que la generalizacion a objetos, posiciones o condiciones de iluminacion no vistas es limitada.
- El policy esta especializado en tareas de apertura y elevacion de portatiles; no es un modelo de proposito general y no debe esperarse que resuelva otras tareas de manipulacion.
- Las instrucciones de tarea estan en ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion en el sentido de acciones incorrectas o inseguras: como todo policy de imitacion, puede producir trayectorias fuera de distribucion ante entradas anomalas.
- Requiere que los nombres y la configuracion de las camaras coincidan exactamente con las claves de observacion del entrenamiento (`cam_high`, `cam_left_wrist`, `cam_right_wrist`); un desajuste invalida la inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones que conviene revisar.
- No se han publicado evaluaciones en robot real, por lo que la tasa de exito en produccion es desconocida.
- El modelo no incluye mecanismos de seguridad; en entornos reales debe combinarse con limites de par, paradas de emergencia y supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/ethanCSL/robotwin_open_laptop_lerobot_source_10_p04_smolvla
- Dataset: https://huggingface.co/datasets/ethanCSL/robotwin_open_laptop_lerobot_source_10_p04
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_open_laptop_lerobot_source_10_p04
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
