# IanHHH698/pi05_train_gb200

## Resumen

π₀.₅ (Pi05) es un modelo de visión-lenguaje-acción (VLA) desarrollado por Physical Intelligence, diseñado para la generalización en entornos abiertos de robótica. Evoluciona el modelo π₀ con el objetivo de generalizar a entornos y situaciones completamente nuevos que no se vieron durante el entrenamiento. La implementación utilizada aquí es la adaptación de LeRobot, derivada del repositorio OpenPI de la compañía.

El modelo que nos ocupa, `IanHHH698/pi05_train_gb200`, es un ajuste fino (fine-tune) del checkpoint base `lerobot/pi05_libero_base`, entrenado específicamente para la tarea de manipulación robótica "close_drawer" sobre un robot Panda. Con aproximadamente 4.140 millones de parámetros y un repositorio de 9,4 GB, se distribuye en formato safetensors y se ejecuta mediante la librería LeRobot.

Es relevante como ejemplo práctico de cómo adaptar un VLA de propósito general a una tarea concreta mediante imitation learning, consumiendo observaciones multimodales (dos cámaras y estado propioceptivo) y produciendo acciones de 7 dimensiones. El modelo está publicado bajo licencia Gemma y no cuenta aún con descargas ni interacciones en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), derivada de π₀.₅ de Physical Intelligence |
| Parametros totales | 4.143.404.816 (≈4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto libre) |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.7.0 |
| Modelo base | lerobot/pi05_libero_base |
| Tipo de robot | Panda |
| Camaras | primary, wrist |
| Tamano del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅ de Physical Intelligence, un modelo de visión-lenguaje-acción que combina percepción visual, comprensión del lenguaje y generación de acciones motoras. La implementación concreta es la de LeRobot, adaptada del repositorio OpenPI. El modelo consume dos flujos de imagen de 256×256 píxeles (cámara primaria y de muñeca), junto con estado propioceptivo del robot: estado cartesiano (6), pinza (1), articulaciones (7), objetivo (6) y un vector de estado agregado de 20 dimensiones. Produce como salida un vector de acción de 7 dimensiones.

El ajuste fino se realizó sobre el dataset `IanHHH698/ian_telop_helloworld_v2`, compuesto por 100 episodios y 13.976 fotogramas a 15 FPS, todos ellos de la tarea "close_drawer". La configuración de entrenamiento fue de 20.000 pasos, batch size de 32, optimizador AdamW, tasa de aprendizaje de 2,5e-05 y semilla 1000. No se dispone de información sobre la composición completa del dataset original de π₀.₅ ni sobre si el ajuste fino incluyó etapas de RLHF o DPO; los datos disponibles solo cubren el proceso de fine-tuning supervisado sobre el dataset citado.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones para un robot Panda en la tarea de cerrar un cajón.
- Percepción visual multimodal mediante dos cámaras (primaria y de muñeca) con resolución de 256×256.
- Integración de estado propioceptivo del robot (posición cartesiana, articulaciones, pinza y objetivo).
- Ejecución de políticas de imitación entrenadas sobre demostraciones de teleoperación.
- Despliegue mediante el comando `lerobot-rollout` con estrategia base.
- Ajuste fino adicional a partir del modelo base con `lerobot-train`.
- No se dispone de información sobre tool calling, agentes multi-paso, capacidades multilingües o modos de razonamiento explícito, ya que el modelo está orientado a control robótico y no a generación de texto libre.

## Casos de uso

- Cierre automatizado de cajones en un robot Panda: el modelo ejecuta la política entrenada para la tarea "close_drawer" mediante `lerobot-rollout`, usando las dos cámaras y el estado propioceptivo como entrada.
- Investigación en imitation learning: sirve como punto de partida para estudiar cómo un VLA de propósito general se adapta a una tarea concreta con solo 100 episodios y 13.976 fotogramas.
- Reentrenamiento sobre nuevas tareas de manipulación: partiendo del modelo base `lerobot/pi05_libero_base`, se puede ajustar con `lerobot-train` sobre datasets propios para otras tareas de pinza y brazo.
- Validación de pipelines de LeRobot: útil para probar el flujo completo de grabación, entrenamiento, despliegue y evaluación con la versión 0.7.0 de la librería.
- Benchmark de generalización en robótica: permite evaluar hasta qué punto un modelo entrenado en un entorno concreto generaliza a posiciones de objetos o condiciones de iluminación distintas.
- Docencia y divulgación: ejemplo reproducible de fine-tuning de un VLA con configuración de entrenamiento documentada (pasos, batch, optimizador, learning rate y semilla).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y que no se ha rellenado la tabla de evaluación con tasas de éxito en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,14 mil millones de parámetros en safetensors, una estimación orientativa en FP16 rondaría los 8-9 GB de pesos, a los que habría que sumar el estado del optimizador y activaciones en entrenamiento.
- GPU recomendadas: no especificadas por el autor. El nombre del repositorio (`pi05_train_gb200`) sugiere entrenamiento en una GPU GB200 de NVIDIA, aunque no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado; por tamaño de parámetros, una GPU con 16 GB o más podría alojar los pesos en precisión reducida, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot 0.7.0 mediante `lerobot-rollout` (estrategia base) y `lerobot-train` para reentrenamiento. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IanHHH698/pi05_train_gb200 | ≈4,14 mil millones | no disponible | Cerrar cajón (Panda) | Gemma | Hugging Face |
| lerobot/pi05_libero_base | no disponible | no disponible | VLA base para fine-tuning | no disponible en la informacion | Hugging Face |
| π₀ (Pi0) de Physical Intelligence | no disponible en la informacion | no disponible | VLA de propósito general | no disponible en la informacion | OpenPI |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estos modelos. La comparativa se limita a aspectos de disponibilidad, licencia y tarea objetivo.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea "close_drawer" sobre un robot Panda; no se espera que funcione en otras tareas sin reentrenamiento.
- No se han publicado resultados de evaluación, por lo que se desconoce la tasa de éxito real en robot físico.
- El dataset de entrenamiento es muy reducido (100 episodios, 13.976 fotogramas), lo que puede limitar la generalización a nuevas posiciones de objetos, iluminación o distracciones.
- La licencia es Gemma, lo que impone condiciones de uso que deben revisarse antes de un despliegue comercial.
- No hay información sobre sesgos, riesgo de alucinación en el sentido textual (no aplica directamente a un modelo de acciones) ni limitaciones idiomáticas.
- El repositorio no tiene descargas ni interacciones, por lo que no hay evidencia de la comunidad sobre su robustez.
- El nombre del repositorio sugiere entrenamiento en GB200, pero no se documenta el hardware exacto ni el tiempo de entrenamiento.
- No se dispone de información sobre cuantizaciones soportadas ni sobre latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IanHHH698/pi05_train_gb200
- Modelo base: https://huggingface.co/lerobot/pi05_libero_base
- Dataset de entrenamiento: https://huggingface.co/datasets/IanHHH698/ian_telop_helloworld_v2
- Blog de π₀.₅ de Physical Intelligence: https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: no disponible en la informacion proporcionada
- Guía de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=IanHHH698/ian_telop_helloworld_v2
