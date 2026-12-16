# Freakyban/Floppy_policy_3

## Resumen

Floppy_policy_3 es una política de imitación para robótica desarrollada por el usuario Freakyban mediante la librería LeRobot de Hugging Face. Implementa el método Action Chunking with Transformers (ACT), una arquitectura de aprendizaje por imitación que predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación y suele lograr tasas de éxito elevadas con datos de teleoperación.

El modelo está especializado en una única tarea: "put the duck in the box", entrenado sobre un dataset de 33 episodios y 9.574 fotogramas a 30 FPS. Consume el estado articular del robot (vector de 6 dimensiones) y dos cámaras (vista superior y vista de muñeca, 480x640 píxeles) para producir un vector de acción de 6 dimensiones. Con 51,7 millones de parámetros, es un modelo compacto pensado para ejecutarse en el robot `so_follower` (SO-100/SO-101 de LeRobot) en tiempo real.

Su relevancia radica en que ejemplifica el flujo completo de entrenamiento y despliegue de políticas robóticas con LeRobot: desde la grabación de demostraciones hasta el rollout en hardware real mediante la CLI `lerobot-rollout`. Es un modelo de nicho, sin descargas ni evaluaciones publicadas, útil como referencia para quienes trabajan con ACT y robots de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación definida por el chunk de acciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | so_follower |
| Camaras | top, wrist |
| Entrada observation.state | STATE (6,) |
| Entrada observation.images.top | VISUAL (3, 480, 640) |
| Entrada observation.images.wrist | VISUAL (3, 480, 640) |
| Salida action | ACTION (6,) |
| Modelo base | Freakyban/Floppy_Woopy |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación basado en un transformer con codificador visual y decodificador de acciones. En lugar de predecir una acción por paso, genera un chunk de acciones futuras, lo que mitiga el problema de compounding error típico de las políticas de imitación paso a paso. La arquitectura incorpora un mecanismo de agregación temporal (temporal ensembling) que combina predicciones solapadas para producir trayectorias más suaves.

El entrenamiento se realizó con LeRobot 0.7.2 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset de entrenamiento es `Freakyban/Floppy_Woopy_20261215_150052`, compuesto por 33 episodios y 9.574 fotogramas a 30 FPS para la tarea "put the duck in the box". El modelo parte del checkpoint base `Freakyban/Floppy_Woopy` y se ha afinado sobre él. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, lo cual es coherente con un pipeline de imitación supervisada.

## Capacidades

- Control robótico por imitación para la tarea "put the duck in the box" sobre el robot `so_follower`.
- Fusión de dos vistas de cámara (superior y de muñeca) con el estado articular del robot.
- Predicción de chunks de acciones (6 dimensiones) a partir de observaciones multimodales.
- Ejecución en tiempo real mediante `lerobot-rollout` con estrategia `base` (sin grabación de episodios).
- Reentrenamiento y fine-tuning desde el checkpoint base `Freakyban/Floppy_Woopy` con `lerobot-train`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de robótica, no de lenguaje.

## Casos de uso

- Manipulación pick-and-place de objetos pequeños: el modelo está entrenado específicamente para colocar un pato en una caja, un escenario representativo de tareas de recogida y depósito en robótica de bajo coste con el brazo SO-100/SO-101.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, ajustar hiperparámetros o evaluar el efecto del número de episodios y de las vistas de cámara.
- Prototipado de pipelines LeRobot: permite validar el flujo completo (grabación de datos, entrenamiento, rollout) antes de escalar a tareas más complejas o a robots con más grados de libertad.
- Demostraciones educativas: con 51,7 M de parámetros y un repo de 0,2 GB, es adecuado para talleres y tutoriales sobre robótica con aprendizaje profundo en hardware asequible.
- Base para fine-tuning en tareas relacionadas: al estar afinado desde `Freakyban/Floppy_Woopy`, puede reutilizarse como punto de partida para nuevas tareas de manipulación con el mismo robot y configuración de cámaras.
- Evaluación de robustez visual: al depender de dos cámaras (top y wrist), permite estudiar cómo afectan cambios de iluminación, posición de objetos o distractores al rendimiento de una política ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni métricas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors (repo de 0,2 GB), la huella en memoria es pequeña y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no especificadas por el autor; el comando de entrenamiento de ejemplo usa `--policy.device=cuda`, lo que sugiere GPU NVIDIA, pero no se detalla el modelo mínimo.
- Cabe en GPU consumer: sí, por tamaño de parámetros (51,7 M) es esperable que quepa en GPUs como RTX 3060, RTX 4090 o incluso en CPU para inferencia, aunque no hay datos oficiales de latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La ejecución está pensada a 30 FPS (frecuencia del dataset), pero no se publican mediciones reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Freakyban/Floppy_policy_3 | 51,7 M | state (6,) + 2 imagenes 480x640 | "put the duck in the box" | No disponible | Hugging Face, 0 descargas |
| Freakyban/Floppy_Woopy (base) | No disponible | No disponible | Politica base de la que deriva | No disponible | Hugging Face |
| Otras politicas ACT en LeRobot | Variable (tipicamente decenas de M) | state + imagenes | Tareas de manipulacion diversas | Variable segun autor | Hugging Face (hub de LeRobot) |

No se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Entrenado para una única tarea ("put the duck in the box") y un único tipo de robot (`so_follower`); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Solo 33 episodios y 9.574 fotogramas de entrenamiento: dataset pequeño, con riesgo de sobreajuste y baja robustez ante cambios de posición, iluminación o distractores.
- Sin evaluación publicada: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Depende de la configuración exacta de cámaras (`top`, `wrist`) y del espacio de observación; los nombres e índices deben coincidir con los usados en el entrenamiento.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras en el robot si las observaciones se salen de la distribución de entrenamiento.
- El modelo no procesa lenguaje natural ni instrucciones textuales; la tarea está fijada en el entrenamiento.
- Sin descargas ni likes en el Hub en el momento de la consulta: no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Freakyban/Floppy_policy_3
- Modelo base: https://huggingface.co/Freakyban/Floppy_Woopy
- Dataset de entrenamiento: https://huggingface.co/datasets/Freakyban/Floppy_Woopy_20261215_150052
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Freakyban/Floppy_Woopy_20261215_150052
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
