# advanced-control/act_piper_hang_cup_1227_n40

## Resumen

`advanced-control/act_piper_hang_cup_1227_n40` es una política de imitación para robótica basada en el método Action Chunking with Transformers (ACT), entrenada y publicada con LeRobot. El modelo aprende a partir de datos de teleoperación y predice fragmentos de acciones de varios pasos en lugar de comandos individuales, lo que reduce el error acumulado en tareas de manipulación. Lo desarrolla el usuario `advanced-control` y se distribuye con licencia Apache 2.0.

El modelo resuelve una tarea concreta de manipulación —identificada genéricamente como `"task"`, con el nombre del repositorio apuntando a colgar una taza en la variante de robot Piper— recibiendo el estado del robot (7 dimensiones) y tres cámaras RGB de 360x640 (`camera_hand`, `camera_chest`, `camera_top`) y produciendo una acción de 7 dimensiones. No es un modelo de lenguaje: no procesa texto ni genera respuestas, sino comandos motores a partir de observaciones visuales y propioceptivas.

Es relevante como ejemplo de política ACT entrenada con el stack actual de LeRobot (versión 0.6.1), 100 000 pasos, batch 8 y un dataset pequeño de 40 episodios y 19 630 fotogramas a 15 FPS. Su utilidad práctica está limitada a la configuración exacta de robot, cámaras y tarea con la que se entrenó, y no dispone de resultados de evaluación publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de trozos de acción |
| Parámetros totales | 51.670.663 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica: no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina una columna vertebral transformer con un esquema de *chunking* de acciones: en cada paso de control el modelo observa el estado del robot y las tres cámaras y emite un bloque de acciones futuras, que se ejecutan de forma secuencial antes de volver a inferir. Este diseño mitiga el problema de la covariate shift típico de las políticas de imitación de un solo paso.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_hang_cup_1227_n40`: 40 episodios, 19 630 fotogramas a 15 FPS, con observaciones `observation.state` de forma `(7,)` y tres flujos de imagen RGB de `(3, 360, 640)`. La configuración fue de 100 000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documentan fases de RLHF, DPO ni otros ajustes por preferencias, ni detalles sobre composición del dataset más allá de los recuentos indicados.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones de 7 dimensiones a partir de estado propioceptivo y tres vistas de cámara.
- Predicción de trozos de acción (action chunking) para reducir el error acumulado durante la ejecución.
- Fusión de múltiples vistas visuales: `camera_hand`, `camera_chest` y `camera_top`.
- Ejecución en bucle con LeRobot mediante `lerobot-rollout` sobre un robot del tipo Piper.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: ninguna documentada; no hay modo de pensamiento, visión generalista ni audio.

## Casos de uso

- Automatización de una tarea de manipulación concreta en el robot Piper: colgar una taza siguiendo la política entrenada, con ejecución continua mediante `lerobot-rollout --strategy.type=base`.
- Recogida de demostraciones y reproducción en laboratorio: el modelo sirve como referencia para validar el pipeline completo de LeRobot (grabación, entrenamiento y despliegue) con 40 episodios.
- Punto de partida para reentrenamiento: usando `lerobot-train --policy.type=act` se puede ajustar la política con un dataset propio del mismo formato y comparar tasas de éxito.
- Investigación en aprendizaje por imitación: permite estudiar el efecto del número de episodios y de la resolución de cámara (360x640) en políticas ACT de ~51,7 M de parámetros.
- Integración en bancos de pruebas de robótica: al ser un checkpoint safetensors de 0,2 GB, se puede cargar en scripts de evaluación automatizada sin infraestructura pesada.
- Prototipado de control basado en visión con tres cámaras sincronizadas a 15 FPS, útil para validar calibración y sincronía antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y el modelo tiene 51,7 M de parámetros, por lo que el peso en FP32 ronda los 0,2 GB y la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponibles en la documentación; el ejemplo de entrenamiento usa `--policy.device=cuda`.
- GPU de consumo: por tamaño de parámetros, cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores), aunque no hay cifras publicadas de latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`), con soporte de checkpoints en safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el dataset se grabó a 15 FPS, pero no se publica latencia de inferencia.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye políticas comparables de ACT ni de otros métodos de imitación con métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real de la política.
- Sesgos conocidos: no disponibles; al entrenarse con 40 episodios de un único operador y configuración, la política puede sobreajustarse a esas condiciones.
- Riesgo de generalización limitada: cambios en iluminación, posiciones de objetos, distractores o un robot distinto del mismo tipo pueden degradar el rendimiento.
- Dependencia estricta de la configuración: los nombres y formas de las observaciones (`camera_hand`, `camera_chest`, `camera_top` a 360x640 y estado de 7 dimensiones) deben coincidir exactamente con los del entrenamiento.
- El campo de tarea del dataset es genérico (`"task"`), lo que dificulta identificar la tarea exacta sin revisar el nombre del repositorio.
- No apta para tareas de lenguaje, razonamiento simbólico ni aplicaciones fuera del control robótico.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de notificación del método ACT y de LeRobot citados en la model card.
- En producción, la ausencia de métricas de latencia y de robustez impide garantizar comportamiento seguro sin validación previa en el robot destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1227_n40
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_hang_cup_1227_n40
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_hang_cup_1227_n40
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
