# Dexverse-CSI/DexJoCo-X_single_Joint_smolvla_held-out

## Resumen

DexJoCo-X_single_Joint_smolvla_held-out es un checkpoint de política robótica publicado por Dexverse-CSI en el Hub de Hugging Face. Se trata de una variante de SmolVLA (un modelo de visión-lenguaje-acción compacto orientado a manipulación robótica) entrenada sobre el conjunto DexJoCo-X de un solo brazo, con 18 celdas de la forma (tarea, mano) y tres celdas retenidas para evaluación: hammer_nail con mano xhand, pick_bucket con allegro y single_hand_hanoi con wuji. El sufijo "Joint" indica que el modelo opera en espacio articular (joint space) en lugar de un espacio de mano concreta, lo que permite generalización entre morfologías de mano (cross-embodiment).

El checkpoint contiene aproximadamente 450 millones de parámetros en pesos safetensors y ocupa 0,9 GB en el repositorio, lo que lo sitúa en la categoría de modelos pequeños desplegables en GPU de consumo. Su interés radica en la evaluación de generalización composicional: el modelo debe resolver combinaciones de tarea y mano no vistas durante el entrenamiento, un problema central en el aprendizaje de políticas robóticas transferibles entre hardware diverso.

La model card es mínima y no incluye resultados de evaluación todavía ("Evaluation results will be added"), ni datos de licencia, idiomas o arquitectura detallada. El repositorio incluye el checkpoint de política en formato LeRobot `pretrained_model`, un archivo `settings.json`, un `CONVENTION.md` y un directorio `normalization/` con normalización de tarea, escala de muñeca y estadísticas latentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción), variante "Joint" en espacio articular; detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones publicadas no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo se basa en SmolVLA, una familia de políticas de visión-lenguaje-acción de pequeño tamaño diseñada para control robótico. La variante "Joint" opera en espacio articular conjunto en lugar de un espacio específico de mano ("hand space: none (joint space)"), lo que permite aplicar una misma política a distintas morfologías de mano siempre que las articulaciones se mapeen al espacio conjunto.

El entrenamiento se realizó sobre el conjunto DexJoCo-X de un solo brazo, cubriendo 18 celdas de la forma (tarea, mano). Las tres celdas retenidas para evaluación son hammer_nail:xhand, pick_bucket:allegro y single_hand_hanoi:wuji, lo que configura un protocolo de generalización composicional: el modelo nunca vio esas combinaciones concretas de tarea y mano durante el entrenamiento. No se dispone de información sobre el número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de acciones robóticas en espacio articular para manipulación diestra de un solo brazo.
- Generalización composicional entre tareas y morfologías de mano no vistas en entrenamiento (cross-embodiment).
- Política condicionada por observaciones visuales y de estado, según el paradigma SmolVLA (visión-lenguaje-acción).
- Integración con el ecosistema LeRobot mediante el formato `pretrained_model`.
- Soporte de normalización de tareas y estadísticas latentes incluidas en el repositorio.
- Capacidades de tool calling, agentes, multilingüismo, visión general o audio: no disponibles para este checkpoint (es una política robótica, no un modelo de chat).

## Casos de uso

- Evaluación de generalización composicional en robótica: usar el checkpoint para medir el rendimiento en las tres celdas retenidas (hammer_nail:xhand, pick_bucket:allegro, single_hand_hanoi:wuji) y comparar con políticas entrenadas específicamente para cada celda.
- Transferencia entre morfologías de mano: al operar en espacio articular, el modelo puede desplegarse sobre manos xhand, allegro o wuji sin reentrenamiento específico por mano, facilitando la reutilización de una misma política en distintos bancos de pruebas.
- Investigación en aprendizaje por imitación: servir como línea base de SmolVLA en espacio articular para experimentos de cross-embodiment en manipulación diestra.
- Integración en pipelines LeRobot: cargar el checkpoint como `pretrained_model` en LeRobot para ejecutar rollouts en simulación o en hardware compatible con las tareas del conjunto DexJoCo-X.
- Benchmarking de políticas pequeñas: con 450 M de parámetros y 0,9 GB, el modelo es adecuado para experimentos reproducibles en GPU de consumo dentro de estudios comparativos de VLA compactos.
- Desarrollo de políticas multi-tarea de un solo brazo: el entrenamiento sobre 18 celdas (tarea, mano) lo hace útil como punto de partida para ampliar el conjunto de tareas o afinar sobre nuevas celdas retenidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de evaluación se añadirán más adelante ("Evaluation results will be added").

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en precisión de los pesos safetensors publicados; en fp16/bf16 el checkpoint de 450 M de parámetros ronda 1 GB de pesos, más overhead de activaciones y observaciones visuales (estimación no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre, aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: LeRobot (formato `pretrained_model` nativo); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no son el formato habitual para políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_Joint_smolvla_held-out | 450 M | no disponible | sin resultados publicados | no disponible | Hugging Face (0 descargas) |
| SmolVLA (base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Políticas específicas por mano (xhand, allegro, wuji) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados para este checkpoint ni de alternativas concretas verificadas en la información proporcionada.

## Limitaciones y advertencias

- La model card no incluye resultados de evaluación; no hay evidencia publicada del rendimiento en las celdas retenidas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sin información sobre sesgos, datos de entrenamiento ni composición del dataset.
- El modelo está restringido a manipulación de un solo brazo en espacio articular; no es un modelo de propósito general ni de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto de investigación sin validación comunitaria.
- No se especifican requisitos de hardware, versiones de LeRobot compatibles ni procedimiento de evaluación.
- Riesgo de alucinación en el sentido de acciones no válidas fuera de la distribución de las 18 celdas de entrenamiento: no cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_Joint_smolvla_held-out
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
