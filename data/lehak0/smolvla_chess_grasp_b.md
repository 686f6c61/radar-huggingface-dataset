# LeHak0/smolvla_chess_grasp_b

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y estado propioceptivo. Este repositorio concreto, `LeHak0/smolvla_chess_grasp_b`, es un fine-tuning del modelo base `lerobot/smolvla_base` para una tarea muy especifica: el agarre de piezas de ajedrez con un robot SO-101 (variante `so_follower`), entrenado sobre el dataset `LeHak0/so101_chess_grasp_skill`.

El modelo consume tres imagenes RGB de 256x256 (camaras configuradas en el dataset, con la camara de muneca como principal) y un vector de estado de 6 dimensiones, y produce acciones de 6 dimensiones a 30 FPS. Con 450 millones de parametros, esta pensado para inferencia en hardware de consumo y despliegue de bajo coste, lo que lo hace relevante para laboratorios y aficionados que quieren reproducir politicas de imitacion sin infraestructura de datacenter.

Este checkpoint es un artefacto de investigacion y aprendizaje (8 descargas, 1 like en el momento de la ficha), sin resultados de evaluacion publicados. Su interes no esta en la generalidad sino en servir como ejemplo reproducible del flujo LeRobot: grabar demostraciones, fine-tunear SmolVLA y ejecutar la politica con `lerobot-rollout`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA; transformer multimodal con codificador visual y cabecera de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de imitacion; ventana de observacion definida por el dataset, no por contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de robotica; las instrucciones de tarea son en ingles: "pick up the black pawn", etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1.8 GB |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower (SO-101) |
| Camaras | wrist (camara de muneca) y hasta tres entradas visuales de 3x256x256 |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Frecuencia de control | 30 FPS (segun el dataset de entrenamiento) |
| Libreria | lerobot 0.6.2 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual (procesa las imagenes de 256x256) con un modelo de lenguaje pequeno y una cabecera de politica que mapea la representacion multimodal a acciones continuas de 6 grados de libertad. El modelo base `lerobot/smolvla_base` se preentrena de forma general y despues se fine-tunea por imitacion sobre datasets de robot especificos. En este caso, el fine-tuning parte del base y se entrena sobre 433 episodios y 65.543 frames a 30 FPS del dataset `so101_chess_grasp_skill`, que contiene 12 tareas de agarre de piezas de ajedrez (peon, caballo, alfil, torre, reina y rey, en blanco y negro).

La configuracion de entrenamiento registrada en la model card es: 10.000 pasos, batch de 64, optimizador AdamW, learning rate 3e-5, semilla 1000 y LeRobot 0.6.2. No se documenta el numero de tokens de entrenamiento (no aplica en el sentido de LLM), la composicion del dataset mas alla de las 12 tareas, ni si hubo RLHF/DPO (no procede en politicas de imitacion). La innovacion tecnica relevante es la propia propuesta de SmolVLA: conseguir comportamiento VLA competitivo con un modelo de ~450M de parametros desplegable en hardware de consumo, descrito en el paper arXiv:2506.01844.

## Capacidades

- Control de robot manipulador SO-101 (`so_follower`) mediante imitacion visual: genera acciones de 6 dimensiones a partir de imagenes y estado.
- Percepcion visual multi-camara: acepta hasta tres entradas de imagen de 3x256x256 (la configuracion entrenada usa la camara de muneca).
- Ejecucion condicionada por instruccion de tarea en lenguaje natural: 12 tareas de agarre de piezas de ajedrez ("pick up the black pawn", "pick up the white king", etc.).
- Politica de imitacion end-to-end: no requiere planificacion simbolica ni deteccion de objetos separada.
- Despliegue en hardware de consumo: tamano de 450M de parametros y pesos en safetensors de 1.8 GB.
- Integracion con el ecosistema LeRobot: entrenamiento con `lerobot-train` y ejecucion con `lerobot-rollout`.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento: es una politica de robotica, no un LLM de proposito general.

## Casos de uso

