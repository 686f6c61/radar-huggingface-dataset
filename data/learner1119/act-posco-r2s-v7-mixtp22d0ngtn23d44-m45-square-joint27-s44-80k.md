# learner1119/act-posco-r2s-v7-mixtp22d0ngtn23d44-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-mixtp22d0ngtn23d44-m45-square-joint27-s44-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. La publica el usuario `learner1119` en Hugging Face y su propósito concreto es controlar el brazo y la mano derechos de un robot para colocar un plato o bandeja cuadrado («square saggar») sobre la bandeja derecha, dentro de un entorno MuJoCo de real2sim denominado POSCO v7.

El modelo se entrena sobre un conjunto mixto de 45 episodios (22 de teleoperación humana reproducida en MuJoCo y 23 de generación por movimiento planificado más caminos gaussianos), con observaciones de dos cámaras (cabeza y muñeca derecha) y acciones expresadas como objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). Se ha entrenado durante 80 000 pasos en una NVIDIA B200, con checkpoints cada 10 000 pasos, y el repositorio ocupa 1,0 GB.

Su relevancia es acotada pero clara para quien investiga manipulación robótica con ACT: documenta una receta reproducible (semilla 44, AdamW a 5e-5, chunk de 30, normalización media/desvío, imágenes de 192 x 336) para comparar datos de teleoperación frente a datos sintéticos generados por planificación, un eje de trabajo habitual en aprendizaje por imitación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación con chunk de 30 pasos de acción; no hay ventana de contexto de lenguaje documentada) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt` con pesos y estadísticas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos y estadísticas de normalización) |

Datos adicionales de entrenamiento publicados en la model card:

| Parametro | Valor |
|---|---|
| Dataset | `posco_r2s_v7_mixtp22d0ngtn23d44_m45_square_joint27` |
| Episodios | 45 (22 de teleoperación + 23 de MP + GRP) |
| Entrada de estado/acción | `joint27` (brazo derecho 7 + mano derecha 20), objetivos articulares absolutos |
| Cámaras | cabeza + muñeca derecha (render de MuJoCo), resolución 192 x 336 |
| Chunk de acción | 30 |
| Normalización | media/desvío |
| Optimizador | AdamW, learning rate 5e-5 |
| Batch | 32 |
| Pasos | 80 000 (checkpoint cada 10 000) |
| Semilla | 44 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers), una política de imitación que combina un codificador visual de imágenes junto con un transformer que predice secuencias de acciones de longitud fija («chunks»). En este caso el chunk es de 30 pasos y las acciones son objetivos articulares absolutos de 27 dimensiones para el brazo y la mano derechos. La entrada visual son dos vistas renderizadas en MuJoCo (cámara de cabeza y cámara de muñeca derecha) a 192 x 336 píxeles, normalizadas con media y desvío por canal.

Los datos provienen de un experimento de comparación de fuentes de datos sobre 45 configuraciones reales de la tarea. De ellas, 22 episodios son reproducciones de teleoperación humana (TP replay) en el modelo MuJoCo v7 y 23 son generados por movimiento planificado (MP) más un camino gaussiano aleatorio (GRP), con tiempos de fase escalados por configuración y etiquetas de retorno en las excursiones. La selección se hace con `perm = numpy.default_rng(44).permutation(45)` y la regla teleop `perm[:22]` + d0ngtn `perm[22:]`. El entorno simula una pantalla derecha como muro de colisión y un plato de 400 g. El entrenamiento se realizó en una B200 con AdamW a 5e-5, batch 32, semilla 44 y 80 000 pasos, con guardado cada 10 000 pasos.

## Capacidades

- Política de manipulación robótica de una sola tarea: colocar un plato cuadrado en la bandeja derecha con brazo y mano derechos.
- Predicción de chunks de acción de 30 pasos en objetivos articulares absolutos (`joint27`: 7 de brazo + 20 de mano).
- Procesamiento de observaciones multimodales visuales procedentes de dos cámaras (cabeza y muñeca derecha).
- Normalización estadística integrada en el checkpoint (`model.pt` guarda pesos y estadísticas).
- Control de mano articulada de 20 grados de libertad.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni multilingüismo: no es un modelo de lenguaje.
- No se documentan capacidades de visión general (reconocimiento de objetos, VQA, descripción de imágenes).

## Casos de uso

- Investigación en imitación robótica (behavior cloning): el checkpoint sirve como política base para reproducir la tarea de colocación de plato en el modelo MuJoCo v7 y comparar configuraciones de datos de teleoperación frente a datos sintéticos de planificación más ruido gaussiano.
- Estudio de real2sim / sim2real: al haberse entrenado sobre simulaciones MuJoCo con muros de colisión y una pantalla modelada como pared, puede servir para evaluar la brecha entre simulación y realidad en una tarea de manipulación concreta.
- Aprendizaje por imitación con datos sintéticos: el dataset mixto (22 episodios reales + 23 generados) permite experimentar con aumentación y generación automática de trayectorias cuando la teleoperación es escasa.
- Control de manos articuladas de 20 GDL: la salida de `joint27` se puede reutilizar como referencia para tareas de prensión y colocación con manos antropomórficas derechas en el mismo robot.
- Reproducción de experimentos de chunking: sirve para estudiar el efecto del tamaño de chunk de acción (30) y del horizonte de predicción en políticas ACT sobre un benchmark pequeño y bien documentado.
- Formación y prototipado con LeRobot: el checkpoint se carga con la versión 0.4.4 de LeRobot y `posco_act_task_train.py`, lo que facilita reentrenar con otras semillas o combinaciones de episodios (por ejemplo, permutaciones distintas de los 45 layouts).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la receta de entrenamiento y la composición del dataset; no se facilitan tasas de éxito, métricas de error articular ni comparaciones con otros checkpoints (por ejemplo, variantes todas-teleoperación o todas-d0ngtn).

## Requisitos de hardware

- Repositorio de 1,0 GB; el checkpoint `model.pt` incluye pesos y estadísticas. El número de parámetros no está publicado, por lo que no se puede derivar una cifra de VRAM precisa.
- Entrenamiento documentado en una NVIDIA B200 durante 80 000 pasos con batch 32; no se indica la duración ni el consumo de memoria.
- Las políticas ACT de este tamaño (entrada de dos imágenes a 192 x 336 y chunk de 30) suelen inferirse en GPU de gama media o incluso en CPU, pero para este modelo concreto no hay mediciones publicadas: VRAM estimada no disponible.
- GPU recomendadas: no disponibles para inferencia; la única referencia es la B200 usada para entrenar.
- Compatibilidad con GPU doméstica (por ejemplo, RTX 4090, RTX 3090 o similares): plausible por el tamaño del repositorio (1,0 GB), pero no confirmada por el autor.
- Opciones de despliegue: LeRobot 0.4.4 con el script `posco_act_task_train.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje y no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. La categoría natural de comparación son otras políticas ACT de LeRobot entrenadas sobre la misma tarea POSCO v7 (por ejemplo, variantes de solo teleoperación o con otras combinaciones del mixto), pero no se facilitan sus identificadores ni sus métricas.

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| act-posco-r2s-v7-...-s44-80k | ACT (LeRobot 0.4.4) | no disponible | no disponible (chunk 30) | no disponible | no disponible | Hugging Face |
| Otras variantes POSCO v7 de `learner1119` | ACT | no disponible | no disponible | no disponible | no disponible | no confirmada en la información disponible |

