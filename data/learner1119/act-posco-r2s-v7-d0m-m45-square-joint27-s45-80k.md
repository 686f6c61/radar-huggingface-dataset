# learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s45-80k

## Resumen

`act-posco-r2s-v7-d0m-m45-square-joint27-s45-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y forma parte de una escalera de datos denominada "POSCO v7": en concreto, la variante `d0m` con 45 layouts reales, modelo real2sim de MuJoCo, cámara de cabeza y cámara de muñeca derecha, y acción en espacio articular de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha).

La tarea modelada es depositar una "square saggar" (bandeja cuadrada de 400 g) en la bandeja derecha con el brazo y la mano derechos. El modelo se entrenó durante 80.000 pasos con semilla 45, guardando un checkpoint cada 10.000 pasos, en una única NVIDIA B200. El repositorio pesa 1,7 GB y contiene los pesos en formato `model.pt` junto con las estadísticas de normalización.

Su relevancia es acotada: no es un modelo de lenguaje, sino un artefacto de investigación para imitación robótica que documenta una ablación de datos (velocidades de movimiento tomadas de D1 con las esperas de D0 y las retenciones de D1 eliminadas). Resulta útil como referencia reproducible de entrenamiento ACT y de construcción de datasets real2sim, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas) |

Datos adicionales del entrenamiento:

| Parametro | Valor |
|---|---|
| Chunk de acción | 30 |
| Normalización | media/desviación estándar |
| Optimizador | AdamW, learning rate 5e-5 |
| Batch size | 32 |
| Resolución de imagen | 192 x 336 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Semilla | 45 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Cámaras | cabeza + muñeca derecha (render MuJoCo) |
| Espacio de estado/acción | joint27 (brazo derecho 7 + mano derecha 20), objetivos articulares absolutos |
| Simulador | MuJoCo (real2sim), pantalla derecha como pared de colisión, saggar de 400 g |

## Arquitectura y entrenamiento

ACT es un transformer con decodificación por chunks: en lugar de predecir una única acción, predice una secuencia de 30 acciones futuras a partir de las observaciones (dos cámaras renderizadas en MuJoCo a 192 x 336 píxeles) y del estado articular actual. La normalización media/desviación estándar se aplica a estados y acciones, y el entrenamiento usa AdamW con learning rate 5e-5 y batch de 32 durante 80.000 pasos en una NVIDIA B200.

El dataset es la variante `posco_r2s_v7_d0m_m45_square_joint27`, que combina 45 layouts reales (los 45 que conservaron las siete series de la escalera) con una modificación temporal: se usan las velocidades de movimiento de D1 sobre las partes móviles de D0, manteniendo las esperas de D0 y eliminando las retenciones de D1. El entorno es un modelo real2sim de MuJoCo con la pantalla derecha modelada como pared de colisión y un saggar de 400 g. No se documenta en la información disponible ningún uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Política de imitación de una sola tarea: depositar el saggar cuadrado en la bandeja derecha con el brazo y la mano derechos.
- Control articular continuo de 27 grados de libertad (7 del brazo + 20 de la mano), con objetivos articulares absolutos.
- Predicción de chunks de 30 acciones, lo que reduce el error de acumulación frente a políticas de acción única.
- Entrada multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Entrenada íntegramente sobre render MuJoCo (real2sim), por lo que su dominio de entrada es visual sintético.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Reproducción de la ablación de datos D0M: el checkpoint permite comparar directamente, frente a los checkpoints D0 y D1 de la misma escalera, el efecto de sustituir velocidades manteniendo esperas y eliminando retenciones.
- Validación de pipelines real2sim: sirve como caso de prueba para verificar que un modelo MuJoCo con pared de colisión en la pantalla derecha reproduce la dinámica del saggar de 400 g antes de transferir a hardware real.
- Benchmark de políticas ACT: con 80.000 pasos y checkpoints cada 10.000, permite trazar curvas de aprendizaje y elegir el punto de parada óptimo para la tarea de manipulación.
- Base para fine-tuning en tareas de manipulación bimanual o de una sola mano: el espacio joint27 (7+20) es reutilizable para otras tareas de brazo y mano diestra con la misma configuración de cámaras.
- Estudio de sensibilidad a la resolución de entrada: al estar fijada en 192 x 336, sirve de referencia para medir el impacto de reducir resolución en el coste de inferencia en robot real.
- Docencia e investigación en imitation learning: ejemplo completo y reproducible de configuración LeRobot 0.4.4 con normalización, chunking y registro de checkpoints.
- Evaluación de robustez a variaciones de layout: los 45 layouts del conjunto permiten medir generalización posicional dentro de la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, errores de posición ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,7 GB, lo que da una cota superior del peso en disco de los pesos y estadísticas.
- GPU de entrenamiento documentada: 1 x NVIDIA B200.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio (1,7 GB) es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: el formato es `model.pt` de LeRobot 0.4.4, por lo que el despliegue natural es mediante LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| act-posco-r2s-v7-d0m-m45-square-joint27-s45-80k | ACT (LeRobot 0.4.4), política robótica | no disponible | no aplica | no disponible | no disponible | Hugging Face, repo de 1,7 GB |
| Checkpoints D0 y D1 de la misma escalera POSCO v7 | ACT (LeRobot 0.4.4) | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |
| Otras políticas de imitación (p. ej. Diffusion Policy, pi0) | Políticas robóticas | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación sin reentrenamiento o fine-tuning.
- Entrenado sobre render MuJoCo (real2sim): el dominio de entrada son imágenes sintéticas a 192 x 336; el gap sim-to-real no está cuantificado en la información disponible.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, matemáticas, visión general ni multilingüismo.
- Licencia no especificada: no se puede determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso productivo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de acciones fuera de distribución ante observaciones no vistas.
- La información sobre parámetros totales, cuantizaciones y latencia no está publicada, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia comunitaria de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s45-80k
- LeRobot (librería referenciada en la model card, versión 0.4.4): no se proporciona URL en la información disponible
- Script de entrenamiento citado (`posco_act_task_train.py`): no se proporciona URL en la información disponible
- Paper de ACT: no se proporciona URL en la información disponible
