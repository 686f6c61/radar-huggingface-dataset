# felsager/smolvla_joint_pick_cube_rel_acts_long_warmup

## Resumen
`felsager/smolvla_joint_pick_cube_rel_acts_long_warmup` es un policy de robotica (vision-language-action) obtenido mediante fine-tuning supervisado de `lerobot/smolvla_base`, la base compacta presentada en el paper SmolVLA (arXiv:2506.01844). Lo ha publicado el usuario `felsager` en el Hub de Hugging Face con la libreria LeRobot y la licencia Apache 2.0. El modelo aprende una tarea concreta de manipulacion: recoger un cubo de color (azul, amarillo, verde o rojo) con un brazo `ur5e_hand_e` equipado con dos camaras (`top` y `wrist`, 480x640 a 30 FPS).

El modelo recibe el estado conjunto `observation.state` (10 dimensiones) mas tres imagenes (las dos camaras reales y una tercera `empty_camera_0`), y devuelve un vector de accion de 10 dimensiones. Tiene unos 450 millones de parametros segun los metadatos del Hub y el repo ocupa 10,6 GB en safetensors. Se entreno con 80.000 pasos a batch 256 sobre el dataset `felsager/vla_cubes_v4` (1000 episodios, 239.640 frames). Es relevante porque demuestra como un VLA pequeno se puede ajustar a hardware de consumo y a un brazo industrial asequible con datos de imitacion modestos, sin necesidad de modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); no se detalla en la model card (tipo transformer segun el paper base) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de policy robotica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

Datos adicionales del repo: tamano 10,6 GB, robot `ur5e_hand_e`, camaras `top` y `wrist`, pipeline `robotics`.

## Arquitectura y entrenamiento
El modelo hereda la arquitectura SmolVLA descrita en arXiv:2506.01844: un VLA compacto disenado para ejecutarse en hardware de consumo, con un backend de vision-lenguaje pequeno y un cabezal de acciones que mapea observaciones (imagenes y estado) a comandos motores continuos. En este checkpoint especifico, la entrada combina las imagenes `observation.images.top`, `observation.images.wrist` y `observation.images.empty_camera_0` (3x480x640 cada una) con el vector de estado de 10 dims, y la salida es un vector de accion de 10 dims por paso.

El fine-tuning se realizo con LeRobot 0.6.2, 80.000 pasos, batch 256, optimizador AdamW, learning rate 1e-3 y semilla 0, sobre 1.000 episodios / 239.640 frames a 30 FPS con cuatro tareas de picking por color. El sufijo `rel_acts_long_warmup` sugiere acciones relativas y un calentamiento prolongado del entrenamiento, aunque la model card no documenta explicitamente esos detalles. No se indica si hubo RLHF/DPO; en este tipo de policy de imitacion no es lo habitual.

## Capacidades
- Control de robot para tareas de picking: agarra un cubo y lo levanta segun la instruccion textual ("pick up the blue/yellow/green/red cube.").
- Consumo de multiples vistas: fusiona las imagenes de las camaras `top` y `wrist` (mas una tercera vista `empty_camera_0`) para estimar la posicion del objeto.
- Salida de acciones continuas de 10 dimensiones, adecuada para el brazo `ur5e_hand_e` con mano/efector final.
- Condicionamiento por tarea mediante prompt en lenguaje natural (`--task`), aunque el vocabulario efectivo en este checkpoint se limita a los cuatro colores de la tarea.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un policy estrictamente de bajo nivel.
- No dispone de capacidades de vision general, texto libre ni audio fuera del contexto de la tarea.

