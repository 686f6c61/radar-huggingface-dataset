# LeHak0/smolvla_chess_grasp

## Resumen

smolvla_chess_grasp es un modelo de vision-lenguaje-accion (VLA) compacto, resultado del ajuste fino del modelo base lerobot/smolvla_base sobre un dataset propio de agarre de piezas de ajedrez. Lo desarrolla el usuario LeHak0 y se publica bajo licencia Apache 2.0 a traves de la libreria LeRobot de Hugging Face. Su proposito es controlar un brazo robotico SO-101 (tipo so_follower) para ejecutar tareas de picking sobre un tablero de ajedrez, traduciendo observaciones visuales y de estado articular en comandos de accion de 6 dimensiones.

El modelo resuelve el problema de la manipulacion robotica dirigida por lenguaje en hardware de consumo: recibe tres camaras de 256x256 pixeles y un vector de estado de 6 componentes, y emite una accion de 6 componentes por paso, a 30 FPS. Con 450 millones de parametros se posiciona como una alternativa ligera frente a VLA de mayor tamano, siguiendo la filosofia de SmolVLA (paper arXiv:2506.01844) de lograr rendimiento competitivo con coste computacional reducido y despliegue en hardware asequible.

Es relevante ahora porque demuestra el flujo completo de LeRobot: grabacion de datos, entrenamiento de un policy de imitacion y publicacion en el Hub, con un caso concreto y reproducible (agarre de las 12 piezas de ajedrez). El repositorio, de 3,6 GB, contiene los pesos en safetensors y el modelo se entreno durante 20 000 pasos con batch de 64 y learning rate de 3e-05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA; policy de imitacion para robot |
| Parametros totales | 450 046 176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica por paso con observaciones de 3 camaras y estado de 6 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones de tarea en ingles: "pick up the black pawn", etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Modelo base | lerobot/smolvla_base (fine-tune) |
| Robot objetivo | so_follower (SO-101) |
| Camaras | wrist (3 vistas, 256x256, 3 canales) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Dataset de entrenamiento | LeHak0/so101_chess_grasp_skill (433 episodios, 65 543 frames, 30 FPS) |
| Pasos de entrenamiento | 20 000 |
| Batch size | 64 |
| Optimizador | AdamW |
| Learning rate | 3e-05 |
| Seed | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un VLA compacto que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, disenado para inferencia eficiente en hardware de consumo. La policy consume tres imagenes de 256x256 (observation.images.camera1, camera2 y camera3) junto con el estado articular de 6 dimensiones, y produce un vector de accion de 6 dimensiones. El ajuste fino se realizo desde lerobot/smolvla_base mediante aprendizaje por imitacion (behavior cloning) sobre el dataset so101_chess_grasp_skill.

El entrenamiento uso 20 000 pasos con batch de 64, optimizador AdamW, learning rate de 3e-05 y semilla 1000, sobre 433 episodios y 65 543 frames grabados a 30 FPS. El dataset cubre 12 tareas de agarre, una por pieza de ajedrez (peon, caballo, alfil, torre, dama y rey, en negro y blanco). No se documentan fases de RLHF ni DPO, algo coherente con un policy de imitacion robotica. No se especifican innovaciones adicionales mas alla de las propias de SmolVLA.

## Capacidades

- Generacion de acciones motoras de 6 dimensiones para un brazo SO-101 a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa tres flujos de imagen de 256x256 simultaneamente.
- Comprension de instrucciones de tarea en lenguaje natural en ingles ("pick up the black pawn", "pick up the white knight", etc.).
- Ejecucion de 12 tareas de agarre distintas sobre piezas de ajedrez.
- Control reactivo a 30 FPS, adecuado para bucles de control de robot en tiempo real.
- Despliegue en hardware de consumo segun la filosofia de SmolVLA.
- No soporta tool calling ni function calling (es un policy robotico, no un LLM conversacional).
- No soporta razonamiento multi-paso tipo agente ni modo thinking.
- No dispone de capacidades de vision general, audio ni generacion de texto libre.

