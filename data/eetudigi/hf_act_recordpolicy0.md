# eetudigi/hf_act_recordpolicy0

## Resumen

`eetudigi/hf_act_recordpolicy0` es una política de imitación para robótica basada en Action Chunking with Transformers (ACT), el método presentado en el paper arXiv:2304.13705. En lugar de predecir una acción individual por paso, el modelo predice fragmentos cortos de acciones (action chunks), lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación aprendidas a partir de datos de teleoperación. Ha sido entrenada y publicada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robots reales.

El modelo está especializado en una única tarea concreta: "Grab the yellow cap", ejecutada por un robot `so_follower` (SO-100/SO-101 de LeRobot) equipado con dos cámaras (`wrist` y `top`) a resolución 640x480 y 30 FPS. Consume un vector de estado de 6 dimensiones junto con las dos imágenes y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros, es un modelo compacto que puede ejecutarse en GPUs de consumo.

Su relevancia es la de un artefacto reproducible de aprendizaje por imitación: el dataset, la configuración de entrenamiento y el pipeline de despliegue están documentados, lo que permite replicar el flujo completo (grabación de datos, entrenamiento con `lerobot-train` y ejecución con `lerobot-rollout`) sin infraestructura propietaria. No es un modelo de propósito general ni un LLM, sino una política visuomotora de un solo task.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación definida por la configuración de ACT, no documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo visuomotor, sin entrada ni salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), `observation.images.wrist` (3, 480, 640), `observation.images.top` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tipo de robot | `so_follower` |
| Camaras | `wrist`, `top` |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un encoder de imágenes y un decodificador que genera chunks de acciones. La predicción por chunks (varias acciones futuras por inferencia) mitiga el problema de acumulación de errores típico de las políticas que predicen un solo paso, y suele traducirse en tasas de éxito más altas sobre datos teleoperados. El modelo consume el estado propioceptivo de 6 dimensiones y dos vistas de cámara, y emite comandos de 6 dimensiones, lo que encaja con la morfología del `so_follower`.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `eetudigi/record-test_20261104_175931`, compuesto por 25 episodios y 11.461 frames a 30 FPS, todos correspondientes a la tarea "Grab the yellow cap". La configuración fue de 10.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el número de tokens (no aplica), la composición del dataset más allá de los episodios indicados, ni si hubo etapas de RLHF o DPO (no procede en este tipo de política). Tampoco se describen innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control visuomotor de manipulación: genera comandos de acción de 6 dimensiones a partir de estado propioceptivo y dos cámaras RGB.
- Aprendizaje por imitación: reproduce la tarea "Grab the yellow cap" tal y como fue teleoperada.
- Predicción por chunks de acciones: emite secuencias cortas de acciones en cada inferencia, lo que estabiliza la ejecución.
- Entrada multimodal: fusiona estado de 6 dimensiones con dos imágenes de 480x640.
- Integración con LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable con `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-step, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Recogida automatizada de objetos en línea de laboratorio: el modelo ejecuta la tarea "Grab the yellow cap" sobre un `so_follower`, adecuado para demostrar pipelines de manipulación con dos cámaras y estado propioceptivo.
- Prototipado de aprendizaje por imitación: sirve como referencia reproducible para validar el flujo completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas propias.
- Benchmark interno de políticas ACT: al estar documentados los hiperparámetros y el dataset, permite comparar variantes de entrenamiento sobre la misma tarea y hardware.
- Educación y formación en robótica: el modelo y su dataset asociado permiten a estudiantes inspeccionar cómo se comporta una política visuomotora real y qué fallos aparecen.
- Pruebas de integración hardware-software: útil para verificar calibración de cámaras `wrist` y `top`, puerto del robot y frecuencia de 30 FPS en un entorno controlado.
- Base para fine-tuning en tareas similares: al ser un checkpoint ACT de 51,7 M de parámetros, puede reentrenarse con `lerobot-train` sobre nuevos datasets de manipulación con morfología similar.
- Demostración de despliegue en GPU de consumo: por su tamaño, es viable ejecutar la inferencia en estaciones de trabajo modestas durante sesiones de 60 segundos o más con `--duration`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"), por lo que no existen tasas de éxito, métricas de MMLU, HumanEval, GSM8K ni equivalentes para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors (≈0,2 GB en fp32), la huella es muy reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; no se documentan modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; no se especifican modelos mínimos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la ejecución se plantea a 30 FPS según el dataset, pero no se publican mediciones de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eetudigi/hf_act_recordpolicy0` | 51,7 M | no disponible | Manipulación (grab yellow cap) | no disponible | Hugging Face, 21 descargas |
| Políticas ACT de LeRobot (referencia) | variable | no disponible | Manipulación genérica | según repositorio | Hugging Face / LeRobot |
| Políticas Diffusion Policy (referencia) | variable | no disponible | Manipulación genérica | según repositorio | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada. La comparación se limita a la categoría (políticas de imitación para robótica integradas en LeRobot) y no a métricas de éxito, ya que este modelo carece de evaluación publicada.

## Limitaciones y advertencias

- Especialización extrema: solo ha sido entrenado para la tarea "Grab the yellow cap"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- Dependencia del hardware: requiere un robot `so_follower` y dos cámaras `wrist` y `top` con los nombres e índices exactos usados en el entrenamiento; cualquier cambio en la configuración invalida la política.
- Dataset pequeño: 25 episodios y 11.461 frames son una base limitada, lo que incrementa el riesgo de sobreajuste a las condiciones de grabación.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- Sin soporte de texto ni multilingüe: no es aplicable como modelo de lenguaje, chatbot ni generador de código.
- Riesgo de alucinación en el sentido de acciones incorrectas: como política de imitación, puede producir comandos erráticos fuera de la distribución de entrenamiento.
- Idiomas no disponibles: no procede, al no existir entrada o salida textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eetudigi/hf_act_recordpolicy0
- Dataset de entrenamiento: https://huggingface.co/datasets/eetudigi/record-test_20261104_175931
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=eetudigi/record-test_20261104_175931
