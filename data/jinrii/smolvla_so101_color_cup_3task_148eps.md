# Jinrii/smolvla_so101_color_cup_3task_148eps

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante imitación y desplegable en hardware de consumo. Esta ficha concreta, publicada por el usuario Jinrii, es un fine-tuning del checkpoint base `lerobot/smolvla_base` sobre un conjunto de datos propio de 148 episodios para el robot SO-101 (brazo seguidor de bajo coste), orientado a tres tareas de manipulación con vasos de colores.

El modelo resuelve el problema de traducir observaciones multimodales (estado de las articulaciones más tres cámaras) en comandos de acción de 6 dimensiones, sin necesidad de planificación explícita ni de un LLM externo. Su relevancia radica en que demuestra que un VLA de solo 450 millones de parámetros puede ejecutar políticas de manipulación específicas en GPUs de consumo, algo impensable con los VLA de gran escala tipo OpenVLA.

La arquitectura es un transformer multimodal con codificador visual y de lenguaje acoplados a un cabezal de acciones, entrenado por imitación supervisada (behavior cloning) sobre 50.207 fotogramas a 30 FPS. El contexto es implícito: la política consume una ventana corta de observaciones, no una ventana de texto larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action transformer (SmolVLA) con codificador visual, codificador de lenguaje y experto de acciones |
| Parametros totales | 450.046.176 (aproximadamente 450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación con ventana corta de observaciones; no aplica contexto de texto extenso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés, pero el modelo no se evalúa como modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,2 GB, incluye checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

SmolVLA combina un codificador visual (procesa tres cámaras a 256x256) y un codificador de instrucciones en lenguaje natural con un experto de acciones que emite vectores de 6 dimensiones correspondientes al estado del robot SO-101. La política se entrena por imitación supervisada: dada una observación (estado articular de 6 valores más tres imágenes) y una instrucción textual, predice la acción siguiente. El modelo base se describe en el paper arXiv:2506.01844 como un VLA compacto y eficiente para hardware de consumo.

El fine-tuning de esta ficha usó el dataset `zsoo0o/so101_color_cup_3task_148eps` con 148 episodios, 50.207 fotogramas a 30 FPS, tres tareas (coger objeto rojo y ponerlo en el vaso derecho, verde en el central, azul en el izquierdo). Configuración: 35.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4, semilla 1000, LeRobot 0.7.1. No se documenta uso de RLHF ni DPO; es puro behavior cloning. Las cámaras de entrenamiento son `top` y `wrist` según la model card, aunque la tabla de inputs declara tres features visuales (`camera1`, `camera2`, `camera3`), una inconsistencia que conviene verificar antes de desplegar.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para el brazo SO-101 a partir de observaciones visuales y de estado articular.
- Seguimiento de instrucciones de tarea en lenguaje natural (tres instrucciones específicas de recogida y colocación de objetos por color).
- Percepción visual multi-cámara: procesa hasta tres imágenes de 256x256 (vista superior y de muñeca, según la model card).
- Ejecución de políticas de imitación en tiempo real a 30 FPS sobre hardware de consumo.
- No soporta tool calling ni function calling: no es un modelo de lenguaje conversacional.
- No soporta razonamiento multi-paso explícito ni agentes basados en texto.
- Capacidades multilingües: no aplica; las instrucciones se proporcionan en inglés.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Automatización de picking y placing en laboratorio: el modelo ejecuta la secuencia de coger un objeto de color y depositarlo en el vaso correspondiente, adecuado para bancos de pruebas de manipulación con el brazo SO-101.
- Clasificación de objetos por color en línea de montaje educativa: las tres tareas entrenadas permiten separar piezas rojas, verdes y azules en contenedores distintos, útil en docencia de robótica.
- Base para fine-tuning en nuevos robots SO-101: al partir de `lerobot/smolvla_base` y estar entrenado con LeRobot 0.7.1, sirve como punto de partida reproducible para experimentos de imitación con pocos episodios.
- Investigación en VLA de bajo coste: permite reproducir el pipeline completo (grabación, entrenamiento, rollout) en una sola GPU de consumo, sin clústeres.
- Demostraciones de comportamiento reactivo: la política responde a la posición actual de los objetos en la escena, por lo que puede usarse en vídeos o demos de manipulación reactiva ante cambios de posición dentro de la distribución de entrenamiento.
- Evaluación de robustez ante variaciones de iluminación y posiciones: el modelo sirve para medir la degradación de una política de imitación cuando se alteran condiciones no vistas durante el entrenamiento (la model card no reporta tasas de éxito, así que habría que medirlas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de éxito vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M de parámetros en fp32, los pesos ocupan aproximadamente 1,8 GB; en fp16 unos 0,9 GB. Sumando activaciones y buffers de imagen, un despliegue típico requiere entre 2 y 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para reentrenamiento con batch 8 y tres cámaras se recomienda RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Jinrii/smolvla_so101_color_cup_3task_148eps`), integración con el stack de Hugging Face; no se documentan variantes para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponible en la información proporcionada; el dataset se grabó a 30 FPS, lo que sugiere que el bucle de control debe sostener ese régimen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA (esta ficha, fine-tuning) | 450 M | no aplica (ventana corta de observaciones) | Manipulación SO-101, 3 tareas | apache-2.0 | Hugging Face, LeRobot |
| SmolVLA base (`lerobot/smolvla_base`) | 450 M | no aplica | VLA generalista para fine-tuning | apache-2.0 | Hugging Face, LeRobot |
| OpenVLA | 7 B (aprox.) | no disponible | Manipulación generalista | no disponible en esta ficha | Hugging Face |
| RT-2 / RT-X | no disponible | no disponible | VLA a gran escala | no disponible | no disponible |

La comparación cuantitativa de rendimiento no está disponible: ni esta ficha ni la model card publican tasas de éxito, por lo que no es posible contrastar métricas con OpenVLA u otros VLA.

## Limitaciones y advertencias

- Sin resultados de evaluación: la model card declara que no se han reportado tasas de éxito, por lo que se desconoce la fiabilidad real de la política.
- Especialización estrecha: solo se entrenó para tres instrucciones concretas con objetos y vasos de colores; fuera de esa distribución (nuevos objetos, posiciones o colores) el comportamiento es impredecible.
- Inconsistencia en las entradas: la model card menciona cámaras `top` y `wrist`, pero la tabla de inputs declara tres features visuales (`camera1`, `camera2`, `camera3`); hay que verificar los nombres exactos antes del rollout.
- Riesgo de sobreajuste al entorno de grabación: 148 episodios y 35.000 pasos con batch 8 pueden producir una política frágil ante cambios de iluminación, fondo o disposición de los vasos.
- Sin capacidades de lenguaje general: no debe usarse como chatbot, generador de código ni asistente; su salida es un vector de acciones.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar la atribución a SmolVLA y LeRobot.
- Sesgos: no se documentan sesgos específicos, pero al ser behavior cloning hereda los sesgos de las demostraciones humanas (trayectorias, velocidades y estilos de agarre del operador).
- Alucinación en sentido robótico: puede generar acciones plausibles pero incorrectas cuando la observación se aleja de los datos de entrenamiento; no hay mecanismo de verificación interno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jinrii/smolvla_so101_color_cup_3task_148eps
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/zsoo0o/so101_color_cup_3task_148eps
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=zsoo0o/so101_color_cup_3task_148eps
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
