# LongoCris/act_so101_yellow_usb

## Resumen

`LongoCris/act_so101_yellow_usb` es una politica de imitacion basada en ACT (Action Chunking with Transformers) publicada en Hugging Face Hub mediante la libreria LeRobot. La desarrolla el usuario LongoCris y esta asociada al dataset `LongoCris/yellow-usb_v5_20261226_204100`. El modelo resuelve una tarea robotica concreta de manipulacion: colocar un pendrive USB amarillo en una caja de carton, operando sobre un brazo `so_follower` con dos camaras (`birdsEyes` y `claw`).

Tecnicamente es un transformer de 51.668.614 parametros que consume el estado articular (vector de 6 valores) y dos imagenes RGB de 480x640, y produce un chunk de acciones de 6 dimensiones. Se entreno con 100.000 pasos, batch 8 y optimizador AdamW sobre 50 episodios y 14.315 fotogramas a 30 FPS. Es relevante como ejemplo de policy de robotica de codigo abierto reproducible con `lerobot-rollout`, aunque su alcance es estrictamente de un unico task.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con backbone visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (policy de horizonte fijo por chunk de acciones; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no maneja lenguaje; el prompt de task es una cadena fija) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT predice chunks de acciones cortas en lugar de un unico paso, lo que reduce el error de composicion en tareas de imitacion. La policy consume `observation.state` (6,) y dos entradas visuales `observation.images.birdsEyes` y `observation.images.claw`, ambas de (3, 480, 640), y emite una accion de (6,). El backbone visual y el transformer se entrenan de forma conjunta sobre datos de teleoperacion.

El entrenamiento usa el dataset `LongoCris/yellow-usb_v5_20261226_204100`: 50 episodios, 14.315 fotogramas a 30 FPS, con la tarea "Place the yellow USB flash drive into the cardboard box". Configuracion: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, seed 1000, LeRobot 0.7.2. No se documenta RLHF, DPO ni tecnicas adicionales de refinamiento.

## Capacidades

- Manipulacion robotica por imitacion: genera trayectorias de 6 dimensiones para un brazo `so_follower`.
- Fusion multimodal estado + vision: combina el vector articular con dos vistas de camara.
- Prediccion por chunks de acciones, que aporta mayor estabilidad frente a politicas paso a paso.
- Ejecucion en tiempo real a 30 FPS coherente con la frecuencia de captura del dataset.
- Integracion con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, agentes, razonamiento multi-paso, lenguaje natural ni audio.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea de insertar el pendrive en la caja tras recibir el estado del brazo y las dos imagenes, con la ventaja de que el chunk de acciones amortigua el ruido de percepcion en tareas cortas.
- Reproduccion de experimentos de imitacion: sirve como referencia reproducible con 50 episodios y configuracion documentada para comparar variantes de ACT en un mismo task.
- Base para fine-tuning con LeRobot: `lerobot-train --policy.type=act` permite partir de esta configuracion y reentrenar con nuevos datasets de la misma tarea.
- Demostraciones de bajo coste: pensado para el brazo `so_follower`, encaja en plataformas SO-101 economicas y en montajes con camaras OpenCV a 640x480 y 30 FPS.
- Generacion de datos sinteticos de trayectorias: la policy puede utilizarse como generador de rollouts para analizar distribuciones de acciones en el task de USB.
- Validacion de pipelines de robotica open source: util para probar el flujo completo instalacion de LeRobot, calibracion de hardware, rollout y evaluacion en un caso acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No existen datos de tasa de exito, latencia ni throughput documentados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,7 M de parametros en fp32 (~207 MB) y dos entradas visuales de 480x640, el consumo es bajo; no hay medicion oficial publicada.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con CUDA capaz de mover un transformer de decenas de millones de parametros es suficiente; ejecucion en CPU tambien es viable para pruebas.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, RTX 4090, etc.), aunque no se documenta el requisito minimo.
- Opciones de despliegue: LeRobot con `lerobot-rollout --strategy.type=base --policy.path=LongoCris/act_so101_yellow_usb`; entrenamiento con `lerobot-train --policy.type=act --policy.device=cuda`.
- Latencia y throughput: no disponibles. La politica esta diseñada para operar a 30 FPS (frecuencia del dataset), pero no se han publicado mediciones reales.

## Comparativa con modelos similares

No disponible. No se proporcionan enlaces ni datos de otras politicas ACT comparables en la misma tarea o en el mismo brazo `so_follower`.

## Limitaciones y advertencias

- Licencia no especificada: la model card marca "License: More Information Needed", por lo que no se garantiza el uso comercial.
- Sin resultados de evaluacion: no hay tasa de exito medida ni en el task original ni en variaciones de posicion, iluminacion o distractores.
- Sobreajuste al task: entrenada exclusivamente para colocar un pendrive USB amarillo en una caja de carton con 50 episodios; se espera baja generalizacion a objetos o tareas distintas.
- Dependencia de camaras fijas: la policy asume dos vistas concretas con nombres `birdsEyes` y `claw` a 480x640; cambiar la configuracion de camaras invalida las observaciones.
- Dependencia del robot: calibracion y estado articular de un `so_follower`; otra plataforma tank necesita reentrenamiento.
- Prompt fijo: la cadena de task "Place the yellow USB flash drive into the cardboard box" debe reproducirse tal cual.
- Riesgo de alucinacion en sentido estricto no aplica (no es un modelo generativo de lenguaje), pero si hay riesgo de trayectorias erroneas por sobreajuste a las condiciones de entrenamiento.
- Sin datos de sesgo, idioma o contexto porque no corresponde a un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/LongoCris/act_so101_yellow_usb
- Dataset: https://huggingface.co/datasets/LongoCris/yellow-usb_v5_20261226_204100
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Guia ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=LongoCris/yellow-usb_v5_20261226_204100
