# learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-s46-80k

## Resumen

`act-posco-r2s-v7-d0n-m45-square-joint27-s46-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) mediante la librería LeRobot 0.4.4. La tarea consiste en manipular un "square saggar" (una bandeja o recipiente cuadrado de 400 g) con el brazo y la mano derechos para colocarlo sobre la bandeja derecha, dentro de un entorno MuJoCo de simulación real2sim con una pared de colisión en la pantalla derecha. El autor es el usuario de Hugging Face `learner1119`.

El modelo pertenece a una escalera de datos ("POSCO v7 data ladder") y se entrenó sobre la variante `posco_r2s_v7_d0n_m45_square_joint27`, que combina 45 layouts reales con una política de movimiento sin esperas (D0N: se eliminan todas las pausas de inicio, cierre y apertura de mano, uniones y final). El espacio de estado y acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos.

Es relevante como ejemplo de política de manipulación entrenada en simulación con MuJoCo real2sim y renderizado de cámaras (cabeza y muñeca derecha), útil para investigar transferencia sim-a-real, chunking de acciones y entrenamiento de políticas con LeRobot. El repositorio ocupa 0,8 GB y contiene checkpoints cada 10.000 pasos hasta 80.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acciones de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo implementa ACT (Action Chunking with Transformers), un transformer que predice un chunk de 30 acciones futuras a partir de observaciones visuales y de estado. La entrada visual proviene de dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha), con resolución de 192 x 336 píxeles. El estado y la acción son vectores `joint27` (7 articulaciones del brazo derecho + 20 de la mano derecha) expresados como objetivos articulares absolutos, normalizados con media y desviación estándar.

El entrenamiento se realizó con AdamW a tasa de aprendizaje 5e-5, batch de 32, semilla 46 y 80.000 pasos, con un checkpoint cada 10.000 pasos, sobre una única NVIDIA B200. El dataset `posco_r2s_v7_d0n_m45_square_joint27` corresponde a la variante D0N (D0 sin ninguna espera: se eliminan las pausas de inicio, cierre y apertura de mano, uniones y final; los ticks en movimiento mantienen la velocidad de D0 y las esperas se pasan a la velocidad de sus vecinos en movimiento, sin retención en el cierre y sin ticks de D1) sobre 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). El entorno MuJoCo real2sim incluye la pantalla derecha como pared de colisión y un saggar de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Generación de acciones de manipulación robótica: predice chunks de 30 acciones articulares absolutas para el brazo y la mano derechos.
- Control de brazo de 7 articulaciones y mano de 20 articulaciones (vector `joint27`).
- Percepción visual desde dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Política de una sola tarea: colocar el square saggar sobre la bandeja derecha.
- Entrenada en simulación real2sim con modelo de colisión (pantalla derecha) y masa del objeto (400 g).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni visión general fuera del dominio de la tarea.

## Casos de uso

- Investigación en transferencia sim-a-real: el modelo sirve como política de referencia entrenada en MuJoCo real2sim para evaluar la brecha entre simulación y robot físico en una tarea de colocación de precisión.
- Evaluación de action chunking: al predecir chunks de 30 acciones, es adecuado para estudiar el efecto del tamaño de chunk y la frecuencia de replanificación en tareas de manipulación.
- Estudio de políticas sin esperas (D0N): permite analizar cómo afecta la eliminación de pausas en el dataset al suavizado y la estabilidad del movimiento del brazo y la mano.
- Benchmark de entrenamiento con LeRobot: útil como caso reproducible de pipeline LeRobot 0.4.4 (normalización mean/std, AdamW, checkpoints cada 10.000 pasos) para comparar configuraciones.
- Análisis de robustez a layouts: al entrenarse sobre 45 layouts reales, permite medir la generalización a disposiciones de objetos no vistas dentro de la misma tarea.
- Docencia y prototipado en robótica: ejemplo compacto (0,8 GB) de política de manipulación con dos cámaras y espacio articular de 27 grados de libertad para prácticas de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,8 GB, por lo que el checkpoint completo cabe holgadamente en GPUs consumer, aunque el consumo real depende del número de parámetros no especificado.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200, pero no se indican requisitos mínimos de inferencia.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del repo (0,8 GB), aunque no se confirma en la model card.
- Opciones de despliegue: no disponible; el formato es `model.pt` de PyTorch con estadísticas de normalización, compatible con el ecosistema LeRobot, pero no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama no aplican a este tipo de política).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Como referencia de categoría, ACT es el algoritmo base de LeRobot para políticas de imitación, pero no se dispone de datos de otros checkpoints de la misma escalera POSCO v7 para comparar parámetros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0n-m45-square-joint27-s46-80k | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Política de una sola tarea: solo está entrenada para colocar el square saggar sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenada en simulación (MuJoCo real2sim): el rendimiento en un robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Depende de las cámaras y del renderizado de MuJoCo (cabeza y muñeca derecha, 192 x 336); cambios en la configuración de cámaras o en la iluminación pueden afectar la política.
- El dataset D0N elimina todas las esperas; esto puede producir movimientos continuos sin pausas que no sean adecuados para tareas que requieran retención o precisión en el cierre.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles: es un modelo de política robótica, no lingüístico.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí existe riesgo de acciones fuera de distribución ante layouts u objetos no vistos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad ni de resultados reproducidos.
- No se documentan parámetros totales, requisitos de hardware de inferencia ni benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-s46-80k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
