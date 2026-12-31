# masato-ka/act-merged-2omx-red-blocks-in-the-cup-v2

## Resumen

`act-merged-2omx-red-blocks-in-the-cup-v2` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario masato-ka en Hugging Face Hub y entrenada con la librería LeRobot. Resuelve una tarea robótica concreta de manipulación: introducir bloques rojos en una taza ("Put the red blocks in the cup."), a partir de observaciones de estado propioceptivo y una única cámara cenital.

El modelo predice fragmentos de acción (action chunks) de forma (6,) en lugar de pasos individuales, una estrategia que reduce el error de acumulación en tareas de precisión y que se apoya en la arquitectura transformer descrita en el artículo ACT (arXiv:2304.13705). Los pesos ocupan 0,2 GB y suman 51.668.614 parámetros, lo que lo sitúa en el rango de políticas pequeñas ejecutables en hardware de consumo.

Su relevancia es acotada pero práctica: es un ejemplo reproducible de un pipeline completo de imitación en robots reales (dataset de 42 episodios y 23.786 fotogramas a 30 FPS, entrenamiento de 60.000 pasos y despliegue mediante `lerobot-rollout`) para el robot `omx_follower`. No es un modelo de lenguaje ni un modelo multimodal generalista: es un controlador visuomotor específico de tarea, con licencia no especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica: política de control por observación, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precisión completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje; la instrucción de tarea es una cadena fija "Put the red blocks in the cup.") |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio de 0,2 GB, librería `lerobot`) |
| Entradas | `observation.state` (6,) · `observation.images.overhead` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tipo de robot | `omx_follower` |
| Camaras | `overhead` |
| Tarea entrenada | "Put the red blocks in the cup." |
| Biblioteca / pipeline | `lerobot` / `robotics` |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes) con un transformer encoder-decoder que, en lugar de predecir una única acción por paso, genera un chunk de acciones futuras. El objetivo es mitigar el error de compounding de las políticas de imitación de un solo paso y permitir movimientos más suaves y consistentes en manipulación de precisión. En esta instancia, la política consume un vector de estado de 6 dimensiones y una imagen RGB de 480x640 desde la cámara `overhead`, y emite un vector de acción de 6 dimensiones compatible con el robot `omx_follower`.

El entrenamiento se realizó íntegramente con datos de teleoperación del dataset `masato-ka/merged-2omx-red-blocks-in-the-cup-v2`: 42 episodios, 23.786 fotogramas a 30 FPS, todos etiquetados con la misma instrucción de tarea. La configuración registrada en la model card son 60.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot 0.7.2. No se documenta composición de dataset, aumentos de datos, ni fases de RLHF/DPO, algo esperable en una política de imitación supervisada. Tampoco se detalla el número de capas, dimensión de las representaciones internas, tamaño del chunk de acción ni la arquitectura exacta del codificador visual.

## Capacidades