## Casos de uso
- Automatizacion de picking por color en lineas de montaje: el modelo puede ejecutar directamente la tarea "pick up the blue cube" en un UR5e con las camaras calibradas, usando `lerobot-rollout` para lanzar el episodio.
- Clasificacion y separacion de piezas en celdas de laboratorio: como accion condicionada por texto, se puede invocar con distintas instrucciones de color para segregar una bandeja de cubos.
- Demostracion de extremo a extremo de un flujo de imitation learning: sirve como policy de referencia que se puede copiar y reentrenar con datos propios usando `lerobot-train` y `lerobot/smolvla_base`.
- Prototipado de politicas en hardware de consumo: con 450M de parametros es viable ejecutarlo en una GPU de gama media (RTX 3090/4090) junto con el controlador del robot, sin un servidor dedicado.
- Benchmark interno de datos: permite comparar rapidamente un dataset nuevo (`vla_cubes_v4` versus otro) midiendo si el policy replica picking correctamente antes de escalar a tareas mas complejas.
- Investigacion sobre acciones relativas y warmup largo: el checkpoint (`rel_acts_long_warmup`) es util como punto de partida para estudiar si representaciones relativas de accion mejoran la generalizacion en brazos de 6-7 DOF.
- Integracion en pipelines de evaluacion fisica: puede cargarse desde un job CI/pre-renderizado que ejecute trayectorias cortas (60 s) con `--strategy.type=base` para verificar que la inferencia produce acciones validas antes de llevar el modelo a produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No hay tasas de exito, ni metricas de tarea, ni comparativas publicadas para este checkpoint.

## Requisitos de hardware
- VRAM estimada: con ~450M de parametros en punto flotante de 16 bits se necesita aproximadamente 1 GB solo de pesos, mas activaciones y buffers de vision (tres imagenes 480x640 en cada paso); se espera un uso de entre 2 y 4 GB en inferencia. No hay datos oficiales de VRAM publicados por el autor.
- GPU recomendadas: ninguna indicada por el autor. Por tamano y por el enfasis del paper SmolVLA en "consumer-grade hardware", deberia ejecutarse en RTX 3090, RTX 4090, L40S o cualquier GPU con 8-16 GB; tambien en datacenter (A100, H100) si ya forma parte de la infraestructura robotica.
- Compatibilidad con consumer GPU: si, por tamano (450M) cabe en GPUs de gama media (RTX 3060 12 GB, RTX 4070 12 GB). No se ha verificado el benchmark real en estas tarjetas.
- Despliegue: la via documentada es LeRobot (`lerobot-rollout`); tambien se puede integrar via `lerobot-train` para reentrenamiento. vLLM, llama.cpp, Ollama o TGI no son aplicables porque no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles. Dependeran del controlador, del paso de control del robot y de la GPU; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `felsager/smolvla_joint_pick_cube_rel_acts_long_warmup` | 450M | no aplica | sin evaluacion en la model card | Apache 2.0 | Hugging Face (10 descargas) |
| `lerobot/smolvla_base` | ~450M (modelo base de este checkpoint) | no aplica | resultados de policy base en el paper SmolVLA | Apache 2.0 | Hugging Face |
| `felsager/smolvla_*` (otros checkpoints del mismo autor) | ~450M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| `lerobot/pi0` (policy de referencia LeRobot) | mayor (no disponible en esta ficha) | no aplica | no disponible en esta informacion | no disponible | Hugging Face |

No hay tablas publicadas de comparacion cuantitativa entre estos policies en la informacion disponible; la unica referencia comun es el paper SmolVLA (arXiv:2506.01844) frente a su base `smolvla_base`.

## Limitaciones y advertencias
- No se ha publicado evaluacion en robot real: no hay tasas de exito verificadas ni condiciones de prueba (posiciones de objeto, iluminacion, distractores).
- El dominio efectivo se limita a cuatro instrucciones ("pick up the {blue, yellow, green, red} cube") y a un brazo `ur5e_hand_e` con su configuracion de camaras; fuera de ese dominio las acciones seran impredecibles.
- Depende fuertemente de la calibracion de las camaras y del mapeo de nombres de observacion (`top`, `wrist`, `empty_camera_0`); un fallo de nombre o de resolucion rompe la inferencia.
- El tercer canal de imagen `empty_camera_0` sugiere que el entrenamiento incluia una camara virtual o sin uso real; usarlo en produccion con datos distintos puede introducir ruido.
- Hay riesgo de comportamientos seguros pero inutiles (accion nula) o de movimientos erraticos ante objetos fuera de distribucion, algo tipico en policies de imitacion sin capa de seguridad adicional.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad de seguridad fisica al ejecutar el modelo sobre un robot real.
- No hay garantia de soporte en otros brazos (por ejemplo Franka, xArm) sin reentrenamiento o re-mapeo de observaciones/acciones.

## Enlaces
- Repositorio Hugging Face del modelo: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_long_warmup
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion completa de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
