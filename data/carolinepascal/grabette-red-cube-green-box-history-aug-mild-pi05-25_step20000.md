# CarolinePascal/grabette-red-cube-green-box-history-aug-mild-pi05-25_step20000

## Resumen

Grabette red cube green box history aug mild pi05 25 step20000 es una política de visión-lenguaje-acción (VLA) derivada de π₀.₅ (Pi05) de Physical Intelligence, fine-tuneada por CarolinePascal mediante la librería LeRobot de Hugging Face. El modelo resuelve una tarea robótica concreta de manipulación: colocar un cubo rojo dentro de una caja verde, a partir de una única cámara RGB y el estado articular del robot. Se trata de un checkpoint de imitación (behavior cloning) entrenado sobre 177 episodios y 31.496 fotogramas a 30 FPS, no de un modelo de propósito general.

El interés de esta ficha es doble: por un lado documenta un caso real de fine-tuning de π₀.₅ sobre un robot de tipo `grabette` con una sola cámara (`cam0`); por otro, ilustra el flujo completo de LeRobot 0.7.0 para entrenar y desplegar políticas VLA en hardware físico. El modelo base, π₀.₅, está diseñado para generalización en entornos abiertos, pero este checkpoint concreto está especializado en una única tarea y un único montaje experimental.

Con 4.143.472.400 parámetros (aproximadamente 4,14 mil millones) y un repositorio de 489,7 GB, el modelo arrastra el peso de los checkpoints intermedios y del estado del optimizador. La licencia es `gemma`, lo que condiciona su uso comercial. No se han publicado resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), adaptación LeRobot del repositorio OpenPI |
| Parametros totales | 4.143.472.400 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (el modelo recibe instrucciones de tarea en texto, pero no se especifican idiomas) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | grabette |
| Camaras | cam0 (RGB, 3x360x480) |
| Entrada de estado | observation.state, shape (2,) |
| Salida de accion | action, shape (11,) |
| Dataset de entrenamiento | local/red-cube-green-box-history-norm_graspproj |
| Episodios / fotogramas | 177 / 31.496 a 30 FPS |
| Tarea | "put the red cube in the green box" |
| Pasos de entrenamiento | 20.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.0 |
| Tamano del repositorio | 489,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es π₀.₅, un modelo VLA de Physical Intelligence que evoluciona π₀ para generalizar a entornos y situaciones no vistos durante el entrenamiento. La implementación utilizada aquí es la adaptación de LeRobot, derivada del repositorio OpenPI de Physical Intelligence. El modelo consume una imagen RGB de 3x360x480 y un vector de estado de dimensión 2, y produce un vector de acción de dimensión 11, lo que corresponde a la cinemática del robot `grabette`.