- Control visuomotor de manipulación: convierte una imagen cenital y el estado articular en comandos de acción de 6 dimensiones para el robot `omx_follower`.
- Predicción por chunks de acción, lo que reduce la acumulación de errores respecto a políticas que deciden paso a paso.
- Ejecución de una única tarea: colocar bloques rojos dentro de una taza.
- Aprendizaje a partir de demostraciones humanas teleoperadas (imitación), sin refuerzo explícito.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` (inferencia) y `lerobot-train` (reentrenamiento con `--policy.type=act`).
- Compatibilidad con políticas base (`--strategy.type=base`) para despliegue sin grabación de episodios.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión generalista ni capacidades multilingües: fuera de su dominio no existe ninguna capacidad documentada.

## Casos de uso

- Automatización de una celda de pick-and-place sencilla: la política ejecuta la secuencia completa de recogida de un bloque rojo y colocación en la taza usando la cámara cenital, sin necesidad de programar una trayectoria a mano. Encaja porque el dataset de 42 episodios cubre la misma tarea con la misma disposición de cámara.
- Prototipado rápido de un pipeline de imitación en robots reales: sirve como referencia verificable (datos, hiperparámetros y comando de despliegue publicados) para equipos que quieran clonar el flujo con LeRobot y luego sustituir el dataset por uno propio.
- Benchmark interno de estabilidad de políticas ACT: al estar todos los hiperparámetros documentados, se puede reproducir el entrenamiento con la semilla 1000 y comparar la estructura de acciones frente a variantes propias.
- Validación de calibración de hardware `omx_follower`: ejecutar la política con `lerobot-rollout` durante 60 segundos sirve para comprobar la correspondencia entre los índices de cámara, puerto del robot y la convención de joints antes de entrenar un modelo nuevo.
- Recogida de datos de evaluación y refinamiento iterativo: como la rollout se hace sin grabar episodios (`--strategy.type=base`), se puede integrar en un bucle en el que se añaden episodios al dataset y se reentrena para cubrir variaciones de posición o iluminación.
- Demostración en entornos educativos o de investigación sin gran presupuesto de cómputo: los 51,7 millones de parámetros y los 0,2 GB de pesos permiten entrenar y ejecutar en una estación con una GPU de gama media con CUDA.
- Base para experimentos de generalización: replicar la política con perturbaciones sobre el número, color o posición de los bloques permite estudiar empíricamente el grado de sobreajuste de ACT con datasets tan reducidos (42 episodios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la sección de evaluación con la anotación explícita "No evaluation results have been provided for this policy yet.", por lo que no existen tasas de éxito en robot real, número de ensayos ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 51,7 M de parámetros en safetensors y una entrada de imagen de 3x480x640, el modelo pesa del orden de 0,2 GB en precisión de entrenamiento; la memoria real depende del codificador visual y del tamaño de chunk, no detallados.
- GPU recomendadas: no se especifican. El comando de entrenamiento de la model card apunta a `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de pesos (0,2 GB) y el total de parámetros, aunque no hay ninguna cifra oficial de consumo en ejecución.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje y no aplicables a este pipeline.
- Latencia y throughput: no disponibles. El bucle de control está pensado para operar sobre datos grabados a 30 FPS, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `masato-ka/act-merged-2omx-red-blocks-in-the-cup-v2` | ACT (LeRobot), robot `omx_follower` | 51.668.614 | No aplica | No disponible | No disponible | Hugging Face Hub |
| Otras políticas ACT en LeRobot Hub | ACT | No disponible | No aplica | No disponible | Variable segun repositorio | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | Diffusion Policy | No disponible | No aplica | No disponible | Variable segun repositorio | Hugging Face Hub |
| Políticas VLA generalistas (p. ej. familias tipo SmolVLA) | Visión-lenguaje-acción | No disponible en esta ficha | No disponible | No disponible | Variable | Hugging Face Hub |

No se dispone de datos verificados en la información proporcionada para establecer comparaciones cuantitativas, ni de licencias de las alternativas citadas; se indican únicamente como categorías de referencia del ecosistema LeRobot.

## Limitaciones y advertencias

- Licencia no especificada: la model card deja el campo como "More Information Needed". El uso comercial del modelo es incierto hasta que el autor publique una licencia; conviene contactar con el autor o tratar el modelo como no apto para producción.
- Tarea única y dataset mínimo: 42 episodios y 23.786 fotogramas para una sola instrucción. Es probable un sobreajuste a posiciones, iluminación y disposición de los bloques presentes en la demo.
- Dependencia estricta de la cámara: solo se entrenó con la vista `overhead` a 480x640. Cualquier cambio de cámara, resolución, ángulo o naming de la observación rompe la correspondencia de claves (`observation.images.overhead`).
- Dependencia del robot: entrenado para `omx_follower` con estado y acción de 6 dimensiones. No es transferible a otro robot o a otra convención de articulaciones sin reentrenamiento.
- Ausencia total de evaluación: no hay tasas de éxito medidas en robot real, por lo que no se puede afirmar fiabilidad ni robustez.
- Riesgo de alucinación en el sentido robótico: al ser una política de imitación sin modelo del mundo explícito, ante condiciones fuera de distribución puede generar trayectorias plausibles pero incorrectas o colisiones, sin señal de incertidumbre.
- Idiomas no soportados: no procesa lenguaje natural; la tarea se pasa como cadena fija en tiempo de ejecución y no se ejecuta una comprensión semántica real de la instrucción.
- Ausencia de cuantizaciones publicadas: no hay GGUF ni variantes de menor precisión que permitan despliegue en dispositivos embebidos sin conversión propia.
- Detalles arquitectónicos incompletos: no se indican chunk de acción, número de capas ni hiperparámetros del codificador visual, lo que dificulta la reproducción exacta fuera de LeRobot 0.7.2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masato-ka/act-merged-2omx-red-blocks-in-the-cup-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/masato-ka/merged-2omx-red-blocks-in-the-cup-v2
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/merged-2omx-red-blocks-in-the-cup-v2
- Artículo ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
