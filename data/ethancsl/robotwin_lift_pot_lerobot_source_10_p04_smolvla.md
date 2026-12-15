# ethanCSL/robotwin_lift_pot_lerobot_source_10_p04_smolvla

## Resumen

`ethanCSL/robotwin_lift_pot_lerobot_source_10_p04_smolvla` es un modelo de politica vision-lenguaje-accion (VLA) para robotica, obtenido mediante ajuste fino del modelo base `lerobot/smolvla_base` con la libreria LeRobot. Lo publica el usuario `ethanCSL` y esta especializado en una unica tarea de manipulacion bimanual: levantar y sostener una olla de cocina metalica gris con ambas manos en un robot de tipo `aloha`.

SmolVLA es una arquitectura VLA compacta disenada para reducir el coste computacional y poder desplegarse en hardware de consumo, segun el paper asociado (arXiv:2506.01844). Este checkpoint concreto tiene 450.046.176 parametros, ocupa 0,9 GB en el repositorio y consume tres imagenes de camara de 256x256 junto con un vector de estado de 6 dimensiones para producir una accion de 14 dimensiones.

Su relevancia es acotada: no es un modelo de proposito general, sino un ejemplo reproducible de ajuste fino de SmolVLA sobre un dataset muy pequeno (10 episodios, 1102 frames a 30 FPS) para una tarea especifica. Resulta util como referencia de flujo de trabajo con LeRobot y para evaluar la viabilidad de politicas VLA ligeras en robotica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) SmolVLA, segun arXiv:2506.01844 |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como modelo de lenguaje; consume observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | aloha |
| Camaras | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada de estado | observation.state, shape (6,) |
| Entrada visual | observation.images.camera1/2/3, shape (3, 256, 256) |
| Salida | action, shape (14,) |
| Tamano del repositorio | 0,9 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, un modelo VLA compacto que combina un codificador visual, un componente de lenguaje y un modulo de decodificacion de acciones. La model card no detalla la arquitectura interna mas alla de remitir al paper arXiv:2506.01844 y a la documentacion de LeRobot; no se especifican el numero de capas, la dimension oculta ni el mecanismo de fusion entre modalidades.

El entrenamiento se realizo con LeRobot 0.6.2 sobre el dataset `ethanCSL/robotwin_lift_pot_lerobot_source_10_p04`, compuesto por 10 episodios y 1102 frames a 30 FPS. La configuracion registrada es de 20000 pasos, batch size 8, optimizador AdamW, learning rate 0,0001 y semilla 1000. Las tareas del dataset son diez variantes textuales de la misma instruccion de levantar una olla de cocina metalica gris con ambas manos, lo que indica un ajuste fino de imitacion supervisada sobre una unica habilidad. No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo.

## Capacidades

- Generacion de acciones de robot a partir de observaciones multimodales: estado articular de 6 dimensiones y tres imagenes RGB de 256x256.
- Control bimanual: la salida de accion tiene 14 dimensiones, coherente con un robot `aloha` de dos brazos.
- Condicionamiento por instruccion en lenguaje natural: acepta una cadena de tarea (`--task`) entre las diez variantes vistas en el dataset.
- Ejecucion de politicas de imitacion en bucle cerrado mediante `lerobot-rollout`.
- Ajuste fino adicional con `lerobot-train` partiendo del modelo base o de este checkpoint.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generacion de texto libre, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Recogida de objetos domesticos en robot bimanual: el modelo ejecuta la secuencia de aproximacion, agarre y elevacion de una olla metalica usando las tres camaras como entrada y devolviendo las 14 componentes de accion a 30 FPS.
- Banco de pruebas de LeRobot: sirve para validar la instalacion, la calibracion de camaras y el pipeline `lerobot-rollout` antes de entrenar politicas propias, ya que el checkpoint es ligero (0,9 GB) y la configuracion de inferencia esta documentada.
- Punto de partida para ajuste fino en tareas de pick-and-place: al estar especializado en una tarea de agarre y elevacion, puede reentrenarse con `lerobot-train` sobre datasets propios de manipulacion similar.
- Evaluacion de politicas VLA en hardware de consumo: con 450 millones de parametros y pesos safetensors de 0,9 GB, es viable medir latencia y tasa de exito en GPU de gama media sin infraestructura de datacenter.
- Investigacion sobre imitacion con datos escasos: el dataset de 10 episodios y 1102 frames permite estudiar el comportamiento de SmolVLA en regimen de muy pocas demostraciones.
- Generacion de datos sinteticos o aumento de dataset: las trayectorias ejecutadas por la politica pueden registrarse con las estrategias de rollout de LeRobot para ampliar el conjunto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de evaluacion de la model card aparece sin rellenar y no incluye tabla de tareas, ensayos ni tasas de exito en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (0,9 GB en el repositorio), la inferencia en precision completa requiere del orden de 2 a 3 GB de VRAM contando activaciones y buffers de imagen, estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles en la documentacion; el paper de SmolVLA indica que el modelo esta pensado para hardware de consumo.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas con 4 GB o mas de VRAM, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path`, y entrenamiento con `lerobot-train --policy.device=cuda`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles. La frecuencia del dataset es de 30 FPS, pero no se publica la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ethanCSL/robotwin_lift_pot_lerobot_source_10_p04_smolvla | 450.046.176 | 3 imagenes 256x256 + estado (6,) | Levantar olla con robot aloha | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| lerobot/smolvla_base | no disponible | no disponible | Base VLA generalista para ajuste fino | no disponible en la informacion | Hugging Face |
| Otros checkpoints SmolVLA ajustados por tarea | no disponible | no disponible | Tareas especificas de manipulacion | variable | Hugging Face |

La comparativa se limita al modelo base y a otros ajustes de la misma familia, porque la informacion proporcionada no incluye datos de alternativas como OpenVLA, pi0 o RT-2. No hay cifras de rendimiento comparables.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo se ha entrenado para diez variantes textuales de una unica tarea (levantar una olla metalica gris). Fuera de ese dominio no hay garantia de comportamiento util.
- Dataset minimo: 10 episodios y 1102 frames son insuficientes para generalizar a variaciones de iluminacion, posicion de la olla, tipo de objeto o configuracion de robot.
- Dependencia del hardware: las acciones de 14 dimensiones y el estado de 6 dimensiones estan ligados a la morfologia `aloha`; no son transferibles sin reentrenamiento.
- Dependencia de las camaras: los nombres y la calibracion de `cam_high`, `cam_left_wrist` y `cam_right_wrist` deben coincidir con los usados en el entrenamiento.
- Riesgo de alucinacion en el sentido de acciones no validas: al ser una politica de imitacion sin verificacion de seguridad, puede generar trayectorias erroneas o inseguras cerca de personas u objetos fragiles.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que no se puede recomendar su uso en produccion sin validacion propia.
- Sesgos: no disponibles; no se documenta analisis de sesgo ni de robustez.
- Licencia apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Sin soporte multilingue documentado: las instrucciones de tarea estan en ingles y no se ha verificado el comportamiento con instrucciones en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_lift_pot_lerobot_source_10_p04_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_lift_pot_lerobot_source_10_p04
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_lift_pot_lerobot_source_10_p04
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