El entrenamiento es un fine-tuning por imitación supervisada sobre el dataset `red-cube-green-box-history-norm_graspproj`, con 177 episodios y 31.496 fotogramas a 30 FPS, todos ellos de la misma tarea. Se realizaron 20.000 pasos con batch size 16, AdamW y learning rate 2,5e-05, con semilla 1000, sobre LeRobot 0.7.0. No se documenta en la información disponible el uso de RLHF, DPO ni de decodificación especulativa; tampoco se detalla la composición exacta del dataset más allá del nombre, que sugiere normalización y proyección de agarre ("norm_graspproj") y un historial de observaciones ("history"). El sufijo "aug_mild" apunta a un aumento de datos suave, aunque no se especifica su naturaleza.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 11 dimensiones para el robot `grabette` a partir de una imagen y el estado articular.
- Ejecución de una tarea de pick-and-place concreta: "put the red cube in the green box".
- Percepción visual monocámara: procesa imágenes RGB de 3x360x480 procedentes de `cam0`.
- Condicionamiento por instrucción en lenguaje natural: la tarea se pasa como texto en el comando de rollout.
- Integración con el ecosistema LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento matemático, generación de código, visión general, audio ni modo de pensamiento. Es un modelo de política robótica, no un LLM de propósito general.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la secuencia de agarre del cubo rojo y su depósito en la caja verde sobre el robot `grabette`, adecuado para tareas repetitivas de clasificación en un puesto fijo.
- Prototipado de políticas VLA en investigación: sirve como punto de partida para estudiar el efecto del historial de observaciones y del aumento de datos suave en tareas de manipulación con una sola cámara.
- Base para fine-tuning con nuevos objetos o contenedores: al partir de `lerobot/pi05_base`, se puede reentrenar con un dataset propio siguiendo el comando `lerobot-train` documentado, manteniendo la misma interfaz de observación y acción.
- Validación de pipelines de imitación en LeRobot 0.7.0: útil para verificar la integración de `lerobot-rollout`, la calibración de cámaras y el formateo de observaciones antes de escalar a tareas más complejas.
- Docencia y demostraciones de robótica con aprendizaje por imitación: el modelo permite mostrar el ciclo completo grabación-calibración-entrenamiento-despliegue con 177 episodios y 20.000 pasos, un coste asumible en un laboratorio.
- Pruebas de robustez ante variaciones de iluminación y posición: al haber sido entrenado con aumento suave, puede emplearse para medir la degradación de la política al mover el cubo o la caja fuera de las posiciones vistas.
- Benchmark interno de referencia: como checkpoint con semilla y configuración documentadas, sirve para comparar futuras variantes de la misma tarea bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación vacía con la nota textual de que no se han proporcionado resultados para esta política, por lo que no existen tasas de éxito, métricas de agarre ni comparaciones numéricas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,14 mil millones de parámetros en safetensors, una estimación orientativa en FP16 rondaría los 8-9 GB solo de pesos, a los que habría que sumar activaciones y buffers de imagen; en FP32 se superarían los 16 GB. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no documentadas por el autor. Por tamaño, una GPU con 16 GB o más (RTX 4090, A100, H100) sería el punto de partida razonable; no se confirma compatibilidad con GPUs de 8 GB.
- ¿Cabe en GPU de consumo? Probablemente en una RTX 4090 (24 GB) en FP16, pero no hay confirmación oficial ni requisitos publicados.
- Opciones de despliegue: el flujo documentado es `lerobot-rollout` con `--policy.path=CarolinePascal/grabette-red-cube-green-box-history-aug-mild-pi05-25_step20000` y `--strategy.type=base`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que además no son adecuadas para un modelo de política robótica.
- Latencia y throughput: no disponibles. La política está pensada para ejecutarse a 30 FPS (la frecuencia del dataset), pero no se publican mediciones de latencia por paso ni de throughput en hardware concreto.
- Almacenamiento: el repositorio ocupa 489,7 GB, lo que exige espacio en disco considerable incluso si solo se descarga el checkpoint final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grabette-red-cube-green-box-history-aug-mild-pi05-25_step20000 | 4,14 mil millones | no disponible | Pick-and-place de una tarea sobre robot grabette | gemma | Hugging Face, 18 descargas |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA base para generalizacion en entornos abiertos | no disponible en la informacion | Hugging Face (modelo base) |
| π₀ (Pi0) de Physical Intelligence | no disponible en la informacion | no disponible | VLA predecesor de π₀.₅ | no disponible en la informacion | Repositorio OpenPI |

La comparación cuantitativa con alternativas de la misma categoría no está disponible: no se publican métricas de éxito ni parámetros de los modelos de referencia en la información proporcionada. La comparación se limita, por tanto, a la relación de parentesco (este checkpoint es un fine-tuning de `lerobot/pi05_base`, que a su vez adapta π₀.₅) y a la licencia heredada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea "put the red cube in the green box" sobre el robot `grabette`; no se espera que generalice a otros objetos, contenedores o morfologías sin reentrenamiento.
- Una sola cámara y un solo montaje: la observación visual se limita a `cam0` con resolución 3x360x480; cambios de cámara, encuadre o calibración pueden degradar el rendimiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real documentadas, por lo que se desconoce su fiabilidad en producción.
- Riesgo de sobreajuste al dataset: con 177 episodios y 20.000 pasos, la política puede memorizar posiciones y condiciones de iluminación del dataset; el sufijo "aug_mild" sugiere un aumento suave, insuficiente quizá para variaciones fuertes.
- Licencia `gemma`: impone condiciones de uso (términos de la licencia Gemma) que deben revisarse antes de cualquier despliegue comercial; no es una licencia permisiva tipo Apache o MIT.
- Idiomas no especificados: aunque la tarea se pasa como texto, no se documenta qué idiomas acepta ni si la instrucción debe coincidir literalmente con la del dataset.
- Repositorio muy pesado (489,7 GB): la descarga y el almacenamiento pueden ser un cuello de botella en entornos con recursos limitados.
- Sesgos: no se documentan sesgos conocidos, pero al tratarse de un modelo entrenado en un único entorno físico, hereda los sesgos de ese montaje (colores, posiciones, iluminación).
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede generar trayectorias plausibles pero fallidas ante situaciones fuera de distribución.
- Sin soporte documentado de cuantización: no se ofrecen variantes GGUF ni AWQ, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarolinePascal/grabette-red-cube-green-box-history-aug-mild-pi05-25_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/local/red-cube-green-box-history-norm_graspproj
- Blog de π₀.₅ (Pi05) de Physical Intelligence: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/red-cube-green-box-history-norm_graspproj
- Repositorio OpenPI de Physical Intelligence: no disponible como enlace directo en la información proporcionada (se menciona en la model card).
