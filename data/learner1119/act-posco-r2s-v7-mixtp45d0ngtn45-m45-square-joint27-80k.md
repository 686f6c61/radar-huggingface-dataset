# learner1119/act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-80k` es una política de imitación de una sola tarea entrenada con la arquitectura ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4, publicada por el usuario learner1119. La tarea consiste en manipular un saggar cuadrado (un recipiente cerámico empleado en procesos industriales) llevando el brazo y la mano derechos hasta la bandeja derecha en un entorno MuJoCo de tipo real2sim, con un muro de colisión que representa la pantalla derecha.

El modelo se entrenó sobre un conjunto sintético y de teleoperación de 90 episodios (45 de replay de teleoperación humana en el modelo MuJoCo v7 y 45 de generación por MP + GRP con rutas gaussianas y etiquetas de retorno), todos correspondientes a los mismos 45 layouts reales. La entrada son imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) de 192 x 336 píxeles, y la salida son objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha).

Su relevancia es acotada pero concreta: sirve como referencia reproducible para comparar políticas entrenadas con datos de teleoperación frente a datos aumentados/generados, y demuestra el flujo completo ACT + LeRobot sobre un caso industrial (POSCO) con una sola GPU NVIDIA B200 durante 80.000 pasos. No es un modelo de lenguaje ni tiene capacidades de texto, visión general o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada multimodal imagen + estado articular, sin texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (checkpoint-<step>/model.pt, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un trozo (chunk) de 30 acciones futuras a partir de las observaciones actuales, con normalización media/desviación estándar de las entradas y salidas. La observación combina dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336 y el estado articular de 27 dimensiones; la acción es el objetivo articular absoluto de esas mismas 27 articulaciones (7 del brazo derecho y 20 de la mano derecha).

El entrenamiento se realizó con AdamW, tasa de aprendizaje 5e-5, batch de 32, semilla 42 y 80.000 pasos en una única NVIDIA B200, guardando un checkpoint cada 10.000 pasos. El conjunto de datos, `posco_r2s_v7_mixtp45d0ngtn45_m45_square_joint27`, mezcla 45 episodios de replay de teleoperación humana sobre el modelo real2sim v7 con 45 episodios generados mediante MP + GRP (D0N más una trayectoria gaussiana aleatoria, con tiempos de fase escalados por layout y excursiones con etiqueta de retorno). Todos los conjuntos comparten los mismos 45 layouts reales. No se registra uso de RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de chunks de 30 acciones articulares absolutas para el brazo y la mano derechos (27 dimensiones).
- Política de una sola tarea: llevar el saggar cuadrado a la bandeja derecha en el entorno MuJoCo real2sim v7.
- Fusión de dos vistas de cámara renderizadas (cabeza y muñeca derecha) con el estado articular.
- Ejecución condicionada por layout (los 45 layouts del conjunto de datos).
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso en el sentido de LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de audio.

## Casos de uso

- Investigación en imitación robótica: base reproducible para comparar políticas entrenadas con teleoperación pura frente a políticas entrenadas con datos aumentados (MP + GRP) sobre los mismos 45 layouts.
- Validación de pipelines real2sim: permite evaluar en MuJoCo, con el muro de colisión de la pantalla derecha y un saggar de 400 g, si una política ACT generaliza entre layouts antes de trasladarla a hardware real.
- Manipulación de precisión con mano diestra: la salida de 20 articulaciones de mano derecha y 7 de brazo permite estudiar agarres y colocaciones de saggar cuadrado en una bandeja, un caso típico de automatización industrial.
- Benchmark interno de ACT en LeRobot 0.4.4: sirve como referencia de configuración (chunk 30, AdamW 5e-5, batch 32, imágenes 192 x 336) para equipos que entrenan políticas propias con la misma librería.
- Estudio de escalado de datos sintéticos: los 45 episodios de MP + GRP frente a los 45 de teleoperación permiten analizar el impacto de rutas gaussianas y etiquetas de retorno en la calidad de la política.
- Reproducción de experimentos en una sola GPU: el entrenamiento completo (80.000 pasos en una B200) y los checkpoints cada 10.000 pasos facilitan replicar o reanudar experimentos sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente la configuración de entrenamiento (80.000 pasos, semilla 42, checkpoints cada 10.000) y no reporta tasas de éxito, errores de posición ni comparativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,6 GB, lo que sugiere que el checkpoint cabe con holgura en GPUs de consumo, pero el dato no está confirmado.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos con batch 32; no se documentan requisitos de inferencia.
- GPU de consumo: no confirmado; por el tamaño del repositorio debería ser viable en GPUs consumer, pero no hay información del autor.
- Opciones de despliegue: LeRobot 0.4.4 con los checkpoints `checkpoint-<step>/model.pt` (pesos + estadísticas), evaluables en MuJoCo mediante el script `posco_act_task_train.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política ACT.
- Latencia y throughput: no disponibles.
- Nota adicional: el modelo requiere renderizado MuJoCo de dos cámaras a 192 x 336 y un estado articular de 27 dimensiones como entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-80k | no disponible | chunk de 30 acciones; 27 articulaciones | no disponible | no disponible | Hugging Face (learner1119) |
| Otras políticas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de imitación robótica (p. ej. Diffusion Policy, pi0) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para construir una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Es una política de una sola tarea y un solo escenario (saggar cuadrado hacia la bandeja derecha); no generaliza a otras tareas ni objetos.
- Entrenada exclusivamente sobre los 45 layouts del conjunto de datos; el comportamiento fuera de esas configuraciones no está verificado.
- Las entradas son renderizados de MuJoCo, no imágenes reales; la transferencia a cámaras físicas puede degradarse.
- Depende del modelo real2sim v7, incluido el muro de colisión que representa la pantalla derecha y el peso de saggar de 400 g; cambios en la simulación o en la física pueden invalidar la política.
- Licencia no especificada: no hay autorización explícita para uso comercial ni término de uso definido.
- Sin resultados de benchmarks publicados: no se conoce la tasa de éxito ni la precisión de la colocación.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de predicciones de acción erróneas ante observaciones fuera de distribución.
- Los datos de entrenamiento son mayoritariamente sintéticos o replicados en simulación (45 episodios de replay y 45 generados con MP + GRP), con el sesgo que ello implica.
- Sin información de parámetros totales ni de cuantizaciones; no se puede planificar el despliegue en hardware con precisión.
- No es un modelo de lenguaje: no debe emplearse en tareas de texto, diálogo, código, matemáticas ni visión general.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-80k
- LeRobot: no disponible (referencia en la model card: versión 0.4.4)
- Script de entrenamiento citado: `posco_act_task_train.py` (no disponible como enlace)
- Conjunto de datos citado: `posco_r2s_v7_mixtp45d0ngtn45_m45_square_joint27` (no disponible como enlace)
- Paper, blog, repositorio adicional o demo: no disponibles
