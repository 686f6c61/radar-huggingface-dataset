# Lerone1980/block_in_tub_policy

## Resumen

`Lerone1980/block_in_tub_policy` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), implementada en la librería LeRobot de Hugging Face. El modelo aprende por imitación a partir de datos de teleoperación y predice bloques cortos de acciones en lugar de pasos individuales, lo que reduce el error acumulado en tareas de manipulación. Lo publica el usuario Lerone1980 el 24 de diciembre de 2026 con licencia Apache 2.0.

El objetivo concreto de esta política es la tarea "Block in tub" sobre un robot de tipo `so_follower`, con dos cámaras (`top` y `wrist`) a 480x640 y 30 FPS. Recibe el estado del robot (vector de 6 componentes) y las imágenes de ambas cámaras, y produce un vector de acción también de 6 componentes. El checkpoint tiene 51.668.614 parámetros según los metadatos del Hub y el repositorio ocupa 0,2 GB.

Su relevancia es acotada: no es un modelo de propósito general ni un modelo de lenguaje, sino una política de imitación específica para una tarea y un robot concretos. Resulta útil como ejemplo reproducible del flujo de entrenamiento y despliegue de ACT con LeRobot, y como base para quien quiera reentrenar o evaluar políticas de manipulación con el mismo pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer para imitación con predicción de chunks de acciones |
| Parametros totales | 51.668.614 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; consume observaciones por paso, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot (version 0.6.1 en el entrenamiento) |
| Pipeline | robotics |
| Robot | so_follower |
| Camaras | top, wrist |
| Entrada observation.state | vector de forma (6,) |
| Entrada observation.images.top | imagen (3, 480, 640) |
| Entrada observation.images.wrist | imagen (3, 480, 640) |
| Salida action | vector de forma (6,) |
| Dataset de entrenamiento | Lerone1980/block_in_tub_20261222_074229 (50 episodios, 30.000 frames, 30 FPS) |
| Tarea | "Block in tub" |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación descrito en el artículo arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo genera un chunk de acciones futuras, lo que mitiga el problema de compounding error típico de las políticas paso a paso y permite frecuencias de control más estables. La arquitectura es un transformer con codificador de imágenes y un decodificador que atiende a las observaciones y a las acciones previas del chunk. Los metadatos indican 51.668.614 parámetros totales, coherente con una política visual de este tipo.

El entrenamiento se realizó con LeRobot 0.6.1 durante 50.000 pasos, con batch size 8, optimizador AdamW y learning rate de 1e-05, semilla 1000. Los datos provienen de 50 episodios teleoperados (30.000 frames a 30 FPS) de la tarea "Block in tub" sobre un robot `so_follower` con dos cámaras. No se documenta en la información disponible el uso de RLHF, DPO ni refuerzo; se trata de aprendizaje por imitación supervisado sobre demostraciones.

## Capacidades

- Control robótico por imitación para la tarea "Block in tub" sobre el robot `so_follower`.
- Fusión de dos vistas visuales (`top` y `wrist`) con el estado proprioceptivo del robot (vector de 6 componentes).
- Predicción de chunks de acciones de 6 componentes para control a 30 FPS.
- Ejecución en bucle con `lerobot-rollout` durante una duración configurable (por ejemplo, 60 segundos) o de forma indefinida.
- Integración con el ecosistema LeRobot para grabación de datos, entrenamiento y despliegue.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento extendido ni de entrada de audio.

## Casos de uso

- Investigación en aprendizaje por imitación: reproduce el pipeline completo de ACT con LeRobot para estudiar el efecto de distintos hiperparámetros (pasos, batch size, learning rate) sobre una tarea de manipulación concreta.
- Benchmark propio de manipulación: sirve como referencia base frente a políticas propias entrenadas con el mismo dataset de 50 episodios, permitiendo comparar tasas de éxito en la tarea "Block in tub".
- Prototipado de robots de bajo coste: despliega en un `so_follower` con dos cámaras USB mediante `lerobot-rollout` para validar el flujo de teleoperación, grabación y ejecución autónoma.
- Recogida de datos adicionales: la ejecución de la política en modo `base` (sin grabación) permite observar su comportamiento y decidir qué episodios nuevos conviene grabar para reentrenar.
- Docencia y demostraciones: ejemplo mínimo y autocontenido (0,2 GB de repo, licencia Apache 2.0) para enseñar el ciclo completo de una política de imitación en robótica.
- Base para fine-tuning en tareas relacionadas: al estar entrenada con LeRobot 0.6.1, se puede reentrenar o adaptar el checkpoint a nuevas tareas de manipulación con el mismo robot y disposición de cámaras.
- Punto de partida para comparativas entre métodos (ACT frente a difusión u otras políticas): permite medir el coste y rendimiento de un baseline transformer en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros y dos imágenes de 3x480x640, el requisito de memoria es modesto, pero no se han publicado cifras.
- GPU recomendadas: no disponibles; la guía de LeRobot apunta a `--policy.device=cuda` para el entrenamiento, sin modelos de GPU concretos citados para la inferencia.
- Compatibilidad con GPU de consumo: no está documentada de forma explícita; el tamaño del modelo sugiere que es viable en GPU de consumo, pero no se aportan datos que lo confirmen.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) con la librería `lerobot`; el entrenamiento se lanza con `lerobot-train`. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.
- Requisitos adicionales: robot `so_follower`, dos cámaras compatibles con OpenCV a 480x640 y 30 FPS, y el puerto del robot configurado en la CLI.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lerone1980/block_in_tub_policy | 51.668.614 | no disponible (no aplica) | safetensors | Apache 2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en el Hub de LeRobot | no disponible | no disponible | safetensors | variable según repo | Hugging Face |
| Otras políticas de imitación en LeRobot (p. ej. difusión) | no disponible | no disponible | safetensors | variable según repo | Hugging Face |

No se dispone en la información proporcionada de comparativas numéricas con modelos equivalentes de la misma categoría y tamaño. Cualquier comparación cuantitativa requeriría datos de evaluación que la model card no incluye.

## Limitaciones y advertencias

- Política específica de una sola tarea ("Block in tub") y de un robot concreto (`so_follower`): no es reutilizable sin reentrenamiento o ajuste a otro robot, tarea o disposición de cámaras.
- No se han publicado resultados de evaluación en robot real, por lo que se desconoce la tasa de éxito y la robustez ante variaciones de iluminación, posición de objetos o distractores.
- Entrenada con solo 50 episodios y 30.000 frames: es probable una cobertura limitada de estados y condiciones de la tarea.
- No es un modelo de lenguaje: no soporta idiomas, generación de texto, tool calling, agentes ni razonamiento multi-paso; cualquier evaluación en esas dimensiones no aplica.
- Riesgo de alucinación en el sentido clásico no aplica, pero sí el riesgo de fallar o actuar de forma incorrecta fuera de la distribución de entrenamiento.
- Requiere sincronización de observaciones (estado y ambas cámaras) y nombres de cámara coincidentes con los claves de observación usadas en el entrenamiento (`top` y `wrist`).
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de LeRobot y de hardware robótico no evaluado en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso o validación.
- No se dispone de información sobre sesgos, datos sensibles o calidad de las demostraciones de teleoperación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lerone1980/block_in_tub_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Lerone1980/block_in_tub_20261222_074229
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Lerone1980/block_in_tub_20261222_074229
- Artículo ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
