# Beuea/act_so101_v3_30k

## Resumen

El modelo `Beuea/act_so101_v3_30k` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente por Zhao et al. en 2023 (arXiv:2304.13705). Lo desarrolla el usuario Beuea y se distribuye a través del ecosistema LeRobot de Hugging Face. No es un modelo de lenguaje: es una política visomotora que, dada una observación compuesta por el estado de las articulaciones y una imagen de cámara en la muñeca, predice directamente comandos de acción para un robot manipulador.

El modelo está especializado en una única tarea física: introducir una goma de borrar en un estuche. Se ha entrenado sobre un conjunto de 50 episodios teleoperados (41.750 fotogramas a 30 FPS) recogidos con un robot del tipo `so_follower` (SO-101). El checkpoint corresponde a 30.000 pasos de entrenamiento con un batch size de 8 y un learning rate de 1e-5, según la configuración declarada por el autor.

Su relevancia es acotada y experimental: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación con LeRobot, desde la recogida de datos hasta el despliegue en hardware real. Con 51,7 millones de parámetros y 0,2 GB de pesos en safetensors, es un modelo pequeño y ligero, pero de uso muy restringido a la tarea y al robot con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; horizonte de chunk de acciones, no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin entrada/salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos (chunks) de acciones de corto plazo en lugar de un único paso, lo que reduce el error de acumulación en tareas de manipulación. La arquitectura combina un codificador visual (procesa la imagen de la cámara de muñeca de 3×480×640) con un transformer que fusiona la observación del estado articular (vector de 6 dimensiones) y genera la secuencia de acciones (vector de 6 dimensiones). Emplea además una técnica de regularización tipo CVAE para modelar la variabilidad de las demostraciones humanas.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `Beuea/so101_my_task_50ep_v3_20261203_161932`, compuesto por 50 episodios teleoperados (41.750 fotogramas a 30 FPS) de la tarea "Put the eraser into the pencil case". Se usaron 30.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni datos adicionales fuera de ese dataset.

## Capacidades

- Control visomotor de un robot manipulador SO-101 (`so_follower`) a partir de una imagen de muñeca y el estado articular.
- Predicción de secuencias de acciones (action chunking) de 6 dimensiones para el efector.
- Ejecución de una única tarea concreta: colocar una goma de borrar en un estuche.
- Integración con el stack LeRobot (`lerobot-rollout`, `lerobot-train`) para despliegue y reentrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de un pipeline de imitación de referencia: sirve como ejemplo didáctico de entrenamiento y despliegue de ACT con LeRobot, útil para quien quiera replicar el flujo con sus propios datos.
- Automatización de una tarea de pick-and-place concreta: el modelo ejecuta la secuencia de recogida e inserción de un objeto en un contenedor sobre el robot SO-101 para el que fue entrenado.
- Evaluación de hardware SO-101: permite validar la calibración, el cableado y las cámaras de un brazo SO-101 ejecutando una política conocida.
- Base para fine-tuning: al ser un checkpoint ACT pequeño (51,7 M de parámetros) y con licencia permisiva, puede servir de inicialización para reentrenar sobre nuevas tareas con pocos episodios.
- Docencia e investigación en aprendizaje por imitación: ofrece un caso acotado y reproducible para comparar variantes de ACT, hiperparámetros o estrategias de aumento de datos.
- Pruebas de integración del stack LeRobot: útil para verificar versiones de LeRobot, formatos de dataset y comandos CLI en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos en safetensors de 0,2 GB, cabe holgadamente en GPUs consumer con 4-8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060 o superior es suficiente); también puede ejecutarse en CPU para inferencia, aunque con mayor latencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo reciente con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch; no se documentan exportaciones a GGUF, ONNX ni TensorRT.
- Latencia y throughput: no disponibles; dependen del robot, la cámara y el hardware de inferencia. La frecuencia de control del dataset es de 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beuea/act_so101_v3_30k | 51,7 M | Tarea única pick-and-place en SO-101 | no aplica | apache-2.0 | Hugging Face |
| Políticas ACT de LeRobot (referencia) | ~50 M (similar) | Tareas de manipulación diversas | no aplica | apache-2.0 | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | variable, mayor | Manipulación visomotora | no aplica | MIT (implementación) | Repos públicos |
| VLA generalistas (p. ej. OpenVLA) | miles de millones | Manipulación multi-tarea | no aplica | permisivas variables | Hugging Face |

La comparación es orientativa: no se dispone de resultados de benchmark de este checkpoint que permitan contrastar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Especialización extrema: solo funciona para la tarea "Put the eraser into the pencil case" y el robot SO-101 con cámara de muñeca; no generaliza a otras tareas, objetos ni configuraciones.
- Sin evaluación publicada: no hay tasas de éxito medidas en robot real, por lo que se desconoce su fiabilidad.
- Dependencia del entorno: cambios en iluminación, posiciones de objetos, calibración o tipo de cámara pueden degradar el rendimiento.
- Sesgos de los datos: al provenir de 50 episodios teleoperados por una persona, hereda los sesgos de estilo y trayectoria del operador.
- Riesgo de alucinación en el sentido de acciones incorrectas: puede generar comandos no válidos o inseguros si la observación se sale de la distribución de entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar en entorno controlado antes de cualquier despliegue.
- No es un modelo de lenguaje ni multimodal general: no admite texto, audio ni razonamiento simbólico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beuea/act_so101_v3_30k
- Dataset de entrenamiento: https://huggingface.co/datasets/Beuea/so101_my_task_50ep_v3_20261203_161932
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Beuea/so101_my_task_50ep_v3_20261203_161932
