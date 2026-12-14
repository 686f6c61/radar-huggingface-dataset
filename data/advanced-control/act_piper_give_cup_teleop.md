# advanced-control/act_piper_give_cup_teleop

## Resumen

`act_piper_give_cup_teleop` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario advanced-control en Hugging Face Hub. El modelo aprende a partir de datos de teleoperación y predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, una estrategia que reduce el error acumulado y suele alcanzar tasas de éxito elevadas en tareas manipulativas. Está entrenado con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_give_cup_merged_teleop`.

La tarea concreta es la entrega de una taza ("give cup") sobre un robot tipo Piper, usando tres cámaras (mano, pecho y vista superior) y un estado propioceptivo de 7 dimensiones. El modelo produce acciones de 7 dimensiones, presumiblemente las articulaciones del brazo y el gripper. Con 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB, es una política compacta orientada a despliegue en tiempo real a 15 FPS.

Es relevante para desarrolladores de robótica que quieran replicar o adaptar un pipeline de imitación de extremo a extremo con LeRobot, ya que incluye configuración de entrenamiento reproducible y una receta de inferencia directa mediante `lerobot-rollout`. No obstante, no se han publicado resultados de evaluación en robot real ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador de observaciones (imágenes de tres cámaras a 360x640 y un vector de estado de 7 dimensiones) con un transformer que decodifica chunks de acciones de 7 dimensiones. La predicción por chunks, frente a la predicción paso a paso, mitiga el problema de la acumulación de errores y permite un control más suave en tareas de manipulación. La arquitectura sigue la propuesta original del paper arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset contiene 71 episodios y 45.318 frames a 15 FPS, grabados mediante teleoperación sobre un robot Piper para la tarea "give cup". No se documenta composición del dataset más allá del número de episodios ni si hubo aumento de datos, RLHF o DPO (no aplica en este paradigma).

## Capacidades

- Control manipulativo de un brazo robótico Piper para la tarea de entregar una taza.
- Predicción de chunks de acciones de 7 dimensiones a partir de observaciones multimodales (tres cámaras + estado propioceptivo).
- Aprendizaje por imitación a partir de datos de teleoperación, sin necesidad de recompensas explícitas.
- Inferencia en tiempo real a 15 FPS sobre hardware de consumo, según la configuración de LeRobot.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.

## Casos de uso

- Replicación de la tarea "give cup" en un robot Piper: sirve como política de referencia para validar el pipeline de hardware y calibración antes de entrenar políticas propias.
- Base para fine-tuning en tareas de entrega de objetos: el modelo puede reentrenarse con nuevos datasets de teleoperación para objetos distintos, manteniendo la misma arquitectura ACT.
- Prototipado de sistemas de imitación con LeRobot: útil como ejemplo reproducible de configuración de entrenamiento (100k pasos, batch 8, AdamW) para comparar hiperparámetros.
- Investigación en aprendizaje por imitación: permite estudiar el efecto de la predicción por chunks frente a políticas paso a paso en una tarea concreta y con datos públicos.
- Evaluación de setups de cámaras múltiples: al requerir tres vistas (mano, pecho, superior), sirve para validar la sincronización y calibración de un sistema multi-cámara.
- Docencia y demos: política ligera (0,2 GB) que cabe en una GPU de consumo y permite demostrar el ciclo completo grabación-entrenamiento-despliegue en un taller o laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (51,7 M de parámetros, 0,2 GB en safetensors) es plausible que quepa en GPUs con 4-8 GB, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, pero no confirmado.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) y `lerobot-train` para reentrenamiento. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: la captura de datos está a 15 FPS; no se publican cifras de latencia de inferencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_give_cup_teleop | 51,7 M | no disponible | Manipulacion "give cup" con Piper | apache-2.0 | Hugging Face Hub |
| Políticas ACT genéricas de LeRobot | no disponible | no disponible | Manipulacion diversa | apache-2.0 (segun repo) | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | no disponible | no disponible | Manipulacion diversa | no disponible | Hugging Face Hub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones en robot real; se desconoce la tasa de éxito de la tarea "give cup".
- El modelo está entrenado para un robot Piper concreto y una disposición de cámaras específica (`camera_hand`, `camera_chest`, `camera_top`); no es directamente transferible a otro hardware sin reentrenamiento.
- Requiere que los nombres y la resolución de las cámaras coincidan con las claves de observación del entrenamiento (360x640); desviaciones pueden degradar el rendimiento.
- El dataset es pequeño (71 episodios, 45.318 frames); la política puede sobreajustarse a posiciones, iluminación y objetos vistos en la teleoperación.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización pobre ante objetos o escenas no vistas.
- No procesa lenguaje natural ni soporta instrucciones en texto; la tarea es fija ("give cup").
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin datos de sesgos, robustez ni comportamiento ante fallos; se recomienda validación exhaustiva antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_give_cup_teleop
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_give_cup_merged_teleop
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_give_cup_merged_teleop
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
