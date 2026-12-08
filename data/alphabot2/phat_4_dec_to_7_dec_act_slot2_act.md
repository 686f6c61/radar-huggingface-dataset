# alphabot2/Phat_4_Dec_to_7_Dec_act_slot2_ACT

## Resumen

Phat_4_Dec_to_7_Dec_act_slot2_ACT es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo lo publica el usuario alphabot2 en Hugging Face y se ha entrenado con el framework LeRobot de Hugging Face sobre un conjunto de datos propio de teleoperación (alphabot2/Phat_4_Dec_to_7_Dec_act_slot2).

El modelo resuelve el problema del control motor de un brazo robótico en una tarea concreta de manipulación (slot 2), aprendiendo directamente de demostraciones humanas. Con 51.689.104 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware modesto, no a generación de texto ni a razonamiento general.

Su relevancia es acotada: se trata de un checkpoint de investigación/prototipo, sin descargas ni interacciones en el momento de la consulta, útil como referencia de un pipeline LeRobot completo (entrenamiento, registro y evaluación) más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.689.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el "contexto" es la ventana de observaciones de la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un esquema de predicción por trozos (action chunking): en lugar de emitir una única acción por paso, el modelo predice un bloque de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad del control. El modelo se entrena con datos de teleoperación, típicamente pares de observaciones (imágenes de cámara y estado de las articulaciones) y acciones, y en la implementación de LeRobot se apoya en un codificador visual y un decodificador que genera las acciones del robot.

No se dispone de información sobre el volumen de episodios, la composición del dataset ni si hubo aumentos de datos o regularización específica. El nombre del dataset (Phat_4_Dec_to_7_Dec_act_slot2) sugiere una recolección entre el 4 y el 7 de diciembre para la tarea "slot 2", pero este extremo no está confirmado en la información proporcionada. El paper de referencia es arXiv:2304.13705, que describe ACT como método de imitación con alta tasa de éxito en tareas de manipulación.

## Capacidades

- Control robótico por imitación: genera comandos de acción a partir de observaciones visuales y del estado del robot.
- Predicción de chunks de acción: emite secuencias cortas de acciones, lo que facilita un control más suave y con menos pasos de inferencia.
- Ejecución sobre robots tipo SO-100 (el ejemplo de la model card usa `so100_follower`).
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Manipulación de un objeto en una ranura concreta: la política se ha entrenado para la tarea "slot 2" y puede ejecutar la inserción o colocación de una pieza en esa posición con un brazo SO-100, aprovechando el chunking para reducir la latencia de control.
- Replicación de un pipeline de imitación: sirve como ejemplo reproducible de entrenamiento ACT con LeRobot sobre un dataset propio, útil para equipos que quieran montar su primer flujo de aprendizaje por imitación.
- Evaluación de políticas en bucle cerrado: con `lerobot-record` y `--episodes=10` se puede medir la tasa de éxito de la política en el robot real y comparar con variantes entrenadas con otros hiperparámetros.
- Base para fine-tuning en tareas similares: al ser un checkpoint compacto (0,2 GB, ~51,7 M de parámetros), se puede reentrenar o ajustar con pocos recursos para tareas de manipulación parecidas.
- Prototipado en laboratorio con hardware de bajo coste: el tamaño reducido permite inferencia en GPUs de consumo, lo que facilita pruebas en estaciones de trabajo sin clúster.
- Docencia y divulgación: ejemplo completo de un modelo de robótica publicado en el Hub con dataset, comandos de entrenamiento y evaluación, adecuado para talleres prácticos de robótica de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (51,7 M de parámetros, ~207 MB de pesos) y menos aún en FP16; el cuello de botella real es el codificador visual y el preprocesado de imágenes.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso de uso con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) como vía oficial; al ser un transformer estándar en safetensors, también se puede cargar con PyTorch directamente si se replica el preprocesado.
- Latencia y throughput: no disponibles. En la práctica, la latencia vendrá dominada por la captura de cámara y el bucle de control del robot más que por el propio modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phat_4_Dec_to_7_Dec_act_slot2_ACT | 51,7 M | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Políticas ACT de referencia en LeRobot | variable | no disponible | no disponible | según checkpoint | Hugging Face Hub |
| Otros métodos de imitación (p. ej. Diffusion Policy) | variable | no disponible | no disponible | según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento comparables en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo específico de una tarea y un robot: entrenado para "slot 2" con un SO-100; no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin métricas publicadas: no hay tasa de éxito, número de episodios ni curva de aprendizaje, por lo que no se puede evaluar su calidad objetivamente.
- Riesgo de sobreajuste al entorno de recogida de datos: cambios de iluminación, posición de cámara o fondo pueden degradar el rendimiento.
- Sin capacidades lingüísticas ni de razonamiento: no es adecuado para tareas de texto, código o agentes.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar el aviso de licencia.
- Repositorio sin descargas ni interacciones: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación futura en los metadatos (2026-12-08): conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphabot2/Phat_4_Dec_to_7_Dec_act_slot2_ACT
- Dataset asociado: https://huggingface.co/datasets/alphabot2/Phat_4_Dec_to_7_Dec_act_slot2
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
