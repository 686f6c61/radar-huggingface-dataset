# KyrieDai/smolvla-so100-red-on-green-stack-50-20261216

## Resumen

SmolVLA fine-tuneado sobre 50 demostraciones de un robot SO-100 para la tarea de apilar un cubo rojo sobre un cubo verde dentro de una zona cuadrada blanca. El modelo parte de `lerobot/smolvla_base` y se ha entrenado únicamente con imitación (behavior cloning) sobre el dataset `KyrieDai/so100_red_on_green_stack_50`, sin refuerzo ni correcciones humanas adicionales.

El repositorio no contiene un único checkpoint, sino diez instantáneas guardadas cada 2.000 pasos de entrenamiento (desde 2.000 hasta 20.000), cada una con el directorio `pretrained_model` (policy lista para evaluación) y `training_state` (optimizador, scheduler, RNG y contador de pasos para reanudar). El autor indica explícitamente que ningún checkpoint está designado como el mejor.

Es relevante porque muestra el flujo completo de fine-tuning de un modelo de robótica open source (LeRobot) sobre un brazo de bajo coste (SO-100), con instrucciones en lenguaje natural, observaciones de dos cámaras y acciones de 6 dimensiones, lo que permite reproducir el entrenamiento y evaluar curvas de aprendizaje paso a paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, familia LeRobot); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica como contexto de texto; usa chunks de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (instrucción de tarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action de la familia LeRobot que mapea observaciones (imágenes de cámara y estado del robot) más una instrucción textual a secuencias de acciones. En este fine-tune concreto, las claves de cámara son `observation.images.top` y `observation.images.wrist`, el estado y la acción tienen 6 dimensiones, y las políticas generan chunks de 50 pasos con un horizonte de ejecución configurado de 10 pasos.

El entrenamiento es puramente de imitación sobre 50 demostraciones del dataset indicado. Se usó batch global de 64, semilla 42 y aumento de imagen. Se guardaron diez checkpoints cada 2.000 pasos hasta 20.000, cada uno con su `training_state` para reanudar. La instrucción de tarea es: "Pick up the red cube and stack it on top of the green cube inside the white square". No se documenta número de tokens, composición del dataset, ni fases de RLHF/DPO.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones condicionadas a instrucción textual e imágenes.
- Control de brazo SO-100 a partir de observaciones de dos cámaras (vista superior y muñeca).
- Ejecución de una tarea concreta de manipulación: apilar un cubo rojo sobre uno verde dentro de una zona delimitada.
- Predicción de chunks de acción de 50 pasos con horizonte de ejecución de 10.
- Reanudación de entrenamiento desde cualquier checkpoint mediante `training_state`.
- No disponible: tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio o modo de pensamiento.

## Casos de uso

- Evaluación de curvas de aprendizaje en imitación robótica: comparar los diez checkpoints (2.000 a 20.000 pasos) para estudiar convergencia y sobreajuste en una tarea de manipulación con 50 demostraciones.
- Reproducción de pipelines LeRobot: usar el directorio `pretrained_model` junto con su configuración, preprocesador, postprocesador y estadísticas de normalización para replicar la inferencia en un SO-100 real.
- Reanudación de entrenamiento: cargar `training_state` (optimizador, scheduler, RNG, contador) para continuar el fine-tune desde el paso 20.000 con datos adicionales.
- Base para transferencia a tareas similares: partir de un checkpoint intermedio como inicialización para nuevas tareas de apilado o pick-and-place con el mismo robot.
- Validación de calibración y mapeo de cámaras: el autor recomienda comprobar el mapeo de cámaras y la calibración de articulaciones antes de desplegar, por lo que el modelo sirve como banco de pruebas de ese checklist.
- Docencia e investigación en imitation learning: ejemplo reproducible de fine-tuning de un VLA con instrucción en lenguaje natural sobre hardware de bajo coste.
- Benchmarking interno de políticas VLA: comparar el rendimiento de SmolVLA frente a otras políticas sobre la misma tarea y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 13,2 GB, pero incluye diez checkpoints y estados de entrenamiento; el tamaño de un único `pretrained_model` no se detalla).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: LeRobot (librería indicada por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KyrieDai/smolvla-so100-red-on-green-stack-50-20261216 | no disponible | no aplica (chunks de 50) | no disponible | no disponible | Hugging Face, repo 13,2 GB con 10 checkpoints |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras políticas LeRobot para SO-100 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento ni licencia frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Entrenado con solo 50 demostraciones y una única tarea; la generalización a otras tareas, objetos o posiciones no está garantizada.
- El autor indica que ningún checkpoint es el mejor; el rendimiento real de cada uno no se documenta.
- Requiere verificar el mapeo de cámaras y la calibración de articulaciones antes de desplegar en un robot físico.
- Riesgo de sobreajuste a las condiciones del dataset (iluminación, posiciones, fondo) no evaluado en la información disponible.
- Idiomas soportados no disponibles; la instrucción de tarea está en inglés.
- Las rutas de inicio del equipo de entrenamiento en los ficheros de configuración están abreviadas a `~`, lo que puede requerir ajustes al reproducir.
- No se documentan sesgos, tasas de alucinación ni métricas de éxito de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KyrieDai/smolvla-so100-red-on-green-stack-50-20261216
- Dataset: https://huggingface.co/datasets/KyrieDai/so100_red_on_green_stack_50/tree/57880fe30a72778dd3a59638ff5a6498c4b6e0f3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Checkpoint 2.000: https://huggingface.co/KyrieDai/smolvla-so100-red-on-green-stack-50-20261216/tree/7c32399062ac9d42fc30b2c25465d3c8be854e40/checkpoints/002000/pretrained_model
- Checkpoint 20.000: https://huggingface.co/KyrieDai/smolvla-so100-red-on-green-stack-50-20261216/tree/7c32399062ac9d42fc30b2c25465d3c8be854e40/checkpoints/020000/pretrained_model
