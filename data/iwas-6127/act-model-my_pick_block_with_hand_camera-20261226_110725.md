# Iwas-6127/act-model-my_pick_block_with_hand_camera-20261226_110725

## Resumen

`Iwas-6127/act-model-my_pick_block_with_hand_camera-20261226_110725` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), implementado en la librería LeRobot de Hugging Face. En lugar de predecir una acción por paso, ACT predice trozos cortos de acciones (action chunks), lo que reduce el error de acumulación y facilita el control continuo de robots manipuladores. El modelo ha sido entrenado específicamente para una tarea de recogida de bloques de colores («My pick task for color blocks with only hand camera») sobre un robot `so_follower` con una única cámara en la mano (`handcamera`).

El repositorio contiene 51.668.614 parámetros en formato safetensors (0,2 GB) y se distribuye bajo licencia Apache 2.0. La entrada son el estado articular de 6 dimensiones y una imagen RGB de 3×480×640; la salida es un vector de acción de 6 dimensiones. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a reproducir una tarea concreta de manipulación más que a un uso general.

Su relevancia es metodológica: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación con LeRobot (grabación de datos, entrenamiento y despliegue mediante `lerobot-rollout`), y permite evaluar ACT en un caso real de bajo presupuesto de datos (10 episodios, 2250 frames a 15 FPS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT): transformer con codificador visual y decodificador de acciones por chunks |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, arXiv:2304.13705) es un método de aprendizaje por imitación supervisado que aprende de datos de teleoperación. La política combina un codificador de observaciones (imagen de cámara y estado propioceptivo) con un transformer que decodifica un chunk de acciones futuras, en lugar de una sola acción por paso. Esta formulación mitiga el problema de compounding error típico de las políticas paso a paso y permite ejecutar trayectorias más suaves.

La configuración de entrenamiento reportada es: 10.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000 y LeRobot 0.6.2. El conjunto de datos es `Iwas-6127/my_pick_block_with_hand_camera_20260826_104230`, con 10 episodios, 2250 frames y 15 FPS. No se indica número de tokens (no aplica), composición de dataset ni uso de RLHF/DPO. Las entradas son `observation.state` (shape `(6,)`) y `observation.images.handcamera` (shape `(3, 480, 640)`); la salida es `action` (shape `(6,)`). El robot objetivo es `so_follower`.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones a partir del estado articular y de la imagen de la cámara en la mano.
- Predicción por chunks de acciones, orientada a trayectorias de manipulación (recogida de bloques de colores).
- Condicionamiento visual: procesa imágenes RGB de 480×640 como observación principal.
- Ejecución de una tarea específica definida en el dataset («My pick task for color blocks with only hand camera»).
- Integración nativa con LeRobot: despliegue mediante `lerobot-rollout` y reentrenamiento mediante `lerobot-train`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de una tarea de pick-and-place con robot SO-100/SO-101: la política ejecuta la recogida de bloques de colores usando solo la cámara de la mano, adecuada para validar el pipeline completo de LeRobot en laboratorio.
- Prototipado de aprendizaje por imitación con pocos datos: con 10 episodios y 2250 frames sirve como referencia para estimar cuántos datos hacen falta para una tarea de manipulación sencilla.
- Benchmark interno de políticas ACT: punto de partida para comparar configuraciones (learning rate, pasos, resolución de cámara) manteniendo el mismo dataset y tarea.
- Docencia y formación en robótica: ejemplo reproducible de entrenamiento y despliegue de una política de imitación con comandos `lerobot-train` y `lerobot-rollout`.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0, puede reentrenarse con un dataset propio de recogida de objetos y reutilizar la arquitectura.
- Validación de hardware y calibración: útil para comprobar el funcionamiento de la cámara `handcamera` y del robot `so_follower` antes de abordar tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors y una imagen de entrada de 3×480×640, el modelo es pequeño y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente; el cuello de botella real es la latencia de control del robot, no la memoria.
- GPU de consumo: sí, previsiblemente cabe en tarjetas como RTX 3060, RTX 4070 o RTX 4090; no se aportan mediciones.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de dispositivo CUDA en entrenamiento (`--policy.device=cuda`). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este modelo) | 51,7 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face (0 descargas) |
| Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | no disponible | Hugging Face / LeRobot |
| SmolVLA (LeRobot) | no disponible | no aplica | no disponible | no disponible | Hugging Face / LeRobot |
| Otras políticas ACT en LeRobot Hub | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparables en la información proporcionada; la comparación se limita a la categoría (políticas de imitación en LeRobot).

## Limitaciones y advertencias

- Política altamente especializada: entrenada para una única tarea (recogida de bloques de colores) y un único robot (`so_follower`) con una sola cámara (`handcamera`); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito medida en robot real, por lo que el rendimiento en producción es desconocido.
- Dataset muy pequeño (10 episodios, 2250 frames): riesgo alto de sobreajuste y de baja robustez ante cambios de iluminación, posición de objetos o distractores.
- Dependencia de la cámara: si se cambia la resolución (480×640), la posición o el tipo de cámara, la política puede degradarse; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como modelo de texto, visión general ni agente conversacional.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Riesgo de alucinación no aplica en el sentido lingüístico; el equivalente es la ejecución de acciones incorrectas o inseguras en el robot, por lo que se recomienda supervisión y límites de seguridad en el hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iwas-6127/act-model-my_pick_block_with_hand_camera-20261226_110725
- Dataset de entrenamiento: https://huggingface.co/datasets/Iwas-6127/my_pick_block_with_hand_camera_20261226_104230
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Iwas-6127/my_pick_block_with_hand_camera_20261226_104230
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
