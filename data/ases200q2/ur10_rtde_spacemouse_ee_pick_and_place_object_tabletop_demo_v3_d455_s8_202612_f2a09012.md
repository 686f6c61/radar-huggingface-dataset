# ases200q2/UR10_RTDE_SpaceMouse_EE_pick_and_place_object_tabletop_demo_v3_d455_s8_202612_f2a09012

## Resumen

Este repositorio contiene una política de imitación basada en Action Chunking with Transformers (ACT), entrenada con LeRobot para una tarea de robótica manipulativa: recogida y colocación de un objeto sobre una mesa (pick and place) mediante un brazo UR10 controlado con un SpaceMouse y con acciones expresadas en el espacio del efector final. El modelo lo publica el usuario ases200q2 y no es un modelo de lenguaje, sino un checkpoint de control motor entrenado sobre un dataset propio de demostraciones teleoperadas.

El checkpoint tiene 51.626.631 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en el rango de políticas ligeras que se pueden ejecutar en tiempo real en hardware de consumo. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors dentro del ecosistema LeRobot.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación (dataset, entrenamiento y evaluación) para un robot industrial UR10, y permite validar la metodología ACT en tareas de pick and place con control en el espacio del efector final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con transformer y decodificador de chunks de acciones |
| Parametros totales | 51.626.631 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; procesa observaciones y predice chunks de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | ases200q2/UR10_RTDE_SpaceMouse_EE_pick_and_place_object_tabletop_demo_v3_d455_s8_20261204-110438 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un chunk de varias acciones futuras. La arquitectura combina un codificador de observaciones (imágenes y estado del robot) con un transformer que genera la secuencia de acciones, y se entrena con pérdida de regresión sobre demostraciones teleoperadas. El paper de referencia es arXiv:2304.13705.

El entrenamiento se ha realizado con LeRobot sobre un dataset propio de demostraciones de pick and place con un UR10 controlado mediante SpaceMouse y acciones en el espacio del efector final (EE). El nombre del dataset sugiere una configuración concreta de recogida de datos (d455, s8, versión 202612), pero no se especifican en la información disponible el número de episodios, el número de tokens de entrenamiento ni si se aplicaron técnicas de aumento de datos o regularización adicional. No hay datos publicados sobre RLHF, DPO ni innovaciones técnicas más allá del propio método ACT.

## Capacidades

- Control motor por imitación: predice chunks de acciones para un brazo UR10 en tareas de pick and place sobre mesa.
- Entrada multimodal: procesa observaciones visuales (cámara, presumiblemente Intel RealSense D455 según el nombre del dataset) y estado del robot.
- Acciones en el espacio del efector final: el control se expresa en coordenadas del end-effector, no en articulaciones.
- Teleoperación asistida: entrenado a partir de demostraciones con SpaceMouse.
- Integración con LeRobot: entrenamiento, evaluación y despliegue mediante las herramientas `lerobot-train` y `lerobot-record`.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modo thinking; no es un modelo de lenguaje.

## Casos de uso

- Automatización de pick and place en laboratorio: el modelo ejecuta la secuencia de recogida y colocación de un objeto sobre una mesa, adecuado para validar pipelines de imitación antes de escalar a producción.
- Generación de datos sintéticos de manipulación: al ejecutar la política se pueden grabar nuevas trayectorias que amplíen el dataset original.
- Benchmark de políticas ACT en robótica industrial: sirve como referencia reproducible para comparar variantes de ACT con el mismo robot UR10 y misma tarea.
- Prototipado rápido de control en el espacio del efector final: útil para equipos que quieran evaluar control EE frente a control articular con SpaceMouse.
- Docencia y formación en aprendizaje por imitación: ejemplo completo de dataset, entrenamiento y evaluación con LeRobot en un robot industrial real.
- Pruebas de integración con LeRobot en CI: el checkpoint permite validar que el pipeline de inferencia y grabación funciona antes de entrenar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 51,6 M de parámetros y pesos safetensors de 0,2 GB, la inferencia en FP32 requiere del orden de 0,2-0,3 GB de VRAM, holgadamente por debajo de cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4090 o A100 son suficientes. Para entrenamiento se recomienda al menos una RTX 3090 o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer reciente (GTX 1660, RTX 2060 en adelante).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de inferencia en CUDA o CPU.
- Latencia y throughput: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT UR10 (este modelo) | 51,6 M | no aplica | Pick and place UR10 | Apache 2.0 | Hugging Face |
| ACT original (paper) | no disponible | no aplica | Manipulación con ALOHA | no disponible | Paper y código |
| Diffusion Policy | no disponible | no aplica | Manipulación por difusión | no disponible | Repositorio público |
| VQ-BeT | no disponible | no aplica | Manipulación por imitación | no disponible | Repositorio público |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo funciona para la tarea, el robot (UR10), la configuración de cámara y el entorno de recogida de datos; no generaliza a otros objetos ni posiciones sin reentrenamiento.
- Sin capacidades lingüísticas ni de razonamiento: no debe evaluarse como modelo de lenguaje.
- Riesgo de sobreajuste a las demostraciones: con un único dataset y sin datos de validación publicados, el comportamiento fuera de distribución es incierto.
- Sin métricas publicadas de éxito: no hay tasas de acierto ni benchmarks que permitan estimar fiabilidad en producción.
- Dependencia de la teleoperación con SpaceMouse: el espacio de acciones está ligado a esa interfaz y al espacio del efector final.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información sobre sesgos: al no tratar datos humanos, los sesgos relevantes son los del dataset de demostraciones (posiciones, iluminación, objetos).
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ases200q2/UR10_RTDE_SpaceMouse_EE_pick_and_place_object_tabletop_demo_v3_d455_s8_202612_f2a09012
- Dataset de entrenamiento: https://huggingface.co/datasets/ases200q2/UR10_RTDE_SpaceMouse_EE_pick_and_place_object_tabletop_demo_v3_d455_s8_20261204-110438
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
