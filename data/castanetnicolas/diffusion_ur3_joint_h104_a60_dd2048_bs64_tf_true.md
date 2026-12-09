# castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs64_tf_true

## Resumen

Este repositorio contiene una política de imitación (policy) entrenada con LeRobot para el brazo robótico Universal Robots UR-3. No es un modelo de lenguaje: es una Diffusion Policy, una arquitectura generativa que trata el control visuomotor como un proceso de difusión, produciendo trayectorias de acción suaves y multimodales a partir de observaciones visuales y de estado articular. El modelo consume dos cámaras (front y wrist) a resolución 240x320 y el estado de las 7 articulaciones, y emite una acción de 7 dimensiones por paso.

La política se entrenó sobre el dataset `castanetnicolas/ur3_50_test_0_joint`, compuesto por 100 episodios y 47.701 frames a 30 FPS (unas 26,5 minutos de demostraciones), para una única tarea denominada genéricamente "test". El checkpoint tiene 277,9 millones de parámetros en formato safetensors y ocupa 1,1 GB en el Hub. La licencia es Apache 2.0.

Su relevancia es acotada: se trata de un artefacto experimental de un autor individual, sin resultados de evaluación publicados, con cero descargas y cero likes en el momento de redactar esta ficha. Resulta útil como ejemplo reproducible de entrenamiento de Diffusion Policy con LeRobot sobre un UR3, pero no debe considerarse un modelo listo para producción sin una validación propia en el robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), implementado en LeRobot |
| Parametros totales | 277.900.231 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de un frame con estado y dos imágenes) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se especifica con la cadena "test") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es una Diffusion Policy según el paper arXiv:2303.04137: en lugar de regresar directamente la acción, el modelo aprende a denoizar una trayectoria de acciones condicionada por la observación (estado articular de 7 dimensiones y dos imágenes RGB de 3x240x320). Este enfoque genera acciones multimodales y suaves, lo que mejora el rendimiento en manipulación con contacto. El nombre del repositorio sugiere hiperparámetros concretos: horizonte de predicción 104, 60 pasos de acción, 2048 dimensiones del modelo de difusión y batch size 64, aunque estos valores no se detallan en la model card.

El entrenamiento se realizó con LeRobot 0.6.1, optimizador Adam, learning rate 1e-4, batch size 64, semilla 1000 y 300.000 pasos. El dataset de origen tiene 100 episodios y 47.701 frames a 30 FPS. No se documenta composición del dataset, aumentos de datos, número de épocas, ni si hubo etapas de ajuste fino adicionales. Tampoco se indica el hardware de entrenamiento ni la duración del mismo.

## Capacidades

- Control visuomotor de un brazo UR3 a partir de dos cámaras (front y wrist) y del estado de 7 articulaciones.
- Generación de trayectorias de acción multimodales y suaves mediante difusión, adecuadas para tareas de manipulación con contacto.
- Ejecución autónoma de una única tarea etiquetada como "test" (no se especifica la tarea real).
- Integración con el ecosistema LeRobot para rollout (`lerobot-rollout`) y reentrenamiento (`lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Replicación de experimentos de Diffusion Policy: sirve como punto de partida reproducible para validar el pipeline de LeRobot sobre un UR3 con dos cámaras y estado articular de 7 dimensiones.
- Benchmark interno de imitación: comparar esta política con otras configuraciones (por ejemplo, ACT o VQ-BeT) sobre el mismo dataset para evaluar el efecto de la difusión en tareas de contacto.
- Base para ajuste fino: reentrenar con `lerobot-train` sobre un dataset propio del mismo formato para adaptar la política a una tarea concreta de pick-and-place.
- Docencia y prototipado: ejemplo didáctico de entrenamiento de políticas visuomotoras con 100 episodios y 47.701 frames, útil en cursos de aprendizaje por imitación.
- Validación de infraestructura de rollout: probar el comando `lerobot-rollout` con `--strategy.type=base` para verificar cableado, calibración de cámaras y puerto del robot antes de entrenar políticas propias.
- Investigación en robustez: analizar cómo se degrada una Diffusion Policy entrenada con pocos episodios ante cambios de iluminación, posición de objetos o distractores, dado que la model card no reporta evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 277,9 millones de parámetros en precisión completa, el checkpoint ronda 1,1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más, aunque no se documenta el consumo real.
- GPU recomendadas: no documentadas por el autor. Por tamaño, una RTX 3060/4060 o superior debería ser suficiente; para entrenamiento con batch size 64 y 300.000 pasos se recomienda una GPU con al menos 24 GB (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La política opera a 30 FPS según el dataset, pero no se reporta latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_ur3_joint_H104_A60_dd2048_bs64_tf_true (este) | 277,9 M | Diffusion Policy | Estado 7D + 2 imagenes 3x240x320 | Apache 2.0 | Hugging Face, 0 descargas |
| ACT (Action Chunking Transformer) | no disponible | Transformer de imitacion | Depende de configuracion | MIT (implementacion LeRobot) | Disponible en LeRobot |
| VQ-BeT | no disponible | Discretizacion + transformer | Depende de configuracion | MIT (implementacion LeRobot) | Disponible en LeRobot |
| Diffusion Policy (paper original) | no disponible | Difusion | Depende de configuracion | MIT (codigo de referencia) | GitHub Columbia |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto, por lo que la comparativa se limita a tipo de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real: se desconoce la tasa de éxito de la política.
- Entrenada para una única tarea etiquetada como "test", sin descripción funcional; es probable que no generalice a otras tareas.
- Dataset pequeño (100 episodios, 47.701 frames) y de un solo operador y entorno; riesgo alto de sobreajuste a posiciones, iluminación y objetos concretos.
- Sin información sobre sesgos, pero al ser una política de imitación hereda los sesgos y la distribución de las demostraciones humanas.
- No procesa lenguaje: la cadena de tarea ("test") no aporta información semántica al modelo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- El nombre del repositorio incluye hiperparámetros no verificados en la model card; conviene inspeccionar la configuración guardada antes de reutilizarlo.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de que el checkpoint haya sido probado fuera del entorno del autor.
- Requiere hardware específico (UR3, dos cámaras calibradas) y el ecosistema LeRobot 0.6.1 o compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs64_tf_true
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
