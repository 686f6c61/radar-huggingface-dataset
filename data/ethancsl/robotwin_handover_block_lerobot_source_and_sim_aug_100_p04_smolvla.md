# ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04_smolvla

## Resumen

SmolVLA es un modelo compacto de vision-language-action (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y de estado. Esta ficha concreta corresponde a un fine-tuning de la política base `lerobot/smolvla_base` realizada por el usuario ethanCSL para la tarea de transferencia de un bloque rojo entre dos brazos robóticos (tipo ALOHA) y su colocación sobre una almohadilla azul.

El modelo combina un codificador visual, un modelo de lenguaje compacto y una cabeza de acciones que produce vectores de acción de 14 dimensiones a partir de tres cámaras (256x256) y un vector de estado de 6 dimensiones. Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, está pensado para ejecutarse en hardware de consumo, algo relevante para laboratorios y desarrolladores que necesitan políticas de imitación ligeras sin infraestructura de gran escala.

La relevancia actual radica en la popularización del paradigma VLA en robótica: en lugar de entrenar políticas específicas desde cero, se parte de un modelo base preentrenado y se adapta con datasets de demostraciones. Este checkpoint ilustra ese flujo de trabajo con un dataset mixto de origen real y simulado aumentado (110 episodios, 31.303 frames a 30 FPS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; codificador visual + modelo de lenguaje + cabeza de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el modelo no es de generacion de texto libre; las instrucciones de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-language-action que procesa observaciones multimodales (imagenes de camaras y estado propioceptivo del robot) y emite acciones continuas para el control del manipulador. La arquitectura sigue el diseno de SmolVLA descrito en el paper arXiv:2506.01844, orientado a reducir el coste computacional frente a VLA de mayor tamano manteniendo un rendimiento competitivo y permitiendo despliegue en hardware de consumo. En esta ficha no se detallan la composicion exacta del backbone de lenguaje ni el numero de tokens de preentrenamiento.

El fine-tuning se realizo con LeRobot 0.6.2 sobre el dataset `ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04`, compuesto por 110 episodios y 31.303 frames a 30 FPS, con datos de origen real y simulado aumentado. La configuracion de entrenamiento fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. Las entradas son `observation.state` de forma (6,), tres imagenes de camara de forma (3, 256, 256) y la salida es un vector `action` de forma (14,). El tipo de robot indicado es `aloha`, con camaras `cam_high`, `cam_left_wrist` y `cam_right_wrist`.

## Capacidades

- Control robótico de manipulacion bimanual: genera acciones continuas de 14 dimensiones para el robot ALOHA a partir de observaciones visuales y de estado.
- Percepcion visual multimodal: consume tres flujos de imagen simultaneos (camara superior y dos camaras de muneca) a 256x256.
- Condicionamiento por instruccion en lenguaje natural: acepta descripciones de tarea en ingles (por ejemplo, "With the left arm grab the red block, hand it to the right arm, then position it onto the blue pad.").
- Ejecucion de tareas de pick-and-place y transferencia entre brazos: agarre del bloque rojo con el brazo izquierdo, transferencia al brazo derecho y colocacion sobre la almohadilla azul.
- Politica de imitacion entrenada con demostraciones (behavior cloning) sobre datos reales y simulados aumentados.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso explicito ni capacidades de audio.

## Casos de uso

- Automatizacion de tareas de pick-and-place en laboratorio: el modelo ejecuta la secuencia de agarre, transferencia y colocacion sobre una superficie objetivo a partir de instrucciones en lenguaje natural, adecuado para prototipos de manipulacion bimanual con ALOHA.
- Transferencia de objetos entre brazos en lineas de ensamblaje: la politica de 14 dimensiones controla ambos brazos de forma coordinada, util en estaciones donde una sola mano no puede completar la tarea.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida para comparar tecnicas de aumento de datos reales frente a simulados, dado que el dataset combina ambas fuentes.
- Evaluacion de sim-to-real: al estar entrenado con datos de origen real y simulado aumentado, permite estudiar la brecha de transferencia entre simulacion y robot fisico.
- Prototipado rapido en hardware de consumo: con 450 millones de parametros y pesos de 0,9 GB, puede desplegarse en equipos con GPU de gama media para pruebas de politica en robot real.
- Generacion de datos sinteticos y aumentados para nuevas tareas: el flujo de LeRobot permite reentrenar la politica base con datasets propios y validar el pipeline completo antes de escalar.
- Docencia y formacion en robotica: ejemplo reproducible de fine-tuning de un VLA con comandos `lerobot-train` y `lerobot-rollout`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de evaluacion de la model card aparece vacia y no se proporcionan metricas de exito de tarea ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (aproximadamente 0,9 GB en precision de 16 bits) el modelo es ligero y cabe en GPU de consumo, aunque no se documenta el pico de memoria durante la ejecucion con tres camaras.
- GPU recomendadas: no disponibles en la informacion proporcionada; el diseno de SmolVLA apunta a hardware de consumo.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base ("can be deployed on consumer-grade hardware"); no se especifican modelos concretos.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--policy.path` apuntando al repositorio; el entrenamiento se realiza con `lerobot-train` en dispositivo CUDA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ethanCSL/robotwin_handover_block_..._smolvla (este) | 450 M | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face Hub |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible | no disponible | no disponible en esta ficha | Hugging Face Hub |
| Otros VLA de la familia LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (transferencia de un bloque rojo entre brazos y colocacion sobre una almohadilla azul); no generaliza a otras tareas sin reentrenamiento.
- Las instrucciones de tarea estan en ingles; no se documenta soporte multilingue.
- El dataset de entrenamiento es pequeno (110 episodios, 31.303 frames), lo que limita la robustez ante variaciones de iluminacion, posicion de objetos o configuracion del robot.
- No se han publicado metricas de evaluacion, por lo que no es posible verificar la tasa de exito de la tarea.
- Requiere que los nombres e indices de camara coincidan exactamente con las claves de observacion del entrenamiento (`cam_high`, `cam_left_wrist`, `cam_right_wrist`); un desajuste impide la ejecucion correcta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que deben verificarse antes de produccion.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas o inseguras: al ser una politica de imitacion sin capa de seguridad explicita, debe acompanarse de limites de par, paradas de emergencia y supervision humana en entornos reales.
- No se documentan sesgos conocidos ni evaluaciones de robustez; el comportamiento fuera de distribucion no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
