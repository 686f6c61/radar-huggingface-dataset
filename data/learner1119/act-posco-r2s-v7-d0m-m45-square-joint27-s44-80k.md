# learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0m-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con ACT (Action Chunking Transformer, implementado en LeRobot 0.4.4) por el usuario `learner1119`. La tarea es manipular un "square saggar" (bandeja cuadrada) con el brazo y la mano derechos para depositarlo sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo ("real2sim") con una pantalla derecha modelada como muro de colisión.

El modelo no es un LLM ni un modelo de lenguaje: es una política de imitación visuomotora que consume imágenes de dos cámaras (cabeza y muñeca derecha) y el estado articular, y emite objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). Pertenece a una "escalera de datos" POSCO v7 (D0M) con 45 layouts reales, y se entrenó durante 80.000 pasos con semilla 44 en una única NVIDIA B200, generando checkpoints cada 10.000 pasos.

Su relevancia es acotada: se trata de un experimento reproducible de política robótica en simulación, útil para estudiar el efecto de variaciones en los datos de entrenamiento (velocidades, tiempos de espera, layouts) sobre el rendimiento de ACT, no un modelo de propósito general. No hay pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |
| Entrada | imágenes de 2 cámaras (cabeza + muñeca derecha), 192 x 336 px; estado articular de 27 dimensiones |
| Salida | objetivos articulares absolutos de 27 dimensiones (brazo derecho 7 + mano derecha 20) |
| Chunk de acción | 30 pasos |
| Normalización | media/desviación estándar |
| Entrenamiento | AdamW, lr 5e-5, batch 32, 80.000 pasos, semilla 44 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de imitación basada en transformer que predice un bloque ("chunk") de 30 acciones futuras a partir de la observación visual y propioceptiva actual, lo que reduce el error de acumulación típico de políticas paso a paso. En esta configuración, el modelo recibe dos vistas renderizadas en MuJoCo (cabeza y muñeca derecha) a 192 x 336 píxeles y el estado articular de 27 grados de libertad, y devuelve objetivos articulares absolutos.

El conjunto de datos es `posco_r2s_v7_d0m_m45_square_joint27`, dentro de la "escalera" POSCO v7. La variante D0M corresponde a D0 con la velocidad de movimiento de D1 (las partes móviles de D0 con el timing de D1, manteniendo las esperas de D0 y eliminando las pausas de D1), sobre 45 layouts reales (los 45 que conservaron las siete variantes de la escalera). El entorno es un modelo real2sim en MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. El entrenamiento usó AdamW con tasa 5e-5, batch 32, normalización media/desviación estándar, 80.000 pasos y checkpoints cada 10.000 pasos, con semilla 44. El script de entrenamiento referenciado es `posco_act_task_train.py`.

## Capacidades

- Política visuomotora de una sola tarea: llevar el saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Control articular de 27 grados de libertad (brazo derecho de 7 + mano derecha de 20) mediante objetivos absolutos.
- Predicción de chunks de 30 acciones, lo que permite ejecución con recesos y suavizado temporal.
- Fusión de dos vistas de cámara (cabeza y muñeca) con el estado propioceptivo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Investigación en imitación robótica: comparar el efecto de la variante de datos D0M frente a D0 y D1 en la misma tarea, manteniendo fija la arquitectura ACT y la semilla 44.
- Evaluación de checkpoints intermedios: los checkpoints cada 10.000 pasos permiten trazar curvas de éxito y sobreajuste a lo largo de las 80.000 iteraciones.
- Validación de un pipeline real2sim: el modelo sirve para comprobar la coherencia entre el entorno MuJoCo (con la pantalla como muro y el saggar de 400 g) y las políticas entrenadas en él.
- Reproducción de experimentos: el repositorio de 1,7 GB contiene pesos y estadísticas de normalización, de modo que un tercero puede reejecutar la política con LeRobot 0.4.4 y el script de entrenamiento.
- Estudio de generalización a layouts: al haberse entrenado sobre 45 layouts reales, permite medir la degradación al evaluar sobre layouts no vistos.
- Línea base para políticas de manipulación de una mano: útil como referencia frente a políticas más recientes (por ejemplo, difusión o flow matching) en la misma tarea y conjunto de datos.
- Análisis de sensibilidad a la velocidad de ejecución: al combinar velocidades de D1 con esperas de D0, permite estudiar cómo afecta el timing de las trayectorias al éxito de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, errores de posición ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 1,7 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo, pero no se confirma el tamaño exacto de los pesos.
- GPU de entrenamiento declarada: 1 x NVIDIA B200.
- GPU recomendadas para inferencia: no disponible. Por el tamaño del repositorio, es plausible que quepa en RTX 3090, RTX 4090 o GPUs de gama media, pero es una estimación no verificada.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.
- Entorno de ejecución: requiere un simulador MuJoCo con el modelo real2sim descrito (pantalla derecha como muro, saggar de 400 g) y las dos cámaras renderizadas a 192 x 336.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0m-m45-square-joint27-s44-80k | Política ACT (LeRobot 0.4.4) | no disponible | chunk 30 | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras variantes POSCO v7 (D0, D1, etc.) | Políticas ACT sobre la misma escalera de datos | no disponible | chunk 30 | no disponible | no disponible en la información proporcionada |
| Políticas de imitación alternativas (difusión, flow matching) | Políticas visuomotoras | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno simulado: no generaliza a otras tareas, objetos ni robots fuera del setup descrito.
- Entrenado exclusivamente en MuJoCo (real2sim); el salto a un robot físico no está validado en la información disponible.
- Depende de las dos cámaras renderizadas (cabeza y muñeca derecha) a 192 x 336 y del estado articular de 27 dimensiones; cualquier cambio en la configuración de sensores invalida la política.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin pipeline, idiomas ni métricas publicadas; no hay evidencia de tasa de éxito ni de robustez ante perturbaciones.
- El nombre del repositorio y la model card están en inglés y describen un experimento interno; la documentación es mínima y no incluye instrucciones de evaluación.
- Riesgo de sobreajuste a los 45 layouts de entrenamiento; el comportamiento en layouts nuevos no está caracterizado.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni desplegarse en pipelines de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s44-80k
- LeRobot 0.4.4: no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible en la información proporcionada
- Paper de ACT: no disponible en la información proporcionada
