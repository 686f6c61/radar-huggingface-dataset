# jwc697/pick_and_place_act

## Resumen

`jwc697/pick_and_place_act` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. El modelo ha sido entrenado y publicado por el usuario jwc697 mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real, y está diseñado específicamente para la tarea de recoger y colocar objetos (pick and place) sobre un robot de tipo `omx_follower` equipado con dos cámaras (muñeca y vista superior).

El modelo resuelve el problema de control robótico de manipulación de precisión a partir de demostraciones teleoperadas: consume el estado articular (6 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones. Con 51,6 millones de parámetros, es un modelo compacto que puede ejecutarse en hardware modesto, lo que lo hace relevante para prototipado rápido y despliegue en robots de bajo coste.

La relevancia actual radica en su carácter práctico: es un ejemplo reproducible de un pipeline completo de imitación con LeRobot, desde la grabación del dataset (50 episodios, 36.420 frames a 30 FPS) hasta el entrenamiento y despliegue con `lerobot-rollout`. No obstante, al ser un modelo entrenado para una tarea y un robot concretos, su generalización fuera de ese dominio es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | omx_follower |
| Cámaras | wrist, top |
| Entrada de estado | observation.state (6,) |
| Entrada visual | observation.images.wrist (3, 480, 640), observation.images.top (3, 480, 640) |
| Salida de acción | action (6,) |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que emplea un transformer para predecir chunks de acciones de longitud fija, lo que reduce el error de acumulación y mejora la estabilidad frente a políticas que predicen un único paso. La arquitectura combina un codificador visual (para las dos cámaras) con un codificador de estado y un decodificador de acciones, e incorpora una técnica de regularización inspirada en VAE (CVAE) para modelar la variabilidad de las demostraciones humanas.

El entrenamiento se realizó sobre el dataset `jwc697/pick_and_place`, compuesto por 50 episodios y 36.420 frames grabados a 30 FPS para la tarea "pick_and_place". La configuración reportada incluye 250 pasos de entrenamiento, batch size de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000, usando LeRobot 0.6.2. No se especifica el número de tokens ni la composición detallada del dataset más allá de los episodios y frames indicados. No se menciona RLHF ni DPO, ya que es un modelo de imitación supervisada, no un modelo de lenguaje.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para el robot `omx_follower` a partir de estado articular e imágenes.
- Aprendizaje por imitación: reproduce la tarea "pick_and_place" aprendida de demostraciones teleoperadas.
- Procesamiento visual multimodal: integra dos cámaras (muñeca y vista superior) para guiar la acción.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la estabilidad.
- Ejecución en tiempo real: diseñado para ejecutarse a 30 FPS con `lerobot-rollout`.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Automatización de pick and place en laboratorio: el modelo puede ejecutar la tarea de recoger y colocar objetos sobre el robot `omx_follower` con las dos cámaras configuradas, siendo adecuado para prototipos de manipulación en entornos controlados.
- Reproducción de experimentos de imitación: investigadores pueden replicar el pipeline completo de LeRobot (grabación, entrenamiento y despliegue) usando este modelo como referencia para validar sus propias configuraciones.
- Base para fine-tuning en tareas similares: al ser un modelo compacto de 51,6M de parámetros, puede servir como punto de partida para reentrenar con nuevos datasets de pick and place en el mismo tipo de robot.
- Docencia y formación en robótica: útil para demostrar el flujo de trabajo de ACT y LeRobot en cursos prácticos, dado su bajo coste computacional y su integración con la CLI de LeRobot.
- Pruebas de integración hardware-software: permite validar la cadena de comunicación entre cámaras, robot y política antes de escalar a tareas más complejas.
- Benchmark interno de políticas de imitación: puede usarse como línea base para comparar nuevas políticas sobre el mismo dataset y robot, aunque no haya resultados de evaluación publicados.
- Despliegue en robots de bajo coste: su tamaño reducido permite ejecución en GPUs de consumo, facilitando pruebas en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6M de parámetros en safetensors, el peso en FP32 ronda los 0,2 GB, por lo que la inferencia es viable en GPUs con 4 GB o menos, aunque no se especifica la cuantización.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) sería suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs consumer actuales, dado el reducido número de parámetros.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el sistema está diseñado para operar a 30 FPS según la tasa del dataset, pero no se reportan medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jwc697/pick_and_place_act | 51,6M | no aplica | Pick and place (omx_follower) | no disponible | Hugging Face |
| Políticas ACT genéricas de LeRobot | no disponible | no aplica | Imitación robótica | según repositorio | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Imitación robótica | según repositorio | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a la categoría (políticas de imitación para robótica) y no a métricas de éxito, que no han sido publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 50 episodios de un único operador y entorno, la política puede sobreajustarse a las condiciones específicas de grabación (posiciones, iluminación, objetos).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero puede generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional. La tarea está fijada a "pick_and_place".
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat para producción: no hay resultados de evaluación publicados, por lo que se desconoce la tasa de éxito real; se recomienda validar en el robot objetivo antes de cualquier despliegue.
- Dependencia de hardware específico: requiere el robot `omx_follower` y dos cámaras con los nombres `wrist` y `top` para que las claves de observación coincidan.
- Entrenamiento corto: 250 pasos con batch size 8 es una configuración muy ligera, lo que puede limitar la robustez de la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwc697/pick_and_place_act
- Dataset de entrenamiento: https://huggingface.co/datasets/jwc697/pick_and_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=jwc697/pick_and_place