## Casos de uso

- Agarre de piezas de ajedrez en un tablero fisico: el modelo ejecuta directamente las 12 tareas de picking para las que fue entrenado, usando las tres camaras para localizar la pieza y el estado articular para planificar el movimiento.
- Demostracion docente de aprendizaje por imitacion: sirve como ejemplo reproducible del flujo LeRobot (grabacion, entrenamiento, rollout) en cursos de robotica.
- Prototipado de pick-and-place con SO-101: util como punto de partida para experimentar con agarre de objetos pequenos y de geometria regular.
- Base para fine-tuning en nuevas tareas de manipulacion: al derivar de smolvla_base, puede reentrenarse con datasets propios siguiendo el comando lerobot-train documentado.
- Validacion de pipelines de datos roboticos: el dataset asociado (433 episodios, 65 543 frames) permite comprobar herramientas de visualizacion y curado de datos de LeRobot.
- Investigacion en VLA compactos: con 450 M de parametros y licencia Apache 2.0, es adecuado para estudiar el equilibrio entre tamano y rendimiento en politicas de imitacion.
- Integracion en entornos de laboratorio con hardware de consumo: al disenarse para desplegarse en equipos asequibles, encaja en setups de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta policy ("No evaluation results have been provided for this policy yet"), por lo que no existe tabla de tasas de exito por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 450 M de parametros, la huella en precision completa seria de aproximadamente 1,8 GB solo en pesos, pero no se confirma el consumo real ni la cuantizacion soportada.
- GPU recomendadas: no especificadas. SmolVLA se disena para hardware de consumo, pero la model card no detalla modelos concretos.
- Compatibilidad con GPU de consumo: probable segun la filosofia del modelo base, pero no confirmada para esta policy concreta.
- Opciones de despliegue: LeRobot (comando lerobot-rollout para ejecucion y lerobot-train para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un policy robotico.
- Latencia y throughput: el dataset se graba a 30 FPS y el control opera a esa frecuencia, pero no se publican cifras de latencia ni throughput de inferencia.
- Almacenamiento: repositorio de 3,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_chess_grasp | 450 M | no aplica (policy por paso) | Agarre de piezas de ajedrez con SO-101 | Apache 2.0 | Hugging Face (LeHak0) |
| lerobot/smolvla_base | no disponible | no aplica (policy por paso) | Base VLA general para fine-tuning | no disponible en la informacion | Hugging Face (lerobot) |
| Otros VLA de mayor tamano (p. ej. familias tipo OpenVLA) | no disponible | no aplica | Manipulacion robotica general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay tasas de exito publicadas, por lo que se desconoce la fiabilidad real de la policy en el robot.
- Especializacion estrecha: solo se entreno para 12 tareas de agarre de piezas de ajedrez; no generaliza a otros objetos ni escenarios sin reentrenamiento.
- Dependencia del hardware: requiere un robot so_follower (SO-101) y tres camaras con los nombres de observacion exactos del entrenamiento; cualquier desviacion invalida la inferencia.
- Sensibilidad a condiciones de captura: cambios de iluminacion, posicion de las piezas o calibracion del robot pueden degradar el comportamiento, aunque no se cuantifica en la model card.
- Idioma: las instrucciones de tarea estan en ingles; no se documenta soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el usuario asume el riesgo en produccion.
- Sin datos de cuantizacion ni de consumo de VRAM: planificar el despliegue requiere medir en el hardware objetivo.
- Riesgo de sobreajuste al dataset: con 433 episodios y 20 000 pasos de entrenamiento, es plausible un ajuste excesivo a las posiciones y condiciones de grabacion, aunque no se confirma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeHak0/smolvla_chess_grasp
- Dataset de entrenamiento: https://huggingface.co/datasets/LeHak0/so101_chess_grasp_skill
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=LeHak0/so101_chess_grasp_skill
