# ases200q2/UR10_RTDE_SpaceMouse_EE_pick_and_place_object_tabletop_demo_v3_d455_s3_s7_cle_03f452fc

## Resumen

Este repositorio contiene una política de robótica entrenada con el método ACT (Action Chunking with Transformers), una técnica de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en Hugging Face mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. Está asociado a un dataset concreto de demostraciones de teleoperación para una tarea de pick and place sobre mesa con un brazo UR10 controlado mediante RTDE y SpaceMouse.

El modelo resuelve el problema de generar comandos de control de extremo a extremo (end-effector) a partir de observaciones visuales y de estado, aprendiendo directamente de demostraciones humanas. Su relevancia radica en que ejemplifica el flujo completo de LeRobot: dataset de teleoperación, entrenamiento de política ACT y despliegue de inferencia sobre hardware real. Con 51,6 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a una tarea específica y no a propósito general.

Es importante señalar que no se trata de un modelo de lenguaje: es una política de control robótico. Por tanto, aspectos como longitud de contexto, idiomas o benchmarks de razonamiento no aplican en el sentido habitual y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.626.631 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observación por episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (política robótica; no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice chunks de acciones (secuencias cortas de comandos) en lugar de una acción por paso. Esta estrategia de chunking reduce el error de acumulación típico de las políticas paso a paso y suele lograr tasas de éxito elevadas en tareas manipulativas. El modelo se entrena a partir de datos de teleoperación, en este caso el dataset `ases200q2/UR10_RTDE_SpaceMouse_EE_pick_and_place_object_tabletop_demo_v3_d455_s3_s7_clean`, que recoge demostraciones de una tarea de pick and place sobre mesa con un UR10.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO, ya que no es habitual en políticas de imitación y la model card no lo especifica. Tampoco se documentan innovaciones adicionales más allá del propio mecanismo de action chunking descrito en el paper de ACT (arXiv:2304.13705).

## Capacidades

- Control robótico de extremo a extremo para tareas de pick and place sobre mesa.
- Aprendizaje por imitación a partir de demostraciones de teleoperación (RTDE + SpaceMouse).
- Predicción de chunks de acciones para reducir el error acumulado.
- Inferencia sobre hardware real mediante `lerobot-record` con `--policy.path`.
- Integración con el ecosistema LeRobot para entrenamiento y evaluación.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de pick and place en laboratorio: el modelo ejecuta la tarea de recogida y colocación de objetos sobre mesa para la que fue entrenado, sirviendo como base para prototipos de manipulación con UR10.
- Evaluación de pipelines de aprendizaje por imitación: permite reproducir el flujo completo de LeRobot (dataset, entrenamiento, inferencia) y medir tasas de éxito con `lerobot-record` y `--episodes`.
- Base para fine-tuning en tareas similares: al ser una política ACT compacta (51,6 M de parámetros), puede reentrenarse con nuevos datasets de teleoperación para variantes de la misma tarea.
- Docencia e investigación en robótica: útil para demostrar el funcionamiento de ACT y del ecosistema LeRobot en entornos académicos con hardware UR10.
- Prototipado rápido de control de extremo a extremo: permite validar la integración RTDE + SpaceMouse en un brazo UR10 antes de escalar a producción.
- Referencia para comparación de políticas: sirve como punto de partida para contrastar ACT con otros métodos de imitación sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros (51,6 M) y el tamaño del repo (0,2 GB).
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) con `--policy.device=cuda`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT para tareas equivalentes) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo específico para una única tarea (pick and place sobre mesa con UR10); no generaliza a otras tareas sin reentrenamiento.
- Depende del dataset de teleoperación concreto; cambios en el entorno, los objetos o la configuración del robot pueden degradar el rendimiento.
- No es un modelo de lenguaje: no procesa texto, no responde a instrucciones en lenguaje natural ni soporta tool calling.
- Riesgo de fallo en condiciones no vistas durante el entrenamiento (variaciones de iluminación, posiciones de objetos, etc.).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset asociado y del hardware.
- No se documentan sesgos, tasas de éxito ni métricas de robustez en la información disponible.
- Para producción, es necesario validar la política en el hardware real y establecer mecanismos de seguridad en el brazo UR10.

## Enlaces

- Hugging Face: https://huggingface.co/ases200q2/UR10_RTDE_SpaceMouse_EE_pick_and_place_object_tabletop_demo_v3_d455_s3_s7_cle_03f452fc
- Dataset: https://huggingface.co/datasets/ases200q2/UR10_RTDE_SpaceMouse_EE_pick_and_place_object_tabletop_demo_v3_d455_s3_s7_clean
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
