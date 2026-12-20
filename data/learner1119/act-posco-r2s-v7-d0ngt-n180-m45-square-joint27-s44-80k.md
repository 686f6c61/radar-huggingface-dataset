# learner1119/act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-s44-80k` es un modelo de política robótica (imitation learning) desarrollado por el usuario `learner1119` y publicado en Hugging Face. Se trata de una implementación de ACT (Action Chunking Transformer) entrenada con la librería LeRobot 0.4.4 para una única tarea: manipular un saggar cuadrado (bandeja refractaria) con el brazo y la mano derechos hasta depositarlo en la bandeja derecha, en un entorno MuJoCo de real2sim.

No es un modelo de lenguaje: es un checkpoint de política de control que mapea observaciones (dos cámaras: cabeza y muñeca derecha, renderizadas en MuJoCo) a acciones de articulación (27 dimensiones: 7 del brazo derecho + 20 de la mano derecha, en targets absolutos). El entrenamiento se realizó sobre 180 demostraciones (45 layouts reales × 4 trayectorias GRP) durante 80.000 pasos en una NVIDIA B200, con un tamaño de repositorio de 0,8 GB.

Es relevante en el contexto de robótica de manipulación y sim2real: muestra un pipeline completo de entrenamiento de políticas ACT con datos sintéticos de MuJoCo, normalización mean/std, chunk de 30 acciones y checkpoints cada 10.000 pasos, reproducible mediante el script `posco_act_task_train.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de 30 acciones) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint con pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer de imitación que predice chunks de 30 acciones a partir de observaciones visuales y de estado. La entrada visual son dos cámaras renderizadas en MuJoCo: cabeza y muñeca derecha, con resolución de 192 × 336 píxeles. El estado y la acción son de 27 dimensiones (`joint27`), correspondientes a 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como targets absolutos de articulación. Se aplica normalización mean/std sobre las entradas y salidas.

El entrenamiento se realizó sobre el dataset `posco_r2s_v7_d0ngt_n180_m45_square_joint27`, compuesto por 180 demostraciones: D0NGT con 4 trayectorias GRP por layout (D0NGT más 3 trayectorias adicionales con los mismos tiempos de fase) sobre 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). El entorno de simulación es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. La configuración de entrenamiento es AdamW con learning rate 5e-5, batch 32, semilla 44, 80.000 pasos con checkpoint cada 10.000, ejecutado en una NVIDIA B200.

## Capacidades

- Control robótico de manipulación de un solo brazo (brazo derecho) con mano diestra de 20 articulaciones.
- Ejecución de una tarea única y específica: trasladar un saggar cuadrado a la bandeja derecha.
- Política de imitación con chunking de acciones (30 pasos por predicción), lo que reduce el error de acumulación a corto plazo.
- Entrada multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Salida de 27 targets absolutos de articulación por paso de control.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el checkpoint permite reproducir la tarea del saggar en MuJoCo y medir tasa de éxito por layout, útil para validar pipelines de entrenamiento ACT antes de pasar a hardware real.
- Sim2real transfer de manipulación diestra: al entrenarse con un modelo real2sim de MuJoCo (pantalla como muro de colisión, saggar de 400 g), sirve como punto de partida para fine-tuning con datos reales de un brazo derecho de 7 ejes y mano de 20.
- Benchmark interno de escaleras de datos: el nombre del checkpoint codifica la variante de la escalera de datos (`v7`, `d0ngt`, `n180`, `m45`, `s44`, `80k`), por lo que es adecuado para comparar configuraciones de dataset y semilla en experimentos controlados.
- Generación de trayectorias sintéticas de referencia: las predicciones del modelo pueden usarse como demostraciones sintéticas para aumentar datasets de entrenamiento en tareas de pick-and-place con objetos de geometría similar.
- Investigación en chunking de acciones: el chunk de 30 acciones y la normalización mean/std permiten estudiar el efecto del horizonte de predicción en estabilidad y precisión de la política.
- Integración en pipelines de LeRobot: al ser un checkpoint LeRobot 0.4.4 con `model.pt` que incluye pesos y estadísticas, se puede cargar directamente en los scripts de evaluación y despliegue de LeRobot para pruebas de política en bucle cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB, por lo que el checkpoint cabe holgadamente en GPUs consumer (por debajo de 4 GB en precisión de entrenamiento).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: carga mediante LeRobot 0.4.4 (`model.pt` con pesos y estadísticas) y ejecución en MuJoCo para evaluación; no se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, ACT (Action Chunking Transformer) de LeRobot es la arquitectura base; no se dispone de métricas de este checkpoint frente a otras políticas (p. ej. Diffusion Policy o VQ-BeT) en la información suministrada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-s44-80k | no disponible | no aplica (chunk 30) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea única: solo ejecuta la tarea del saggar cuadrado con el brazo y la mano derechos; no generaliza a otras tareas, objetos ni brazos.
- Entrenado íntegramente en simulación (MuJoCo real2sim): el rendimiento en hardware real no está validado y puede degradarse por diferencias de dinámica, fricción y percepción.
- Dependencia de las cámaras renderizadas (cabeza y muñeca derecha a 192 × 336): cambios de calibración, resolución o iluminación en el mundo real pueden afectar la política.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones fuera de distribución ante estados no vistos.
- Sin métricas publicadas de tasa de éxito, latencia ni robustez; el checkpoint tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.
- El nombre del checkpoint codifica hiperparámetros (semilla 44, 80.000 pasos, 180 demostraciones, 45 layouts); cambios en el dataset o en la escalera de datos invalidan la comparación directa.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-s44-80k
- LeRobot (librería base, versión 0.4.4): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible.
- Paper de ACT (Action Chunking Transformer): no se proporciona enlace en la información disponible.
