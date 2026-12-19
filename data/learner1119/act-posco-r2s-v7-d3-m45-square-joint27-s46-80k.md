# learner1119/act-posco-r2s-v7-d3-m45-square-joint27-s46-80k

## Resumen

`act-posco-r2s-v7-d3-m45-square-joint27-s46-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking Transformer) sobre LeRobot 0.4.4. La tarea consiste en manipular una pieza denominada saggar (una bandeja cuadrada de 400 g) con el brazo y la mano derechos para depositarla sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo con un modelo real2sim que incluye una pantalla derecha como muro de colisión.

El modelo pertenece al autor `learner1119` y forma parte de una escalera de datos denominada POSCO v7 (data ladder), concretamente el conjunto `posco_r2s_v7_d3_m45_square_joint27`. La variante D3 añade a D2 una desviación aleatoria suave cuya desviación estándar sigue a la de la teleoperación en función de la distancia al punto de agarre (solo posición), y emplea 45 layouts reales de los 45 que conservaron los siete conjuntos de la escalera. El estado y la acción se representan como `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha) con objetivos articulares absolutos.

Es relevante como ejemplo de entrenamiento de políticas de manipulación en simulación con datos real2sim y como referencia reproducible de la familia ACT en LeRobot: el repositorio ocupa 0,8 GB y contiene checkpoints cada 10.000 pasos hasta 80.000 pasos, entrenados con una única NVIDIA B200 y semilla 46.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de chunking con `chunk 30`; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

Otras especificaciones relevantes de la model card:

| Parametro | Valor |
|---|---|
| Tarea | una sola tarea: saggar cuadrado con brazo y mano derechos sobre la bandeja derecha |
| Conjunto de datos | `posco_r2s_v7_d3_m45_square_joint27` |
| Entrada de estado/acción | `joint27` = brazo derecho 7 + mano derecha 20, objetivos articulares absolutos |
| Cámaras | cabeza + muñeca derecha (render de MuJoCo) |
| Resolución de imagen | 192 x 336 |
| Chunk de acción | 30 |
| Normalización | media/desviación estándar |
| Optimizador | AdamW, learning rate 5e-5 |
| Batch size | 32 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Semilla | 46 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Simulador | MuJoCo (modelo real2sim, pantalla derecha como muro de colisión, saggar de 400 g) |
| Script de entrenamiento | `posco_act_task_train.py` |

## Arquitectura y entrenamiento

El modelo usa ACT (Action Chunking Transformer), una arquitectura de política basada en transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de composición y mejora la estabilidad en tareas de manipulación de precisión. La entrada combina observaciones de estado (`joint27`, objetivos articulares absolutos) con dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336, normalizadas con media y desviación estándar.

El entrenamiento se realizó durante 80.000 pasos con AdamW (learning rate 5e-5), batch 32 y semilla 46, guardando un checkpoint cada 10.000 pasos. Los datos provienen de la escalera POSCO v7: la variante D3 parte de D2 y añade una desviación aleatoria suave cuya desviación estándar sigue a la de la teleoperación en función de la distancia al punto de agarre (solo en posición), sobre 45 layouts reales. El entorno es un modelo real2sim de MuJoCo con la pantalla derecha modelada como muro de colisión y un saggar de 400 g. No se dispone de información sobre número de tokens, composición del dataset ni uso de RLHF o DPO (no aplica a este tipo de política).

## Capacidades

- Política de manipulación robótica de una sola tarea: agarrar un saggar cuadrado con el brazo y la mano derechos y colocarlo sobre la bandeja derecha.
- Control articular absoluto de 27 grados de libertad (7 del brazo derecho + 20 de la mano derecha).
- Predicción de chunks de acción de longitud 30, lo que permite ejecutar secuencias de movimiento coherentes.
- Fusión de observaciones visuales de dos cámaras (cabeza y muñeca derecha) con el estado articular.
- Entrenamiento en simulación real2sim (MuJoCo) con condiciones de colisión realistas (pantalla derecha como muro, saggar de 400 g).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como referencia reproducible de ACT sobre LeRobot 0.4.4 para comparar variantes de la escalera de datos POSCO v7 (D1, D2, D3) y medir el efecto de la augmentación con desviación aleatoria en la tasa de éxito.
- Evaluación de políticas en simulación MuJoCo: permite ejecutar rollouts de la tarea saggar/bandeja en el modelo real2sim y analizar fallos de agarre o colisión con la pantalla derecha.
- Desarrollo de pipelines de manipulación con LeRobot: el checkpoint `model.pt` (pesos y estadísticas de normalización) se integra directamente en el flujo de entrenamiento e inferencia de LeRobot 0.4.4 para reproducir el entrenamiento con `posco_act_task_train.py`.
- Estudio de la transferencia sim-a-real: al estar entrenado sobre un modelo real2sim con masa y colisiones específicas (saggar de 400 g, muro de pantalla), es útil para analizar la brecha entre simulación y realidad en tareas de colocación de precisión.
- Benchmark interno de hardware: con 80.000 pasos y checkpoints cada 10.000, permite medir throughput y coste de entrenamiento de ACT en una NVIDIA B200 y extrapolar a otras GPU.
- Generación de datos sintéticos y aumento de datasets: la variante D3 documenta una receta concreta de augmentación (desviación aleatoria dependiente de la distancia al agarre) que puede reutilizarse para aumentar datasets de teleoperación en otras tareas de manipulación.
- Docencia y formación en robótica: ejemplo completo y autocontenido de entrenamiento de una política de una sola tarea con observaciones multimodales (estado + dos cámaras) y chunking de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB, lo que incluye los checkpoints cada 10.000 pasos; el tamaño de un único checkpoint no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única NVIDIA B200; no se especifican requisitos mínimos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El formato es PyTorch (`model.pt`) y el entorno de referencia es LeRobot 0.4.4 con MuJoCo para la simulación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. Como referencia de categoría, este modelo pertenece a la familia de políticas ACT de LeRobot, pero no se han proporcionado datos de otros modelos comparables (parámetros, contexto, rendimiento, licencia ni disponibilidad).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d3-m45-square-joint27-s46-80k | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas ACT / LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta la tarea saggar cuadrado con brazo y mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en un robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Repositorio sin descargas ni likes y sin licencia declarada: no hay evidencia pública de validación por terceros ni de uso en producción.
- No se especifican idiomas, licencia ni pipeline en los metadatos de Hugging Face, lo que impide confirmar condiciones de uso comercial.
- Dependencia de la configuración exacta de observación (dos cámaras a 192 x 336, estado `joint27` con objetivos articulares absolutos); cambios en cámaras, resolución o representación de acciones invalidan el modelo.
- El conjunto de datos se limita a 45 layouts reales; la cobertura de variaciones de posición y orientación del saggar es acotada.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución; al ser una política de control, el riesgo principal es el fallo físico (agarre fallido, colisión con la pantalla derecha) más que la alucinación.
- Los checkpoints intermedios cada 10.000 pasos pueden tener comportamientos distintos; no se documenta cuál es el recomendado para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d3-m45-square-joint27-s46-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
