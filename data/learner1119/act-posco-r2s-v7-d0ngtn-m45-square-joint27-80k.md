# learner1119/act-posco-r2s-v7-d0ngtn-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0ngtn-m45-square-joint27-80k` es un checkpoint de política robótica de una sola tarea entrenado con ACT (Action Chunking with Transformers) sobre el stack LeRobot 0.4.4. El modelo aprende a manipular un saggar cuadrado (400 g) con el brazo y la mano derechos para depositarlo sobre la bandeja derecha, en un entorno MuJoCo de real2sim derivado de datos POSCO v7. El autor es `learner1119` y el repositorio ocupa 1,2 GB, con pesos y estadísticas de normalización en `checkpoint-<step>/model.pt`.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional multimodal, sino un artefacto de investigación de robótica de imitación, publicado con muy poca documentación (sin licencia, sin idiomas, sin pipeline declarado, 0 descargas). Resulta útil para quien quiera reproducir o inspeccionar un pipeline ACT con observaciones de cámara de cabeza y muñeca derecha, estado/acción de 27 articulaciones y entrenamiento de 80.000 pasos en una NVIDIA B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un bloque ("chunk") de 30 acciones futuras a partir de observaciones visuales y del estado propioceptivo. En esta configuración las observaciones son dos cámaras renderizadas en MuJoCo (cabeza + muñeca derecha) a resolución 192 x 336, y el espacio de estado/acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos. La normalización de entradas y salidas es media/desviación estándar.

El entrenamiento se realizó con el script `posco_act_task_train.py`, optimizador AdamW con tasa 5e-5, batch de 32, semilla 42 y 80.000 pasos con un checkpoint cada 10.000, sobre una NVIDIA B200. El conjunto de datos `posco_r2s_v7_d0ngtn_m45_square_joint27` combina D0NGT con las etiquetas de excursión y retorno de D0NGN, y contiene 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). El modelo real2sim de MuJoCo incluye la pantalla derecha como muro de colisión y un saggar de 400 g.

## Capacidades

- Generación de trayectorias de acción en espacio articular para una única tarea: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Predicción de chunks de 30 acciones (action chunking), lo que reduce el error de acumulación en control de frecuencia baja.
- Fusión de observaciones visuales de dos cámaras (cabeza y muñeca derecha) con estado propioceptivo de 27 articulaciones.
- Control de mano dextra de 20 articulaciones junto con brazo de 7 articulaciones, en objetivos articulares absolutos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión generalista, audio ni ninguna capacidad fuera de la política de imitación entrenada.

## Casos de uso

- Reproducción de experimentos de imitación en robótica: cargar `checkpoint-<step>/model.pt` en LeRobot 0.4.4 y evaluar la política sobre el entorno MuJoCo real2sim con la pantalla derecha como muro de colisión.
- Estudio de escaleras de datos ("data ladder"): el checkpoint corresponde a un nivel concreto (45 layouts, 80.000 pasos) y sirve para comparar curvas de éxito frente a otros niveles de la escalera POSCO v7.
- Investigación en real2sim: permite analizar cómo se transfiere una política entrenada con renders de MuJoCo a un montaje físico con saggar de 400 g.
- Evaluación de action chunking: con chunk de 30 y control articular absoluto, es un caso de estudio para medir latencia, suavidad y deriva en tareas de pick-and-place.
- Control de manipulación bimanual parcial (brazo + mano derecha): útil para validar espacios de acción `joint27` en manos de 20 grados de libertad.
- Docencia y formación en robótica de imitación: ejemplo compacto (1,2 GB de repo) de un pipeline completo ACT con dos cámaras, normalización media/std y checkpoints periódicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 1,2 GB y contiene múltiples checkpoints (`checkpoint-<step>/model.pt`), por lo que un único checkpoint ocupa una fracción de ese tamaño. El modelo se entrenó en una NVIDIA B200, lo que indica que el entrenamiento completo no cabe en GPU de consumo.
- GPU recomendadas: no disponible. El autor solo documenta entrenamiento en NVIDIA B200.
- Cabe en GPU de consumo: no disponible; no se especifica el tamaño de un checkpoint individual ni el pico de memoria de inferencia.
- Opciones de despliegue: LeRobot 0.4.4 con el script `posco_act_task_train.py` y el entorno MuJoCo real2sim. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política ACT).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngtn-m45-square-joint27-80k | no disponible | chunk de 30 acciones | no disponible | no disponible | Hugging Face, 0 descargas, 1 like |
| Otros checkpoints ACT de la misma escalera POSCO v7 | no disponible | chunk de 30 acciones | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas ACT genéricas de LeRobot | no disponible | chunk configurable | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a objetos, trayectorias ni entornos distintos del saggar cuadrado de 400 g sobre la bandeja derecha.
- Entrenado en simulación (renders de MuJoCo real2sim): el rendimiento en el robot físico no está documentado y puede degradarse por diferencias de dinámica, fricción o calibración.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue.
- Documentación mínima: sin pipeline, sin idiomas, sin métricas de éxito, sin tamaño de checkpoint individual y sin instrucciones de inferencia más allá de la mención al script de entrenamiento.
- Riesgo de sobreajuste a los 45 layouts concretos del conjunto de datos; el comportamiento fuera de esa distribución no está evaluado.
- Dependencia de la versión LeRobot 0.4.4 y del formato `model.pt` con estadísticas embebidas; cambios de versión pueden romper la carga.
- Repositorio con 0 descargas y 1 like: no hay evidencia comunitaria de validación ni de reproducibilidad independiente.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngtn-m45-square-joint27-80k
- LeRobot (stack utilizado, versión 0.4.4): no disponible en la información proporcionada
- Paper de ACT (Action Chunking with Transformers): no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace en la información proporcionada