- Demostracion reproducible de imitacion visual: ejecutar `lerobot-rollout` con `--policy.path=LeHak0/smolvla_chess_grasp_b` y `--task="pick up the black pawn"` sobre un SO-101 para validar el pipeline completo de LeRobot en un entorno de laboratorio o aula.
- Benchmark interno de agarre de precision: usar las 12 tareas de piezas de ajedrez como suite de evaluacion de agarre fino, comparando tasas de exito entre checkpoints o configuraciones de camaras.
- Base para fine-tuning de tareas de agarre: partir de este checkpoint (o del base) y reentrenar con `lerobot-train` sobre un dataset propio de objetos pequenos, reutilizando la configuracion de 10.000 pasos y batch 64.
- Prototipado de robotica de bajo coste: desplegar una politica VLA de 450M de parametros en una estacion con GPU de consumo para experimentar con manipulacion sin presupuesto de datacenter.
- Investigacion en generalizacion de politicas: evaluar como se comporta el modelo ante cambios de posicion de las piezas, iluminacion o distractores, dado que la model card no reporta evaluacion.
- Educacion en vision-lenguaje-accion: ilustrar el flujo completo (grabacion de datos, visualizacion con el Space de LeRobot, entrenamiento y rollout) con un caso concreto y acotado como el ajedrez.
- Recoleccion de datos asistida: usar el modelo como politica inicial para generar trayectorias y ampliar el dataset `so101_chess_grasp_skill` con nuevas demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No hay tasas de exito por tarea, ni comparaciones con otros checkpoints, ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450M de parametros en safetensors (1.8 GB) la huella de pesos es de aproximadamente 1,8 GB en fp32/bf16 segun el checkpoint, mas el coste de las tres imagenes de 256x256 y del codificador visual. Una GPU con 8 GB o mas deberia ser suficiente en la mayoria de configuraciones, aunque no se documenta.
- GPU recomendadas: no disponible en la model card. Por tamano, una RTX 3060/4060 o superior es un punto de partida razonable para inferencia; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, por el tamano de parametros (450M) y del repo (1,8 GB), aunque la model card no lo confirma con mediciones.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` o grabando episodios), y entrenamiento con `lerobot-train --policy.path=lerobot/smolvla_base`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de robotica.
- Latencia y throughput: no disponibles. El control se ejecuta a 30 FPS segun el dataset, pero no se reporta latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeHak0/smolvla_chess_grasp_b | 450M | VLA fine-tuned para SO-101 | 3 camaras 256x256, accion (6,), 30 FPS | apache-2.0 | Hugging Face (8 descargas) |
| lerobot/smolvla_base | no disponible (modelo base SmolVLA) | VLA base preentrenado | no disponible | apache-2.0 (segun repo base) | Hugging Face |
| Otros checkpoints LeRobot de la misma familia | variable | Politicas de imitacion | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin evaluacion publicada: no hay tasas de exito ni validacion en robot real; no debe asumirse que la politica funciona fuera del entorno de grabacion.
- Altamente especifico: entrenado solo para 12 tareas de agarre de piezas de ajedrez con un SO-101 y una camara de muneca; no generaliza a otros objetos, robots ni tareas sin reentrenamiento.
- Sensible al entorno: cambios de iluminacion, posicion de las piezas, fondo o calibracion de camaras pueden degradar el comportamiento; la model card no documenta robustez.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento (`observation.images.camera1/2/3`), lo que limita la portabilidad.
- Sesgos: no documentados; al ser un dataset pequeno (433 episodios) de una sola configuracion fisica, el modelo hereda los sesgos de posicion y apariencia de esas demostraciones.
- Riesgo de alucinacion en el sentido de acciones incorrectas: al ser una politica generativa de acciones, puede producir movimientos no validos fisicamente; requiere limites de seguridad y parada de emergencia en el robot.
- Licencia apache-2.0: permite uso comercial y modificacion con atribucion; no obstante, el uso en produccion exige validacion propia porque no hay garantias de rendimiento.
- Idiomas: las instrucciones de tarea estan en ingles; no se documenta soporte multilingue.
- Artefacto de investigacion: 8 descargas y 1 like indican baja validacion comunitaria; conviene tratar el checkpoint como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeHak0/smolvla_chess_grasp_b
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/LeHak0/so101_chess_grasp_skill
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=LeHak0/so101_chess_grasp_skill
