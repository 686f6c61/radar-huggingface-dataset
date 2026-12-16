# MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_pi05-policy-v1

## Resumen

`MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_pi05-policy-v1` es una política de visión-lenguaje-acción (VLA) obtenida mediante ajuste fino del modelo base `lerobot/pi05_base`, la implementación en LeRobot de π₀.₅ de Physical Intelligence. El modelo consume el estado articular del robot (7 dimensiones) y una imagen de cámara (3×480×640) para producir una acción de 7 dimensiones, y está especializado en la tarea "push and pick the nut" sobre un robot `rebot_b601_follower`.

Se trata de un checkpoint de robótica de propósito muy concreto: no es un modelo de lenguaje general, sino una política de imitación entrenada con 100 episodios y 72 467 fotogramas a 30 FPS, durante 15 000 pasos de entrenamiento con AdamW y un tamaño de lote de 8. Su relevancia radica en que ejemplifica el flujo actual de fine-tuning de políticas VLA sobre modelos fundacionales de robótica con licencia Apache 2.0, reproducible íntegramente con la herramienta `lerobot-train` y desplegable en robot real con `lerobot-rollout`.

El repositorio ocupa 9,4 GB y los metadatos del Hub indican 4 143 404 816 parámetros en los pesos, lo que refleja el tamaño del backbone VLA heredado de π₀.₅. No consta información sobre arquitectura interna detallada, idiomas ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (implementación LeRobot de OpenPI); detalles internos no disponibles |
| Parametros totales | 4 143 404 816 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/pi05_base`, la versión en LeRobot de π₀.₅ (Pi05) de Physical Intelligence, descrita por el autor como un modelo de visión-lenguaje-acción orientado a la generalización en entornos abiertos. La política consume dos entradas: `observation.state` con forma `(7,)` y `observation.images.right` con forma `(3, 480, 640)`, y emite `action` con forma `(7,)`. El robot objetivo es `rebot_b601_follower` con una única cámara (`right`). No se proporcionan detalles sobre el backbone, el mecanismo de atención, el tokenizador de acciones ni el esquema de difusión o regresión utilizado para generar las acciones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_push_pick_nut_dataset_20261204_170614`: 100 episodios, 72 467 fotogramas a 30 FPS, con la tarea "push and pick the nut". La configuración registrada es de 15 000 pasos, batch size 8, optimizador AdamW, learning rate 2,5e-05 y semilla 42. No se documenta si hubo aumento de datos, mezcla con otros datasets, RLHF/DPO ni ninguna innovación técnica adicional más allá del propio pipeline de imitación de LeRobot.

## Capacidades

- Generación de acciones de 7 grados de libertad a partir de estado articular e imagen RGB para el robot `rebot_b601_follower`.
- Ejecución de la tarea concreta "push and pick the nut" (empujar y recoger una tuerca) en el entorno de entrenamiento.
- Control reactivo a 30 FPS, coherente con la tasa de captura del dataset.
- Política de imitación de un solo brazo con una sola cámara (`right`); no se declara soporte multi-cámara.
- No se declara soporte de tool calling, function calling, agentes multi-paso, razonamiento explícito ni modo thinking.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje conversacional).
- No se declara visión general más allá de la imagen de cámara de entrada ni capacidades de audio.

## Casos de uso

- Automatización de una celda de pick-and-place con el robot `rebot_b601_follower`: la política se ejecuta con `lerobot-rollout --strategy.type=base` y reproduce la secuencia de empuje y recogida de la tuerca aprendida de los 100 episodios.
- Prototipado rápido de tareas de manipulación: al estar ajustada sobre `lerobot/pi05_base`, sirve como plantilla para grabar un dataset nuevo con `lerobot-train` y reentrenar la política sobre la misma configuración (15 000 pasos, batch 8, lr 2,5e-05).
- Benchmark interno de imitación: permite comparar la tasa de éxito de una política fine-tuned frente al modelo base `lerobot/pi05_base` en la misma tarea y robot, siempre que se añada una tabla de evaluación propia.
- Investigación en VLA de bajo coste: el checkpoint es un ejemplo reproducible de fine-tuning de π₀.₅ con licencia Apache 2.0, útil para estudiar sensibilidad a número de episodios, resolución de cámara o tasa de fotogramas.
- Integración en pipelines de robótica con LeRobot: la política se carga por `--policy.path` y se combina con el resto de utilidades de la librería (visualización de dataset, grabación, rollout) sin conversión de formato.
- Educación y demostraciones: el repositorio incluye el comando exacto de rollout y el enlace al visualizador de dataset, lo que facilita reproducir la tarea en laboratorio con hardware equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye explícitamente la frase "No evaluation results have been provided for this policy yet", por lo que no hay tasas de éxito en robot real ni métricas de imitación (MSE de acción, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 9,4 GB y los pesos declarados son 4 143 404 816 parámetros, lo que sugiere que la inferencia en precisión completa requiere del orden de decenas de GB, aunque no se confirma.
- GPU recomendadas: no disponibles; el comando de entrenamiento de la model card usa `--policy.device=cuda` sin especificar modelo de GPU.
- Cabe en GPU de consumo: no disponible; no se indica si el checkpoint cabe en una RTX 4090 u otras GPU consumer.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot) y `lerobot-train` (fine-tuning) con LeRobot 0.6.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la única referencia temporal es la tasa de 30 FPS del dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MakinoKF/...pi05-policy-v1` (este) | 4 143 404 816 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| Otras políticas LeRobot fine-tuned | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (por ejemplo, otras políticas VLA como π₀ o RT-2); la información proporcionada solo identifica el modelo base `lerobot/pi05_base` como referencia directa.

## Limitaciones y advertencias

- Política especializada en una única tarea ("push and pick the nut") y un único robot (`rebot_b601_follower`); no se espera generalización fuera de ese dominio.
- Entrenada con solo 100 episodios; el riesgo de sobreajuste al entorno, posiciones de objeto e iluminación del dataset es alto y no se ha cuantificado.
- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito.
- Depende de una única cámara (`right`) y de un espacio de observación exacto (`observation.state` de 7 dimensiones, imagen 3×480×640); cualquier cambio de cámara, resolución o robot invalida la política.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo ni de robustez.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no obstante, el modelo base `lerobot/pi05_base` tiene su propia licencia que debe verificarse antes de producir.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un checkpoint reciente y sin validación comunitaria.
- No se documenta la composición del dataset ni posibles datos sensibles; el enlace al visualizador de LeRobot permite inspeccionarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_pi05-policy-v1
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
