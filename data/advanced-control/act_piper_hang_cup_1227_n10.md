# advanced-control/act_piper_hang_cup_1227_n10

## Resumen

`advanced-control/act_piper_hang_cup_1227_n10` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), entrenada con LeRobot 0.6.1 sobre el conjunto de datos `advanced-control/piper_pickup_mug_to_tray`. El modelo consume el estado articular del robot (vector de 7 dimensiones) y tres cámaras RGB de resolución 640x360 (`camera_hand`, `camera_chest` y `camera_top`) para producir comandos de acción de 7 dimensiones.

Se trata de un modelo pequeño orientado a control robótico de manipulación (recoger una taza y colocarla en una bandeja), no a generación de texto ni razonamiento general. Su interés radica en que ilustra el flujo completo de LeRobot para entrenar y desplegar políticas de imitación en hardware real, con pesos publicados en safetensors y licencia Apache 2.0.

Cuenta con 51.670.663 parámetros y un repositorio de 0,2 GB. El entrenamiento se realizó durante 100.000 pasos con batch size 8 sobre 100 episodios (56.845 frames a 15 FPS). No se han publicado resultados de evaluación en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política por chunks de acción, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin idioma natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y mejora la estabilidad del control. La política combina un backbone de visión (imágenes RGB de tres cámaras a 640x360) con un transformador que fusiona las observaciones visuales y el estado articular (7 dimensiones) para emitir acciones de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pickup_mug_to_tray`: 100 episodios, 56.845 frames a 15 FPS, tarea etiquetada como "task". Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni técnicas de optimización adicionales.

## Capacidades

- Control robótico de manipulación por imitación: genera comandos de acción de 7 dimensiones a partir de estado articular y tres cámaras RGB.
- Predicción de chunks de acción para reducir el error acumulado a lo largo de la trayectoria.
- Fusión multimodal de tres vistas visuales (`camera_hand`, `camera_chest`, `camera_top`) con el estado propioceptivo del robot.
- Integración con el ecosistema LeRobot: carga directa mediante `lerobot-rollout` y entrenamiento/ajuste con `lerobot-train`.
- Tarea específica: recoger una taza y colocarla en una bandeja (según nombre del repo y dataset asociado).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Recogida y colocación de objetos en laboratorio: ejecutar la política en un robot Piper equipado con las tres cámaras para recoger una taza y depositarla en una bandeja, usando `lerobot-rollout` con `--strategy.type=base`.
- Base para ajuste fino (fine-tuning) de tareas similares: reentrenar con `lerobot-train` sobre un dataset propio de pick-and-place manteniendo la arquitectura ACT y el pipeline de datos de LeRobot.
- Banco de pruebas de hardware y calibración: validar la configuración de cámaras, puertos y calibración articular antes de entrenar políticas más complejas.
- Estudio comparativo de políticas de imitación: usar esta checkpoint como referencia reproducible (semilla 1000, 100.000 pasos) frente a otros entrenamientos con distintos hiperparámetros.
- Integración en pipelines de automatización robótica doméstica o de laboratorio: manipulación de objetos blandos o rígidos en entornos controlados con iluminación estable.
- Docencia y formación en aprendizaje por imitación: reproducir el flujo completo LeRobot (instalación, grabación de datos, entrenamiento y rollout) con un modelo ya entrenado y de tamaño reducido (0,2 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real (tasas de éxito, número de ensayos, condiciones de dificultad).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repo ocupa 0,2 GB y tiene 51,7 millones de parámetros, por lo que cabe holgadamente en GPU de consumo (estimación por tamaño inferior a 1 GB en precisión completa; no confirmado por el autor).
- GPU recomendadas: no especificadas; el entrenamiento se realizó con `--policy.device=cuda`.
- Compatibilidad con GPU de consumo: previsiblemente sí por tamaño del modelo, pero no confirmado en la model card.
- Opciones de despliegue: ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`), con soporte de PyTorch/CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles. La frecuencia del dataset es 15 FPS; la inferencia en tiempo real debe ajustarse al control del robot.
- Cámaras: tres entradas RGB de 640x360 (`camera_hand`, `camera_chest`, `camera_top`) y conexión al robot mediante `--robot.port`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `advanced-control/act_piper_hang_cup_1227_n10` | 51.670.663 | no disponible | Pick-and-place de taza (ACT, LeRobot) | Apache 2.0 | Hugging Face Hub |
| ACT original (Zhao et al., 2023) | no disponible | no disponible | Manipulación general por imitación | Apache 2.0 | Paper/repo (arxiv:2304.13705) |
| Otras políticas LeRobot | no disponible | no disponible | Manipulación con LeRobot | según repositorio | Hugging Face Hub |

No se dispone de datos comparativos de rendimiento (tasas de éxito, benchmarks) para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real; la tasa de éxito de la tarea es desconocida.
- El dataset de entrenamiento es reducido (100 episodios, 56.845 frames) y la tarea está etiquetada de forma genérica ("task"), lo que limita la generalización a variaciones de posición, iluminación o distractores.
- La política depende de tres cámaras con nombres y resolución exactos (`camera_hand`, `camera_chest`, `camera_top` a 640x360); no funcionará si la configuración del robot o las cámaras no coincide.
- Modelo específico de manipulación robótica: no debe usarse para generación de texto, razonamiento, código ni tareas de lenguaje natural.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos generativos de texto, pero sí el riesgo típico de políticas de imitación: fallos por cambios en el entorno, calibración incorrecta o distribución fuera del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos; conviene conservar la cita de LeRobot y del método ACT.
- Requiere hardware específico (robot Piper, tres cámaras, puerto de conexión) y el paquete LeRobot 0.6.1 o superior para reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1227_n10
- Dataset: https://huggingface.co/datasets/advanced-control/piper_pickup_mug_to_tray
- Paper ACT (arxiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pickup_mug_to_tray
