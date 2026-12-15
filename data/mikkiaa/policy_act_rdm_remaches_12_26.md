# Mikkiaa/policy_act_rdm_remaches_12_26

## Resumen

`Mikkiaa/policy_act_rdm_remaches_12_26` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicada en el Hub de Hugging Face mediante la librería LeRobot. El modelo aprende a partir de datos de teleoperación y predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele mejorar las tasas de éxito en tareas de manipulación. El autor es el usuario Mikkiaa y la política está especializada en una única tarea: "colocar remache rdm act".

La política consume el estado del robot (vector de 6 dimensiones) y dos cámaras (`wrist` y `global`) y produce un vector de acción de 6 dimensiones, pensado para un robot `so_follower` (SO-100/SO-101 de LeRobot). Se entrenó sobre un dataset propio de 50 episodios y 31 267 fotogramas a 30 FPS, con 100 000 pasos de entrenamiento, batch size 8, optimizador AdamW y learning rate 1e-5.

Es relevante porque ejemplifica el flujo completo de imitación extremo a extremo en LeRobot: grabar datos con un robot de bajo coste, entrenar una política ACT y desplegarla con `lerobot-rollout`. No obstante, es un modelo muy específico de una sola tarea y sin evaluación publicada, por lo que su utilidad fuera de ese contexto es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51 668 614 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por observación) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en un transformer que combina un backbone visual (codificador de imágenes de las cámaras `wrist` y `global`) con un codificador de estado y un decodificador que genera un chunk de acciones futuras. Al predecir varios pasos de acción de una vez, el modelo mitiga el problema de compounding error típico de las políticas que predicen un solo paso. La entrada es `observation.state` de forma `(6,)` más dos imágenes RGB (`wrist` 3×640×480 y `global` 3×480×640); la salida es `action` de forma `(6,)`.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `Mikkiaa/dataset_para_act_remaches_20261211_130807`: 50 episodios, 31 267 fotogramas a 30 FPS, tarea "colocar remache rdm act". Configuración: 100 000 pasos, batch size 8, AdamW, learning rate 1e-5, semilla 1000. No se documenta el número de tokens ni composición de datos (no aplica), ni si hubo RLHF/DPO (no aplica en imitación supervisada). No se reportan innovaciones adicionales más allá del propio mecanismo de action chunking del paper de ACT.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones para un robot `so_follower`.
- Percepción visual multimodal: procesa simultáneamente dos cámaras (`wrist` y `global`) junto con el estado propioceptivo.
- Predicción de action chunks: emite secuencias cortas de acciones, lo que mejora la estabilidad frente a políticas paso a paso.
- Ejecución de una tarea concreta: "colocar remache rdm act" (colocación de remaches).
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Automatización de una celda de montaje de remaches: la política ejecuta la tarea "colocar remache rdm act" sobre un robot SO follower equipado con cámara de muñeca y cámara global, replicando la trayectoria aprendida de la teleoperación.
- Prototipado rápido de manipulación en laboratorio: sirve como punto de partida para validar el pipeline LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: útil como caso reproducible de ACT con un dataset pequeño (50 episodios) para estudiar sensibilidad a hiperparámetros y a la calidad de las demostraciones.
- Benchmark interno de hardware de bajo coste: permite medir latencia y tasa de éxito de una política ACT en un SO follower con dos cámaras a 30 FPS.
- Reentrenamiento y fine-tuning: el checkpoint puede usarse como inicialización para tareas relacionadas de inserción o colocación de piezas pequeñas, ajustando el dataset.
- Educación y formación en robótica: ejemplo didáctico completo de imitación extremo a extremo con LeRobot, desde la recogida de datos hasta el despliegue con `lerobot-rollout`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (fp32 ≈ 0,2 GB de pesos) más los tensores de las dos cámaras, el modelo cabe holgadamente en GPUs de consumo (por debajo de 2 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con CUDA es suficiente; el entrenamiento se realizó con `--policy.device=cuda`. Para entrenamiento con 100 000 pasos y batch 8, una RTX 3060/4060 o superior es adecuada; para inferencia en tiempo real a 30 FPS basta una GPU de gama media o incluso CPU en muchos casos.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch; no se documentan exportaciones a ONNX, TensorRT, llama.cpp ni Ollama (no aplica).
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y la GPU. El dataset se grabó a 30 FPS, lo que sugiere que la inferencia debe sostener ese ritmo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mikkiaa/policy_act_rdm_remaches_12_26 | 51,7 M | no aplica | sin evaluación publicada | no disponible | Hugging Face Hub |
| Políticas ACT de LeRobot (genéricas) | ~50 M (según configuración) | no aplica | varía según tarea | Apache-2.0 (LeRobot) | Hugging Face Hub / LeRobot |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | varía según tarea | según repo | Hugging Face Hub / LeRobot |
| Políticas SmolVLA (LeRobot) | cientos de millones | no aplica | varía según tarea | según repo | Hugging Face Hub / LeRobot |

No se dispone de comparativas cuantitativas publicadas entre esta política y alternativas; la comparación es cualitativa y se basa en la categoría (políticas de imitación en LeRobot).

## Limitaciones y advertencias

- Modelo especializado en una única tarea ("colocar remache rdm act"); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni número de ensayos que permitan estimar su fiabilidad en producción.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Entrenado con solo 50 episodios y 31 267 fotogramas; sensible a cambios de iluminación, posiciones de objetos, distracciones o a un robot distinto del mismo tipo.
- Depende de la configuración exacta de cámaras (`wrist` y `global`) y del robot `so_follower`; los nombres e índices de cámara deben coincidir con los de entrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingüismo.
- Riesgo de sobreajuste a las demostraciones de teleoperación; el comportamiento fuera de la distribución de entrenamiento no está caracterizado.
- No se documentan sesgos, pero al ser un modelo de robótica física, los fallos pueden tener consecuencias materiales; se recomienda supervisión y límites de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikkiaa/policy_act_rdm_remaches_12_26
- Dataset de entrenamiento: https://huggingface.co/datasets/Mikkiaa/dataset_para_act_remaches_20261211_130807
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Mikkiaa/dataset_para_act_remaches_20261211_130807
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
