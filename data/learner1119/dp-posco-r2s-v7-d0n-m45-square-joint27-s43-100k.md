# learner1119/dp-posco-r2s-v7-d0n-m45-square-joint27-s43-100k

## Resumen

`dp-posco-r2s-v7-d0n-m45-square-joint27-s43-100k` es una política robótica de una sola tarea entrenada con Diffusion Policy sobre el framework LeRobot 0.4.4. El autor, `learner1119`, la ha publicado en Hugging Face como parte de la escalera de datos POSCO v7, y la tarea consiste en colocar el brazo y la mano derechos sobre una bandeja derecha manipulando un saggar cuadrado. No es un modelo de lenguaje: es un modelo de imitación que produce objetivos de articulación absolutos para un brazo robótico de 7 grados de libertad más una mano de 20 grados de libertad (joint27 en total).

El repositorio ocupa 1,1 GB y contiene los pesos del checkpoint final tras 100 000 pasos de entrenamiento, así como las estadísticas de normalización de observaciones y acciones. El entrenamiento se realizó sobre una única NVIDIA B200 con semilla 43 y checkpoints cada 50 000 pasos. La relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea concreta de manipulación, con observaciones de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo, y no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), 2 observaciones, horizonte 32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; horizonte de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint con pesos y estadísticas) |

## Arquitectura y entrenamiento

La política sigue el esquema Diffusion Policy implementado en LeRobot 0.4.4: dos observaciones (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo), estado y acción escalados a `[-1, 1]`, horizonte de predicción de 32 pasos y objetivos de articulación absolutos para 27 articulaciones (7 del brazo derecho más 20 de la mano derecha). Las imágenes de entrada tienen resolución 192 × 336 píxeles. El optimizador es AdamW con tasa de aprendizaje 1e-4 y programación coseno, con tamaño de lote 32.

El conjunto de datos `posco_r2s_v7_d0n_m45_square_joint27` corresponde a la variante D0N de la escalera POSCO v7: una versión de D0 en la que se eliminan todas las esperas (inicio, cierre y apertura de mano, uniones y final), de modo que los ticks en movimiento conservan la velocidad de D0 y las esperas se pasan a la velocidad de sus vecinos en movimiento, sin retención en el cierre y sin ticks de D1. Se usaron 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). El modelo real2sim de MuJoCo incluye la pantalla derecha como pared de colisión y un saggar de 400 g. El entrenamiento consta de 100 000 pasos con semilla 43, un checkpoint cada 50 000 pasos, ejecutado en una NVIDIA B200.

## Capacidades

- Generación de trayectorias de acción para un brazo robótico de 7 GDL y una mano de 20 GDL (joint27).
- Condicionamiento multimodal sobre dos cámaras (cabeza y muñeca derecha) y estado articular.
- Predicción de objetivos de articulación absolutos en el rango `[-1, 1]`.
- Ejecución de una única tarea: colocar el brazo y la mano derechos sobre la bandeja derecha manipulando un saggar cuadrado.
- No soporta tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.
- Integración con LeRobot 0.4.4 para carga de checkpoints (`checkpoint-<step>/model.pt`).

## Casos de uso

- Investigación en imitación robótica: reproducir la política en el entorno MuJoCo real2sim descrito en la model card para validar el pipeline de entrenamiento y la eliminación de esperas del conjunto D0N.
- Benchmark de escaleras de datos: usar el checkpoint como referencia de la escalera POSCO v7 para comparar variantes (D0, D0N, D1) en la misma tarea de saggar cuadrado.
- Evaluación de Diffusion Policy en LeRobot: servir de ejemplo funcional de entrenamiento con dos observaciones, horizonte 32 y 27 articulaciones, útil para depurar configuraciones de LeRobot 0.4.4.
- Estudio de real2sim: emplear el modelo MuJoCo con la pantalla derecha como pared de colisión y el saggar de 400 g para analizar la transferencia de políticas entrenadas en simulación.
- Docencia y formación: ilustrar el ciclo completo de una política de una sola tarea (dataset, normalización, checkpoint, despliegue en LeRobot).
- Punto de partida para fine-tuning: reentrenar la política sobre layouts adicionales o variantes de la tarea reutilizando las estadísticas de normalización incluidas en el checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 1,1 GB, lo que da una cota inferior del tamaño de los pesos, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: carga mediante LeRobot 0.4.4 (`checkpoint-<step>/model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no referencia políticas comparables ni resultados de otros checkpoints de la escalera POSCO v7.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas ni a otros objetos fuera del saggar cuadrado de 400 g.
- Entrenado sobre 45 layouts reales concretos; el comportamiento fuera de esa distribución no está documentado.
- La licencia no está especificada, por lo que el uso comercial queda sin autorización explícita.
- No se han publicado métricas de éxito, benchmarks ni evaluaciones de robustez.
- Las observaciones son renders de MuJoCo (real2sim), por lo que puede existir brecha de dominio respecto a cámaras reales.
- El checkpoint incluye estadísticas de normalización; reutilizarlo sin ellas o con otro escalado puede degradar la política.
- Riesgo de sobreajuste a la variante D0N (sin esperas) y a la velocidad de sus vecinos en movimiento.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de razonamiento o generación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0n-m45-square-joint27-s43-100k
- Repositorio de LeRobot 0.4.4: no disponible en la información proporcionada
- Paper de Diffusion Policy: no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace en la información proporcionada
