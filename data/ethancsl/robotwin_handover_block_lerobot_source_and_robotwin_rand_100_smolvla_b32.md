# ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_rand_100_smolvla_b32

## Resumen

SmolVLA es un modelo de vision-lenguaje-accion (VLA) compacto desarrollado por Hugging Face, disenado para controlar robots manipuladores a partir de observaciones visuales y estado articular, produciendo comandos de accion de bajo nivel. Esta ficha concreta corresponde a un fine-tuning publicado por el usuario ethanCSL sobre el modelo base `lerobot/smolvla_base`, orientado a una tarea especifica de handover (transferencia de un bloque rojo entre brazos) en un entorno simulado tipo RoboTwin con configuracion de robot ALOHA.

El modelo tiene aproximadamente 450 millones de parametros en pesos completos, un tamano de repositorio de 0,9 GB y una licencia Apache 2.0 permisiva. Su relevancia radica en que demuestra el flujo completo de LeRobot: partir de un VLA preentrenado pequeno, ajustarlo con un dataset de demostraciones teleoperadas (110 episodios, 31.301 frames a 30 FPS) y desplegarlo en hardware de consumo, algo inviable con VLA de miles de millones de parametros.

La tarea entrenada es concreta: el brazo izquierdo coge un bloque rojo, lo entrega al brazo derecho y lo deposita sobre una almohadilla azul. El modelo consume tres camaras de 256x256 y un vector de estado de 6 dimensiones, y emite un vector de accion de 14 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), basada en transformer con codificador visual y modulo de lenguaje congelado |
| Parametros totales | 450.046.176 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA sigue el paradigma VLA: un codificador visual procesa las imagenes de camaras (en este caso tres vistas de 256x256), un modulo de lenguaje procesa la instruccion textual de la tarea y un cabezal de politica predice acciones continuas de 14 dimensiones (correspondientes a las articulaciones y pinzas de un robot ALOHA de doble brazo). El modelo base `lerobot/smolvla_base` fue preentrenado por Hugging Face y este repositorio es un fine-tuning supervisado sobre el dataset `ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_rand_100`.

El dataset de entrenamiento contiene 110 episodios y 31.301 frames a 30 FPS, con instrucciones textuales variadas (decenas de parafraseos de la misma tarea de handover), lo que aporta robustez frente a variaciones en el prompt. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO; el paper asociado (arXiv:2506.01844) describe el diseno general de SmolVLA, pero no los detalles de este fine-tuning concreto.

## Capacidades

- Generacion de acciones roboticas continuas de 14 dimensiones para un robot ALOHA de doble brazo.
- Percepcion visual multi-camara: consume tres imagenes de 256x256 (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).
- Condicionamiento por instruccion en lenguaje natural: acepta variaciones textuales de la tarea de handover.
- Control de tareas de manipulacion: agarre, transferencia entre brazos y colocacion sobre una almohadilla.
- No es un modelo de proposito general: no genera texto libre, no hace razonamiento simbolico ni tool calling.
- Soporte de agentes multi-paso: no disponible como capacidad general; la politica produce acciones paso a paso dentro del bucle de control del robot.

## Casos de uso

- **Manipulacion robotica en simulacion (RoboTwin):** el modelo se usa como politica de control en entornos simulados de doble brazo para la tarea de handover; su tamano de 450 M de parametros permite ejecutar el bucle de control a 30 FPS en una GPU de consumo.
- **Transferencia de objetos entre brazos:** escenario de ensamblaje o logistica donde un brazo coge un objeto y lo pasa al otro; el modelo aprende la coordinacion bimanual a partir de las demostraciones del dataset.
- **Investigacion en VLA de bajo coste:** sirve como punto de partida para experimentar con fine-tuning de SmolVLA en nuevas tareas sin necesidad de clusters de GPU, gracias a su tamano reducido y licencia Apache 2.0.
- **Prototipado de politicas con LeRobot:** el flujo de entrenamiento y despliegue esta integrado en la libreria LeRobot, lo que facilita reproducir el pipeline completo (dataset, entrenamiento, evaluacion) en un entorno de laboratorio.
- **Benchmarking de tecnicas de imitation learning:** el dataset de 110 episodios y la tarea bien delimitada lo convierten en un caso de prueba controlado para comparar metodos de aprendizaje por imitacion.
- **Despliegue en hardware de consumo:** al caber en GPUs consumer, permite validar politicas en estaciones de trabajo locales antes de escalar a robots reales o a entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450 M de parametros en safetensors (0,9 GB de repositorio), la inferencia en precision completa requiere del orden de 1-2 GB de VRAM, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible; el paper de SmolVLA indica que el modelo esta disenado para hardware de consumo, pero no se especifican modelos concretos en esta ficha.
- Cabe en GPU consumer: si, segun la descripcion del paper ("can be deployed on consumer-grade hardware"), aunque no se detallan cuales.
- Opciones de despliegue: LeRobot (libreria oficial de Hugging Face para entrenamiento e inferencia); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de accion robotica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA (este fine-tuning) | 450 M | no disponible | no disponible | Apache 2.0 | Hugging Face Hub |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face Hub |
| Otros VLA (p. ej. OpenVLA, pi0) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; los unicos datos confirmados son el modelo base y el tamano de pesos.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (handover de un bloque rojo entre brazos en un entorno RoboTwin/ALOHA); no generaliza a otras tareas sin reentrenamiento.
- Entrenado con 110 episodios y 31.301 frames: dataset pequeno, con riesgo de sobreajuste a las condiciones de simulacion y a las posiciones concretas de los objetos.
- Sesgos conocidos: no disponible; al ser un modelo de accion, los sesgos se manifiestan como fallos de agarre o colocacion, no como sesgos linguisticos.
- Riesgo de alucinacion: no aplica en el sentido textual, pero la politica puede generar trayectorias incorrectas o inseguras fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no disponible; las instrucciones textuales del dataset estan en ingles y son variaciones de una misma tarea.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones que conviene revisar.
- Caveat para produccion: no se han publicado metricas de exito de la tarea ni evaluaciones en robot real; validar exhaustivamente antes de cualquier despliegue fisico.

## Enlaces

- Hugging Face: https://huggingface.co/ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_rand_100_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_rand_100
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_rand_100
