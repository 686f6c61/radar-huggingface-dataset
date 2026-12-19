# learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s46-80k

## Resumen

`act-posco-r2s-v7-d0-m45-square-joint27-s46-80k` es una política robótica de una sola tarea entrenada con ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. El modelo aprende a manipular una saggar cuadrada (bandeja refractaria) depositándola con el brazo y la mano derechos sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo que reproduce el modelo real2sim de una celda POSCO con la pantalla derecha como muro de colisión.

El autor, `learner1119`, lo publica como parte de una escalera de datos ("POSCO v7 data ladder") en la que se combinan planificación de movimiento y 45 layouts reales. El checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 46, ejecutado en una NVIDIA B200. Es relevante como ejemplo de política visuomotora de espacio de articulaciones (joint27) entrenada con datos sintéticos y reales mezclados, y como referencia reproducible de un pipeline ACT completo con LeRobot.

El repositorio pesa 0,8 GB y contiene pesos en `model.pt` junto con las estadísticas de normalización. No hay información pública sobre licencia, idiomas ni pipeline en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación, chunk de 30 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo visuomotor, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Tarea | Una sola tarea: colocar saggar cuadrada con brazo y mano derechos sobre bandeja derecha |
| Espacio de estado/acción | joint27 = 7 articulaciones del brazo derecho + 20 de la mano derecha, objetivos articulares absolutos |
| Entradas visuales | Cámara de cabeza + cámara de muñeca derecha (render MuJoCo), 192 x 336 píxeles |
| Chunk de acción | 30 |
| Normalización | mean/std |
| Optimizador | AdamW, learning rate 5e-5 |
| Batch size | 32 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Semilla | 46 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Dataset | `posco_r2s_v7_d0_m45_square_joint27`: D0 con planificación de movimiento (planificador v7, muro en la comprobación de colisión con margen de 5 cm) + 45 layouts reales + modelo MuJoCo real2sim con pantalla derecha como muro, saggar de 400 g |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de imitación basada en transformer que predice bloques de acciones futuras (chunks) a partir de observaciones visuales y del estado articular actual. En esta configuración el chunk es de 30 pasos y la salida son objetivos articulares absolutos en un espacio de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). La entrada combina dos cámaras (cabeza y muñeca derecha) a resolución 192 x 336 con el estado articular, normalizado con media y desviación estándar calculadas sobre el dataset.

El entrenamiento se realizó durante 80.000 pasos con AdamW a 5e-5, batch 32 y semilla 46, guardando un checkpoint cada 10.000 pasos, en una única NVIDIA B200. Los datos provienen de una mezcla de planificación de movimiento sintética (D0, con el planificador v7 y un muro de colisión con margen de 5 cm) y 45 layouts reales, renderizados mediante un modelo real2sim de MuJoCo que incluye la pantalla derecha como muro de colisión y una saggar de 400 g. No se dispone de información sobre número de tokens, composición detallada del dataset ni sobre uso de RLHF o DPO (no aplica en un modelo de imitación).

## Capacidades

- Política visuomotora de una sola tarea: colocar una saggar cuadrada con el brazo y la mano derechos sobre la bandeja derecha.
- Control en espacio de articulaciones (joint27) con objetivos absolutos, apto para control directo del manipulador.
- Predicción por chunks de 30 acciones, lo que reduce el error de acumulación en tareas de manipulación.
- Entrada multimodal visual: cámara de cabeza y cámara de muñeca derecha, a 192 x 336.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio o visión general fuera del entorno de entrenamiento.

## Casos de uso

- Automatización de una celda de manipulación POSCO: el modelo ejecuta la tarea de colocación de saggar cuadrada sobre bandeja derecha en el entorno real2sim, sirviendo como política de referencia para comparar con control clásico o con otras políticas entrenadas en la misma escalera de datos.
- Validación de pipelines real2sim: al estar entrenado con un modelo MuJoCo que incluye la pantalla derecha como muro de colisión, permite evaluar la transferencia de políticas entrenadas en simulación antes de desplegarlas en el robot físico.
- Estudio de mezcla de datos sintéticos y reales: los 45 layouts reales combinados con D0 (planificación de movimiento) permiten analizar cuánto aporta cada fuente de datos al rendimiento de una política ACT.
- Reproducción de experimentos con LeRobot 0.4.4: el checkpoint y las estadísticas de normalización incluidos en `model.pt` permiten reproducir el entrenamiento y la inferencia con el script `posco_act_task_train.py`.
- Benchmark interno de políticas de manipulación: al ser una tarea única y bien definida, sirve como punto de comparación para políticas de imitación con chunk de acción y espacio articular de 27 dimensiones.
- Docencia e investigación en aprendizaje por imitación: ejemplo completo y de tamaño reducido (0,8 GB) de pipeline ACT con dos cámaras, normalización mean/std y evaluación en MuJoCo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,8 GB, por lo que los pesos caben holgadamente en cualquier GPU consumer; el consumo real depende del tamaño del transformer ACT y de las dos cámaras de entrada, que no se detallan.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; para inferencia es probable que baste con una GPU consumer, pero no hay datos que lo confirmen.
- Cabida en GPU consumer: no confirmado; por el tamaño del repositorio (0,8 GB) es esperable que sí, aunque no se especifica.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas) y el script `posco_act_task_train.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT es la arquitectura base de políticas de imitación en LeRobot, pero no se han publicado en esta ficha datos de otros checkpoints de la misma escalera de datos ni de políticas alternativas con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos distintos de la saggar cuadrada.
- Entrenado en un entorno real2sim concreto (POSCO v7, pantalla derecha como muro, saggar de 400 g); el rendimiento fuera de ese entorno no está garantizado.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, tasas de alucinación (no aplica en sentido lingüístico) ni métricas de éxito en el entorno real.
- No hay datos de evaluación publicados, por lo que no se puede verificar la calidad de la política más allá de la descripción del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Depende de la versión de LeRobot 0.4.4 y de las estadísticas de normalización incluidas en el checkpoint; cambios de versión pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s46-80k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
