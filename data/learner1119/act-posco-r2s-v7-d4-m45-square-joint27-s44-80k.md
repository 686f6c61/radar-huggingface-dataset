# learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d4-m45-square-joint27-s44-80k` es una política de imitación de una sola tarea entrenada con ACT (Action Chunking Transformer) sobre el stack LeRobot 0.4.4, publicada por el usuario `learner1119`. La tarea consiste en coger un saggar cuadrado (una bandeja refractaria de 400 g) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo que replica una celda de trabajo de POSCO.

El modelo no es un modelo de lenguaje: es un policy checkpoint que mapea observaciones (imágenes de cámara de cabeza y de muñeca derecha, más estado articular) a objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 80.000 pasos con semilla 44 en una NVIDIA B200, con checkpoints cada 10.000 pasos, y el repositorio ocupa 1,4 GB.

Su relevancia es acotada: sirve como artefacto reproducible de un experimento concreto de robótica de manipulación (escalera de datos `posco_r2s_v7_d4_m45`), no como modelo de propósito general. La model card no documenta licencia, idiomas ni pipeline, y el repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), implementación de LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF/safetensors documentadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (weights + stats de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder para imitación robótica que predice un *chunk* de 30 acciones futuras a partir de la observación actual, lo que reduce el error de acumulación típico de las políticas paso a paso. En esta configuración, la entrada visual combina dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336, y la salida es un vector de 27 objetivos articulares absolutos (7 del brazo derecho y 20 de la mano derecha). La normalización de entradas y salidas es mean/std, con optimizador AdamW, learning rate 5e-5 y batch 32.

El entrenamiento usa el conjunto `posco_r2s_v7_d4_m45_square_joint27`, construido sobre una escalera de datos v7: D4 corresponde a la demo de teleoperación más cercana (leave-one-out) reajustada al nuevo layout y ejecutada, y 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). El modelo `real2sim` de MuJoCo incluye la pantalla derecha como muro de colisión y un saggar de 400 g. Se ejecutaron 80.000 pasos con semilla 44 en una NVIDIA B200, guardando un checkpoint cada 10.000 pasos. El script de entrenamiento referenciado es `posco_act_task_train.py`.

## Capacidades

- Generación de trayectorias de acción para una única tarea: coger un saggar cuadrado con el brazo y la mano derechos y colocarlo sobre la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas (27 dimensiones) a partir de observaciones visuales y de estado.
- Fusión de dos vistas de cámara (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Operación en el simulador MuJoCo con el modelo `real2sim` descrito (muro de colisión en la pantalla derecha, saggar de 400 g).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo generativo de texto.

## Casos de uso

- Evaluación reproducible de políticas de imitación: el checkpoint permite reproducir el experimento D4/M45 de la escalera `posco_r2s_v7` y comparar checkpoints cada 10.000 pasos para estudiar la curva de aprendizaje.
- Simulación de manipulación en MuJoCo: se puede cargar la política en el entorno `real2sim` con el saggar de 400 g y la pantalla derecha como obstáculo para medir tasas de éxito de la tarea de colocación.
- Estudio de escaleras de datos (data ladders): los 45 layouts reales permiten analizar cómo varía el rendimiento al reducir el número de demos o al reajustar la demo leave-one-out.
- Benchmark interno de políticas ACT: sirve como línea base frente a otras variantes de ACT o de políticas de chunking entrenadas sobre el mismo conjunto.
- Análisis de robustez a variaciones de layout: al estar entrenado sobre 45 layouts distintos, permite medir generalización dentro de esa distribución concreta.
- Docencia y prototipado en robótica: ejemplo autocontenido de pipeline LeRobot 0.4.4 con ACT, normalización mean/std y checkpoints periódicos, útil para entender el flujo completo de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio pesa 1,4 GB, lo que incluye pesos y estadísticas de normalización; el tamaño exacto del modelo no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: el checkpoint está en formato `model.pt` para LeRobot 0.4.4, con el script `posco_act_task_train.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no menciona políticas comparables ni resultados frente a otras variantes de ACT o de chunking.

## Limitaciones y advertencias

- Política de una sola tarea: solo cubre la colocación del saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenada en simulación (MuJoCo `real2sim`) con cámaras renderizadas; el salto a hardware real no está validado en la información disponible.
- Depende de un layout concreto (45 layouts reales de la escalera v7) y de la demo leave-one-out D4; el rendimiento fuera de esa distribución es desconocido.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas de éxito, latencia o robustez; no hay evidencia cuantitativa de rendimiento en la model card.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere un artefacto de investigación sin validación externa.
- El estado y la acción son objetivos articulares absolutos de 27 dimensiones; requiere un robot con esa cinemática (brazo de 7 GDL y mano de 20 GDL) para ejecutar las acciones.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s44-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
