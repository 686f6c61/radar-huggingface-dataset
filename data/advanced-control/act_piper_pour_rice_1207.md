# advanced-control/act_piper_pour_rice_1207

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para control robótico que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. Este repositorio concreto, `advanced-control/act_piper_pour_rice_1207`, es una política entrenada con LeRobot sobre un robot Piper para la tarea de verter arroz, publicada bajo licencia Apache 2.0. No es un modelo de lenguaje: es una política visomotora que consume estado propioceptivo de 7 dimensiones e imágenes de tres cámaras y emite comandos de acción de 7 dimensiones.

El modelo resuelve el problema de la manipulación robótica de precisión a partir de datos de teleoperación: aprende directamente de demostraciones humanas y genera trayectorias suaves y coherentes temporalmente gracias al chunking de acciones. Es relevante para quienes trabajan en imitación robótica de bajo coste, ya que el repositorio ocupa solo 0,2 GB y los pesos suman 51.670.663 parámetros, lo que permite entrenamiento e inferencia en hardware modesto.

La política se entrenó durante 100.000 pasos con un batch de 8 y tasa de aprendizaje 1e-5 sobre un dataset de 42 episodios y 52.088 fotogramas a 15 FPS. Su ámbito de aplicación es estrecho: una única tarea ("task") sobre un robot Piper con una configuración de cámaras concreta (hand, chest, top).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte de chunk, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se etiqueta como "task") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT combina un backbone de visión (encoder de imágenes por cámara) con un transformer que modela la secuencia de observaciones y emite un chunk de acciones futuras, siguiendo el paper 2304.13705. La política recibe tres flujos visuales de resolución 3x360x640 (`camera_hand`, `camera_chest`, `camera_top`) más un vector de estado de 7 dimensiones, y produce una acción de 7 dimensiones. El chunking de acciones reduce el error de compounding y suaviza la ejecución frente a políticas paso a paso.

El entrenamiento es de imitación supervisada (behavior cloning) sobre 42 episodios teleoperados (52.088 fotogramas a 15 FPS), con 100.000 pasos, batch 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, usando LeRobot 0.6.1. No se documenta RLHF, DPO ni aumentos de datos. La model card no reporta innovaciones adicionales más allá del método ACT original.

## Capacidades

- Control robótico visomotor para la tarea de verter arroz con un robot Piper.
- Predicción de chunks de acciones de 7 dimensiones a partir de estado propioceptivo y tres cámaras.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Ejecución en bucle cerrado con realimentación visual a 15 FPS (frecuencia del dataset).
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del pipeline robótico.

## Casos de uso

- Manipulación de vertido de materiales granulares: la política ejecuta la secuencia de verter arroz sobre un robot Piper, adecuada porque fue entrenada exactamente para esa tarea y configuración de cámaras.
- Prototipado de imitación robótica de bajo coste: con 51,7 M de parámetros y 0,2 GB, se puede entrenar y desplegar en estaciones de trabajo con una sola GPU consumer para validar pipelines de LeRobot.
- Investigación en chunking de acciones: sirve como referencia reproducible para comparar ACT frente a políticas paso a paso en tareas de precisión.
- Reentrenamiento con nuevos datasets: el comando `lerobot-train` documentado permite adaptar la política a otras tareas cambiando el repositorio de datos.
- Evaluación de robustez visomotora: al usar tres cámaras (mano, pecho, superior), permite estudiar el impacto de la configuración de sensores en el éxito de la tarea.
- Despliegue en laboratorio con `lerobot-rollout`: ejecución en bucle cerrado durante 60 segundos con `--strategy.type=base` para pruebas sin grabación de episodios.
- Docencia y demostraciones: el reducido tamaño del repo facilita su uso en cursos de aprendizaje por imitación y robótica de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,670,663 parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que la VRAM vendrá dominada por los buffers de las tres cámaras a 360x640 y el batch de inferencia.
- GPU recomendadas: no disponibles en la documentación; el comando de entrenamiento usa `--policy.device=cuda`, por lo que se espera una GPU NVIDIA con CUDA.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,2 GB de pesos); la limitación real es la VRAM para procesar tres imágenes de 360x640.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el dataset se grabó a 15 FPS, lo que sugiere que la política opera en ese orden de frecuencia, pero no se confirma en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_pour_rice_1207 | 51,7 M | 3 cámaras 360x640 + estado (7,) | Verter arroz con Piper | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | no disponible | Manipulación genérica | no disponible | Paper y código de referencia |
| Otras políticas LeRobot (p. ej. diffusion policy) | no disponible | no disponible | Manipulación genérica | no disponible | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la política está entrenada para una única tarea ("task") y un robot Piper concreto; no generaliza a otras tareas, objetos o configuraciones de cámara.
- Riesgo de alucinación: en robótica se traduce en acciones erróneas o inseguras; no hay evaluación en robot real publicada que cuantifique la tasa de éxito.
- Limitaciones de contexto o idioma: no procesa lenguaje natural ni instrucciones textuales; la tarea está fijada en el entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluación de seguridad.
- Caveat para producción: requiere que los nombres de cámara coincidan exactamente con las claves de observación (`camera_hand`, `camera_chest`, `camera_top`) y que el robot sea del mismo tipo; cualquier cambio de calibración o iluminación puede degradar el comportamiento.
- Sin resultados de evaluación: la model card declara que no se han proporcionado resultados de éxito en robot real, por lo que no debe asumirse un rendimiento mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_1207
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_1207
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
