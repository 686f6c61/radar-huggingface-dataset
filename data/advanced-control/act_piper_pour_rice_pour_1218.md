# advanced-control/act_piper_pour_rice_pour_1218

## Resumen

`advanced-control/act_piper_pour_rice_pour_1218` es una política de imitación para robótica basada en Action Chunking with Transformers (ACT), el método presentado en el artículo arXiv 2304.13705. La desarrolla el usuario `advanced-control` y se ha entrenado y publicado con LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real. El modelo consume el estado articular del robot y tres cámaras (`camera_hand`, `camera_chest`, `camera_top`) a 360x640 y produce una acción de 7 dimensiones, típica de un brazo manipulador con pinza.

No es un modelo de lenguaje: es un policy de robótica de 51,67 millones de parámetros con licencia Apache 2.0, orientado a la tarea de verter arroz (pour rice) sobre un robot Piper. Su relevancia es práctica: permite replicar una política entrenada con 59 episodios teleoperados (110.376 fotogramas a 15 FPS) mediante los comandos `lerobot-rollout` y `lerobot-train`, sin necesidad de entrenar desde cero.

El repositorio ocupa 0,2 GB y está en formato safetensors, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (7,), `observation.images.camera_hand` (3, 360, 640), `observation.images.camera_chest` (3, 360, 640), `observation.images.camera_top` (3, 360, 640) |
| Salidas | `action` (7,) |
| Libreria | lerobot 0.6.1 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice chunks cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política combina un backbone transformer con codificación de las tres vistas de cámara y del estado articular, y un decodificador que genera la secuencia de acciones de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_pour_1218`: 59 episodios, 110.376 fotogramas a 15 FPS, tarea etiquetada como `"task"`. Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos; el método es puramente de imitación supervisada sobre datos teleoperados.

## Capacidades

- Generación de acciones de control para un brazo robótico de 7 grados de libertad (posición/orientación y pinza) a partir de observaciones multimodales.
- Percepción visual con tres cámaras simultáneas: mano, pecho y vista superior.
- Ejecución de la tarea específica de verter arroz sobre el robot Piper.
- Aprendizaje por imitación a partir de datos teleoperados; no requiere definición manual de recompensas.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Automatización de una celda de manipulación con robot Piper: la política ejecuta la tarea de verter arroz a partir de las tres cámaras y el estado articular, sustituyendo la teleoperación manual durante ciclos repetitivos.
- Recolección de datos y evaluación de políticas: usar `lerobot-rollout` con `--strategy.type=base` para rodar la política en el robot real y medir tiempos de ciclo antes de desplegar.
- Punto de partida para fine-tuning: reentrenar con `lerobot-train` sobre un dataset propio de la misma tarea para adaptar la política a nuevas posiciones de objeto o a un robot del mismo tipo.
- Investigación en aprendizaje por imitación: referencia reproducible de ACT con configuración completa (pasos, batch, learning rate, semilla) para comparar variantes de arquitectura o de aumentos de datos.
- Benchmark de infraestructura de inferencia robótica: medir latencia de inferencia con tres cámaras a 360x640 en GPU consumer frente a GPU de datacenter.
- Educación y prototipado: ejemplo didáctico de pipeline completo LeRobot (instalación, grabación de datos, entrenamiento y despliegue) con un modelo ya entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,67 millones de parámetros en safetensors (repo de 0,2 GB), la inferencia en FP32 requiere del orden de 0,2-0,5 GB de VRAM, más el coste de procesar tres imágenes de 360x640.
- GPU recomendadas: no disponibles de forma explícita; el entrenamiento se ejecutó con `--policy.device=cuda`, por lo que se asume GPU NVIDIA.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, dado el tamaño del modelo, aunque no hay cifras publicadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `advanced-control/act_piper_pour_rice_pour_1218` | 51,67 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sin resultados de evaluación: no hay tasa de éxito publicada en robot real, por lo que no se puede garantizar su funcionamiento fuera del entorno de entrenamiento.
- Especialización estrecha: entrenada para una única tarea ("task") y un robot Piper concreto; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Dependencia de las cámaras: requiere exactamente las tres vistas (`camera_hand`, `camera_chest`, `camera_top`) con la resolución y los nombres de observación usados en el entrenamiento.
- Dataset pequeño: 59 episodios y 110.376 fotogramas; la cobertura de posiciones, iluminación y distractores es limitada.
- Sesgos: no evaluados; el comportamiento queda sesgado por la distribución de los datos teleoperados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, código o razonamiento.
- Fecha de creación en el Hub: 2026-12-19, con 0 descargas y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_pour_1218
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_pour_1218
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_pour_1218
