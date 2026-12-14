# arno-mni/g07_smolvla_so101_pickplace_v2_40k

## Resumen

`arno-mni/g07_smolvla_so101_pickplace_v2_40k` es un modelo de política robótica (visión-lenguaje-acción) obtenido por ajuste fino de SmolVLA sobre el conjunto de datos `tigrouboom/so101_pickplace_v2`. Lo publica el usuario `arno-mni` en Hugging Face y está pensado para controlar un brazo robótico SO-101 en una tarea concreta de recoger y colocar un cubo en una caja, guiado por la instrucción en lenguaje natural "Pick the cube and place it in the box".

El modelo parte de un checkpoint intermedio (`g07_smolvla_so101_pickplace_v1_20k`) y se entrena durante 40 000 pasos adicionales sobre 40 episodios (20 729 fotogramas a 30 fps) que incluyen demostraciones de recuperación. Con 450 millones de parámetros totales y un tamaño de repositorio de 0,9 GB, es un modelo compacto orientado a inferencia en robótica de escritorio, distribuido bajo licencia Apache 2.0 y en formato safetensors para la librería LeRobot.

Su relevancia radica en que ejemplifica el flujo actual de políticas robóticas open source: un modelo base de visión-lenguaje pequeño ajustado con datos de demostración propios, reproducible con herramientas estándar (LeRobot 0.7.0) y desplegable en hardware asequible. No obstante, el autor indica que aún no se ha realizado evaluación en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción sobre LeRobot); detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (instrucción de tarea en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.7.0 |
| Pipeline | robotics |
| Tamano del repositorio | 0,9 GB |
| Modelo base | arno-mni/g07_smolvla_so101_pickplace_v1_20k |
| Dataset de ajuste | tigrouboom/so101_pickplace_v2 (revisión 750d59bc) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SmolVLA, una política de visión-lenguaje-acción orientada a control robótico de bajo coste. La model card no detalla la arquitectura interna (número de capas, tipo de atención, codificador visual), por lo que esos datos figuran como no disponibles. Sí se especifica que durante el ajuste se entrenaron únicamente el experto de acción y la proyección de estado, manteniendo congelado el codificador visual.

El entrenamiento se realizó sobre `tigrouboom/so101_pickplace_v2`, compuesto por 40 episodios y 20 729 fotogramas a 30 fps: las demostraciones de la versión v1 más demostraciones de recuperación. Se ejecutaron 40 000 pasos con tamaño de lote 8 (aproximadamente 15,4 épocas), optimizador AdamW con pico de 1e-4, 1 000 pasos de calentamiento y decaimiento coseno hasta 2,5e-6. Los primeros 12 500 pasos usaron un decaimiento planificado a 20 000 pasos; al reanudar, el decaimiento se extendió a 40 000 y la tasa de aprendizaje subió de 3,3e-5 a 7,8e-5. El entrenamiento se llevó a cabo en una NVIDIA A100 de 80 GB (Modal) y la última pérdida registrada fue 0,023. El mapeo de cámaras es `front` → `camera1` y `wrist` → `camera2`.

## Capacidades

- Generación de acciones robóticas para un brazo SO-101 a partir de observaciones visuales (cámara frontal y de muñeca) y estado del robot.
- Seguimiento de instrucciones en lenguaje natural para una tarea concreta: "Pick the cube and place it in the box".
- Política multimodal visión-lenguaje-acción (VLA) con condicionamiento por instrucción textual.
- Ejecución episódica mediante `lerobot-rollout --strategy.type=episodic`.
- Ajuste específico para la tarea de pick and place con demostraciones de recuperación incluidas en el dataset.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Automatización de pick and place en banco de laboratorio: el modelo controla un SO-101 para recoger un cubo y depositarlo en una caja siguiendo la instrucción textual, usando las cámaras frontal y de muñeca como entrada.
- Investigación en aprendizaje por imitación: sirve como punto de partida para reproducir el flujo de ajuste fino de SmolVLA con LeRobot 0.7.0 sobre datos propios de 40 episodios.
- Evaluación de pipelines de políticas VLA: permite comparar checkpoints intermedios (v2_5k, v2_10k, v2_40k) en el mismo entorno y tarea para estudiar el efecto de los pasos de entrenamiento.
- Prototipado de robótica de escritorio de bajo coste: con 450 millones de parámetros y 0,9 GB de pesos, es viable en equipos con una sola GPU consumer para experimentación.
- Generación de datos sintéticos o de recuperación: las demostraciones de recuperación del dataset permiten entrenar variantes que se recuperen de fallos en la manipulación.
- Integración en flujos de robótica educativa: el modelo y el brazo SO-101 forman una plataforma didáctica para enseñar ajuste fino de políticas VLA con licencia permisiva Apache 2.0.
- Despliegue en entornos controlados de laboratorio mediante `lerobot-rollout` con estrategia episódica, siempre que se valide previamente en robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida final de entrenamiento (0,023) y advierte de que no hay evaluación en robot real.

## Requisitos de hardware

- Entrenamiento: la model card indica que se usó una NVIDIA A100 de 80 GB (Modal) con lote 8 para 40 000 pasos; no se reportan tiempos totales.
- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros y pesos safetensors de 0,9 GB, la inferencia en precisión nativa debería caber holgadamente en GPUs consumer, pero no hay cifras publicadas.
- GPU recomendadas: no disponibles; el entrenamiento se hizo en A100 80 GB. Para inferencia no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente sí por tamaño de parámetros, aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot 0.7.0 con `lerobot-rollout --strategy.type=episodic --policy.path=arno-mni/g07_smolvla_so101_pickplace_v2_40k`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arno-mni/g07_smolvla_so101_pickplace_v2_40k | 450 M | no disponible | Pick and place SO-101 | Apache 2.0 | Hugging Face |
| arno-mni/g07_smolvla_so101_pickplace_v1_20k | no disponible | no disponible | Pick and place SO-101 (base) | no disponible en la informacion | Hugging Face |
| arno-mni/g07_smolvla_so101_pickplace_v2_5k | no disponible | no disponible | Pick and place SO-101 (checkpoint) | no disponible en la informacion | Hugging Face |
| arno-mni/g07_smolvla_so101_pickplace_v2_10k | no disponible | no disponible | Pick and place SO-101 (checkpoint) | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los checkpoints intermedios o del modelo base en la información proporcionada, por lo que la comparativa se limita a la relación de linaje y disponibilidad.

## Limitaciones y advertencias

- No hay evaluación en robot real: el autor lo indica explícitamente, por lo que el rendimiento en hardware físico no está validado.
- Tarea muy específica: el modelo está ajustado para una única instrucción ("Pick the cube and place it in the box") y un brazo concreto (SO-101); no se documenta generalización a otras tareas, objetos o robots.
- Dependencia del mapeo de cámaras: requiere que `front` corresponda a `camera1` y `wrist` a `camera2`; un mapeo distinto puede degradar el comportamiento.
- Dataset pequeño: 40 episodios y 20 729 fotogramas, lo que limita la diversidad de condiciones de iluminación, posiciones y objetos.
- Idiomas: no se documentan idiomas soportados; la instrucción de tarea está en inglés.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se detallan restricciones adicionales del modelo base ni del dataset.
- Riesgo de sobreajuste a las demostraciones y de fallos ante objetos o entornos fuera de distribución; no hay métricas de éxito publicadas.
- No se documentan cuantizaciones ni requisitos de VRAM, lo que dificulta planificar el despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v2_40k
- Modelo base: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v1_20k
- Dataset: https://huggingface.co/datasets/tigrouboom/so101_pickplace_v2
- Checkpoint intermedio v2_5k: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v2_5k
- Checkpoint intermedio v2_10k: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v2_10k
