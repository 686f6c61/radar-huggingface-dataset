# MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2_wrist_cam_pi05-policy-v1

## Resumen

`MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2_wrist_cam_pi05-policy-v1` es una política de robótica basada en π₀.₅ (Pi05), el modelo visión-lenguaje-acción (VLA) de Physical Intelligence, adaptado a la librería LeRobot de Hugging Face y afinado por el usuario MakinoKF. Resuelve una tarea concreta de manipulación: recoger un perno ("pick the bolt.") con un robot `rebot_b601_follower` equipado con dos cámaras (`top` y `right`).

La política parte del modelo base `lerobot/pi05_base` y se ha entrenado con un dataset propio de 159 episodios y 41 540 fotogramas a 30 FPS. El repositorio pesa 18,7 GB y los metadatos del Hub declaran 4 143 404 816 parámetros en los pesos completos. Es relevante porque muestra el flujo completo de imitación robótica en código abierto con LeRobot: grabar datos, afinar una política VLA preentrenada y desplegarla en hardware real mediante `lerobot-rollout`.

La licencia es Apache 2.0 y el formato de pesos es safetensors. No se han publicado resultados de evaluación ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅ (Pi05), adaptada en LeRobot desde OpenPI |
| Parametros totales | 4 143 404 816 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | rebot_b601_follower |
| Camaras | top, right |
| Entrada `observation.state` | STATE, forma (7,) |
| Entrada `observation.images.right` | VISUAL, forma (3, 480, 640) |
| Salida `action` | ACTION, forma (7,) |
| Libreria | lerobot (version 0.6.0 en entrenamiento) |
| Tarea | "pick the bolt." |
| Tamano del repositorio | 18,7 GB |

## Arquitectura y entrenamiento

La política es un ajuste fino de π₀.₅ (Pi05), un modelo visión-lenguaje-acción de Physical Intelligence diseñado para generalizar a entornos y situaciones no vistas durante el entrenamiento. La implementación de LeRobot está adaptada del repositorio OpenPI del propio Physical Intelligence. El modelo consume el estado del robot (vector de 7 dimensiones) y una imagen de la cámara `right` de 3×480×640 píxeles, y produce un vector de acción de 7 dimensiones. La model card declara dos cámaras (`top` y `right`), pero la tabla de entradas y salidas solo detalla `observation.images.right`.

El entrenamiento se realizó con el dataset `MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2`: 159 episodios, 41 540 fotogramas a 30 FPS, tarea "pick the bolt.". La configuración fue de 30 000 pasos, batch size 4, optimizador AdamW, learning rate 2,5e-05 y semilla 42. No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, y tampoco se detallan innovaciones técnicas adicionales del ajuste fino.

## Capacidades

- Control robótico por imitación: genera acciones de 7 dimensiones a partir del estado articular y una imagen de cámara.
- Ejecución de una tarea concreta de manipulación: "pick the bolt." sobre el robot `rebot_b601_follower`.
- Percepción visual mediante cámara RGB a 640×480 y 30 FPS.
- Integración nativa con LeRobot: se ejecuta con `lerobot-rollout` y se reentrena con `lerobot-train`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; al ser una política VLA especializada, esas capacidades no aplican en el uso descrito.

## Casos de uso

- Recogida automatizada de pernos en una celda de montaje: la política ejecuta la tarea "pick the bolt." sobre el robot `rebot_b601_follower` con las cámaras `top` y `right`, lo que permite sustituir una operación de pick manual en una línea de ensamblaje.
- Base para nuevos ajustes finos: al partir de `lerobot/pi05_base`, el repositorio sirve como punto de partida para entrenar políticas de manipulación similares con `lerobot-train` y datasets propios.
- Validación de pipelines de imitación robótica: útil para comprobar el flujo completo de LeRobot (grabación de datos, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Investigación en VLA: permite reproducir y comparar el comportamiento de π₀.₅ en una tarea acotada con 159 episodios y 41 540 fotogramas.
- Prototipado de automatización de bajo coste: al ser Apache 2.0 y safetensors, se puede desplegar en hardware propio sin restricciones de licencia para uso comercial.
- Generación de datos de evaluación: la política puede ejecutarse con `--duration=60` para registrar trayectorias y medir tasas de éxito en el robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 4 143 404 816 parámetros y pesos safetensors en un repositorio de 18,7 GB, el requisito real depende de la precisión y del pipeline de LeRobot.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=...`), que es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento se realizó con `--policy.device=cuda` y batch size 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta política (π₀.₅ afinada, pick the bolt) | 4 143 404 816 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face, 3 descargas |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- La política está entrenada para una única tarea ("pick the bolt.") y un único tipo de robot (`rebot_b601_follower`); no se espera generalización fuera de ese dominio.
- No hay resultados de evaluación publicados, por lo que no se conoce la tasa de éxito real.
- Las entradas deben respetar exactamente las claves y formas documentadas: `observation.state` (7,), `observation.images.right` (3, 480, 640) y acción (7,).
- La model card menciona dos cámaras (`top` y `right`), pero la tabla de entradas solo incluye `observation.images.right`; conviene verificar la configuración de cámaras antes de desplegar.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma; al ser una política robótica, estos conceptos no aplican del mismo modo que en un LLM.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- El repositorio tiene 3 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- El tamaño del repositorio (18,7 GB) y los 4 143 404 816 parámetros implican requisitos de almacenamiento y cómputo considerables para inferencia en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2_wrist_cam_pi05-policy-v1
- Dataset: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2
