# learner1119/act-posco-r2s-v7-mixtp45d0ngtn11d42-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-mixtp45d0ngtn11d42-m45-square-joint27-80k` es un checkpoint de una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking with Transformers) mediante LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y corresponde a un experimento de comparación de datos sobre el conjunto POSCO v7: la tarea consiste en colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado de MuJoCo con el modelo real2sim v7.

El entrenamiento combina 56 episodios derivados de 45 layouts reales: 45 episodios de teleoperación humana reproducidos en el simulador y 11 episodios generados por una política MP + GRP (D0NGTN), con permutación fija `numpy.default_rng(42).permutation(45)`. El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y produce objetivos absolutos de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) en *chunks* de 30 pasos.

Es relevante como artefacto reproducible de investigación en robótica de manipulación: documenta con precisión la composición del dataset, la semilla, el presupuesto de cómputo (80 000 pasos en una NVIDIA B200) y la configuración de entrenamiento, lo que permite auditar y replicar el experimento. No es un modelo de lenguaje ni un modelo multimodal de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de política robótica, sin entrada ni salida de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de política para imitación que predice un *chunk* de 30 acciones futuras a partir de observaciones visuales y del estado propioceptivo, lo que reduce el error de composición típico de las políticas paso a paso. En esta configuración, la entrada visual son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336, y la salida son objetivos absolutos de 27 articulaciones: 7 del brazo derecho y 20 de la mano derecha. La normalización de entradas y salidas es media/desviación estándar.

El entrenamiento usa AdamW con tasa de aprendizaje 5e-5, tamaño de lote 32 y semilla 42, durante 80 000 pasos con un checkpoint cada 10 000 pasos en una NVIDIA B200. El dataset `posco_r2s_v7_mixtp45d0ngtn11d42_m45_square_joint27` contiene 56 episodios sobre los mismos 45 layouts reales: 45 de teleoperación humana reproducida en el modelo MuJoCo v7 y 11 de una política MP + GRP (D0N más una trayectoria gaussiana aleatoria, con tiempos de fase escalados por layout y excursiones con etiqueta de retorno). El modelo real2sim incluye la pantalla derecha como pared de colisión y un saggar de 400 g. La lista exacta de episodios está en `meta/subset.json` del dataset.

## Capacidades

- Generación de acciones de manipulación robótica: predice *chunks* de 30 pasos de objetivos articulares absolutos para brazo y mano derechos.
- Política de una sola tarea: colocación de un saggar cuadrado sobre la bandeja derecha en el entorno simulado POSCO v7.
- Condicionamiento visual multimodal: integra dos vistas de cámara (cabeza y muñeca derecha) con el estado articular.
- Control de mano diestra de 20 articulaciones junto con brazo de 7 articulaciones (espacio conjunto de 27 dimensiones).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de mezclas de datos en imitación robótica: el checkpoint sirve para comparar el efecto de añadir 11 episodios sintéticos MP + GRP a 45 episodios de teleoperación sobre una misma tarea y los mismos 45 layouts.
- Replicación de experimentos de real2sim: al estar fijados semilla, hiperparámetros, composición del dataset y presupuesto de pasos, permite reproducir la curva de entrenamiento checkpoint a checkpoint.
- Línea base para políticas de manipulación de una sola tarea: se puede usar como referencia frente a políticas entrenadas con otros volúmenes o proporciones de datos sintéticos.
- Estudio de generalización a layouts: los 45 layouts comunes permiten medir el rendimiento por layout y detectar sobreajuste a configuraciones concretas.
- Integración en pipelines de LeRobot: el formato `model.pt` con pesos y estadísticas de normalización se carga directamente en LeRobot 0.4.4 para inferencia en el simulador MuJoCo v7.
- Análisis de robustez ante colisiones y masa del objeto: el entorno incluye la pantalla derecha como pared de colisión y un saggar de 400 g, útil para estudiar el comportamiento de la política en contacto.
- Docencia y prototipado en robótica: ejemplo completo y bien documentado de entrenamiento ACT con datos teleoperados y sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,2 GB, lo que da una cota superior del tamaño de los pesos publicados; el consumo real de VRAM durante la inferencia no está documentado.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 80 000 pasos con lote 32.
- GPU de consumo: no disponible; no hay datos que confirmen si el checkpoint cabe en tarjetas como RTX 4090.
- Opciones de despliegue: LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt`; no se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-mixtp45d0ngtn11d42-m45-square-joint27-80k | no disponible | chunk de 30 pasos | sin benchmarks publicados | no disponible | Hugging Face (`learner1119`) |
| Otros checkpoints ACT de la familia POSCO v7 | no disponible | no disponible | no disponible | no disponible | no verificado en la informacion proporcionada |
| Políticas ACT estándar de LeRobot | no disponible | no disponible | no disponible | no disponible | no verificado en la informacion proporcionada |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos ni escenarios fuera del POSCO v7 simulado.
- Entrenado íntegramente en simulación (MuJoCo real2sim): el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Dataset pequeño: 56 episodios sobre 45 layouts, con solo 11 episodios sintéticos; riesgo alto de sobreajuste a los layouts de entrenamiento.
- Sesgo de datos: la política MP + GRP genera trayectorias gaussianas con etiqueta de retorno, lo que puede introducir un sesgo hacia movimientos de excursión y retorno poco naturales.
- Riesgo de alucinación en el sentido de acciones no válidas: como toda política de imitación, puede producir objetivos articulares fuera de rango o inseguros ante observaciones fuera de distribución; no se documentan límites de seguridad.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Idiomas: no aplica; el modelo no procesa texto.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad ni de informes de terceros.
- No se documentan métricas de éxito de la tarea ni curvas de evaluación, por lo que no es posible verificar la calidad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn11d42-m45-square-joint27-80k
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- Dataset citado: `posco_r2s_v7_mixtp45d0ngtn11d42_m45_square_joint27`, con lista de episodios en `meta/subset.json` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona URL en la información disponible
