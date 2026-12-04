# chenproject35/act_pick-and-place-b601-hil-72ep-yaw0-dagger-r1_b_hil_36ep_dagger_r1_b

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y facilita el entrenamiento sobre datos de teleoperación. Este repositorio concreto es una política entrenada con LeRobot para la tarea "Pick up inreach2 and place it in the jig" sobre un robot `rebot_b601_follower` con dos cámaras (frontal y de muñeca), publicada por el usuario chenproject35.

El modelo es una política de robótica de tipo ACT con 51.670.663 parámetros, formato safetensors y licencia Apache 2.0. Consume un vector de estado de 7 dimensiones y dos imágenes RGB de 480x640, y produce un vector de acción de 7 dimensiones. El entrenamiento se realizó sobre un dataset propio de 91 episodios y 79.078 fotogramas a 30 FPS, combinando datos de intervención humana (HIL) y DAgger en varias rondas.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo generalista, sino un artefacto de investigación aplicada para una tarea y un robot específicos. Resulta útil como ejemplo reproducible de un pipeline completo de imitación con LeRobot y como base para experimentos de manipulación pick-and-place con dos cámaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; usa ventana de observación de la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | rebot_b601_follower |
| Cámaras de entrada | cam_front, cam_wrist (3x480x640 cada una) |
| Entrada de estado | observation.state (7,) |
| Salida de acción | action (7,) |
| Pasos de entrenamiento | 25.992 |
| Batch size | 32 |
| Optimizador | AdamW |
| Learning rate | 1e-5 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

ACT es un transformer que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras a partir de las observaciones actuales. Esto mitiga el problema de compounding error típico de las políticas de imitación paso a paso y permite un control más suave y estable. La política combina un codificador de imágenes (las dos cámaras se procesan y fusionan) con el estado propioceptivo de 7 dimensiones, y una cabeza de decodificación que emite el vector de acción de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.2 durante 25.992 pasos, con batch de 32, AdamW y learning rate de 1e-5, sobre el dataset `chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r1_b`. Ese dataset contiene 91 episodios y 79.078 fotogramas a 30 FPS, recolectados mediante teleoperación con intervención humana (HIL) y agregación de datos con DAgger en varias rondas (el nombre del repositorio sugiere rondas de 72 y 36 episodios). La tarea es única: "Pick up inreach2 and place it in the jig". No se documentan innovaciones adicionales como decodificación especulativa ni atención lineal; el interés técnico está en el esquema de chunking y en el pipeline de recogida de datos con DAgger.

## Capacidades

- Manipulación robótica pick-and-place: recoge un objeto ("inreach2") y lo coloca en un utillaje ("jig") sobre el robot rebot_b601_follower.
- Percepción visual con dos cámaras: procesa simultáneamente una vista frontal y una vista de muñeca a 480x640.
- Control de extremo a extremo: mapea estado propioceptivo de 7 dimensiones e imágenes a acciones de 7 dimensiones.
- Aprendizaje por imitación con datos de intervención humana y DAgger, lo que permite corregir errores de la política durante la recolección.
- Ejecución de políticas en tiempo real mediante `lerobot-rollout` a 30 FPS.
- No soporta tool calling, function calling, razonamiento multi-step textual, ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Automatización de una celda pick-and-place: la política se despliega con `lerobot-rollout` sobre el robot rebot_b601_follower para recoger la pieza "inreach2" y colocarla en el jig, sustituyendo la teleoperación manual en una estación repetitiva.
- Prototipado de pipelines de imitación con LeRobot: sirve como referencia reproducible de entrenamiento ACT con dos cámaras, útil para equipos que quieran validar su propio flujo de datos y entrenamiento antes de escalar.
- Investigación en aprendizaje por imitación con DAgger: el dataset y la política documentan rondas sucesivas de agregación de datos, lo que permite estudiar el efecto de las correcciones humanas sobre el rendimiento.
- Base para fine-tuning en tareas similares: al ser una política ACT de tamaño moderado (51,7 M de parámetros) y licencia Apache 2.0, puede reentrenarse sobre un dataset propio de otra pieza o utillaje con el mismo robot y cámaras.
- Evaluación de robustez visual: al usar dos cámaras (frontal y muñeca), permite experimentar con cambios de iluminación, posiciones de objeto y oclusiones para medir la sensibilidad de la política.
- Docencia y demostraciones: un ejemplo completo y ligero para explicar el ciclo teleoperación, grabación de dataset, entrenamiento y despliegue en robótica real.
- Integración en líneas de montaje de bajo volumen: dado su coste computacional reducido, puede ejecutarse en un PC con GPU de gama media junto al robot, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors, los pesos ocupan del orden de 0,2 GB en fp32, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; una RTX 3060, RTX 4060 o superior es suficiente para inferencia a 30 FPS. Para reentrenamiento, se recomienda RTX 4090, A100 o H100 por velocidad de iteración.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, incluidas GTX 1660, RTX 3050 y superiores.
- Opciones de despliegue: LeRobot con `lerobot-rollout` (estrategia base) y `lerobot-train` para reentrenamiento; el formato safetensors es compatible con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles de forma oficial; el dataset se grabó a 30 FPS y el bucle de control está pensado para operar a esa frecuencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repositorio) | Política de imitación con chunking | 51,7 M | Estado 7D + 2 cámaras 480x640 | Apache 2.0 | Hugging Face, LeRobot |
| Diffusion Policy | Política de imitación generativa | no disponible | Estado + imágenes | no disponible | Repositorios de investigación |
| VQ-BeT | Política de imitación con tokenización de acciones | no disponible | Estado + imágenes | no disponible | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: la política está entrenada para una única tarea, un único objeto y un único robot; generalizará mal fuera de esa distribución.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede producir acciones erróneas o inseguras ante objetos, posiciones o iluminaciones no vistas durante el entrenamiento.
- Limitaciones de contexto e idioma: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional. La tarea se pasa como cadena fija ("Pick up inreach2 and place it in the jig.").
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el autor no ofrece garantías; el despliegue en producción es responsabilidad del integrador.
- Caveat para producción: no hay resultados de evaluación publicados en robot real, por lo que el éxito de la política no está cuantificado; se recomienda validarla con múltiples ensayos antes de usarla en un entorno real.
- Dependencia de hardware específico: requiere el robot rebot_b601_follower y dos cámaras configuradas con los nombres de observación exactos (cam_front, cam_wrist) y resolución 480x640 a 30 FPS.
- Repositorio con muy poca tracción (17 descargas, 0 likes) y sin demo en vídeo, lo que limita la evidencia de funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenproject35/act_pick-and-place-b601-hil-72ep-yaw0-dagger-r1_b_hil_36ep_dagger_r1_b
- Dataset de entrenamiento: https://huggingface.co/datasets/chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r1_b
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r1_b
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
