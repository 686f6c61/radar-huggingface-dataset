# learner1119/dp-posco-r2s-v7-tp-m45-square-joint27-100k

## Resumen

`dp-posco-r2s-v7-tp-m45-square-joint27-100k` es una política robótica de una sola tarea entrenada con Diffusion Policy sobre el framework LeRobot 0.4.4, publicada por el usuario `learner1119`. La tarea consiste en manipular un "square saggar" (una pieza cuadrada tipo bandeja refractaria) depositándola con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado en MuJoCo que replica 45 layouts reales de teleoperación (dataset `posco_r2s_v7_tp_m45_square_joint27`).

El modelo no es un modelo de lenguaje: es un checkpoint de control de robot de 1.1 GB que mapea observaciones (imágenes de cámara de cabeza y muñeca derecha más estado articular) a acciones articulares absolutas de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). Su relevancia es acotada: sirve como referencia reproducible de un pipeline real2sim con Diffusion Policy entrenado durante 100.000 pasos en una NVIDIA B200, con semilla 42 y checkpoints cada 50.000 pasos.

No se dispone de información sobre arquitectura de red detallada, licencia, idiomas ni resultados de evaluación más allá de los hiperparámetros declarados en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica (horizonte de predicción de 32 pasos) |
| Tipos de cuantización | no disponible (checkpoint `model.pt` en punto flotante; precisión no especificada) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt` con pesos y estadísticas) |
| Observaciones | 2 (cámara de cabeza + cámara de muñeca derecha, render MuJoCo, 192 x 336) |
| Dimensión de estado/acción | 27 (brazo derecho 7 + mano derecha 20), objetivos articulares absolutos |
| Escalado | Estado y acción escalados a [-1, 1] |
| Tamaño del repositorio | 1.1 GB |
| Entrenamiento | 100.000 pasos, AdamW 1e-4 con decaimiento coseno, batch 32, semilla 42, 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy tal como se distribuye en LeRobot 0.4.4: una política generativa que produce trayectorias de acción condicionadas por observaciones visuales (dos cámaras renderizadas en MuJoCo a resolución 192 x 336) y por el estado articular actual. El horizonte de predicción es de 32 pasos y las acciones son objetivos articulares absolutos de 27 dimensiones. La model card no detalla el backbone visual, el número de pasos de difusión ni la arquitectura exacta del denoiser, por lo que esos datos deben considerarse no disponibles.

El entrenamiento se realizó sobre el dataset `posco_r2s_v7_tp_m45_square_joint27`, compuesto por 45 layouts reales de teleoperación reproducidos en el modelo MuJoCo v7 (real2sim). En la simulación se modela la pantalla derecha como muro de colisión y se asigna al saggar una masa de 400 g. Se entrenó durante 100.000 pasos con AdamW a tasa 1e-4 y decaimiento coseno, batch 32, semilla 42, guardando un checkpoint cada 50.000 pasos en una única NVIDIA B200.

## Capacidades

- Control robótico de una sola tarea: colocar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Política de imitación condicionada por visión (cámara de cabeza y cámara de muñeca derecha) y estado articular.
- Generación de acciones articulares absolutas de 27 dimensiones (7 del brazo + 20 de la mano) con horizonte de 32 pasos.
- Operación en el simulador MuJoCo v7 con el que se generaron los datos de entrenamiento (real2sim).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de pensamiento, visión semántica ni audio.

## Casos de uso

- Reproducción de experimentos real2sim: cargar el checkpoint en LeRobot 0.4.4 y ejecutar la política en el modelo MuJoCo v7 con los 45 layouts del dataset para validar la fidelidad de la transferencia sim-a-real antes de desplegar en hardware.
- Evaluación comparativa de políticas de difusión: servir como línea base de Diffusion Policy entrenada 100.000 pasos con una configuración concreta (AdamW 1e-4, batch 32, semilla 42) frente a variantes con otros hiperparámetros o datasets.
- Estudio de escalado de datos ("data ladder"): el identificador del dataset (`v7 data ladder`, 45 layouts comunes a los siete conjuntos) permite analizar cómo varía el rendimiento al cambiar el número de layouts o el modelo de simulación.
- Análisis de robustez a la masa del objeto: el saggar está parametrizado a 400 g en la simulación, lo que permite estudiar la sensibilidad de la política a variaciones de masa o fricción en MuJoCo.
- Depuración de pipelines de teleoperación: comparar las trayectorias generadas por la política con las trayectorias de teleoperación originales de los 45 layouts para detectar discrepancias de retargeting o de cinemática de la mano.
- Docencia e investigación en aprendizaje por imitación: ejemplo reproducible de un pipeline completo (teleoperación, real2sim, entrenamiento con Diffusion Policy, checkpoints intermedios) con hiperparámetros y hardware documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1.1 GB, pero la model card no especifica el consumo de memoria en inferencia ni la precisión del checkpoint.
- GPU de entrenamiento declarada: 1 x NVIDIA B200 durante 100.000 pasos.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint (1.1 GB) es plausible ejecutarlo en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga mediante LeRobot 0.4.4 (`checkpoint-<step>/model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables ni referencias a otros checkpoints de Diffusion Policy con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Tarea única: la política está especializada en una sola tarea (saggar cuadrado con brazo y mano derechos sobre la bandeja derecha) y no generaliza a otras tareas sin reentrenamiento.
- Dominio simulado: los datos son repeticiones en MuJoCo v7 de episodios reales de teleoperación; el rendimiento en hardware real no está documentado.
- Dependencia del simulador: las observaciones son renders de MuJoCo a 192 x 336; cambios en la cámara, la iluminación o el modelo de colisión pueden degradar el comportamiento.
- Condiciones físicas fijadas: saggar de 400 g y pantalla derecha modelada como muro de colisión; no se documenta robustez frente a variaciones de masa, fricción o geometría.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Sin métricas de evaluación: no hay tasas de éxito ni errores publicados, por lo que no es posible valorar la calidad de la política a partir de la información disponible.
- Repositorio sin descargas ni likes y con fecha de creación en 2026-12-19: procedencia y mantenimiento no verificables.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto, código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-tp-m45-square-joint27-100k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
