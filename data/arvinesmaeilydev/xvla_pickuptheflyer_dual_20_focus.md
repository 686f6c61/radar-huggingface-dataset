# arvinesmaeilydev/xvla_PickupTheFlyer_Dual_20_Focus

## Resumen

X-VLA (xvla_PickupTheFlyer_Dual_20_Focus) es una política robótica de tipo Vision-Language-Action (VLA) afinada por el usuario arvinesmaeilydev a partir del modelo base lerobot/xvla-base, desarrollado en el ecosistema LeRobot de Hugging Face. El modelo implementa el marco X-VLA, un framework de flow-matching con soft prompts que trata cada configuración de robot o hardware como una "tarea" codificada mediante un pequeño conjunto de embeddings de soft prompt aprendibles, lo que permite que un único modelo reconcilie morfologías de robot, sensores y espacios de acción diversos.

Esta instancia concreta está especializada en una única tarea de manipulación: recoger un folleto ("pick up the flyer") con un robot de tipo so_follower equipado con dos cámaras (top y wrist). Se ha afinado sobre un dataset propio de 20 episodios y 8761 fotogramas a 30 FPS, con 20000 pasos de entrenamiento y batch de 32.

El modelo es relevante como ejemplo práctico de aplicación de X-VLA a un caso de imitación concreta con hardware de bajo coste (SO-100/SO-101), y como plantilla reproducible para quien quiera adaptar el framework a sus propias tareas de recogida de objetos. Con 879,7 millones de parámetros y licencia Apache 2.0, es desplegable en GPU de consumo y sirve como referencia de flujo de trabajo completo: grabación de datos, entrenamiento con LeRobot y rollout en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con flow-matching y soft prompts (X-VLA) |
| Parametros totales | 879.687.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 19,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

X-VLA es un framework VLA basado en flow-matching que combina un codificador visual y un modelo de lenguaje con un cabezal de acción generativo. Su innovación principal son los soft prompts: cada configuración de robot, conjunto de sensores y espacio de acción se representa mediante un pequeño conjunto de embeddings aprendibles, de modo que un mismo modelo puede atender morfologías y tareas heterogéneas sin cambiar la arquitectura. La política consume tres entradas visuales (dos imágenes de 3×256×256 y una de 3×224×224) más un vector de estado de 8 dimensiones, y produce un vector de acción de 6 dimensiones.

El afinamiento se realizó con LeRobot 0.6.2 sobre el dataset arvinesmaeilydev/PickupTheFlyer_Dual_20_Focus: 20 episodios, 8761 fotogramas a 30 FPS, tarea única "pick up the flyer". La configuración de entrenamiento incluye 20000 pasos, batch de 32, optimizador xvla-adamw, learning rate 1e-4 y semilla 1000. No se documenta en la model card el número de tokens de preentrenamiento del modelo base ni la composición completa de su dataset; esa información corresponde al paper X-VLA (arXiv:2510.10274).

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot so_follower a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente dos vistas de 256×256 y una tercera de 224×224 (cámaras top y wrist).
- Ejecución de tareas de recogida de objetos: especializado en la tarea "pick up the flyer".
- Aprendizaje por imitación: política entrenada mediante imitation learning sobre demostraciones teleoperadas.
- Soporte de soft prompts: capacidad del framework base para adaptarse a distintas morfologías y espacios de acción.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni procesamiento de audio para esta instancia.

## Casos de uso

- Recogida automatizada de folletos en línea de producción: el modelo ejecuta la tarea "pick up the flyer" sobre un robot so_follower con dos cámaras, adecuado para demostrar un ciclo pick-and-place sencillo en un banco de pruebas.
- Prototipado de políticas VLA con hardware de bajo coste: sirve como plantilla para validar el flujo completo de LeRobot (grabación, entrenamiento, rollout) en robots SO-100/SO-101 antes de escalar a tareas más complejas.
- Generación de datos sintéticos y aumentación: al ser una política entrenada con solo 20 episodios, permite estudiar la sensibilidad del aprendizaje por imitación a datasets pequeños y comparar con recogidas adicionales.
- Docencia y formación en robótica: ejemplo reproducible de entrenamiento de una política VLA con 20000 pasos y batch 32, útil en cursos de aprendizaje por imitación.
- Benchmark interno de infraestructura: permite medir latencia y throughput de inferencia de un modelo de 880 M de parámetros en GPUs de consumo dentro de un pipeline LeRobot.
- Base para fine-tuning en tareas de recogida similares: al partir de lerobot/xvla-base y licencia Apache 2.0, se puede reentrenar con nuevos datasets de objetos y posiciones para ampliar la tarea.
- Investigación en adaptación multi-robot: los soft prompts del framework permiten experimentar con la misma política en distintas morfologías de robot sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: con 879,7 M de parámetros en precisión completa (fp32) se requieren aproximadamente 3,5 GB solo para pesos; en fp16/bf16 unos 1,8 GB; el repo de 19,5 GB incluye checkpoints de entrenamiento además de los pesos finales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en fp16; RTX 3060/4060, RTX 4090, A100 o H100 son adecuadas. Para entrenamiento con batch 32 se recomienda al menos 24 GB (RTX 4090, A6000, A100).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior para inferencia; para entrenamiento se recomienda RTX 4090 o superior.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como vía principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje generativo de texto.
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control (30 FPS en el dataset) y la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xvla_PickupTheFlyer_Dual_20_Focus | 879,7 M | no disponible | Manipulación "pick up the flyer" (so_follower) | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/xvla-base | no disponible | no disponible | VLA base multi-robot con soft prompts | no disponible en la información | Hugging Face (LeRobot) |
| Otras políticas LeRobot (ACT, Diffusion Policy) | no disponible en la información | no disponible | Manipulación por imitación | no disponible en la información | Hugging Face (LeRobot) |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenado con solo 20 episodios y una única tarea ("pick up the flyer"); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: la model card declara que no hay resultados de éxito en robot real, por lo que se desconoce la tasa de acierto.
- Riesgo de sobreajuste: el dataset es muy pequeño (8761 fotogramas), lo que puede provocar mala generalización ante cambios de iluminación, posición del objeto o distractores.
- Dependencia de hardware concreto: las cámaras y el robot deben coincidir con los nombres y resoluciones de las observaciones de entrenamiento (so_follower, cámaras top y wrist).
- Sesgos: no documentados; al ser un modelo robótico no se aplican los sesgos lingüísticos típicos, pero sí posibles sesgos de posición y apariencia del objeto en las demostraciones.
- Alucinación: no aplica en el sentido textual, pero la política puede generar trayectorias no válidas o fallar en la recogida si la escena difiere del dataset.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base lerobot/xvla-base debe verificarse por separado; la información disponible no detalla su licencia.
- Limitaciones de idioma: no disponible; la instrucción de tarea es textual ("pick up the flyer") y no se documenta soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvinesmaeilydev/xvla_PickupTheFlyer_Dual_20_Focus
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Dataset de entrenamiento: https://huggingface.co/datasets/arvinesmaeilydev/PickupTheFlyer_Dual_20_Focus
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=arvinesmaeilydev/PickupTheFlyer_Dual_20_Focus
- Paper X-VLA: https://huggingface.co/papers/2510.10274
- Guía LeRobot X-VLA: https://huggingface.co/docs/lerobot/main/en/xvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
