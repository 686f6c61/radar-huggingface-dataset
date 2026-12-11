# advanced-control/act_piper_pour_rice_return

## Resumen

`advanced-control/act_piper_pour_rice_return` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario advanced-control en Hugging Face y entrenada con la librería LeRobot. No es un modelo de lenguaje: es un controlador robótico que traduce observaciones (estado articular de 7 dimensiones y tres cámaras RGB) en comandos de acción de 7 dimensiones. Su propósito concreto es ejecutar una tarea de manipulación sobre un robot Piper: verter arroz y volver a una posición de retorno.

El modelo resuelve el problema clásico de imitación de políticas visuomotoras de horizonte corto: en lugar de predecir una única acción por paso, ACT predice fragmentos (chunks) de acciones, lo que reduce el error acumulado y mejora la estabilidad de la ejecución. Con 51,67 millones de parámetros, es un modelo compacto que puede ejecutarse en tiempo real en hardware modesto.

Es relevante ahora porque forma parte del ecosistema LeRobot, que estandariza el entrenamiento, la evaluación y el despliegue de políticas robóticas en PyTorch, y porque demuestra un flujo completo de extremo a extremo: dataset de teleoperación (96 episodios, 29.177 fotogramas a 15 FPS), entrenamiento con ACT y publicación del checkpoint en el Hub. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), transformer con encoder visual y decodificador de chunks de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política por pasos con historial de observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de chunking de acciones: el modelo observa el estado y las imágenes y emite un bloque de acciones futuras en lugar de una sola. La entrada del modelo son tres cámaras (`camera_hand`, `camera_chest`, `camera_top`) con resolución 360x640 y tres canales, más un vector de estado de 7 dimensiones; la salida es un vector de acción de 7 dimensiones. El entrenamiento se realizó con LeRobot 0.6.1, optimizador AdamW, learning rate de 1e-5, batch size de 8, semilla 1000 y 100.000 pasos.

El dataset de entrenamiento es `advanced-control/piper_pour_rice_return`, con 96 episodios y 29.177 fotogramas capturados a 15 FPS, correspondientes a la tarea "task" (verter arroz y retornar). No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos adicionales. La innovación principal es el propio chunking de acciones del método ACT, que mitiga el error de compounding en políticas de imitación.

## Capacidades

- Control visuomotor de un robot Piper para la tarea de verter arroz y retornar a la posición inicial.
- Fusión de tres vistas de cámara (mano, pecho y vista superior) con estado articular de 7 dimensiones.
- Predicción de chunks de acciones de 7 dimensiones para ejecución estable en tiempo real.
- Aprendizaje por imitación a partir de datos de teleoperación, sin necesidad de recompensas explícitas.
- Ejecución autónoma mediante `lerobot-rollout` con la estrategia base.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües, de visión general o de audio.

## Casos de uso

- Manipulación robótica de laboratorio: reproducir la tarea de verter arroz con un robot Piper en un entorno controlado, usando las tres cámaras y el estado articular como entradas.
- Investigación en aprendizaje por imitación: servir como baseline reproducible de ACT sobre un dataset pequeño (96 episodios) para comparar variantes de arquitectura o de aumentos de datos.
- Prototipado de pipelines de teleoperación: validar el flujo completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Automatización de tareas repetitivas de cocina o dosificación: el modelo puede adaptarse a tareas análogas de vertido si se reentrena con datos propios.
- Docencia y formación en robótica: ejemplo didáctico de política visuomotora con licencia permisiva para cursos y talleres.
- Base para fine-tuning en dominios similares: al ser Apache 2.0 y con pesos safetensors, se puede reentrenar con nuevos datasets de manipulación de objetos granulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,67 millones de parámetros, el checkpoint en fp32 ocupa aproximadamente 207 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM; una RTX 3060 o superior es suficiente para ejecución en tiempo real.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y CUDA; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica).
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pour_rice_return | 51,67 M | no aplica | Vertido de arroz con robot Piper | Apache 2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | no aplica | Manipulación genérica | variable | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación visuomotora | variable | Hugging Face / repos |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real publicados; el éxito de la política no está verificado.
- El modelo está entrenado para una tarea y un robot concretos (Piper, vertido de arroz); su generalización a otras tareas u objetos es limitada sin reentrenamiento.
- Requiere que las cámaras de despliegue coincidan con los nombres y la configuración de las usadas en entrenamiento (`camera_hand`, `camera_chest`, `camera_top`).
- Dataset pequeño (96 episodios, 29.177 fotogramas) que puede limitar la robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- Riesgo de sobreajuste a las condiciones del entorno de teleoperación original.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías ni soporte por parte del autor.
- No dispone de capacidades lingüísticas ni de razonamiento simbólico; cualquier uso fuera del control robótico no es aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_return
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_return
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_return