## Limitaciones y advertencias

- Política de una sola tarea y para una geometría concreta: el plato cuadrado y la bandeja derecha en el modelo MuJoCo v7; no se espera generalización a otras tareas, objetos o configuraciones de robot fuera de los 45 layouts usados.
- Entrenado en simulación (render MuJoCo); no hay evidencia de transferencia a hardware real ni de robustez frente a cambios de iluminación, cámara o fricción.
- Sin licencia declarada: uso comercial y redistribución sin autorización explícita del autor.
- Metadatos incompletos: sin pipeline asignado, sin idiomas, sin número de parámetros publicados y con 0 descargas y 0 likes en el momento de la consulta, lo que reduce la trazabilidad y la validación por terceros.
- Riesgo de sobreajuste a la trayectoria esperada: al tratarse de imitación pura con 45 episodios, las desviaciones de estado pueden degradar la colocación sin mecanismos de recuperación documentados.
- Las estadísticas de normalización y los pesos están acoplados en `model.pt`; modificar la entrada o el orden de conjuntos articulares sin recalcular las estadísticas invalida el checkpoint.
- No se documenta la composición de los 45 layouts ni los episodios concretos de `meta/subset.json` en la model card, por lo que reproducir la partición exacta exige descargar el dataset.
- Sesgos: no disponibles (no es un modelo de lenguaje; el sesgo relevante es el derivado de las 45 configuraciones simuladas y de la teleoperación humana de origen).

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp22d0ngtn23d44-m45-square-joint27-s44-80k
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
