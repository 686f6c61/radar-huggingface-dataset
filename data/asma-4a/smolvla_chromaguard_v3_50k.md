# asma-4a/smolvla_chromaguard_v3_50k

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta, `asma-4a/smolvla_chromaguard_v3_50k`, es un ajuste fino del checkpoint base `lerobot/smolvla_base` sobre el dataset `shilpitha-03/so101_sharpener_cube_lang`, orientado a tareas de picking and placing con el robot SO-101 (tipo `so_follower`).

El modelo resuelve el problema de la imitation learning end-to-end en robotica de bajo coste: recibe el estado articular del robot y tres flujos de imagen de 256x256 píxeles, y emite un vector de accion de 6 dimensiones. Con 450 millones de parametros, esta pensado para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios y desarrolladores que no disponen de clusters de GPU.

La relevancia actual reside en que SmolVLA (paper arXiv:2506.01844) demuestra que un VLA de tamano reducido puede competir con modelos mucho mayores en tareas de manipulacion, y este checkpoint ilustra el flujo tipico de LeRobot: partir de un modelo base y especializarlo con un dataset propio de pocas horas de teleoperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, segun SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones del dataset estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | 3 entradas visuales de (3, 256, 256) |
| Entrada de estado | `observation.state` de forma (6,) |
| Salida | `action` de forma (6,) |
| Dataset de entrenamiento | `shilpitha-03/so101_sharpener_cube_lang` |
| Pasos de entrenamiento | 50.000 |
| Tamano del repo | 12,5 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones, entrenada para predecir acciones motoras a partir de observaciones multimodales. El modelo base `lerobot/smolvla_base` se ha preentrenado sobre datos de robotica y este checkpoint lo especializa mediante ajuste fino supervisado (imitation learning) con el optimizador AdamW, learning rate 2e-5, batch size 32 y semilla 42, durante 50.000 pasos, usando LeRobot 0.7.1.

El dataset de ajuste contiene 125 episodios y 82.054 frames a 30 FPS, con tres tareas en ingles: coger el cubo rojo y depositarlo en la taza marron, coger el cubo amarillo y depositarlo en la taza marron, y coger el sacapuntas y depositarlo en la taza roja. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo de robotica basado en imitation learning, lo habitual es que no se empleen.

## Capacidades

- Control de robot manipulador SO-101 mediante prediccion de acciones de 6 dimensiones a partir de observaciones visuales y estado articular.
- Percepcion visual multi-camara: procesa tres flujos de imagen de 256x256 simultaneamente.
- Condicionamiento por lenguaje natural: ejecuta instrucciones como "Pick up the red cube and place it in the brown cup.".
- Manipulacion de objetos: picking and placing de cubos de colores y un sacapuntas en tazas de colores.
- Ejecucion en bucle cerrado a 30 FPS, alineada con la frecuencia del dataset de entrenamiento.
- Despliegue en hardware de consumo segun la model card del modelo base.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de picking and placing en laboratorio: el modelo ejecuta la tarea de coger un cubo y depositarlo en una taza siguiendo una instruccion en lenguaje natural, adecuado para prototipos de manipulacion con el robot SO-101.
- Investigacion en imitation learning: sirve como punto de partida reproducible (semilla 42, hiperparametros documentados) para comparar variantes de ajuste fino sobre el mismo dataset.
- Clasificacion y separacion de objetos por color: las tres tareas del dataset cubren cubos rojo y amarillo y un sacapuntas, lo que permite evaluar la robustez del modelo ante variaciones de objeto y destino.
- Docencia y formacion en robotica: al ejecutarse en hardware de consumo y con el CLI de LeRobot, es util para cursos practicos de VLA e imitation learning.
- Base para ajuste fino con datos propios: el checkpoint puede reentrenarse con `lerobot-train` sobre nuevos datasets manteniendo la misma arquitectura y pipeline.
- Evaluacion de pipelines de teleoperacion: permite validar de extremo a extremo la cadena de captura de datos, entrenamiento y rollout con `lerobot-rollout`.
- Benchmark interno de politicas SO-101: util como referencia base frente a otros checkpoints ajustados sobre el mismo robot y tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet.").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros, en precision completa (fp32) el modelo ocupa aproximadamente 1,8 GB y en bf16/fp16 alrededor de 0,9 GB, a lo que hay que sumar el coste de procesar tres imagenes de 256x256.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo, cabe en GPUs de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, segun la model card del modelo base, que indica despliegue en hardware de consumo; no se detallan modelos concretos.
- Opciones de despliegue: LeRobot con los comandos `lerobot-rollout` (inferencia) y `lerobot-train` (entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VLA de robotica.
- Latencia y throughput estimados: no disponibles; el dataset y el rollout operan a 30 FPS, pero no se publican mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_chromaguard_v3_50k (este) | 450 M | no disponible | Picking and placing SO-101 (3 tareas) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Modelo base VLA generalista | Apache 2.0 | Hugging Face |
| Otros VLA de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros VLA (por ejemplo, OpenVLA o pi0), por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las tres tareas del dataset de entrenamiento; no generaliza a otras instrucciones ni objetos fuera de ese dominio.
- Requiere el robot SO-101 (`so_follower`) y tres camaras configuradas con los nombres de observacion exactos del entrenamiento (`observation.images.camera1`, `camera2`, `camera3`); un desajuste en la configuracion impide la inferencia.
- No se han publicado resultados de evaluacion, por lo que se desconoce la tasa de exito real en el robot fisico.
- Riesgo de sobreajuste al dataset de 125 episodios y a las condiciones de iluminacion, posiciones y fondo especificos de la grabacion.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al ser un modelo de robotica, los riesgos se refieren a fallos de manipulacion fisica.
- No se documentan limitaciones de idioma mas alla de que las instrucciones del dataset estan en ingles; no se garantiza el funcionamiento con instrucciones en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio ocupa 12,5 GB, lo que puede dificultar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asma-4a/smolvla_chromaguard_v3_50k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/shilpitha-03/so101_sharpener_cube_lang
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=shilpitha-03/so101_sharpener_cube_lang
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
