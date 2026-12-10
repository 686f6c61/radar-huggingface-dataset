# moonjongsul/kcare_hang_cup_pink_upper_smolvla_260923

## Resumen

Este modelo es un ajuste fino de SmolVLA, un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot. Lo publica el usuario moonjongsul y está especializado en una tarea robótica concreta: manipular vasos de color rosa en un entorno de laboratorio. El modelo parte de `lerobot/smolvla_base` y se ha entrenado con el dataset `smolvla_hang_cup_3cups_260921_260923_pink_upper`, lo que lo convierte en una política de imitación muy específica más que en un modelo de propósito general.

SmolVLA está pensado para ejecutarse en hardware de consumo, con un tamaño de aproximadamente 450 millones de parámetros, lo que permite desplegarlo en GPUs modestas. Su relevancia radica en que demuestra que es posible obtener políticas VLA funcionales sin necesidad de clústeres de GPU, aunque en este caso concreto el alcance se limita a la tarea para la que fue entrenado.

La ficha se basa en la información pública disponible en Hugging Face y en la model card del autor. No se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Libreria | lerobot |
| Tamano del repo | 6,3 GB |
| Dataset de entrenamiento | yunjuyoung64/smolvla_hang_cup_3cups_260921_260923_pink_upper |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para generar comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural. La arquitectura exacta (número de capas, dimensión de los embeddings, mecanismo de atención) no se detalla en la información proporcionada. El modelo base está documentado en el paper arXiv:2506.01844.

Este ajuste fino se ha entrenado mediante aprendizaje por imitación con el dataset indicado, que contiene demostraciones de la tarea de manipulación de vasos rosas. No se especifica el número de episodios, tokens ni si se aplicaron técnicas de RLHF o DPO. El entrenamiento se realizó con LeRobot, la librería de Hugging Face para robótica, y el resultado se publicó como política lista para evaluar con `lerobot-record`.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de robots tipo SO-100 follower (según el ejemplo de la model card).
- Ejecución de tareas de manipulación específicas: agarre y manipulación de vasos rosas.
- Integración con el ecosistema LeRobot para entrenamiento y evaluación.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Manipulación de vasos en laboratorio: el modelo puede ejecutar la tarea de agarre y colocación de vasos rosas para la que fue entrenado, usando las observaciones de cámara del robot SO-100.
- Evaluación de políticas VLA: sirve como punto de partida para comparar el rendimiento de SmolVLA en tareas de manipulación con otras políticas de LeRobot.
- Reproducción de experimentos: permite reproducir el entrenamiento y la evaluación descritos en la model card con el dataset público.
- Docencia e investigación en robótica: útil para demostrar el flujo completo de entrenamiento y despliegue de una política VLA en hardware de consumo.
- Prototipado de automatización de laboratorio: puede adaptarse a tareas similares de clasificación o manipulación de objetos si se reentrena con nuevos datos.
- Pruebas de integración con LeRobot: sirve para validar pipelines de `lerobot-train` y `lerobot-record` en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors, el peso en FP32 ronda los 1,8 GB, por lo que cabría en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: no especificadas; el modelo base SmolVLA está diseñado para hardware de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-record`), con soporte para `--policy.path` apuntando a un checkpoint local o del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| moonjongsul/kcare_hang_cup_pink_upper_smolvla_260923 | 450 M | no disponible | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | Hugging Face |
| Otras políticas LeRobot (ACT, Diffusion Policy) | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para una tarea muy específica (vasos rosas) y no generaliza a otras tareas sin reentrenamiento.
- No se documentan sesgos conocidos, pero al ser un ajuste fino sobre un dataset concreto, puede heredar sesgos de las demostraciones.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede generar acciones incorrectas fuera de la distribución de entrenamiento.
- No se especifican limitaciones de contexto o idioma.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset.
- No hay información sobre robustez ante cambios de iluminación, posición de objetos o variaciones del entorno.
- El número de descargas (10) y likes (0) sugiere que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/moonjongsul/kcare_hang_cup_pink_upper_smolvla_260923)
- [Paper SmolVLA (arXiv:2506.01844)](https://huggingface.co/papers/2506.01844)
- [Documentación de LeRobot](https://huggingface.co/docs/lerobot/index)
- [Guía de entrenamiento de LeRobot](https://huggingface.co/docs/lerobot/il_robots#train-a-policy)
- [Repositorio LeRobot en GitHub](https://github.com/huggingface/lerobot)
- [Modelo base lerobot/smolvla_base](https://huggingface.co/lerobot/smolvla_base)
- [Dataset de entrenamiento](https://huggingface.co/datasets/yunjuyoung64/smolvla_hang_cup_3cups_260921_260923_pink_upper)
