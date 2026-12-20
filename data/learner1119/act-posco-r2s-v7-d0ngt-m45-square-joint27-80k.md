# learner1119/act-posco-r2s-v7-d0ngt-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0ngt-m45-square-joint27-80k` es un checkpoint de política robótica de una sola tarea entrenado con ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4, publicado por el usuario `learner1119`. La tarea consiste en trasladar una saggar cuadrada (un recipiente refractario de 400 g) con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado en MuJoCo derivado de datos reales de POSCO (escalera de datos v7).

No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones (dos cámaras, cabeza y muñeca derecha, renderizadas en MuJoCo, más el estado articular) a objetivos absolutos de 27 articulaciones (7 del brazo derecho + 20 de la mano derecha). El repositorio ocupa 1,2 GB y contiene pesos y estadísticas de normalización en formato `model.pt`, con checkpoints cada 10.000 pasos hasta 80.000.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline de entrenamiento ACT con real2sim, escalado temporal por fase y conjunto de 45 layouts reales, más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin GGUF ni safetensors publicados) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), checkpoints `checkpoint-<step>/model.pt` con pesos y estadísticas |
| Entrada de observación | 2 cámaras (cabeza + muñeca derecha), imágenes 192 x 336, estado articular de 27 dimensiones |
| Salida | 27 objetivos articulares absolutos (brazo derecho 7 + mano derecha 20) |
| Normalización | media/desviación estándar |
| Entrenamiento | AdamW, lr 5e-5, batch 32, semilla 42, 80.000 pasos, 1x NVIDIA B200 |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder para imitación con *action chunking*: el encoder procesa las imágenes de las dos cámaras y el estado articular, y el decoder predice un bloque de 30 acciones futuras (objetivos articulares absolutos), lo que reduce el error de acumulación típico de políticas paso a paso. La configuración sigue la implementación de LeRobot 0.4.4 con normalización mean/std de las acciones y resolución de imagen 192 x 336.

Los datos provienen del conjunto `posco_r2s_v7_d0ngt_m45_square_joint27`: la variante D0NGT aplica un escalado temporal por fase manteniendo la trayectoria espacial, sobre 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera v7). El entorno de simulación es un modelo real2sim en MuJoCo con la pantalla derecha como muro de colisión y una saggar de 400 g. El entrenamiento se ejecutó durante 80.000 pasos en una única NVIDIA B200, guardando checkpoint cada 10.000 pasos. No se documenta el número de episodios, el tamaño del dataset ni si hubo aumentos de datos adicionales.

## Capacidades

- Control robótico de una sola tarea: transporte de una saggar cuadrada con el brazo y la mano derechos a la bandeja derecha.
- Predicción de bloques de 30 acciones articulares absolutas (chunking), con horizonte de ejecución de 30 pasos de control.
- Política multimodal: fusión de dos vistas de cámara (cabeza y muñeca derecha) con el estado propioceptivo de 27 articulaciones.
- Mano diestra de 20 grados de libertad, lo que permite control fino de agarre además del posicionamiento del brazo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Validación de pipelines real2sim: el checkpoint permite comprobar que una política entrenada íntegramente en MuJoCo con muros de colisión y masas realistas (saggar de 400 g) ejecuta la tarea de forma estable antes de transferirla a un robot físico.
- Referencia reproducible de ACT en LeRobot: sirve como línea base para comparar hiperparámetros (lr 5e-5, batch 32, 80.000 pasos) frente a nuevas variantes de la escalera de datos v7.
- Estudio de escalado temporal por fase (D0NGT): al mantener la trayectoria y reescalar la duración de cada fase, se puede medir el efecto de la velocidad de ejecución en la tasa de éxito del agarre.
- Benchmark interno de manipulación con mano de 20 GdL: útil para evaluar el control de dedos en una tarea de agarre y colocación con objetivos articulares absolutos.
- Generación de datos sintéticos de demostración: las trayectorias predichas por el modelo en MuJoCo pueden usarse para preentrenar o aumentar políticas posteriores en la misma tarea.
- Depuración de entornos de simulación: si la política falla sistemáticamente en un layout, es una señal directa de discrepancias en el modelo de colisión o en la masa del objeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 1,2 GB y contiene 8 checkpoints (cada 10.000 pasos hasta 80.000), por lo que un único checkpoint debería ocupar del orden de 150 MB, aunque el dato exacto no está publicado.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia, una política ACT de este tamaño es previsiblemente ejecutable en GPUs consumer, pero no hay mediciones publicadas.
- Cabe en GPU consumer: no confirmado por el autor; por tamaño de checkpoint es plausible en RTX 4090 o inferiores, sin dato de latencia.
- Opciones de despliegue: carga directa en PyTorch con LeRobot 0.4.4 (`model.pt`); no se publican exportaciones a ONNX, TensorRT ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngt-m45-square-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints ACT de LeRobot | ACT | no disponible | chunk configurable (por defecto 100 en la implementación estándar) | Apache-2.0 en el código de LeRobot | Repositorio público de LeRobot |
| Políticas de difusión (p. ej. Diffusion Policy) | Diffusion Policy | no disponible | horizonte de acción configurable | variable según implementación | Repositorios públicos de investigación |

La comparación cuantitativa no está disponible: no hay métricas publicadas de tasa de éxito ni de precisión de agarre para este checkpoint.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto (saggar cuadrada de 400 g): no generaliza a otras geometrías, masas ni bandejas.
- Entrenado sobre 45 layouts reales concretos; el rendimiento fuera de esa distribución no está caracterizado.
- Depende del render de MuJoCo con la pantalla derecha como muro de colisión: cambios en la escena o en la iluminación pueden degradar la política.
- Licencia no especificada: no hay autorización explícita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin métricas publicadas de tasa de éxito, latencia ni robustez; no hay evidencia de transferencia a hardware real.
- Riesgo de sobreajuste a los 45 layouts y a la escala temporal D0NGT; no se documenta validación en layouts no vistos.
- El repositorio incluye 8 checkpoints sin indicación de cuál es el recomendado para inferencia.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí existe riesgo de acciones fuera de rango articular si las observaciones se salen de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-m45-square-joint27-80k
- LeRobot (framework utilizado, versión 0.4.4): https://github.com/huggingface/lerobot
- MuJoCo (simulador real2sim): https://github.com/google-deepmind/mujoco
- No se han encontrado en la información disponible enlaces a paper, blog, demo ni repositorio adicionales del autor.
