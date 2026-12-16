# advanced-control/act_piper_pour_rice_pour_merged

## Resumen

`advanced-control/act_piper_pour_rice_pour_merged` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), un método publicado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real, y está asociado a la tarea de verter arroz con un robot Piper.

La política consume el estado articular del robot (vector de 7 dimensiones) y tres cámaras (`camera_hand`, `camera_chest` y `camera_top`, cada una con resolución 360x640) y produce un vector de acción de 7 dimensiones. Con 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a control robótico de precisión, no a generación de texto.

Su relevancia radica en que ejemplifica el flujo completo de imitación robótica con LeRobot: grabación de datos teleoperados, entrenamiento de una política ACT y despliegue directo sobre hardware mediante `lerobot-rollout`. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que utiliza un transformer para predecir "chunks" de acciones: en lugar de emitir una única acción por paso, genera una secuencia corta de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad del control. La política toma como entrada el estado del robot (7 dimensiones) y tres vistas visuales (cada una de 3x360x640) y produce una acción de 7 dimensiones.

El entrenamiento se realizó sobre el dataset `advanced-control/piper_pour_rice_pour_merged`, con 146 episodios, 137.766 frames y una tasa de 15 FPS, para la tarea "task" (verter arroz). La configuración de entrenamiento fue: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot versión 0.6.1. No se especifica en la información disponible si hubo RLHF, DPO u otras técnicas de ajuste posteriores.

## Capacidades

- Control robótico por imitación: genera acciones de 7 dimensiones a partir de observaciones multimodales (estado + tres cámaras).
- Predicción de chunks de acciones: reduce el error acumulado en tareas de manipulación.
- Percepción visual multi-cámara: integra tres vistas simultáneas (`camera_hand`, `camera_chest`, `camera_top`).
- Ejecución en robot real mediante `lerobot-rollout`.
- Entrenamiento y reentrenamiento con `lerobot-train`.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Vertido de arroz con robot Piper: la política está entrenada específicamente para esta tarea y puede ejecutarse directamente sobre el robot mediante `lerobot-rollout` con la configuración de cámaras adecuada.
- Base para fine-tuning en tareas de manipulación similares: al estar bajo Apache 2.0 y en formato LeRobot, puede reentrenarse con nuevos datasets de vertido o trasvase de materiales granulares.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de una política ACT entrenada con LeRobot 0.6.1 y configuración documentada.
- Evaluación de pipelines de robótica: permite validar el flujo completo de grabación, entrenamiento y despliegue con datos teleoperados.
- Prototipado de control visual multi-cámara: su entrada de tres vistas permite estudiar fusión de observaciones visuales en políticas de manipulación.
- Benchmark interno de políticas ACT: al tener configuración de entrenamiento explícita (pasos, batch, LR, semilla), facilita comparaciones controladas con otras políticas ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y entrada visual de tres cámaras 360x640, el modelo es compacto y previsiblemente cabe en GPUs de consumo, pero no se especifica una cifra.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible (no se confirma ni descarta).
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría (políticas ACT para tareas de vertido con robot Piper).

## Limitaciones y advertencias

- Entrenada para una única tarea ("task", vertido de arroz) y un robot concreto (Piper); no se garantiza generalización a otras tareas, objetos o robots.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Depende de la configuración exacta de cámaras (`camera_hand`, `camera_chest`, `camera_top`) y de sus nombres de observación; un desajuste en los nombres o resoluciones impide la ejecución.
- El estado de observación y la acción tienen 7 dimensiones; no es adaptable sin reentrenamiento a robots con otra cinemática.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía ni soporte.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras en el robot real; se recomienda supervisión y límites de seguridad en el hardware.
- No es un modelo de lenguaje: no soporta idiomas, texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_pour_merged
- Dataset: https://huggingface.co/datasets/advanced-control/piper_pour_rice_pour_merged
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_pour_merged
