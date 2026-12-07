# MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824_act-policy-v1

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de control robótico entrenada con el método ACT (Action Chunking with Transformers) sobre la librería LeRobot de Hugging Face. El autor, MakinoKF, la ha entrenado para una única tarea de manipulación: recoger un perno ("pick the bolt") con un robot de tipo `rebot_b601_follower` equipado con dos cámaras (superior e izquierda). La política consume el estado articular de 7 dimensiones y dos imágenes de 480x640 y produce un vector de acción de 7 dimensiones, es decir, comandos directos para el robot.

El modelo se apoya en el paper ACT (arXiv:2304.13705), un método de aprendizaje por imitación que predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y mejora la estabilidad en tareas de precisión. La arquitectura combina un transformer con un encoder visual y una cabeza de predicción de acciones, entrenada sobre 160 episodios teleoperados (44.599 fotogramas a 30 FPS) durante 30.000 pasos con AdamW y batch de 32.

Es relevante como ejemplo práctico de pipeline completo de robótica con LeRobot: desde la grabación de datos hasta el despliegue con `lerobot-rollout`. No obstante, su alcance es muy acotado: una sola tarea, un solo tipo de robot y sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre LeRobot |
| Parametros totales | 51.670.663 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | No aplica (política robótica; la tarea se especifica en inglés: "pick the bolt.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que emplea un transformer para predecir secuencias de acciones (chunks) a partir de observaciones multimodales: estado propioceptivo y varias cámaras. En esta política concreta, la entrada son 7 valores de estado articular y dos imágenes RGB de 480x640 (cámaras `top` y `left`), y la salida es un vector de 7 dimensiones que corresponde a las acciones del robot `rebot_b601_follower`. El uso de chunks de acción mitiga el problema de acumulación de errores típico de políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.6.0 durante 30.000 pasos, batch de 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset contiene 160 episodios y 44.599 fotogramas a 30 FPS, todos de la tarea "pick the bolt". No se documenta el uso de RLHF, DPO ni data augmentation; es aprendizaje supervisado puro a partir de demostraciones teleoperadas. No se especifica el número de tokens ni composición del dataset más allá de la tarea única.

## Capacidades

- Control robótico de manipulación: ejecuta la tarea "pick the bolt" sobre un robot `rebot_b601_follower`.
- Percepción visual multimodal: procesa dos cámaras simultáneas (`top` y `left`) a 480x640.
- Predicción de acciones en chunks: genera secuencias cortas de comandos articulares de 7 dimensiones.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de razonamiento simbólico.
- No dispone de modo thinking, visión general, audio ni otras capacidades cognitivas.

## Casos de uso

- Automatización de una celda de picking de pernos: la política se despliega con `lerobot-rollout` sobre el robot `rebot_b601_follower` para ejecutar de forma autónoma la tarea de recogida, sustituyendo la teleoperación manual en un puesto repetitivo.
- Prototipado rápido de pipelines de imitación: sirve como referencia para equipos que quieran replicar el flujo completo (grabación, entrenamiento con `lerobot-train`, despliegue) antes de escalar a tareas más complejas.
- Benchmark interno de hardware robótico: al estar acotada a una tarea concreta, permite comparar la repetibilidad y precisión de distintos efectores o configuraciones de cámara sobre el mismo robot.
- Formación y docencia en robótica: ejemplo didáctico de cómo una política ACT consume estado e imágenes y produce acciones, útil en cursos de aprendizaje por imitación.
- Base para fine-tuning en tareas similares: al ser Apache 2.0 y estar en formato LeRobot, puede reentrenarse con nuevos datasets de picking de componentes.
- Validación de calibración de cámaras: la dependencia de dos vistas fijas (`top`, `left`) permite usar la política como test de que la calibración extrínseca e intrínseca del robot es correcta antes de producción.
- Investigación en robustez visual: permite estudiar cómo afectan cambios de iluminación o posición de objetos a una política entrenada con 160 episodios en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni métricas de precisión en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,67 M de parámetros; en FP32 ocupa aproximadamente 0,2 GB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, incluyendo GTX 1650, RTX 3050 o superiores.
- GPU recomendadas: no se especifica en la información; por tamaño, cualquier GPU con CUDA es suficiente. Para entrenamiento se recomienda al menos una RTX 3060/4090 o una A100/H100 si se quiere reducir el tiempo de los 30.000 pasos.
- Cabe en GPU consumer: sí, con margen amplio; el cuello de botella real es el procesamiento de las dos cámaras a 30 FPS, no la política.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integración con el stack LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La política debe ejecutarse a 30 FPS para coincidir con la frecuencia del dataset; el rendimiento real dependerá del hardware del robot y de la GPU de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MakinoKF/rebot_pick_bolt...act-policy-v1 | 51,67 M | No aplica | Pick bolt (robot rebot_b601) | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas en LeRobot | Variable (típicamente 20-80 M) | No aplica | Tareas de manipulación diversas | Apache 2.0 | Hugging Face / LeRobot Hub |
| Políticas Diffusion Policy (LeRobot) | Variable | No aplica | Manipulación con acción continua | Apache 2.0 | Hugging Face / LeRobot Hub |
| Políticas VQ-BeT / SmolVLA | Variable | No aplica | Manipulación y control visual-lenguaje | Apache 2.0 | Hugging Face / LeRobot Hub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 160 episodios de un único operador y entorno, la política puede sobreajustarse a posiciones, iluminación y disposición concretas del dataset original.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas o no generalizables fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: la tarea está fijada en inglés ("pick the bolt.") y no hay soporte multilingüe ni de instrucciones en lenguaje natural variables.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el despliegue en producción es responsabilidad del integrador.
- Caveat importante para producción: no hay evaluación publicada de tasa de éxito, robustez ni repetibilidad; antes de usar en un entorno real debe validarse con ensayos propios y contarse con protocolos de parada de emergencia.
- Dependencia de hardware concreto: solo se ha validado (presumiblemente) con el robot `rebot_b601_follower` y las cámaras `top` y `left`; cambiar la configuración de cámaras o el robot invalida la política.
- Frecuencia fija: el dataset está a 30 FPS; desviaciones en la frecuencia de control pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
