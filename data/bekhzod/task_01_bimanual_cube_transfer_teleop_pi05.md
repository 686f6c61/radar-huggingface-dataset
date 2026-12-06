# Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05

## Resumen

El modelo `Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05` es un ajuste fino de la política robótica vision-lenguaje-acción π₀.₅ (Pi05) de Physical Intelligence, publicado por el usuario Bekhzod en Hugging Face. Se trata de una política de imitación entrenada con LeRobot para una tarea concreta de manipulación bimanual: coger un cubo con el brazo derecho, dejarlo en el centro y depositarlo en una caja con el brazo izquierdo. El modelo parte de `lerobot/pi05_base` y se ha especializado mediante aprendizaje por imitación sobre 75 episodios de teleoperación.

La relevancia de esta ficha no reside en el modelo base —que es un VLA de propósito general— sino en el ejemplo de flujo de trabajo completo de LeRobot: recogida de datos teleoperados, entrenamiento de una política y despliegue en un robot real. El modelo tiene 4.143.404.816 parámetros en formato safetensors, un repositorio de 9,4 GB y consume tres cámaras RGB de 480×640 junto con un vector de estado de 14 dimensiones para producir acciones de 14 dimensiones.

Es, por tanto, un artefacto de robótica de imitación, no un modelo de lenguaje: no genera texto libre ni responde a instrucciones conversacionales, sino que mapea observaciones multimodales a comandos motores a 30 FPS. Su licencia Apache 2.0 permite reutilización y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅ (Pi05), implementación LeRobot adaptada de OpenPI |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico; no procesa lenguaje natural como salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | `lerobot/pi05_base` |
| Tipo de robot | Fairino |
| Cámaras | `top`, `left`, `right` (3×480×640 RGB) |
| Entrada de estado | `observation.state` de forma `(14,)` |
| Salida de acción | `action` de forma `(14,)` |
| Frecuencia de datos | 30 FPS |
| Repositorio | 9,4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π₀.₅, la evolución de π₀ de Physical Intelligence orientada a generalización en entornos abiertos. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de la propia compañía. La arquitectura es de tipo vision-lenguaje-acción: procesa simultáneamente observaciones visuales de tres cámaras y un vector propioceptivo de 14 dimensiones, y emite directamente un vector de acción de 14 dimensiones que corresponde a las articulaciones del robot bimanual Fairino.

El entrenamiento se realizó por imitación sobre el dataset `Bekhzod/TASK_01_bimanual_cube_transfer_teleop_train`, compuesto por 75 episodios y 49.128 fotogramas a 30 FPS. La configuración reportada incluye 20.000 pasos de entrenamiento, batch size de 32, optimizador AdamW, learning rate de 2,5e-05 y semilla 1000, sobre LeRobot 0.6.1. No se documenta el uso de RLHF, DPO ni fases de refuerzo adicionales; se trata de aprendizaje supervisado puro sobre demostraciones teleoperadas.

## Capacidades

- Control motor bimanual: genera acciones de 14 dimensiones para un robot Fairino con dos brazos.
- Percepción visual multi-cámara: integra tres vistas simultáneas (superior, izquierda y derecha) a 480×640.
- Ejecución de una tarea específica de manipulación: recoger un cubo con el brazo derecho, colocarlo en el centro y meterlo en una caja con el brazo izquierdo.
- Política de imitación en tiempo real: entrenada para operar a 30 FPS sobre datos teleoperados.
- Integración con el ecosistema LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto: es un modelo de acción, no un asistente conversacional.
- Capacidades multilingües: no disponibles; el modelo no produce lenguaje natural.

## Casos de uso

- Transferencia bimanual de objetos en línea de montaje: la política ejecuta la secuencia completa de coger, reposicionar y depositar un cubo, adecuada para tareas de pick-and-place con dos brazos coordinados.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline LeRobot completo, desde la teleoperación hasta el despliegue, con hiperparámetros documentados.
- Prototipado de nuevas tareas por fine-tuning: al partir de `lerobot/pi05_base` y estar entrenado con LeRobot 0.6.1, se puede reajustar con un dataset propio para tareas de manipulación similares.
- Validación de infraestructura robótica: útil para verificar cámaras, calibración y puertos de un robot Fairino antes de escalar a tareas más complejas.
- Docencia y demostraciones: ejemplo tangible de VLA aplicado a robótica real, con comandos de despliegue incluidos en la model card.
- Benchmark interno de políticas de imitación: punto de comparación para medir la calidad de nuevas políticas entrenadas sobre el mismo dataset o robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.143 millones de parámetros en safetensors, el peso en precisión completa ronda los 8,3 GB solo en pesos, por lo que se requiere una GPU con al menos 12-16 GB para inferencia en FP16, aunque este cálculo no está confirmado por el autor.
- GPU recomendadas: no disponibles; el autor no documenta hardware de referencia.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 16 GB o más (RTX 4080/4090), pero no está verificado.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05` y `--strategy.type=base`; también `lerobot-train` para reentrenamiento con `--policy.path=lerobot/pi05_base`.
- Latencia y throughput: no disponibles; los datos de entrenamiento están a 30 FPS, lo que sugiere que la política está pensada para operar a esa frecuencia, pero no se documenta el rendimiento real en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05` | 4.143 M | no disponible | Manipulación bimanual específica | Apache 2.0 | Hugging Face |
| `lerobot/pi05_base` | no disponible | no disponible | VLA de propósito general (base) | Apache 2.0 | Hugging Face |
| π₀ (Pi0) de Physical Intelligence | no disponible | no disponible | VLA de propósito general | no disponible | OpenPI (código abierto) |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único robot (Fairino); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir exactamente con las claves de observación (`top`, `left`, `right`); cualquier cambio invalida la política.
- Dataset pequeño: 75 episodios y 49.128 fotogramas son una base limitada; el riesgo de sobreajuste y de fallo ante variaciones de iluminación, posición de objetos o distractores es alto.
- Sin capacidades lingüísticas: no procesa instrucciones en lenguaje natural más allá de la tarea fijada en el entrenamiento; no debe evaluarse con benchmarks de texto.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el usuario asume la responsabilidad sobre el comportamiento del robot y los riesgos físicos asociados.
- Sin datos de cuantización ni de despliegue en GPU de consumo: la viabilidad en hardware modesto no está documentada.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones fuera de distribución ante estados no vistos, con riesgo de colisión o daño en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05
- Dataset de entrenamiento: https://huggingface.co/datasets/Bekhzod/TASK_01_bimanual_cube_transfer_teleop_train
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ (Pi05): https://www.physicalintelligence.company/blog/pi05
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizar dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Bekhzod/TASK_01_bimanual_cube_transfer_teleop_train
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
