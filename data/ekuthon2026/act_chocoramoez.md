# Ekuthon2026/act_chocoramoez

## Resumen

`act_chocoramoez` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), el método presentado en el artículo arXiv 2304.13705. La desarrolla el usuario Ekuthon2026 y se ha entrenado y publicado con LeRobot, la librería de Hugging Face para robótica de mundo real. El modelo resuelve una tarea concreta de manipulación robótica: ejecutar la tarea "chocoramo" sobre un brazo `so_arm101` equipado con dos cámaras (muñeca y estática).

A diferencia de los modelos de lenguaje, no es un modelo generativo de texto ni un transformer de gran escala: es una política visomotora de 51,6 millones de parámetros que consume dos imágenes RGB de 480x480 y un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones. Predice trozos (chunks) de acciones en lugar de pasos individuales, lo que estabiliza el control y reduce el error acumulado en tareas de imitación.

Es relevante ahora como ejemplo reproducible de un flujo completo de imitación en robótica de bajo coste: dataset público de 26 episodios y 16.129 fotogramas a 50 FPS, entrenamiento de 20.000 pasos con LeRobot 0.6.0 y licencia Apache 2.0. Su utilidad es acotada a la tarea y al robot con los que se entrenó; no es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; consume observaciones por paso, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes) con un transformer que predice secuencias de acciones (chunks) en lugar de una sola acción por paso. La política recibe dos flujos visuales (`observation.images.wrist` y `observation.images.static`, ambos de forma (3, 480, 480)) y un vector de estado de 6 dimensiones (`observation.state`), y emite un vector de acción de 6 dimensiones. El chunking de acciones es la innovación central del método: al predecir varios pasos futuros de forma conjunta se reduce el error de acumulación y se mejora la estabilidad del control.

El entrenamiento se realizó sobre el dataset `Ekuthon2026/chocoramoez`, con 26 episodios, 16.129 fotogramas a 50 FPS y una única tarea ("chocoramo"). La configuración documentada es de 20.000 pasos, batch de 32, optimizador AdamW, learning rate 1e-5, semilla 1000 y LeRobot 0.6.0. No se documentan detalles sobre composición del dataset, aumentos de datos ni etapas de RLHF/DPO (no aplicables a este tipo de política). Tampoco se especifica el backbone visual concreto ni el número de capas del transformer.

## Capacidades

- Control visomotor para manipulación robótica: genera acciones de 6 grados de libertad a partir de dos cámaras y el estado del robot.
- Predicción de chunks de acciones, lo que aporta suavidad y estabilidad en la ejecución.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (26 episodios en el dataset de entrenamiento).
- Ejecución de una tarea concreta ("chocoramo") sobre el robot `so_arm101`.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de la tarea "chocoramo": ejecutar la política sobre un `so_arm101` con las cámaras `wrist` y `static` para reproducir la manipulación aprendida, usando `lerobot-rollout` con `--policy.path=Ekuthon2026/act_chocoramoez`.
- Base para fine-tuning en tareas similares: reentrenar con `lerobot-train` sobre un dataset propio de pocos episodios para adaptar la política a una nueva manipulación con el mismo brazo.
- Evaluación de pipelines de imitación: usar el modelo como referencia para comparar configuraciones de entrenamiento (pasos, batch, learning rate) en LeRobot.
- Docencia y prototipado en robótica de bajo coste: el `so_arm101` y LeRobot permiten montar un banco de pruebas asequible con una política ya entrenada.
- Investigación en chunking de acciones: analizar el efecto del tamaño de chunk y de la fusión de dos cámaras en la estabilidad del control.
- Integración en flujos de recogida de datos: desplegar la política en modo `base` para generar ejecuciones que sirvan como nuevas demostraciones o para validar la infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6 millones de parámetros en safetensors, los pesos ocupan del orden de 0,2 GB en FP32, por lo que la política cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no documentadas por el autor; por tamaño, una RTX 3060 o superior es suficiente para inferencia, y el entrenamiento documentado usa `--policy.device=cuda`.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; el cuello de botella real es el procesamiento de dos cámaras a 480x480.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con backend PyTorch/CUDA; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la frecuencia de control del robot (el dataset se grabó a 50 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_chocoramoez (este) | 51.668.614 | no aplica | Manipulación "chocoramo" en `so_arm101` | Apache 2.0 | Hugging Face, LeRobot |
| ACT original (paper 2304.13705) | no disponible en la informacion | no aplica | Imitación general con chunking | según implementación | Paper y código de referencia |
| Políticas LeRobot de la comunidad | variable | no aplica | Tareas diversas por robot | variable | Hugging Face Hub |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política solo se ha entrenado para la tarea "chocoramo" y el robot `so_arm101`; no generaliza a otras tareas ni a otros brazos sin reentrenamiento.
- Sin resultados de evaluación: no hay tasas de éxito publicadas, por lo que se desconoce su fiabilidad en robot real.
- Dataset pequeño: 26 episodios y 16.129 fotogramas limitan la robustez frente a cambios de iluminación, posiciones de objetos o distracciones.
- Dependencia de las cámaras: las claves de observación (`wrist`, `static`) y las resoluciones deben coincidir exactamente con las del entrenamiento.
- Sesgos: no se documentan sesgos específicos, pero al ser imitación de demostraciones humanas puede reproducir los sesgos de la teleoperación.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas ante observaciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos; no se documentan restricciones adicionales.
- En producción: requiere calibración del robot, puerto y cámaras correctos, y supervisión humana por la ausencia de métricas de éxito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ekuthon2026/act_chocoramoez
- Dataset de entrenamiento: https://huggingface.co/datasets/Ekuthon2026/chocoramoez
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ekuthon2026/chocoramoez
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
