# castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs64_tf_false

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con el algoritmo Diffusion Policy (papel arXiv 2303.04137) y empaquetada en formato LeRobot. No es un modelo de lenguaje: es una política de imitación para un brazo robotico Universal Robots UR3, que consume el estado articular y dos flujos de imagen (camara frontal y de muneca) y produce una accion de 7 dimensiones. La desarrolla el usuario castanetnicolas y se publica bajo licencia Apache 2.0.

El modelo trata el control como un proceso generativo de difusion: en lugar de predecir una unica accion, genera trayectorias de accion multimstep suaves, lo que mejora el rendimiento en tareas de manipulacion con contacto rico. La arquitectura es una red de difusion condicionada por observaciones, con 277,9 millones de parametros totales y pesos en safetensors (1,1 GB de repositorio).

Es relevante como ejemplo reproducible de entrenamiento de políticas con LeRobot 0.6.1 sobre un dataset propio de 100 episodios y 47.701 frames a 30 FPS. Su interes es practico y acotado: sirve para replicar el pipeline de imitacion en un UR3, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (red de difusion condicionada para control visuomotor) |
| Parametros totales | 277.900.231 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de accion H=104, A=60 segun nombre del repo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; salida de acciones, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política sigue el paradigma de Diffusion Policy: un proceso de difusion que modela la distribucion de secuencias de accion condicionada por el estado del robot y las imagenes de las camaras `front` y `wrist`. Las observaciones de entrada son `observation.state` de forma (7,), `observation.images.front` de forma (3, 240, 320) y `observation.images.wrist` de forma (3, 240, 320). La salida es `action` de forma (7,). El nombre del repositorio sugiere un horizonte de prediccion H=104, un horizonte de accion A=60 y una dimension de difusion dd=2048, aunque estos valores no se detallan en la model card.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `castanetnicolas/ur3_50_test_0_joint`: 100 episodios, 47.701 frames a 30 FPS, con la tarea etiquetada como "test". La configuracion fue de 300.000 pasos, batch size 64, optimizador Adam, learning rate 0.0001 y semilla 1000. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; es entrenamiento por imitacion supervisada.

## Capacidades

- Generacion de trayectorias de accion multimstep suaves para control de un UR3 de 7 grados de libertad.
- Control visuomotor a partir de dos camaras (frontal y de muneca) y estado articular.
- Manipulacion con contacto rico, gracias al enfoque generativo de difusion.
- Ejecucion de la tarea etiquetada como "test" en el dataset de entrenamiento.
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Replicacion de experimentos de imitation learning: sirve como punto de partida para validar el pipeline de LeRobot en un UR3 antes de escalar a datasets mayores.
- Manipulacion robotica de laboratorio: ejecutar la tarea "test" sobre el banco de trabajo para comprobar la reproducibilidad del entrenamiento.
- Benchmark interno de Diffusion Policy: comparar la politica entrenada contra otras variantes (ACT, VQ-BeT) sobre el mismo dataset de 100 episodios.
- Docencia y formacion: ejemplo completo de entrenamiento visuomotor con dos camaras y estado articular de 7 dimensiones.
- Base para fine-tuning: reentrenar sobre un dataset propio del mismo robot y camaras para adaptar la politica a una tarea concreta.
- Validacion de hardware: probar la integracion de camaras OpenCV y el puerto del UR3 con `lerobot-rollout` antes de desplegar políticas mas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 277,9 millones de parametros en safetensors (1,1 GB), la inferencia en fp32 requiere aproximadamente 1,1 GB de pesos mas overhead de activaciones y vision.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU consumer moderna (RTX 3060 12 GB o superior) es suficiente para inferencia.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de `policy.device=cuda` para entrenamiento.
- Latencia y throughput: no disponibles. El control opera a 30 FPS segun el dataset, pero no se documenta la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_ur3_joint (este) | 277,9 M | no aplica | sin evaluacion publicada | Apache 2.0 | Hugging Face |
| Otras políticas LeRobot (ACT, VQ-BeT, TDMPC) | no disponible | no aplica | no disponible | Apache 2.0 (segun repo LeRobot) | Hugging Face / LeRobot |
| Diffusion Policy original (referencia) | no disponible | no aplica | resultados en paper 2303.04137 | no disponible | paper |

No se dispone de datos comparativos de rendimiento entre estas políticas en la informacion proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluacion: se desconoce la tasa de exito real de la politica.
- Entrenada sobre un dataset etiquetado como "test" (100 episodios), lo que sugiere un caracter experimental y no un despliegue en produccion.
- Especifica a un UR3 con dos camaras concretas (`front`, `wrist`); no es transferible a otro robot o configuracion de camaras sin reentrenamiento.
- Sin datos sobre sesgos, alucinacion o limitaciones de idioma: no aplica al ser una politica de control, pero tampoco hay analisis de robustez ante cambios de iluminacion, posicion de objetos o distracciones.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion desaconseja su uso en produccion sin validacion previa.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs64_tf_false
- Dataset: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
