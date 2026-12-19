# learner1119/act-posco-r2s-v7-tp-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-tp-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. El autor, identificado como `learner1119`, la publica como checkpoint de 80 000 pasos (semilla 43) para una tarea concreta de manipulación: colocar un "saggar" cuadrado (una bandeja refractaria de 400 g) con el brazo y la mano derechos sobre la bandeja derecha, en una réplica MuJoCo del entorno real de POSCO.

No es un modelo de lenguaje ni un modelo fundacional multimodal: es un policy checkpoint de robótica que consume observaciones de cámara (cabeza y muñeca derecha, renders de MuJoCo a 192 x 336 píxeles) y estado articular, y produce objetivos de articulación absolutos para 27 grados de libertad (7 del brazo derecho más 20 de la mano derecha). El repositorio pesa 0,8 GB y contiene el fichero `checkpoint-<step>/model.pt` con pesos y estadísticas de normalización.

Su relevancia es acotada pero clara para quien trabaja en real2sim y en cadenas de datos de teleoperación: documenta una "escalera de datos" v7 con 45 layouts reales replicados en MuJoCo, incluyendo una pared de colisión correspondiente a la pantalla derecha, lo que lo convierte en un caso reproducible de entrenamiento de políticas con datos reales reinyectados en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4, chunk de 30 pasos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de horizonte fijo con chunk de 30) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas de normalización) |
| Entradas | Cámaras cabeza y muñeca derecha (render MuJoCo, 192 x 336) + estado articular |
| Salidas | Objetivos de articulación absolutos, 27 dimensiones (brazo derecho 7 + mano derecha 20) |
| Entrenamiento | 80 000 pasos, AdamW lr 5e-5, batch 32, semilla 43, un NVIDIA B200 |
| Checkpoints | Uno cada 10 000 pasos |

## Arquitectura y entrenamiento

ACT es un transformer con encoder visual y decoder autorregresivo que predice un "chunk" de acciones futuras (aquí 30 pasos) a partir de la observación actual, lo que reduce el error de acumulación típico de políticas paso a paso y permite control a mayor frecuencia efectiva. La entrada visual son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336; el estado y la acción son vectores de 27 dimensiones de objetivos articulares absolutos. La normalización es media/desviación estándar y el entrenamiento usa AdamW con tasa 5e-5 y batch 32 durante 80 000 pasos en una única NVIDIA B200.

Los datos provienen del conjunto `posco_r2s_v7_tp_m45_square_joint27`: reproducción (TP replay) de episodios reales de teleoperación de 45 layouts, reejecutados en el modelo MuJoCo v7. Esos 45 layouts son los que las siete configuraciones de la escalera de datos conservaron, y la simulación incorpora el modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g. La innovación técnica destacable no está en la arquitectura (ACT es estándar) sino en el protocolo de datos: filtrado de layouts por consenso entre siete conjuntos y reinyección en simulación para entrenar una política de una sola tarea con variabilidad controlada.

## Capacidades

- Manipulación robótica de una sola tarea: trasladar un saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Control continuo de brazo de 7 grados de libertad y mano de 20 grados de libertad mediante objetivos articulares absolutos.
- Predicción de chunks de 30 acciones, lo que aporta suavidad y robustez frente a perturbaciones de corto plazo.
- Política reactiva basada en visión: dos vistas (cabeza y muñeca) como única entrada perceptiva.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think; es un modelo puramente de control.

## Casos de uso

- Automatización de una celda de manipulación concreta: la política se despliega en el puesto donde debe colocarse el saggar cuadrado en la bandeja derecha, siempre que la escena coincida con los 45 layouts de entrenamiento. Es adecuada porque el chunk de 30 acciones da estabilidad al movimiento de colocación.
- Validación de un pipeline real2sim: sirve para comprobar si una política entrenada íntegramente con renders de MuJoCo (incluida la pared de colisión de la pantalla derecha) transfiere al entorno físico, comparando el éxito en simulación con el del robot real.
- Generación de datos sintéticos de imitación: al ser un checkpoint de una tarea con variabilidad de layouts, puede usarse como política de referencia para rodar episodios en MuJoCo y aumentar el conjunto de entrenamiento de políticas posteriores.
- Estudio de sensibilidad a la masa del objeto: el saggar está fijado en 400 g, de modo que el modelo es un punto de partida útil para experimentos de robustez variando la masa en la simulación y midiendo la degradación.
- Benchmark interno de la escalera de datos v7: los 45 layouts son los que sobrevivieron a siete conjuntos, por lo que este checkpoint permite comparar configuraciones de filtrado de datos bajo una misma política y semilla.
- Docencia y reproducción de ACT con LeRobot 0.4.4: el repositorio documenta hiperparámetros, resolución de imagen, normalización y script de entrenamiento (`posco_act_task_train.py`), lo que lo hace utilizable como ejemplo ejecutable de entrenamiento de políticas con LeRobot.
- Control de precisión en tareas de colocación con mano articulada: los 20 grados de libertad de la mano derecha permiten estudiar agarres y liberaciones del saggar sobre la bandeja, aunque limitado a la tarea entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito en simulación o en real, ni métricas de error de posición o de agarre.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,8 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer con 8 GB o más, asumiendo que el pico de memoria lo marca el encoder visual a 192 x 336 con dos cámaras.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifica GPU objetivo y cualquier GPU con soporte CUDA es suficiente en la práctica.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no hay datos publicados que confirmen latencias.
- Opciones de despliegue: LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt`; no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, ACT es el algoritmo base implementado en LeRobot y existen otras políticas de imitación (por ejemplo, políticas basadas en difusión o en transformers de acción), pero no se han aportado datos de parámetros, contexto, rendimiento ni licencia de alternativas concretas, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a objetos, bandejas ni configuraciones fuera del saggar cuadrado y la bandeja derecha.
- Dependencia fuerte del dominio de entrenamiento: solo 45 layouts, todos ellos conservados por siete conjuntos de la escalera v7, lo que reduce la diversidad efectiva.
- Entrenado con renders de MuJoCo: el salto a imágenes reales (dominio real) no está validado en la información disponible y es el principal riesgo de transferencia.
- La masa del saggar está fijada en 400 g; cambios de peso o de fricción pueden degradar el comportamiento sin aviso.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución; debe consultarse al autor antes de cualquier despliegue en producción.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones fuera de distribución ante observaciones no vistas.
- Sesgos conocidos: no disponibles; cabría esperar sesgo hacia las condiciones de iluminación, cámara y colocación presentes en los 45 layouts.
- No hay métricas publicadas de éxito ni de seguridad, por lo que no se recomienda su uso en entornos con presencia humana sin validación previa.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tp-m45-square-joint27-s43-80k
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona enlace en la información disponible
- Paper de ACT: no se proporciona enlace en la información disponible
