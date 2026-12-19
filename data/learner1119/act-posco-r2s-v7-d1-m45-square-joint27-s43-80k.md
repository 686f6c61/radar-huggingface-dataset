# learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d1-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking Transformer) implementada en LeRobot 0.4.4. El autor, `learner1119`, la entrena para una tarea concreta de manipulación: llevar con el brazo y la mano derechos un "square saggar" (una bandeja cuadrada de 400 g) hasta la bandeja derecha, dentro de un entorno simulado real2sim en MuJoCo.

La política consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y predice objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha), con un horizonte de predicción (*chunk*) de 30 pasos. El modelo se entrenó durante 80.000 pasos con semilla 43 en una NVIDIA B200, con checkpoints cada 10.000 pasos, sobre un conjunto de 45 layouts reales.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de investigación muy específico de robótica (imitation learning) que ilustra el flujo de entrenamiento ACT con LeRobot y un pipeline de datos denominado "POSCO v7 data ladder". El repositorio ocupa 0,6 GB y no presenta descargas ni documentación adicional más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; horizonte de chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, no de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

La arquitectura es ACT (*Action Chunking Transformer*), un transformer de imitación que mapea observaciones visuales y de estado a una secuencia de acciones futuras (*action chunking*) de 30 pasos. La entrada visual son imágenes de 192 x 336 píxeles procedentes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo), y la salida son 27 objetivos articulares absolutos: 7 del brazo derecho y 20 de la mano derecha. El entrenamiento emplea normalización media/desviación típica, optimizador AdamW con tasa de aprendizaje 5e-5 y tamaño de lote 32.

El conjunto de datos, `posco_r2s_v7_d1_m45_square_joint27`, corresponde al nivel D1 de la "POSCO v7 data ladder": una ruta D0 re-temporizada según el progreso de la demo de teleoperación más cercana (eliminando paradas cerca del agarre y cerrando la mano en movimiento), con 45 layouts reales conservados por los siete conjuntos de la escalera. El entorno de simulación es un modelo real2sim en MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. El entrenamiento se ejecutó durante 80.000 pasos con semilla 43, guardando un checkpoint cada 10.000 pasos, en una única NVIDIA B200.

## Capacidades

- Generación de acciones de control robótico para una tarea única: transportar el saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de chunks de 30 pasos de objetivos articulares absolutos (27 dimensiones: 7 del brazo + 20 de la mano).
- Procesamiento de observaciones multimodales visuales: dos cámaras (cabeza y muñeca derecha) a resolución 192 x 336.
- Control de mano articulada de 20 grados de libertad, incluyendo cierre de la mano durante el movimiento.
- Operación en entorno simulado MuJoCo con modelo real2sim (colisiones y peso del objeto modelados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de imitación, no un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas de imitación en simulación: ejecutar los checkpoints en el entorno MuJoCo real2sim para medir la tasa de éxito de la tarea de transporte del saggar y comparar checkpoints (cada 10.000 pasos) para analizar la curva de aprendizaje.
- Investigación en *action chunking*: usar el modelo como referencia reproducible (semilla 43, hiperparámetros documentados) para estudiar el efecto del horizonte de chunk de 30 pasos en tareas de manipulación con brazo y mano articulada.
- Estudio de la "data ladder" POSCO v7: comparar el nivel D1 (re-temporización de la ruta D0) frente a otros niveles para evaluar cómo afecta la re-temporización de demos de teleoperación al rendimiento de ACT.
- Validación de pipelines real2sim: emplear el modelo y su dataset para verificar que un modelo MuJoCo con muro de colisión y objeto de 400 g reproduce fielmente la dinámica de la tarea antes de transferir a hardware real.
- Benchmark interno de entrenamiento en hardware concreto: servir como referencia de tiempo y estabilidad de entrenamiento de ACT en una NVIDIA B200 durante 80.000 pasos con lote 32.
- Docencia y formación en robótica de imitación: ejemplo completo y autocontenido de política ACT con LeRobot 0.4.4, con pesos, estadísticas de normalización y configuración de entrenamiento incluidos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,6 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo, aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio (0,6 GB), pero no se confirma en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT de una sola tarea).

## Limitaciones y advertencias

- Modelo de una sola tarea: solo está entrenado para transportar el saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en hardware real no está documentado y puede degradarse por la brecha sim2real.
- Dependencia de cámaras renderizadas: las observaciones son renders de MuJoCo (cabeza y muñeca derecha); cambios en la configuración de cámaras o iluminación pueden afectar al comportamiento.
- Licencia no disponible: no se especifican términos de uso comercial; debe consultarse con el autor antes de cualquier uso en producción.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni evaluación cuantitativa en la información disponible.
- Repositorio sin descargas y con documentación mínima: la reproducibilidad depende de scripts externos mencionados en la model card (`posco_act_task_train.py`) que no forman parte de la información proporcionada.
- Riesgo de sobreajuste a los 45 layouts del conjunto de datos: no se documenta el rendimiento en layouts no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s43-80k
- LeRobot (framework citado en la model card): no se proporciona enlace en la información disponible
- Paper de ACT: no se proporciona enlace en la información disponible
- Repositorio de código (`posco_act_task_train.py`): no se proporciona enlace en la información disponible
