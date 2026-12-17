# Leeyounggi/smolvla_policy

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) orientado a robótica, desarrollado en el ecosistema LeRobot de Hugging Face. Esta ficha corresponde a un fine-tuning concreto del modelo base `lerobot/smolvla_base`, publicado por el usuario Leeyounggi, especializado en una tarea de pick-and-place sobre un robot Alice M1 con tres cámaras de entrada.

El modelo resuelve el problema de control robótico mediante imitación: recibe el estado articular y hasta tres vistas de cámara a 256x256 y produce una acción de 21 dimensiones. Con unos 450 millones de parámetros totales, está diseñado para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios y desarrolladores que necesitan prototipar políticas VLA sin infraestructura de gran escala.

La versión publicada se ha entrenado sobre un dataset propio de 20 episodios y 159.286 frames a 30 FPS, con una tarea concreta: seleccionar latas no abolladas y colocarlas en las seis cavidades de una caja amarilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 (~450 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es una política VLA compacta que combina percepción visual, comprensión del lenguaje de la tarea y generación de acciones motoras. El modelo consume `observation.state` (vector de 6 dimensiones), tres imágenes de cámara de 3x256x256 píxeles y una instrucción textual de tarea, y produce un vector de acción de 21 dimensiones. El modelo base `lerobot/smolvla_base` se ha preentrenado y este repositorio lo especializa mediante fine-tuning supervisado en el dataset `Leeyounggi/pick_and_place`.

El entrenamiento se realizó con LeRobot 0.6.0 durante 70.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-4 y semilla 1000. El dataset contiene 20 episodios, 159.286 frames a 30 FPS, con la instrucción "pick up only the undamaged cans, leave the dented cans on the table, and fill all six compartments of the yellow box with one can each". No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de acciones motoras de 21 dimensiones a partir de observaciones visuales y de estado.
- Comprensión de instrucciones de tarea en lenguaje natural (condicionamiento textual de la política).
- Percepción visual multi-cámara: soporta hasta tres vistas simultáneas (`observation.images.camera1`, `camera2`, `camera3`).
- Ejecución de tareas de manipulación pick-and-place en robótica real.
- Integración con el ecosistema LeRobot para rollout, grabación y entrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del dominio robótico ni soporte multilingüe explícito.

## Casos de uso

- Manipulación pick-and-place en robot Alice M1: el modelo ejecuta directamente la tarea entrenada (seleccionar latas no abolladas y colocarlas en la caja amarilla) mediante `lerobot-rollout` con `--strategy.type=base`.
- Prototipado de políticas VLA en laboratorio: sirve como punto de partida para validar el pipeline completo de LeRobot (grabación, entrenamiento, rollout) con hardware de consumo.
- Fine-tuning sobre datasets propios pequeños: al estar construido sobre `lerobot/smolvla_base`, se puede reentrenar con `lerobot-train` sobre nuevos datasets de manipulación con decenas de episodios.
- Clasificación visual implícita en tareas de selección: la política distingue objetos dañados de no dañados a partir de las tres cámaras, útil como base para tareas de control de calidad en línea de montaje.
- Investigación en imitación robótica: permite reproducir experimentos de VLA compacta sin requerir GPUs de datacenter, facilitando la comparación con modelos mayores.
- Integración en cadenas de automatización de laboratorio: el modelo puede desplegarse en un bucle de control a 30 FPS, coherente con la tasa de captura del dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~450 M de parámetros en safetensors, la inferencia en fp32 ronda los 1,8-2 GB de pesos, y en fp16/bf16 aproximadamente 1 GB, más el overhead de las tres cámaras de 256x256.
- GPU recomendadas: no especificadas en la información disponible; SmolVLA está diseñado para "consumer-grade hardware" según la model card.
- Compatibilidad con GPU de consumo: sí, por el tamaño del modelo (450 M de parámetros) y el diseño explícito de SmolVLA para hardware asequible.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) con `--policy.path=Leeyounggi/smolvla_policy`; el entrenamiento se realiza con `lerobot-train` y `--policy.device=cuda`.
- Latencia y throughput: no disponibles; el dataset se grabó a 30 FPS, lo que sugiere un objetivo de control en torno a esa frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leeyounggi/smolvla_policy | ~450 M | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos VLA (p. ej. OpenVLA, pi0) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas. La única referencia directa es el modelo base `lerobot/smolvla_base`, del que este repositorio es un fine-tuning.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea y un único robot (Alice M1) con una configuración de tres cámaras; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- El dataset de entrenamiento es muy pequeño (20 episodios), lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminación, posiciones de objetos o distractores.
- La model card no reporta evaluación en robot real, por lo que no hay evidencia publicada de tasa de éxito.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos de lenguaje; al ser una política de acción, el riesgo principal es la ejecución de acciones incorrectas en el robot.
- No hay soporte multilingüe documentado; la instrucción de tarea se proporciona en inglés en los ejemplos.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado antes de producción.
- El repositorio tiene muy pocas descargas (35) y ningún "like", lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación (2026-12-11) y actualización (2026-12-16) son posteriores a la información de entrenamiento típica; conviene verificar la integridad del repositorio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Leeyounggi/smolvla_policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/Leeyounggi/pick_and_place
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Leeyounggi/pick_and_place
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
