# addifer/my_policy

## Resumen

`addifer/my_policy` es una política de robótica entrenada con el método ACT (Action Chunking with Transformers), un enfoque de aprendizaje por imitación que predice fragmentos de acciones en lugar de pasos individuales. El modelo ha sido desarrollado por el usuario addifer y publicado en Hugging Face Hub mediante la librería LeRobot de Hugging Face, que estandariza el entrenamiento, la evaluación y el despliegue de políticas robóticas en PyTorch.

El modelo resuelve una tarea concreta de manipulación robótica: "Pick and place eraser" (recoger y colocar una goma de borrar). Consume el estado del robot (6 dimensiones) y dos flujos de vídeo de cámaras (una superior a 240x320 y una lateral a 480x640), y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de consumo.

Es relevante ahora porque forma parte del ecosistema LeRobot, que está democratizando el entrenamiento de políticas robóticas con hardware asequible (tipo SO-100/SO-101). Sin embargo, se trata de una política experimental entrenada sobre un dataset propio pequeño (50 episodios, 34.496 fotogramas), sin resultados de evaluación publicados y sin licencia especificada, por lo que su uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (no aplica; modelo robótico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower |
| Cámaras de entrada | top (3, 240, 320), side (3, 480, 640) |
| Entrada de estado | observation.state (6,) |
| Salida de acción | action (6,) |
| Tarea entrenada | "Pick and place eraser" |
| Dataset de entrenamiento | addifer/record-test_20261203_164417 |
| Episodios de entrenamiento | 50 |
| Fotogramas de entrenamiento | 34.496 a 30 FPS |
| Pasos de entrenamiento | 100.000 |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador visual (procesa las imágenes de las cámaras `top` y `side`), un codificador del estado propioceptivo del robot (vector de 6 dimensiones) y un transformer que genera un chunk de acciones futuras en lugar de una sola acción por paso. Esta predicción por chunks reduce el error de acumulación y mejora la estabilidad en tareas de manipulación de precisión.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `addifer/record-test_20261203_164417`, compuesto por 50 episodios de teleoperación (34.496 fotogramas a 30 FPS) de la tarea "Pick and place eraser". Se usaron 100.000 pasos de entrenamiento, batch size de 8, optimizador AdamW, learning rate de 1e-5 y semilla 1000. No se especifica en la model card si hubo aumento de datos, RLHF, DPO ni ninguna innovación técnica adicional más allá del propio método ACT.

## Capacidades

- Manipulación robótica de precisión: recoger y colocar una goma de borrar sobre una mesa, a partir de dos vistas de cámara.
- Control de un robot tipo `so_follower` con 6 grados de libertad de acción.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Predicción de chunks de acciones (no paso a paso), lo que aporta suavidad y robustez en la ejecución.
- Fusión multimodal de estado propioceptivo y dos flujos visuales de distinta resolución.
- Ejecución en tiempo real a 30 FPS sobre hardware de consumo.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo se ejecuta con `lerobot-rollout` sobre un robot SO-follower para recoger y colocar objetos pequeños en tareas repetitivas de investigación.
- Generación de datos sintéticos para entrenamiento: al ejecutarse de forma autónoma durante sesiones largas, puede producir trayectorias adicionales que alimenten datasets de imitación.
- Prototipado rápido de políticas robóticas: sirve como plantilla para que otros equipos entrenen sus propias políticas ACT con LeRobot sobre tareas similares.
- Benchmark interno de hardware robótico: permite comparar latencia y estabilidad de distintos robots SO-follower o configuraciones de cámara con una política fija.
- Docencia y formación en robótica de imitación: ejemplo real de pipeline completo LeRobot (grabación, entrenamiento, despliegue) para cursos y talleres.
- Pruebas de robustez visual: al depender de dos cámaras con resoluciones distintas, es útil para estudiar cómo afectan cambios de iluminación o posición de cámara al éxito de la tarea.
- Integración en cadenas de montaje ligeras: en entornos controlados, puede encargarse de la manipulación de piezas pequeñas donde la precisión prima sobre la variedad de objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (51,7 M de parámetros, ~207 MB en FP32); en la práctica, el cuello de botella es el procesamiento de las dos cámaras.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se ha entrenado con `--policy.device=cuda`, por lo que se espera una GPU NVIDIA.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) con `--strategy.type=base`; también es posible cargar la política con la API Python de LeRobot.
- Latencia y throughput estimados: no disponibles; el modelo está pensado para ejecutarse a 30 FPS sincronizado con las cámaras, pero no se han publicado mediciones.
- Requiere robot físico SO-follower y dos cámaras configuradas con los nombres `top` y `side` para que coincidan con las claves de observación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| addifer/my_policy (ACT) | 51,7 M | no aplica | Pick and place eraser | no disponible | Hugging Face (LeRobot) |
| Políticas ACT oficiales de LeRobot | ~50 M (típico) | no aplica | Varias tareas de manipulación | Apache 2.0 (LeRobot) | Hugging Face / GitHub |
| Políticas Diffusion Policy | variable (decenas de M) | no aplica | Manipulación multimodal | según implementación | Hugging Face / papers |
| Políticas VQ-BeT | variable | no aplica | Manipulación discreta | según implementación | Hugging Face / papers |

No se dispone de datos de rendimiento comparativo para este modelo concreto. La comparación se limita a la categoría (políticas de imitación para manipulación robótica) y a la disponibilidad pública.

## Limitaciones y advertencias

- Sin licencia especificada: no se puede garantizar el uso comercial; la model card indica "License: [More Information Needed]".
- Sin resultados de evaluación: no hay tasas de éxito publicadas, por lo que no se puede afirmar que la política funcione de forma fiable.
- Dataset de entrenamiento muy pequeño: 50 episodios y una única tarea ("Pick and place eraser"), lo que limita la generalización a otros objetos, posiciones o entornos.
- Dependencia de la configuración exacta de cámaras: los nombres `top` y `side` y sus resoluciones deben coincidir con las del entrenamiento; cualquier cambio degrada el rendimiento.
- Dependencia del robot `so_follower`: no es portable a otras morfologías sin reentrenamiento.
- Riesgo de sobreajuste al entorno de grabación: cambios de iluminación, fondo o posición de la goma pueden provocar fallos.
- Sin soporte de lenguaje natural ni instrucciones verbales: la tarea está fijada en el prompt de entrenamiento.
- No apto para producción sin validación previa en el robot objetivo y con métricas de éxito medidas.
- El modelo está fechado en 2026 y su autor es un usuario individual; no hay garantía de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/addifer/my_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/addifer/record-test_20261203_164417
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=addifer/record-test_20261203_164417
