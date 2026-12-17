# GerardSD19/g1-cupstack-act-it2

## Resumen

`GerardSD19/g1-cupstack-act-it2` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación publicado en el artículo arXiv 2304.13705. El modelo ha sido entrenado y subido al Hub con la librería LeRobot de Hugging Face, y está asociado al dataset `GerardSD19/g1-cupstack-it2` (aparentemente una tarea de apilado de vasos sobre un robot G1). Su pipeline es `robotics`, no generación de texto: no es un modelo de lenguaje sino un policy de control para brazos robóticos.

La relevancia de ACT radica en que predice "chunks" de acciones cortas en lugar de pasos individuales, lo que reduce el error de composición y mejora las tasas de éxito en tareas de manipulación aprendidas de datos de teleoperación. El checkpoint tiene 51.673.736 parámetros y ocupa 0,2 GB en el repositorio, lo que lo hace ligero y desplegable en estaciones de trabajo con GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por episodios) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone de visión (codificador de imágenes) con un transformer que predice secuencias de acciones (chunks) de longitud fija en lugar de una única acción por paso. El objetivo es mitigar el error de composición típico de políticas que predicen paso a paso y permitir movimientos más suaves y coherentes. El modelo se entrena con datos de teleoperación, en este caso el dataset `GerardSD19/g1-cupstack-it2`, que presumiblemente contiene episodios de la tarea de apilado de vasos.

No se dispone de información sobre el número de tokens, composición del dataset, ni si se aplicó RLHF/DPO (no aplica en el contexto de políticas robóticas de imitación). Tampoco se detallan innovaciones adicionales más allá del propio mecanismo de action chunking descrito en el paper.

## Capacidades

- Control robótico por imitación para tareas de manipulación (apilado de vasos en este checkpoint concreto).
- Predicción de chunks de acciones (secuencias cortas) en lugar de acciones individuales.
- Entrada multimodal: observaciones visuales (cámara) y estado del robot.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) e inferencia/evaluación (`lerobot-record`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Apilado de vasos con robot G1: el checkpoint está entrenado específicamente para esta tarea y puede ejecutarse en bucle con `lerobot-record` sobre un robot `so100_follower` o similar, usando `--policy.path` apuntando a este repositorio.
- Reentrenamiento y ajuste fino: sirve como punto de partida para reentrenar ACT sobre nuevos datasets de teleoperación con `lerobot-train --policy.type=act`.
- Evaluación de políticas de imitación: útil para comparar tasas de éxito de ACT frente a otras políticas en tareas de manipulación con el mismo dataset.
- Investigación en action chunking: base reproducible para estudiar el efecto de la longitud de chunk y la arquitectura en tareas de precisión.
- Prototipado de pipelines de robótica con LeRobot: ejemplo funcional de extremo a extremo (dataset, entrenamiento, evaluación) para equipos que adoptan LeRobot.
- Benchmarking interno de hardware: al ser un modelo de ~51,7 M de parámetros y 0,2 GB, permite medir latencia de inferencia en GPU consumer sin gran inversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB), la inferencia cabe holgadamente en GPUs consumer (por ejemplo, RTX 3060/4060 con 8 GB) siempre que se añada el coste de las imágenes de entrada.
- GPU recomendadas: no disponible; el autor no especifica. Por tamaño, cualquier GPU con CUDA y al menos 4-6 GB de VRAM sería suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia/evaluación, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GerardSD19/g1-cupstack-act-it2 | 51.673.736 | no aplica | Política ACT para apilado de vasos | apache-2.0 | Hugging Face Hub |
| ACT original (paper 2304.13705) | no disponible | no aplica | Política ACT general | no disponible | Paper / código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, TDMPC) | no disponible | no aplica | Manipulación robótica | variable | Hugging Face Hub / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para una tarea y un robot concretos (apilado de vasos, presumiblemente G1); su generalización a otras tareas o morfologías no está garantizada.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento ni tareas de NLP.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de fallo de política fuera de la distribución de entrenamiento.
- No se han publicado métricas de éxito ni benchmarks; no hay evidencia cuantitativa de rendimiento en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero el dataset asociado (`GerardSD19/g1-cupstack-it2`) puede tener condiciones propias no detalladas aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y sin validación comunitaria.
- No se especifican requisitos de versión de LeRobot ni dependencias; conviene revisar la documentación oficial antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/GerardSD19/g1-cupstack-act-it2
- Dataset asociado: https://huggingface.co/datasets/GerardSD19/g1-cupstack-it2
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
