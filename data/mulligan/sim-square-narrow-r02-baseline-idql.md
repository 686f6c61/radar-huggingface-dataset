# mulligan/sim-square-narrow-r02-baseline-idql

## Resumen

`sim-square-narrow-r02-baseline-idql` es un agente de aprendizaje por refuerzo offline (offline RL) para robótica, publicado por el proyecto Mulligan en Hugging Face. No es un modelo de lenguaje: es una política de control entrenada para la tarea de simulación `sim-square-narrow`, presumiblemente una variante de inserción de una pieza cuadrada en una ranura estrecha dentro de un entorno simulado. El artefacto principal es un checkpoint de PyTorch (`policy.pt`) acompañado de ficheros de normalización (`stats.json`), empaquetado en cinco carpetas, una por semilla de entrenamiento.

Técnicamente implementa IDQL (Implicit Diffusion Q-Learning), un algoritmo de offline RL que combina un actor de difusión con un crítico escalar basado en IQL (Implicit Q-Learning). El modelo trabaja sobre observaciones de estado (state-based), no sobre imágenes, lo que reduce los requisitos de cómputo y lo hace adecuado como línea base reproducible en experimentos de manipulación.

Su relevancia es metodológica más que de producto: forma parte de una campaña de evaluación comparativa (ronda R2, brazo "baseline") con evaluación sobre una rejilla de estados iniciales retenidos y resultados por rollout publicados como dataset. El repositorio ocupa 1,4 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (política generativa) con crítico escalar IQL; IDQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch de precisión nativa) |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) más `stats.json` con normalizadores |
| Tarea | `sim-square-narrow` |
| Ronda y brazo | R2, baseline |
| Celda de campaña | `square_narrow_r2_baseline_uniform_no_cf_human_only` |
| Semillas incluidas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tipo de observación | estado (state-based) |

## Arquitectura y entrenamiento

IDQL separa la política del crítico. El crítico es un Q-función escalar entrenado con el objetivo de IQL, que evita consultar acciones fuera de la distribución del dataset mediante expectile regression sobre el valor de estado; el actor es un modelo de difusión que genera acciones y se selecciona, en inferencia, la acción candidata mejor valorada por el crítico. Esta combinación permite aprender de datos offline sin exploración en línea y sin el sesgo de sobreestimación típico del Q-learning estándar.

El entrenamiento se realizó sobre una mezcla de cinco datasets del proyecto: teleoperación base (`c00-teleop-baseline`), rollouts de la política base (`c01`, `c02`) y datos de DAgger sobre esa política base (`c01-dagger-baseline`, `c02-dagger-baseline`). La celda de campaña indica muestreo uniforme, sin contrafactuales (no_cf) y con datos exclusivamente humanos en la fuente inicial. El checkpoint publicado corresponde al paso 150001. No se especifican en la información disponible el número de tokens, el tamaño de la red ni la composición exacta de los datasets.

## Capacidades

- Control robótico de manipulación en simulación para la tarea `sim-square-narrow`.
- Generación de acciones multimodales mediante política de difusión, útil cuando la distribución de acciones es multimodal.
- Aprendizaje puramente offline: no requiere interacción con el entorno durante el entrenamiento.
- Evaluación reproducible: cinco semillas entrenadas de forma independiente para estimar varianza.
- Normalización de observaciones y acciones incluida en `stats.json`.
- No soporta tool calling, agentes multi-paso, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Línea base en investigación de offline RL: sirve como referencia "baseline" para comparar variantes de la ronda R2 del proyecto Mulligan sobre la misma tarea y rejilla de evaluación.
- Reproducción de experimentos: los run configs referenciados permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Estudio de estabilidad entre semillas: las cinco semillas con éxito entre 7251/8000 y 7397/8000 permiten analizar la varianza del algoritmo en una tarea de precisión.
- Evaluación de técnicas de DAgger: al incluir datos de DAgger en el entrenamiento, el checkpoint permite medir el efecto de la agregación de datos sobre el rendimiento final.
- Prototipado de pipelines de política de difusión: el par `policy.pt` + `stats.json` es un formato mínimo para integrar un actor de difusión en un bucle de simulación propio.
- Análisis de selección de acciones por crítico: al ser IDQL, permite estudiar cómo el crítico IQL filtra las muestras del actor de difusión en entornos con datos limitados.
- Docencia y benchmarking interno: tarea de inserción estrecha como caso de control fino donde la precisión posicional es crítica.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales retenidos (dataset `sim-square-narrow-r00-r03-eval`), 8000 rollouts por semilla:

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 7296 | 91,20 % |
| seed-2 | 8000 | 7375 | 92,19 % |
| seed-3 | 8000 | 7397 | 92,46 % |
| seed-4 | 8000 | 7395 | 92,44 % |
| seed-5 | 8000 | 7251 | 90,64 % |

La media de las cinco semillas es aproximadamente 91,79 % de éxito, con un rango de 1,82 puntos porcentuales entre la mejor y la peor semilla. No se han publicado resultados de benchmarks comparativos con otros algoritmos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (1,4 GB) incluye cinco checkpoints, por lo que cada uno es sustancialmente menor, pero no se detalla la arquitectura de red.
- GPU recomendadas: no disponible. Por el tipo de tarea (control de baja dimensión sobre estado), es probable que una GPU de consumo sea suficiente, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no confirmado; el checkpoint es un fichero PyTorch estándar y no requiere cuantización para cargarse.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) en un entorno de confianza; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r02-baseline-idql | IDQL (actor de difusión + crítico IQL) | sim-square-narrow | no disponible | no disponible | MIT | Hugging Face |
| Otras variantes de la ronda R2 de Mulligan | offline RL | sim-square-narrow | no disponible | no disponible | MIT (presumible) | no verificadas en la información disponible |
| IQL estándar | offline RL (crítico implícito) | tareas de control | no disponible | no disponible | no disponible | literatura |
| CQL | offline RL (regularización conservadora) | tareas de control | no disponible | no disponible | no disponible | literatura |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-narrow`); no es generalizable a otras tareas sin reentrenamiento.
- Entrenado sobre observaciones de estado, no sobre imágenes; no puede aplicarse directamente a configuraciones con entrada visual.
- Dependencia de los normalizadores de `stats.json`: cargar el checkpoint sin ellos produce acciones incorrectas.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza por riesgo de ejecución de código arbitrario.
- El rendimiento cae fuera de la distribución de estados iniciales de entrenamiento; la evaluación publicada usa una rejilla retenida, pero no se documenta el comportamiento ante perturbaciones.
- No hay información sobre sesgos, calibración ni robustez ante cambios en la dinámica del simulador.
- Licencia MIT permite uso comercial, pero el modelo depende de datos de teleoperación cuya procedencia y condiciones no se detallan más allá de los datasets enlazados.
- No se especifican los hiperparámetros de la política de difusión ni el tamaño de red, lo que dificulta estimar costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-baseline-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Rollouts de política base c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- DAgger base c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Rollouts de política base c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
- DAgger base c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
