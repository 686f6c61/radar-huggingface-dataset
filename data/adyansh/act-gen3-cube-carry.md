# Adyansh/act-gen3-cube-carry

## Resumen

`Adyansh/act-gen3-cube-carry` es una política de manipulación robótica basada en ACT (Action Chunking Transformer) implementada con la librería LeRobot de Hugging Face. La desarrolla el usuario Adyansh como parte de su stack de manipulación diestra `deft`, y está entrenada para la tarea concreta de transportar un cubo con un brazo robótico Kinova Gen3 equipado con una pinza Robotiq 2F-85 en el simulador Isaac Sim.

El modelo se entrenó durante 80.000 pasos sobre el dataset `Adyansh/gen3-cube-carry` y se distribuye en formato safetensors con 51.680.904 parámetros, ocupando aproximadamente 0,2 GB en el repositorio. Es relevante como ejemplo de política de imitación reproducible en simulación (no se ha probado en un brazo físico), útil para quienes desarrollan pipelines de aprendizaje por imitación con LeRobot y quieren evaluar o extender políticas ACT para manipulación pick-and-place.

Al tratarse de un modelo de robótica y no de un modelo de lenguaje, muchas de las especificaciones habituales (idiomas, contexto, cuantización) no aplican y se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación de LeRobot |
| Parámetros totales | 51.680.904 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo es una política ACT (Action Chunking Transformer), una arquitectura de aprendizaje por imitación que predice secuencias de acciones ("chunks") a partir de observaciones (típicamente imágenes de cámara y estado del robot) mediante un transformer con un encoder visual y un decoder autorregresivo. En LeRobot, `ACTPolicy` implementa esta arquitectura y se carga con `ACTPolicy.from_pretrained("Adyansh/act-gen3-cube-carry")`.

El entrenamiento se realizó durante 80.000 pasos sobre el dataset `Adyansh/gen3-cube-carry`, generado en el simulador Isaac Sim con un brazo Kinova Gen3 y pinza Robotiq 2F-85. La tarea es transportar un cubo. No se dispone de información sobre número de episodios, composición del dataset, aumentos de datos ni técnicas de regularización más allá de lo indicado en la model card.

## Capacidades

- Generación de acciones de manipulación robótica para la tarea concreta de transportar un cubo.
- Política de imitación entrenada en simulación (Isaac Sim) con el brazo Kinova Gen3 y pinza Robotiq 2F-85.
- Integración con la librería LeRobot mediante `ACTPolicy.from_pretrained`.
- Compatible con el stack `deft` del autor para manipulación diestra.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: es una política de robótica especializada.

## Casos de uso

- Evaluación de políticas ACT en simulación: cargar el modelo con LeRobot e integrarlo en un entorno Isaac Sim para reproducir la tarea de transporte de cubo y medir tasas de éxito.
- Punto de partida para fine-tuning en tareas de pick-and-place: reutilizar los pesos como inicialización y reentrenar sobre un dataset propio con el mismo robot o uno similar.
- Benchmark de referencia para comparar políticas de imitación: usar esta política como baseline frente a otras arquitecturas (Diffusion Policy, VLA) en la misma tarea simulada.
- Desarrollo de pipelines de manipulación con LeRobot: servir de ejemplo reproducible de extremo a extremo (dataset, entrenamiento, checkpoint, carga) para equipos que adoptan LeRobot.
- Investigación en transferencia sim-a-real: emplear la política como caso de estudio para analizar la brecha entre simulación y brazo físico antes de desplegar en hardware.
- Educación y demos de robótica: ilustrar el flujo completo de entrenamiento de una política ACT con un modelo pequeño (51,7 M de parámetros, 0,2 GB) que se ejecuta en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors (0,2 GB), la huella de pesos es inferior a 1 GB en FP32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna.
- Opciones de despliegue: LeRobot (`ACTPolicy.from_pretrained`), integración con Isaac Sim para ejecución en simulación. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas de robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Entrenado y ejecutado únicamente en simulación (Isaac Sim); nunca se ha probado en un brazo físico, por lo que el rendimiento sim-a-real es desconocido.
- Especializado en una única tarea (transporte de un cubo) y un único robot (Kinova Gen3 + Robotiq 2F-85); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso, pero conviene revisar los términos completos antes de producción.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni soporte conocido.
- No dispone de información sobre sesgos, alucinación o idiomas porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Adyansh/act-gen3-cube-carry
- Dataset: https://huggingface.co/datasets/Adyansh/gen3-cube-carry
- Repositorio del stack deft: https://github.com/Adyansh04/deft
- Librería LeRobot: https://github.com/huggingface/lerobot
