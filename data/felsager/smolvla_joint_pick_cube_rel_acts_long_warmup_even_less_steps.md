# felsager/smolvla_joint_pick_cube_rel_acts_long_warmup_even_less_steps

## Resumen

`s molvla_joint_pick_cube_rel_acts_long_warmup_even_less_steps` es un policy de robotica basado en SmolVLA (vision-language-action) publicado por el usuario felsager en Hugging Face. Se trata de un fine-tuning de `lerobot/smolvla_base`, entrenado con el framework LeRobot (version 0.6.2) sobre el dataset propio `felsager/vla_cubes_v4`, compuesto por 1000 episodios y 239.640 frames grabados a 30 FPS. El modelo resuelve una tarea concreta de manipulacion: recoger cubos de cuatro colores (azul, amarillo, verde y rojo) con un robot UR5e equipado con mano `ur5e_hand_e`.

El modelo combina observaciones visuales (tres camaras de 480x640: `top`, `wrist` y `empty_camera_0`) y un vector de estado de 10 dimensiones para producir una accion de 10 dimensiones. Con aproximadamente 450 millones de parametros y pesos en formato safetensors, el policy esta disenado para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios y desarrolladores que quieren reproducir experimentos de imitation learning sin infraestructura de gran escala.

La relevancia actual reside en que SmolVLA (paper arXiv:2506.01844) propone un modelo VLA compacto con costes computacionales reducidos y rendimiento competitivo frente a modelos VLA mucho mayores. Este repositorio concreto es un ejemplo de fine-tuning especifico de tarea, aunque no incluye resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 4.0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un modelo vision-language-action compacto de tipo transformer que consume observaciones multimodales (imagenes de camaras y estado del robot) y emite acciones continuas para el control del manipulador. La entrada se compone de `observation.state` de forma (10,), tres imagenes visuales de (3, 480, 640) correspondientes a las camaras `top`, `wrist` y `empty_camera_0`, y la salida es `action` de forma (10,). El modelo base es `lerobot/smolvla_base` y este repo representa un fine-tuning posterior.

El entrenamiento se realizo con LeRobot 0.6.2 sobre el dataset `felsager/vla_cubes_v4`: 1000 episodios, 239.640 frames a 30 FPS, con cuatro tareas de recogida de cubos por color. La configuracion fue de 30000 pasos de entrenamiento, batch size 128, optimizador AdamW, learning rate 0.001 y seed 0. No se detalla en la model card informacion sobre composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de lo indicado en el paper de referencia.

## Capacidades

- Generacion de acciones de robotica para manipulacion (pick) en un UR5e con mano `ur5e_hand_e`.
- Control guiado por lenguaje: acepta tareas textuales como "pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube." y "pick up the red cube.".
- Fusión de multiples entradas visuales (tres camaras) con estado propioceptivo de 10 dimensiones.
- Evaluacion en tiempo real mediante `lerobot-rollout` con estrategia `base`.
- Ejecucion en hardware de consumo segun la model card del metodo SmolVLA.
- No dispone de capacidades de generacion de texto libre, tool calling, agentes multi-paso, vision general ni audio; esta especializado en la tarea de robotica entrenada.

## Casos de uso

- Automatizacion de picking de cubos por color en laboratorio: el policy recibe las imagenes de las camaras `top` y `wrist` y emite la accion de 10 dimensiones para que el UR5e recoja el cubo del color indicado en el prompt.
- Reproduccion de experimentos de imitation learning: sirve como referencia para validar el pipeline LeRobot 0.6.2 con un dataset propio de 1000 episodios a 30 FPS.
- Benchmark interno de fine-tuning VLA: al partir de `lerobot/smolvla_base`, permite comparar el efecto de distintos hiperparametros (learning rate 0.001, 30000 pasos, batch 128) sobre una tarea acotada.
- Pruebas de despliegue en hardware de consumo: la naturaleza compacta del modelo permite ejecutar el policy en estaciones con GPU de gama media, sin servidores dedicados.
- Generacion de datos sinteticos o aumentados en tareas de pick: el policy puede servir de profesor o agente de recoleccion en un bucle de evaluation con `lerobot-rollout --duration=60`.
- Educacion en robotica: caso practico de extremo a extremo con grabacion de episodios (30 FPS, 239.640 frames), entrenamiento con AdamW y ejecucion en robot fisico.
- Integracion en celdas de manipulacion para tareas de clasificacion de objetos pequenos por color, con tres camaras como sensores principales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que todavia no se han proporcionado resultados de evaluacion para este policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (repo de 4.0 GB), el modelo cabe en GPUs de consumo, aunque la model card no detalla cifras concretas por cuantizacion.
- GPU recomendadas: no especificadas en la informacion disponible. La model card de SmolVLA indica que el metodo puede desplegarse en hardware de consumo.
- Cabida en GPU de consumo: si, segun la descripcion del metodo SmolVLA; sin datos de VRAM exacta publicados.
- Opciones de despliegue: LeRobot 0.6.2 mediante `lerobot-rollout` con `--strategy.type=base` y `--policy.path=felsager/smolvla_joint_pick_cube_rel_acts_long_warmup_even_less_steps`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este tipo de policy.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felsager/smolvla_joint_pick_cube_rel_acts_long_warmup_even_less_steps | 450.046.176 | no disponible | sin evaluacion publicada | apache-2.0 | Hugging Face, LeRobot |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otros policies LeRobot VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: no se dispone de datos comparativos de benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el policy puede producir acciones no validas si las condiciones visuales se alejan de las del dataset de entrenamiento.
- Especializacion muy estrecha: entrenado solo para recoger cubos de cuatro colores con un UR5e y tres camaras concretas (`top`, `wrist`, `empty_camera_0`); cualquier cambio de robot, camara o tarea probablemente invalide el comportamiento.
- Sin evaluacion publicada: la model card declara que no hay resultados de evaluacion, por lo que no existe evidencia cuantitativa de tasa de exito.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero se recomienda revisar la licencia del modelo base `lerobot/smolvla_base` y del dataset `felsager/vla_cubes_v4` antes de uso en produccion.
- Caveat para produccion: el modelo se ha publicado con 9 descargas y 0 likes; no hay evidencia de validacion por terceros. La configuracion de camaras y puertos del robot debe coincidir con los nombres de observacion usados en entrenamiento.
- No se especifican requisitos de cuantizacion ni opciones de despliegue fuera del ecosistema LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_long_warmup_even_less_steps
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Visualizar dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Entrenamiento con imitation learning: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
