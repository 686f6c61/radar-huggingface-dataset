# Juro2008/act_jenga_parallel_10

## Resumen

`Juro2008/act_jenga_parallel_10` es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada mediante aprendizaje por imitación sobre el conjunto de datos `Juro2008/so101_jenga_parallel`. En lugar de predecir una acción aislada por paso de control, ACT predice fragmentos (chunks) de acciones futuras, lo que reduce el error de composición y mejora la estabilidad en tareas de manipulación de precisión como el montaje de piezas de Jenga en paralelo con un brazo SO-101.

El modelo lo publica el usuario Juro2008 en el Hub de Hugging Face dentro del ecosistema LeRobot, con licencia Apache 2.0 y un total de 51.668.614 parámetros en pesos completos (tamaño de repositorio de 0,2 GB). Está pensado para ejecutarse con el stack de LeRobot sobre un robot `so100_follower`/SO-101, no como un modelo de lenguaje: su pipeline es `robotics` y su formato de pesos es `safetensors`.

Su relevancia es práctica: demuestra un flujo completo de entrenamiento y despliegue de una política de imitación de código abierto, reproducible con los comandos `lerobot-train` y `lerobot-record`, y sirve como referencia para tareas de ensamblaje fino con un brazo de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un codificador de observaciones (imágenes de cámara y estado de las articulaciones) y un decodificador que emite un chunk de acciones de longitud fija. La innovación clave frente a políticas paso a paso es la predicción de chunks: al predecir varios pasos de una vez se mitiga el problema de la composición de errores y se suaviza el comportamiento del brazo en tareas que requieren precisión. El artículo de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot sobre el dataset `Juro2008/so101_jenga_parallel`, compuesto por episodios teleoperados del robot SO-101. No se dispone de información sobre el número de episodios, el número de tokens/pasos de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización adicionales. La política se entrenó con el comando `lerobot-train` usando `--policy.type=act` y dispositivo CUDA.

## Capacidades

- Generación de acciones de manipulación robótica en chunks a partir de observaciones visuales y del estado articular.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Ejecución de tareas de ensamblaje de precisión (en este caso, piezas de Jenga en paralelo con un brazo SO-101).
- Integración nativa con el ecosistema LeRobot para entrenamiento, registro de episodios y evaluación.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Ensamblaje de precisión con brazo SO-101: la política predice chunks de acciones que permiten colocar piezas de Jenga en paralelo con movimientos suaves, aprovechando la reducción de error de composición de ACT.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar variantes de ACT, longitudes de chunk o configuraciones de cámara sobre el mismo dataset.
- Evaluación de pipelines LeRobot: el modelo se usa con `lerobot-record --policy.path=...` para validar el flujo completo de registro y evaluación con `--episodes=10`.
- Benchmark interno de políticas robóticas: al tener pesos públicos y licencia permisiva, puede emplearse como línea base en experimentos de manipulación con robots de bajo coste.
- Prototipado de automatización de laboratorio: tareas repetitivas de colocación de piezas pequeñas donde el coste de un brazo SO-101 es bajo y la precisión requerida es alta.
- Docencia y formación en robótica: ejemplo completo de entrenamiento y despliegue de una política de imitación con comandos reproducibles.
- Reentrenamiento sobre datasets propios: la configuración de ACT y el script de entrenamiento permiten adaptar la política a nuevas tareas de ensamblaje con datos teleoperados adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos safetensors, la huella en memoria es del orden de cientos de MB, pero el consumo real depende de las imágenes de entrada y del tamaño de batch.
- GPU recomendadas: no se especifican; el entrenamiento se documenta con `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: plausible en GPUs consumer con CUDA (por ejemplo, RTX 3060 o superiores), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) con `--policy.path` apuntando a un checkpoint local o del Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juro2008/act_jenga_parallel_10 | 51.668.614 | no disponible | no disponible | apache-2.0 | Hub de Hugging Face |
| ACT (implementación de referencia en LeRobot) | no disponible | no disponible | no disponible | apache-2.0 (según LeRobot) | GitHub de LeRobot |
| Otras políticas de imitación en LeRobot (p. ej. Diffusion Policy, TDMPC) | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Dependencia del dataset: el rendimiento está ligado a la distribución de `Juro2008/so101_jenga_parallel`; fuera de esa tarea o configuración de robot el comportamiento no está garantizado.
- Sin métricas publicadas: no hay tasas de éxito, curvas de aprendizaje ni evaluaciones cuantitativas en la información disponible.
- Riesgo de sobreajuste a la configuración de cámara y al robot SO-101 concreto utilizado en la teleoperación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de las dependencias de LeRobot.
- Sin soporte multilingüe ni de texto: cualquier uso fuera de robótica de manipulación queda fuera del alcance del modelo.
- No se documentan cuantizaciones ni requisitos de hardware oficiales, por lo que el despliegue en producción requiere validación empírica.

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_10
- Dataset: https://huggingface.co/datasets/Juro2008/so101_jenga_parallel
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
