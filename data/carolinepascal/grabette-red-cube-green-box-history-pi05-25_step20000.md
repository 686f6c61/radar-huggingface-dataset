# CarolinePascal/grabette-red-cube-green-box-history-pi05-25_step20000

## Resumen

Grabette-red-cube-green-box-history-pi05-25_step20000 es una política de aprendizaje por imitación (Vision-Language-Action, VLA) obtenida mediante fine-tuning del modelo base lerobot/pi05_base, la implementación en LeRobot de π₀.₅ de Physical Intelligence. El modelo ha sido entrenado por la usuaria CarolinePascal para una tarea robótica concreta: introducir un cubo rojo en una caja verde ("put the red cube in the green box"), sobre un robot de tipo `grabette` con una única cámara (`cam0`).

A diferencia de un LLM de propósito general, este artefacto no genera texto: consume observaciones visuales de forma `(3, 360, 480)` y un vector de estado de dimensión 2, y emite un vector de acción de dimensión 11 a 30 FPS. El checkpoint corresponde al paso 20.000 de entrenamiento (batch 16, AdamW, learning rate 2,5e-5, semilla 1000) sobre un dataset de 177 episodios y 31.496 fotogramas teleoperados.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de fine-tuning de π₀.₅ con LeRobot 0.7.0 para una tarea de manipulación pick-and-place, y como punto de partida para quien quiera replicar el pipeline con su propio robot y dataset. No es un modelo generalista ni un VLA reutilizable fuera de la tarea y la morfología para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅, implementación LeRobot/OpenPI |
| Parametros totales | 4.143.472.400 (~4,14 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; instrucción de tarea en inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de π₀.₅ de Physical Intelligence, un VLA que combina un backbone visión-lenguaje con un cabezal de acciones, adaptado en LeRobot desde el repositorio OpenPI. La entrada visual es una imagen RGB de 360×480 píxeles procedente de `cam0`, junto con un estado propioceptivo de 2 dimensiones; la salida es una acción continua de 11 dimensiones. El checkpoint contiene 4.143.472.400 parámetros en safetensors, lo que sitúa el repositorio en 489,7 GB (probablemente por checkpoints intermedios y estados del optimizador).

El entrenamiento es un fine-tuning supervisado (aprendizaje por imitación) sobre el dataset `local/red-cube-green-box-history-norm_graspproj`: 177 episodios, 31.496 fotogramas a 30 FPS, con normalización de acciones y proyección de agarre. Se ejecutaron 20.000 pasos con batch 16, optimizador AdamW y learning rate 2,5e-5. No se documenta RLHF, DPO ni ninguna etapa de alineación; tampoco se detalla la composición del dataset más allá de la tarea única. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la model card.

## Capacidades

- Control robótico de manipulación: genera acciones continuas de 11 dimensiones para ejecutar la tarea "put the red cube in the green box" sobre el robot `grabette`.
- Percepción visual mono-cámara: procesa imágenes de 360×480 desde `cam0` para guiar la política.
- Integración de estado propioceptivo: usa un vector de estado de 2 dimensiones como entrada adicional.
- Ejecución en bucle cerrado a 30 FPS mediante `lerobot-rollout` con `--strategy.type=base`.
- Fine-tuning reproducible: el mismo pipeline (`lerobot-train`) permite reentrenar desde `lerobot/pi05_base` con otro dataset.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la secuencia de agarre del cubo rojo y su depósito en la caja verde sobre el robot `grabette`, adecuada para validar pipelines de imitación antes de escalar a tareas más complejas.
- Reproducción de experimentos de VLA: sirve como referencia para comparar resultados de fine-tuning de π₀.₅ con distintos datasets y números de pasos, dado que el checkpoint está publicado con su configuración de entrenamiento completa.
- Base para fine-tuning con nuevos objetos: partiendo de este checkpoint o de `lerobot/pi05_base`, se puede adaptar la política a otras tareas de manipulación con el mismo robot y cámara.
- Docencia y formación en robótica de imitación: el repositorio incluye comandos de rollout y entrenamiento listos para usar, lo que facilita prácticas guiadas con LeRobot 0.7.0.
- Pruebas de integración hardware-software: permite verificar la calibración de `grabette`, la resolución de cámara y la frecuencia de control antes de desplegar políticas más costosas.
- Evaluación de robustez frente a variaciones: al ser una tarea simple y acotada, es útil para medir sensibilidad a cambios de iluminación, posición inicial del cubo o distracciones en la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 4,14 mil millones de parámetros, una estimación orientativa en fp16 sería de unos 8-9 GB solo para pesos, más overhead de activaciones y del backbone visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs de consumo con 12-16 GB o más (RTX 4080/4090) y en A100/H100 para entrenamiento o lotes mayores.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 16 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: el control opera a 30 FPS según la tasa del dataset; no se publican medidas de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grabette-red-cube-green-box-history-pi05-25_step20000 | ~4,14 mil millones | no aplica | Pick-and-place cubo rojo en caja verde | gemma | Hugging Face (20 descargas) |
| lerobot/pi05_base | no disponible en la informacion | no aplica | VLA generalista base para fine-tuning | no disponible en la informacion | Hugging Face |
| π₀.₅ (Physical Intelligence) | no disponible en la informacion | no aplica | VLA para generalización open-world | no disponible en la informacion | Blog y OpenPI |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política solo ha sido entrenada para la tarea "put the red cube in the green box" con el robot `grabette` y la cámara `cam0`; no generaliza a otras tareas, objetos ni morfologías sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real, por lo que se desconoce su fiabilidad en producción.
- Dataset pequeño y único: 177 episodios y una sola tarea limitan la diversidad; es probable sobreajuste a posiciones, iluminación y fondo del entorno de recogida.
- Dependencia de hardware concreto: requiere el robot `grabette`, la cámara configurada y las claves de observación exactas (`observation.images.cam0`, `observation.state`); cualquier cambio invalida la política.
- Licencia gemma: impone las condiciones de la licencia Gemma de Google; es necesario revisar sus restricciones antes de un uso comercial.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones fuera de distribución ante escenas novedosas, con riesgo de colisiones o daños físicos.
- Sin soporte de lenguaje natural libre: la instrucción de tarea es fija y en inglés; no hay comprensión multilingüe ni diálogo.
- Repositorio de gran tamaño (489,7 GB): la descarga y el almacenamiento pueden ser problemáticos; conviene verificar qué checkpoints son necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarolinePascal/grabette-red-cube-green-box-history-pi05-25_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/local/red-cube-green-box-history-norm_graspproj
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/red-cube-green-box-history-norm_graspproj
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
