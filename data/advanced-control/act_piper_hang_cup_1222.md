# advanced-control/act_piper_hang_cup_1222

## Resumen

`advanced-control/act_piper_hang_cup_1222` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real, por el usuario `advanced-control`.

La política está especializada en una única tarea de manipulación (identificada genéricamente como "task" en la model card, y asociada por el nombre del repositorio a la tarea de colgar una taza sobre un robot Piper). Consume el estado articular del robot (vector de 7 dimensiones) y tres cámaras RGB de 360x640 píxeles (`camera_hand`, `camera_chest`, `camera_top`), y produce un vector de acción de 7 dimensiones. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robot.

Su relevancia radica en que ejemplifica el flujo completo de imitación robótica reproducible con LeRobot: dataset teleoperado de 100 episodios y 54.290 fotogramas a 15 FPS, entrenamiento de 100.000 pasos con AdamW y despliegue directo con `lerobot-rollout`. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (7,), `observation.images.camera_hand` (3, 360, 640), `observation.images.camera_chest` (3, 360, 640), `observation.images.camera_top` (3, 360, 640) |
| Salidas | `action` (7,) |
| Libreria | lerobot (version 0.6.1) |
| Pipeline | robotics |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el artículo arXiv 2304.13705. En lugar de predecir una acción por paso de control, el modelo predice un fragmento (chunk) de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación de precisión. La arquitectura combina un codificador de observaciones visuales (tres cámaras RGB) y de estado propioceptivo con un transformer que genera el chunk de acciones. La model card no detalla el número de capas, dimensiones de atención ni el tamaño exacto del chunk, por lo que esos datos se consideran no disponibles.

El entrenamiento se realizó sobre el dataset `advanced-control/piper_hang_cup_1222`, compuesto por 100 episodios teleoperados, 54.290 fotogramas a 15 FPS y una única tarea etiquetada como "task". La configuración de entrenamiento registrada es: 100.000 pasos, batch size de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000. No se indica en la información disponible si se aplicó regularización adicional, aumento de datos o técnicas de RLHF/DPO (no aplicables a este tipo de política).

## Capacidades

- Generación de acciones robóticas de 7 dimensiones a partir de observaciones multimodales (estado articular y tres vistas de cámara).
- Aprendizaje por imitación a partir de demostraciones teleoperadas, sin necesidad de recompensas explícitas.
- Predicción de chunks de acción, lo que aporta estabilidad en tareas de manipulación fina.
- Percepción visual multi-cámara (mano, pecho y vista superior) con resolución 360x640.
- Ejecución en tiempo real mediante `lerobot-rollout` con estrategia `base`.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento simbólico ni multilingüismo; es una política de control motor especializada.

## Casos de uso

- Manipulación de objetos en robot Piper: la política está entrenada específicamente para la tarea de colgar una taza, por lo que su uso principal es ejecutar esa tarea sobre el robot Piper con las tres cámaras configuradas.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0 y en formato LeRobot, puede reentrenarse con `lerobot-train` sobre nuevos datasets de manipulación (por ejemplo, colgar otros objetos) partiendo de esta política.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ACT con un dataset público de 100 episodios y configuración de entrenamiento documentada.
- Evaluación de pipelines de robótica: útil para validar la integración de LeRobot con hardware real, calibración de cámaras y despliegue de políticas en el Hub.
- Prototipado de control visual multi-cámara: demuestra cómo fusionar tres vistas RGB y estado propioceptivo en una política de acción continua.
- Docencia y formación: ejemplo didáctico del flujo completo teleoperación -> dataset -> entrenamiento -> rollout en robótica de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros y pesos safetensors de 0,2 GB, la inferencia en FP32 requiere aproximadamente 0,2-0,3 GB de VRAM, y en FP16 aproximadamente 0,1-0,15 GB, sin contar el coste de los codificadores visuales de tres cámaras.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; también es viable la inferencia en CPU para pruebas.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=advanced-control/act_piper_hang_cup_1222`), y entrenamiento con `lerobot-train`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El dataset se grabó a 15 FPS, lo que sugiere que la política debe ejecutarse al menos a esa frecuencia para control en tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa, ACT es una de las políticas de imitación más utilizadas en LeRobot junto con Diffusion Policy y TD-MPC, pero no se han encontrado en la información disponible métricas que permitan una comparación numérica rigurosa con alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_hang_cup_1222 | 51,67 M | no aplica | sin evaluacion publicada | apache-2.0 | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("task") y un robot concreto (Piper); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Sin evaluación publicada: no hay resultados de tasa de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia de las cámaras: requiere exactamente las tres cámaras (`camera_hand`, `camera_chest`, `camera_top`) con resolución 360x640; cambios de calibración, iluminación o posición alteran el rendimiento.
- Sesgos de dataset: con 100 episodios y una sola tarea, el modelo hereda los sesgos y la variabilidad limitada de las demostraciones teleoperadas.
- Riesgo de alucinación motora: como toda política de imitación, puede producir acciones fuera de distribución ante observaciones novedosas; se recomienda supervisión y límites de seguridad en el robot.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones de atribución y no se ofrece garantía alguna.
- Sin soporte de lenguaje ni contexto textual: no es adecuado para tareas que requieran instrucciones en lenguaje natural sin un componente adicional.
- Fecha de creación futura en los metadatos (2026-12-23): conviene verificar la integridad del repositorio antes de su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1222
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_hang_cup_1222
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_hang_cup_1222
- Articulo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
