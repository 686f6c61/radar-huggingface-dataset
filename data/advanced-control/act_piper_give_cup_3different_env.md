# advanced-control/act_piper_give_cup_3different_env

## Resumen

`advanced-control/act_piper_give_cup_3different_env` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Ha sido desarrollada por el usuario `advanced-control` y entrenada con LeRobot 0.6.1, la librería de Hugging Face para aprendizaje automático en robótica del mundo real. El modelo resuelve una tarea concreta de manipulación: entregar una taza en tres entornos distintos, usando un robot Piper con tres cámaras (mano, pecho y vista superior).

La política consume el estado articular del robot (vector de 7 dimensiones) y tres imágenes RGB de 360x640 píxeles, y produce un vector de acción de 7 dimensiones. Los pesos ocupan 51,67 millones de parámetros en formato safetensors, con un tamaño de repositorio de 0,2 GB. Se entrenó sobre 221 episodios y 104.371 fotogramas a 15 FPS, durante 100.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5.

Su relevancia radica en ser un ejemplo reproducible de entrenamiento de políticas de imitación con LeRobot y en publicar la configuración completa de entrenamiento y el dataset asociado, lo que facilita la replicación y el ajuste fino en tareas similares de robótica manipulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Entradas | observation.state (7,), observation.images.camera_hand (3, 360, 640), observation.images.camera_chest (3, 360, 640), observation.images.camera_top (3, 360, 640) |
| Salidas | action (7,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el artículo arXiv 2304.13705. En lugar de predecir una única acción por paso de tiempo, el modelo predice un fragmento (chunk) de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un codificador visual (procesa las tres cámaras) con un transformer que integra el estado articular y genera las acciones. El modelo aprende de datos de teleoperación y suele alcanzar tasas de éxito altas en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_give_cup_3different_env`, compuesto por 221 episodios y 104.371 fotogramas a 15 FPS. La configuración usó 100.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. La tarea registrada en el dataset es genérica ("task") y el modelo está especializado en la entrega de una taza en tres entornos diferentes. No se especifica en la información disponible si hubo aumento de datos, regularización o técnicas adicionales como decodificación especulativa.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones a partir de observaciones multimodales (estado articular y tres cámaras RGB).
- Aprendizaje por imitación: reproduce comportamientos de teleoperación para la tarea de entregar una taza.
- Procesamiento de visión multi-cámara: integra tres vistas simultáneas (mano, pecho y superior) a resolución 360x640.
- Control de robot manipulador tipo Piper con 7 grados de libertad (según la dimensionalidad del estado y la acción).
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia base.
- No dispone de capacidades de lenguaje natural, tool calling, agentes, razonamiento simbólico ni multilingüismo, al ser una política de robótica.

## Casos de uso

- Entrega de objetos en entornos domésticos o de laboratorio: el modelo ejecuta la tarea de dar una taza en tres configuraciones de entorno distintas, lo que permite evaluar su generalización a variaciones de posición y contexto.
- Replicación de experimentos de imitación robótica: al publicarse la configuración completa de entrenamiento (pasos, batch, optimizador, semilla) y el dataset, sirve como referencia para reproducir resultados con LeRobot.
- Ajuste fino para tareas de manipulación similares: el modelo puede servir como punto de partida para entrenar políticas de entrega de otros objetos o en otros robots Piper mediante `lerobot-train`.
- Integración en pipelines de investigación en robótica: permite comparar ACT frente a otros métodos de imitación en condiciones controladas con tres cámaras y 15 FPS.
- Evaluación de robustez multi-entorno: al haberse entrenado con tres entornos diferentes, es útil para estudiar la variabilidad de éxito en función de la configuración de la escena.
- Despliegue en robots de bajo coste con GPU consumer: el tamaño de 51,67 millones de parámetros y 0,2 GB de pesos facilita la inferencia en hardware modesto, aunque no se han publicado requisitos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,67 millones de parámetros en safetensors (0,2 GB), la inferencia en precisión completa requeriría aproximadamente 0,2 GB de pesos más el coste de procesar tres imágenes de 360x640, pero no se especifica una cifra oficial.
- GPU recomendadas: no disponible. Por el tamaño del modelo, es plausible que funcione en GPU consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--policy.path=advanced-control/act_piper_give_cup_3different_env`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 15 FPS, lo que sugiere que el bucle de control opera a esa frecuencia, pero no se publica latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. No se han encontrado en la búsqueda web alternativas de políticas ACT para el robot Piper ni modelos de imitación con la misma configuración de cámaras y tarea.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_give_cup_3different_env | 51.670.663 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado resultados de evaluación en robot real, por lo que se desconoce la tasa de éxito de la política.
- El modelo está especializado en una única tarea (entregar una taza) y en un robot concreto (Piper); no es una política generalista.
- La tarea del dataset está etiquetada de forma genérica como "task", lo que dificulta interpretar la variabilidad de la tarea.
- No hay información sobre sesgos, aunque al ser un modelo de imitación hereda los sesgos y limitaciones de los datos de teleoperación.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización deficiente fuera de las condiciones de entrenamiento (posiciones, iluminación, distractores).
- La licencia apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales del autor.
- No se dispone de requisitos de hardware oficiales ni de latencia medida, lo que complica la planificación de despliegue en producción.
- El modelo depende de la librería LeRobot 0.6.1 y de la API `lerobot-rollout`, por lo que cambios de versión podrían afectar la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_give_cup_3different_env
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_give_cup_3different_env
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_give_cup_3different_env
