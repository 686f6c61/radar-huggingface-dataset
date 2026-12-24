# learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d1-m45-square-joint27-s44-80k` es una política robótica de una sola tarea entrenada con ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4, publicada por el usuario `learner1119`. Resuelve una tarea concreta de manipulación: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha, dentro de un modelo de simulación real2sim en MuJoCo. El interés del repositorio no radica en ser un modelo de lenguaje, sino en documentar un experimento reproducible de aprendizaje por imitación con planificación de acción por bloques.

El checkpoint corresponde al paso 80.000 de una escalera de datos denominada POSCO v7, con 45 disposiciones reales, entrada de dos cámaras (cabeza y muñeca derecha renderizadas en MuJoCo) y estado/acción de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha, en objetivos absolutos). El repositorio ocupa 1,7 GB y no declara licencia, idiomas ni pipeline de Hugging Face.

Es relevante como referencia técnica para quien trabaje en robótica de manipulación con LeRobot: muestra una receta completa (normalización media/desviación, AdamW a 5e-5, batch 32, imágenes de 192 x 336, semilla 44, entrenamiento en una NVIDIA B200) y el formato exacto de los checkpoints `model.pt` con pesos y estadísticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de acción, chunk de 30 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) en `checkpoint-<step>/model.pt`, con pesos y estadísticas de normalización |

## Arquitectura y entrenamiento

El modelo implementa ACT, un transformer de troceado de acciones que predice un bloque de 30 acciones futuras en lugar de una acción individual, lo que reduce el error de acumulación en tareas de manipulación. La entrada combina dos cámaras (cabeza y muñeca derecha, renderizadas con MuJoCo a 192 x 336 píxeles) con el estado articular de 27 articulaciones del brazo y la mano derechos; la salida son objetivos absolutos de articulación para esas mismas 27 articulaciones. Los datos se normalizan con media y desviación estándar.

El conjunto de entrenamiento `posco_r2s_v7_d1_m45_square_joint27` combina la ruta D0 re-temporizada según el progreso de la demo de teleoperación más cercana (se eliminan las paradas cerca del agarre y la mano se cierra en movimiento), 45 disposiciones reales que todas las siete variantes de la escalera conservaron, y un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch 32, semilla 44, 80.000 pasos con checkpoint cada 10.000, sobre una única NVIDIA B200; el script citado es `posco_act_task_train.py`. No se informa del número de tokens, del volumen de episodios ni de si hubo etapas de refuerzo o preferencia.

## Capacidades

- Ejecución de una única tarea de manipulación: llevar el saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Predicción de bloques de 30 acciones en objetivos articulares absolutos (27 articulaciones: 7 de brazo, 20 de mano).
- Fusión de dos vistas de cámara (cabeza y muñeca derecha) con estado propioceptivo.
- Control de cierre de la mano sincronizado con el movimiento de aproximación.
- Operación en el entorno simulado real2sim de MuJoCo con colisiones configuradas (pantalla derecha como muro, saggar de 400 g).
- No dispone de generación de texto, razonamiento lingüístico, código, visión generalista, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de aprendizaje por imitación: cargar `checkpoint-80000/model.pt` en LeRobot 0.4.4 y evaluar la política sobre el entorno MuJoCo real2sim con el saggar de 400 g para comparar curvas de éxito frente a checkpoints intermedios cada 10.000 pasos.
- Estudio de escaleras de datos: comparar la ruta D1 (re-temporizada según la demo más cercana) con D0 y con las demás variantes de la escalera POSCO v7 sobre las mismas 45 disposiciones, aislando el efecto de eliminar paradas cerca del agarre.
- Análisis de chunking de acciones: medir cómo el horizonte de 30 acciones afecta al error de seguimiento y a la estabilidad del cierre de la mano en movimiento, usando la normalización media/desviación registrada en el checkpoint.
- Validación de real2sim: verificar que la política entrenada sobre renders de MuJoCo (head + right wrist) transfiere al montaje físico con brazo y mano derechos, y detectar discrepancias en la colisión de la pantalla o en la masa del saggar.
- Base para ajuste fino en tareas adyacentes: reutilizar los pesos como inicialización en nuevas tareas de una sola mano con la misma interfaz de 27 articulaciones y dos cámaras, cambiando únicamente el conjunto de demostraciones.
- Auditoría de reproducibilidad: reconstruir el entrenamiento con la semilla 44, AdamW 5e-5, batch 32 e imágenes 192 x 336 para confirmar que los resultados publicados son repetibles en hardware equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repositorio pesa 1,7 GB, pero incluye varios checkpoints, por lo que el peso de un único `model.pt` es menor y no se detalla.
- Entrenamiento documentado: una NVIDIA B200, 80.000 pasos, batch 32, imágenes de 192 x 336.
- GPU recomendadas para inferencia: no disponibles; por el tamaño de entrada (dos cámaras a 192 x 336) y el número de articulaciones, es plausible su ejecución en GPU de gama media, pero no hay datos publicados que lo confirmen.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 con el formato `checkpoint-<step>/model.pt` y el script `posco_act_task_train.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de acción).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / horizonte | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| act-posco-r2s-v7-d1-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | no disponible | Hugging Face, 0 descargas, 1 like |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | no disponible | no disponible | según repositorio | no disponible en la información proporcionada |
| Otras variantes de la escalera POSCO v7 (D0, etc.) | ACT | no disponible | no disponible | no disponible | no disponible | citadas en la model card, sin enlaces |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Política de una sola tarea y un solo objeto (saggar cuadrado de 400 g) con una sola configuración de brazo y mano derechos: no generaliza a otras tareas sin reentrenamiento.
- Entrenada sobre renders de MuJoCo (real2sim): el rendimiento en el montaje físico no está documentado y puede degradarse por diferencias de iluminación, calibración de cámaras, fricción o masa.
- Sin licencia declarada: no se especifican condiciones de uso comercial, redistribución ni atribución; debe tratarse como uso no autorizado hasta que el autor aclare los términos.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de evaluación que permitan valorar la calidad del checkpoint de 80.000 pasos frente a los intermedios.
- El repositorio de 1,7 GB contiene checkpoints cada 10.000 pasos, lo que complica saber qué archivo corresponde a qué evaluación sin documentación adicional.
- Sin información sobre parámetros, cuantización ni requisitos de VRAM: la planificación de despliegue exige inspeccionar el `model.pt` directamente.
- Dependencia de LeRobot 0.4.4 y de la interfaz exacta de 27 articulaciones absolutas y dos cámaras: cualquier cambio de versión o de convención de ejes puede invalidar el checkpoint.
- Sin pipeline declarado en Hugging Face: no hay una API estándar de inferencia asociada al repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s44-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
