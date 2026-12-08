# lenawngr/ACT_pick-place_L_nv_default_v2

## Resumen

ACT_pick-place_L_nv_default_v2 es una política de aprendizaje por imitación para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario lenawngr en Hugging Face. El modelo no es un modelo de lenguaje: es un controlador visuomotor entrenado para ejecutar una tarea concreta de manipulación (pick-and-place) sobre un robot SO-101, a partir del dataset de teleoperación lenawngr/pick-place_so101. Se distribuye con la librería LeRobot de Hugging Face y el pipeline declarado es robotics.

El método ACT, descrito en el artículo arXiv 2304.13705, predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y estabiliza el control. La política tiene 51.668.614 parámetros en formato safetensors y un repositorio de 0,2 GB, con licencia Apache 2.0. Es relevante como ejemplo reproducible de entrenamiento de políticas de imitación con LeRobot y como punto de partida para tareas de pick-and-place con brazos SO-100/SO-101.

La ficha se limita a lo declarado en la model card y en los metadatos del repositorio. No se han publicado resultados de benchmarks, idiomas soportados ni detalles del dataset de entrenamiento más allá de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación visuomotora |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer que mapea observaciones (imágenes de cámara y estado de las articulaciones) a secuencias de acciones. En lugar de predecir una sola acción por paso, genera un chunk de k acciones futuras y las ejecuta de forma agregada, lo que mitiga el error acumulado típico de las políticas paso a paso. La variante entrenada aquí corresponde a la implementación de LeRobot y se ha ajustado sobre el dataset de teleoperación lenawngr/pick-place_so101, asociado a un robot SO-101.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, el número de episodios ni si se aplicaron técnicas de regularización adicionales. Tampoco se documentan innovaciones específicas más allá del propio mecanismo de action chunking descrito en el artículo original. El entrenamiento se realizó con `lerobot-train` y el despliegue con `lerobot-record`, según los comandos incluidos en la model card.

## Capacidades

- Control visuomotor para tareas de manipulación: predice secuencias de acciones articulares a partir de observaciones de cámara y estado del robot.
- Ejecución de pick-and-place sobre el robot SO-101, según el nombre y el dataset asociado.
- Aprendizaje por imitación a partir de datos de teleoperación, sin necesidad de recompensas explícitas.
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y registro de episodios mediante CLI.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües, de visión general ni de audio: la visión se limita a la observación del entorno de la tarea.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea sobre un SO-101 tras el entrenamiento con teleoperación, adecuada para prototipos de manipulación repetitiva.
- Reproducción de experimentos de imitación: sirve como referencia para comparar variantes de ACT con LeRobot sobre el mismo dataset.
- Base para fine-tuning en tareas similares: al ser una política pequeña (51,7 M de parámetros) y con licencia Apache 2.0, puede reentrenarse con nuevos datos de teleoperación.
- Evaluación de pipelines de robot learning: útil para validar el flujo `lerobot-train` / `lerobot-record` antes de escalar a tareas más complejas.
- Docencia y formación: ejemplo didáctico de entrenamiento de políticas visuomotoras con datos teleoperados.
- Pruebas de integración hardware-software: permite verificar la comunicación con el brazo SO-101 y las cámaras en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (51,7 M de parámetros, repo de 0,2 GB), es previsible que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del checkpoint sugiere que sí, sin dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una tarea concreta (pick-and-place) y un robot concreto (SO-101); no generaliza a otras tareas sin reentrenamiento.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas de robustez en la información disponible.
- Dependencia del dataset de teleoperación: el rendimiento queda condicionado por la calidad y cobertura de lenawngr/pick-place_so101, cuyos detalles no se documentan.
- Idiomas no aplicables: no es un modelo de lenguaje, por lo que no procede evaluar capacidades multilingües.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las dependencias de LeRobot y del hardware.
- Sin información sobre sesgos: no se documentan sesgos conocidos, aunque al ser un modelo robótico el riesgo principal es el fallo de ejecución física.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lenawngr/ACT_pick-place_L_nv_default_v2
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset asociado: lenawngr/pick-place_so101 (referenciado en la model card)
