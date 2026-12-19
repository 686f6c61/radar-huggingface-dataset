# celeste12333/smolvla_bunny

## Resumen

`celeste12333/smolvla_bunny` es un modelo de tipo vision-language-action (VLA) obtenido mediante ajuste fino de `lerobot/smolvla_base`, el modelo compacto de robotica presentado en el paper SmolVLA (arXiv:2506.01844). Lo publica el usuario `celeste12333` dentro del ecosistema LeRobot y esta especializado en una unica tarea de manipulacion: recoger un peluche (toy bunny) y colocarlo en una cesta.

El modelo consume observaciones del robot `so_follower` (estado articular de 6 dimensiones y varias camaras, incluidas dos de 256x256 y una de 480x640) y produce un vector de accion de 6 dimensiones a 30 FPS. Cuenta con 450.046.176 parametros (unos 450 millones) en pesos completos, con un tamano de repositorio de 0,9 GB en formato safetensors, lo que lo hace desplegable en hardware de consumo.

Su relevancia es practica: demuestra el flujo completo de imitacion en LeRobot (grabacion de 31 episodios y 21.476 frames, entrenamiento de 2.000 pasos con AdamW) y sirve como ejemplo reproducible de ajuste fino de un VLA para un brazo SO-101. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA); detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control por paso, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada visual y de estado; instruccion textual de tarea) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Biblioteca | lerobot |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Camaras | front, wrist (mas `empty_camera_0` de 480x640 en las entradas) |
| Entrada de estado | `observation.state`, shape (6,) |
| Salida de accion | `action`, shape (6,) |
| FPS de entrenamiento | 30 |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un VLA compacto de la familia SmolVLA, disenado para combinar percepcion visual, comprension de la instruccion de tarea y generacion de acciones de control con un coste computacional reducido. La model card no detalla el numero de capas, la dimension del codificador visual ni el mecanismo de fusion, por lo que esos datos figuran como no disponibles.

El ajuste fino se realizo con LeRobot 0.7.1 sobre el dataset `celeste12333/so101_pick_bunny_20261219_205601`, compuesto por 31 episodios, 21.476 frames a 30 FPS y la tarea "Pick up the toy bunny and place it in the basket". La configuracion de entrenamiento fue de 2.000 pasos, batch size 8, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se indica en la informacion disponible si se emplearon tecnicas de RLHF, DPO u otras fases posteriores al aprendizaje por imitacion.

## Capacidades

- Control robotico por imitacion: genera acciones de 6 dimensiones para el brazo `so_follower` a partir de estado articular y observaciones visuales.
- Percepcion multimodal: procesa varias camaras simultaneamente (dos de 256x256 y una de 480x640) junto con el estado del robot.
- Condicionamiento por tarea: acepta una instruccion textual de tarea ("Pick up the toy bunny and place it in the basket") que condiciona la politica.
- Ejecucion en bucle cerrado: pensado para rollout continuo a 30 FPS sobre el robot real.
- Integracion nativa con LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni modo de razonamiento explicito; es una politica de robotica, no un asistente conversacional.

## Casos de uso

- Recogida y deposito de objetos en un brazo SO-101: el caso directo para el que fue entrenado; se ejecuta con `lerobot-rollout` sobre el robot `so_follower` con las camaras front y wrist configuradas.
- Banco de pruebas de imitacion en LeRobot: sirve como referencia reproducible para validar instalacion, calibracion y pipeline de entrenamiento antes de abordar tareas propias.
- Prototipado de politicas VLA en hardware de consumo: al tener 450 millones de parametros y 0,9 GB de pesos, permite experimentar con un VLA real sin infraestructura de centro de datos.
- Base para ajuste fino adicional: se puede partir de `lerobot/smolvla_base` o de este checkpoint para nuevas tareas de manipulacion con el mismo robot.
- Evaluacion de robustez de politicas por imitacion: util para medir sensibilidad a posiciones de objeto, iluminacion o distracciones, aunque el propio repositorio aun no publica resultados.
- Docencia y demostraciones de robotica: ejemplo completo de dataset, configuracion de entrenamiento y despliegue en un unico repositorio.
- Integracion en laboratorios de investigacion: punto de partida para comparar SmolVLA con otras arquitecturas VLA en tareas de pick-and-place.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros y pesos safetensors de 0,9 GB, la inferencia en precision completa ronda el orden de 1-2 GB de memoria, y menos con cuantizacion.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cabe en GPU de consumo como RTX 3060/4060 o superiores, y tambien en A100/H100 si se busca margen.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es una politica de robotica y no un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; el entrenamiento y la inferencia se plantean a 30 FPS, pero no se publican cifras de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| celeste12333/smolvla_bunny | 450.046.176 | no disponible | sin evaluacion publicada | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible | no disponible | apache-2.0 (segun repositorio base) | Hugging Face |
| Otras politicas VLA (p. ej. familias tipo OpenVLA) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos verificados de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: entrenado solo para la tarea "Pick up the toy bunny and place it in the basket" con 31 episodios; no se espera generalizacion a otras tareas u objetos.
- Sin evaluacion publicada: no hay tasa de exito medida en robot real, por lo que el rendimiento en produccion es desconocido.
- Dependencia de la configuracion de camaras: los nombres y resoluciones de las camaras deben coincidir con las claves de observacion del entrenamiento (`observation.images.camera1`, `camera2`, `camera3`, `empty_camera_0`).
- Dependencia del robot: disenado para `so_follower`; otro robot requeriria reentrenamiento o recalibracion.
- Dataset pequeno: 31 episodios y 21.476 frames limitan la robustez frente a variaciones de iluminacion, posicion o distractores.
- Riesgo de sobreajuste al entorno de grabacion: no se documentan tecnicas de aumento de datos ni validacion cruzada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y el citation solicitado en la model card.
- Idiomas: no aplica como modelo de lenguaje; la instruccion textual de tarea esta en ingles.
- Sin datos de cuantizacion ni de despliegue fuera de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/celeste12333/smolvla_bunny
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/celeste12333/so101_pick_bunny_20261219_205601
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=celeste12333/so101_pick_bunny_20261219_205601
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
