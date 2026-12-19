# learner1119/act-posco-r2s-v7-d4-m45-square-joint27-80k

## Resumen

El modelo `act-posco-r2s-v7-d4-m45-square-joint27-80k` es una política de imitación de una sola tarea basada en la arquitectura ACT (Action Chunking with Transformers), implementada sobre LeRobot 0.4.4. Lo publica el usuario `learner1119` y no es un modelo de lenguaje, sino un checkpoint de robótica que controla un brazo y una mano diestra para depositar un saggar cuadrado de 400 g sobre una bandeja situada a la derecha. El estado y la acción se representan como vectores de 27 articulaciones (7 del brazo derecho más 20 de la mano derecha) en forma de objetivos articulares absolutos.

El entrenamiento se ha realizado sobre el conjunto de datos `posco_r2s_v7_d4_m45_square_joint27`, que combina una demostración de teleoperación (esquema leave-one-out) reajustada al nuevo layout y 45 layouts reales conservados por los siete conjuntos de la escalera de datos POSCO v7, renderizados mediante un modelo MuJoCo real2sim con la pantalla derecha como pared de colisión. Se han ejecutado 80.000 pasos con semilla 42 en una NVIDIA B200, con checkpoints cada 10.000 pasos.

Su relevancia es acotada: es un artefacto de investigación de robótica con 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, y el repositorio pesa 0,8 GB. No debe confundirse con un modelo fundacional de lenguaje: no procesa texto ni soporta conversación, tool calling o agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; se usa chunk de acción 30) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice una secuencia de acciones (chunk de 30 pasos en este caso) a partir de observaciones de cámara y del estado articular actual. La entrada visual combina dos cámaras: una en la cabeza y otra en la muñeca derecha, renderizadas por MuJoCo. Las imágenes se redimensionan a 192 x 336 píxeles. La normalización de entradas y salidas es de tipo mean/std, y el estado/acción es un vector de 27 articulaciones con objetivos articulares absolutos.

El entrenamiento se ha llevado a cabo con AdamW a tasa de aprendizaje 5e-5, batch de 32 y 80.000 pasos, con evaluación cada 10.000 pasos. Los datos proceden de la escalera POSCO v7: una demostración de teleoperación reajustada al nuevo layout (esquema leave-one-out, la más cercana) y 45 layouts reales que todos los siete conjuntos de la escalera mantuvieron. El modelo real2sim en MuJoCo incluye la pantalla derecha como pared de colisión y modela el saggar con una masa de 400 g. No se documenta en la información disponible el número de tokens, la composición detallada del dataset ni si hubo fases de RLHF o DPO (no aplica en un modelo de imitación).

## Capacidades

- Ejecución de una única tarea robótica: depositar un saggar cuadrado de 400 g sobre una bandeja situada a la derecha, con brazo y mano derechos.
- Generación de chunks de acción de 30 pasos a partir de observaciones de cámara y estado articular.
- Control de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) mediante objetivos articulares absolutos.
- Procesamiento de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo a 192 x 336 píxeles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de capacidades de visión general fuera del pipeline de imitación.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible de una política ACT entrenada con la escalera de datos POSCO v7, útil para comparar configuraciones de chunk, normalización y número de pasos.
- Validación de pipelines real2sim: permite comprobar la transferencia de una política entrenada en MuJoCo con colisiones específicas (pantalla derecha como pared) a un layout físico concreto.
- Estudio de generalización a layouts: al haberse entrenado con 45 layouts reales, permite analizar el rendimiento de ACT cuando se varía la posición del saggar y de la bandeja dentro de ese conjunto.
- Depuración de control articular: el vector de 27 articulaciones con objetivos absolutos facilita integrar la política en un bucle de control de bajo nivel para comprobar seguimiento de trayectorias.
- Benchmark interno de hardware: el checkpoint se entrenó en una NVIDIA B200, por lo que puede usarse para calibrar tiempos de entrenamiento y de inferencia de ACT en ese tipo de GPU.
- Educación y demostraciones: como artefacto pequeño (0,8 GB) y de una sola tarea, es adecuado para enseñar el flujo completo de LeRobot 0.4.4, desde la carga de checkpoints hasta la ejecución en simulación.
- Línea base para ablaciones: los checkpoints cada 10.000 pasos permiten estudiar la evolución de la política a lo largo del entrenamiento y fijar una línea base frente a variantes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, pero no se especifica el consumo real en inferencia.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se documentan requisitos mínimos.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño del repositorio es plausible, pero no está confirmado.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d4-m45-square-joint27-80k | Política ACT de una tarea (robótica) | no disponible | no aplica (chunk 30) | no disponible | Hugging Face, 0 descargas |
| ACT (implementación de referencia, LeRobot) | Política ACT genérica | no disponible | no aplica | según LeRobot | Repositorio de LeRobot |
| Políticas de imitación comparables (p. ej. Diffusion Policy) | Política de imitación | no disponible | no aplica | no disponible | Repositorios públicos |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la información proporcionada no incluye métricas de éxito, parámetros ni licencias de modelos comparables.

## Limitaciones y advertencias

- Es una política de una sola tarea: no generaliza a otras tareas ni a objetos distintos del saggar cuadrado de 400 g.
- Entrenada con un conjunto reducido (una demostración reajustada más 45 layouts reales); el riesgo de sobreajuste a esos layouts es alto.
- Depende de un modelo real2sim concreto (MuJoCo, pantalla derecha como pared de colisión); cambios en la escena física pueden degradar el rendimiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, tool calling ni multilingüismo.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas públicas de éxito ni benchmarks: no hay evidencia cuantitativa de rendimiento en la información disponible.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones incorrectas o inseguras en el robot si el estado observado se sale de la distribución de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay señales de mantenimiento ni de soporte.
- Los checkpoints están cada 10.000 pasos; no se indica cuál es el recomendado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d4-m45-square-joint27-80k
- LeRobot (framework utilizado, versión 0.4.4): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible.
- Dataset `posco_r2s_v7_d4_m45_square_joint27`: mencionado en la model card, sin enlace disponible.
