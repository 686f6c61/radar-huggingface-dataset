# MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_pi05-policy-v1

## Resumen

Este repositorio contiene una politica de robotica entrenada mediante imitacion sobre la base del modelo vision-lenguaje-accion pi05 (Pi05) de Physical Intelligence, adaptado a la libreria LeRobot de Hugging Face. Se trata de un fine-tuning especifico para la tarea "push and pick the nut" sobre un robot rebot_b601_follower con una unica camara. El modelo consume el estado articular (7 dimensiones) y una imagen RGB de 480x640 y produce un vector de accion de 7 dimensiones a 30 FPS.

Pi05 es un modelo VLA disenado para generalizacion en entornos abiertos: evoluciona pi0 para adaptarse a situaciones y entornos no vistos durante el entrenamiento. La implementacion en LeRobot deriva del repositorio OpenPI de Physical Intelligence. Este checkpoint concreto no es un modelo de proposito general, sino una politica especializada en una tarea de manipulacion muy acotada, entrenada con 100 episodios y 72.467 frames.

El modelo tiene 4.143.404.816 parametros (aproximadamente 4,1 mil millones) y un tamano de repositorio de 9,4 GB. Es relevante como ejemplo practico de flujo de trabajo completo en LeRobot: grabacion de datos, entrenamiento de politica y despliegue en robot real mediante el comando `lerobot-rollout`. No obstante, carece de evaluacion publicada y de resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), basada en pi05 (derivada de pi0) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de entrada y salida:

| Elemento | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | (7,) |
| `observation.images.right` | VISUAL | (3, 480, 640) |
| `action` | ACTION | (7,) |

## Arquitectura y entrenamiento

La arquitectura subyacente es pi05, un modelo vision-lenguaje-accion de Physical Intelligence que evoluciona pi0 para generalizar a entornos y situaciones nuevas. La implementacion utilizada es la de LeRobot, adaptada del repositorio OpenPI. El modelo procesa conjuntamente observaciones visuales y de estado para emitir acciones continuas de control del robot. Los detalles internos de la arquitectura (tipo de transformer, mecanismos de atencion, composicion del dataset de preentrenamiento original) no se detallan en la informacion disponible.

El entrenamiento de este checkpoint concreto es un fine-tuning supervisado por imitacion sobre el dataset `MakinoKF/rebot_push_pick_nut_dataset_20261204_170614`, compuesto por 100 episodios y 72.467 frames a 30 FPS de la tarea "push and pick the nut". La configuracion de entrenamiento fue: 30.000 pasos, batch size 1, optimizador AdamW, learning rate 2,5e-05, semilla 42 y LeRobot 0.6.0. No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo; se trata de aprendizaje por imitacion puro. El modelo parte de `lerobot/pi05_base`.

## Capacidades

- Control de robot manipulador mediante imitacion: genera acciones de 7 dimensiones a partir de estado articular e imagen.
- Percepcion visual: procesa imagenes RGB de 480x640 desde una camara ("right").
- Ejecucion de la tarea especifica "push and pick the nut" (empujar y recoger una tuerca).
- Operacion en bucle cerrado a 30 FPS mediante `lerobot-rollout`.
- Integracion con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingue, thinking mode, vision general, audio ni generacion de texto.

## Casos de uso

- Automatizacion de una tarea de pick-and-place concreta: la politica ejecuta "push and pick the nut" en el robot rebot_b601_follower, adecuada para demostrar un pipeline completo de aprendizaje por imitacion en produccion o laboratorio.
- Prototipado de flujos de trabajo en LeRobot: sirve como referencia para grabar datos, entrenar una politica pi05 y desplegarla con `lerobot-rollout` en un robot real.
- Investigacion en manipulacion robotica: permite reproducir y comparar el comportamiento de un fine-tuning de pi05 sobre una tarea acotada con 100 episodios.
- Base para nuevos fine-tunings: al derivar de `lerobot/pi05_base`, puede reutilizarse como punto de partida para tareas similares de manipulacion.
- Demostraciones y validacion de hardware: util para verificar la calibracion, el cableado y las camaras de un rebot_b601_follower antes de escalar a tareas mas complejas.
- Educacion y formacion: ejemplo didactico de entrenamiento de politicas VLA con LeRobot 0.6.0 y configuracion reproducible (semilla 42, AdamW, 30.000 pasos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4,14 mil millones de parametros, en precision completa (fp32) el modelo ocuparia aproximadamente 16,6 GB solo en pesos; en bf16/fp16, unos 8,3 GB. Estas cifras son estimaciones teoricas a partir del numero de parametros, no datos oficiales.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de 16-24 GB en bf16 (por ejemplo, RTX 4090, A100 40 GB, H100), pero no se confirma en la informacion.
- Cabe en GPU de consumo: probablemente si en tarjetas de 16 GB o mas en bf16, aunque no se confirma oficialmente.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion en robot, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica robotica.
- Latencia y throughput: el sistema opera a 30 FPS (frecuencia del dataset y de las camaras), pero no se proporcionan mediciones de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (pi05 fine-tuned) | 4.143.404.816 | no disponible | Push and pick nut (rebot_b601_follower) | apache-2.0 | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | Politica VLA base para fine-tuning | no disponible | Hugging Face (modelo base) |
| pi0 (Physical Intelligence) | no disponible | no disponible | Politica VLA generalista | no disponible | OpenPI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a la relacion de dependencia (este checkpoint deriva de `lerobot/pi05_base`, que a su vez se basa en pi05/pi0).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse con 100 episodios de una unica tarea, el modelo puede sobreajustarse a las condiciones especificas de recogida de datos (posiciones, iluminacion, objetos).
- Riesgo de alucinacion: en el contexto de politicas roboticas, el riesgo se traduce en acciones erroneas o inseguras ante situaciones no vistas; no hay evaluacion que lo cuantifique.
- Limitaciones de contexto e idioma: no se documenta ventana de contexto ni soporte multilingue; la tarea esta definida en ingles ("push and pick the nut.").
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base (`lerobot/pi05_base`) y pi05 podrian tener condiciones propias que conviene verificar antes de un despliegue comercial.
- Sin resultados de evaluacion: no hay tasas de exito publicadas, por lo que no se puede garantizar su fiabilidad en produccion.
- Dependencia de hardware especifico: entrenado para el robot `rebot_b601_follower` con una camara "right"; no es portable directamente a otros robots o configuraciones de camaras sin reentrenamiento.
- Fecha de creacion futura (2026-12-13) en los metadatos, lo que sugiere que el repositorio podria ser experimental o de prueba.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_pi05-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de pi05 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
