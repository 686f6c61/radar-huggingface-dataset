# mulligan/sim-square-narrow-r03-auto-plain-il-n1-idql

## Resumen

`mulligan/sim-square-narrow-r03-auto-plain-il-n1-idql` es un agente de control robótico basado en estado (state-based) entrenado con IDQL (Implicit Q-Learning con actor de difusión) dentro del proyecto Mulligan, un marco de investigación sobre aprendizaje por imitación iterativo en robótica. Lo publica el usuario `mulligan` en Hugging Face y se corresponde con la ronda R3 de la tarea simulada `sim-square-narrow`, en la celda de campaña denominada `iterative-IL comparator`.

El modelo resuelve el problema de generar políticas de actuación para una tarea de manipulación simulada a partir de datos de demostración y rollouts de políticas previas. A diferencia de un modelo de lenguaje, no procesa texto ni imágenes: consume el estado del entorno y produce acciones, y se distribuye como un checkpoint de PyTorch (`policy.pt`) acompañado de normalizadores (`stats.json`), con cinco semillas independientes (seed-1 a seed-5) dentro del repositorio de 1,4 GB.

Su relevancia es metodológica: forma parte de un conjunto de comparadores reproducibles para medir si el aprendizaje por imitación iterativo mejora frente a líneas base de teleoperación, y publica evaluaciones exhaustivas sobre una rejilla de estados iniciales retenidos (8000 rollouts por semilla) junto con los datasets de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, state-based); no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de politica estado-accion, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) mas normalizadores en `stats.json`, un directorio por semilla |

## Arquitectura y entrenamiento

El agente implementa IDQL: un actor de difusion que modela la distribucion de acciones condicionada al estado y un critico escalar de IQL que puntua las acciones candidatas, lo que permite filtrar las muestras generadas hacia las acciones de mayor valor sin requerir un actor explicito en el bucle de Q-learning. El checkpoint entregado es `policy.pt`, junto con los normalizadores de observaciones y acciones en `stats.json`. Se entrenaron cinco ejecuciones independientes, una por semilla (seed-1 a seed-5), todas detenidas en el paso de entrenamiento 150001.

Los datos de entrenamiento proceden de cuatro datasets del proyecto: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperacion), `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts`, `sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts` y `sim-square-narrow-c03-auto-plain-il-n1-policy-rollouts` (rollouts de politicas generadas automáticamente). El número exacto de trayectorias, transiciones y la composición por celda no están disponibles en la información proporcionada. Las configuraciones de cada ejecución están en el repositorio de código (`release/run-configs/...__seed-N.json`) y permiten reproducir el entrenamiento.

## Capacidades

- Control robótico en simulación: genera acciones continuas a partir de observaciones de estado para la tarea `sim-square-narrow`.
- Aprendizaje por imitación de alta calidad: el actor de difusión captura distribuciones multimodales de acciones con el critico IQL como filtro de selección.
- Robustez mediante ensamblado por semillas: cinco checkpoints entrenados de forma independiente permiten medir varianza entre semillas y construir un ensamblado.
- Evaluación reproducible sobre estados iniciales retenidos: incluye resultados por rollout en el dataset `sim-square-narrow-r00-r03-eval`.
- Trazabilidad de datos: enlaces explícitos a los cuatro datasets de entrenamiento y al dataset de evaluación.
- No dispone de capacidades de lenguaje, visión, tool calling, razonamiento multi-paso textual ni multilingüismo, al no ser un modelo generativo de texto.

## Casos de uso

- Benchmark de aprendizaje por imitación iterativo: usar los cinco seeds como línea base comparativa frente a métodos BC o RL para medir si la recolección de rollouts automáticos mejora la tasa de éxito en `sim-square-narrow`.
- Selección de política por ensamblado: combinar las predicciones de los cinco checkpoints (media, mediana o condensación de difusión) para reducir la varianza de la acción y aumentar la fiabilidad en ejecución.
- Validación de infraestructura de simulación: emplear el agente como cliente fijo de un entorno y verificarlo frente a las 8000 evaluaciones por semilla publicadas para detectar regresiones en el simulador o en el pipeline de evaluación.
- Estudio de varianza entre semillas: analizar la dispersión de tasas de éxito entre seeds (5056 a 5261 sobre 8000) para calibrar el número de semillas necesario en comparativas experimentales.
- Generación de datos para entrenamiento posterior: ejecutar el agente en el simulador y recolectar rollouts para alimentar rondas siguientes de aprendizaje por imitación o para DAgger iterativo.
- Punto de partida para ajuste en tareas de manipulación cercanas: reutilizar el actor de difusión y el critico como inicialización para tareas con geometría de objeto similar, después de fine-tuning con datos propios.
- Reproducción académica del método IDQL: al incluir run configs y pesos finales, sirve para reproducir los resultados del paper arXiv:2610.05882 y validar implementaciones propias del algoritmo.

## Benchmarks y rendimiento

| Dataset | Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|---|
| sim-square-narrow-r00-r03-eval | seed-1 | 1 | 5056/8000 | 63,20 % |
| sim-square-narrow-r00-r03-eval | seed-2 | 1 | 5089/8000 | 63,61 % |
| sim-square-narrow-r00-r03-eval | seed-3 | 1 | 5261/8000 | 65,76 % |
| sim-square-narrow-r00-r03-eval | seed-4 | 1 | 5196/8000 | 64,95 % |
| sim-square-narrow-r00-r03-eval | seed-5 | 1 | 5253/8000 | 65,66 % |

La media aritmética de las cinco semillas es 64,64 % de éxito sobre 8000 rollouts por semilla (desviación aproximada de ±1,1 puntos porcentuales). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio completo ocupa 1,4 GB, pero ese tamaño incluye los cinco checkpoints y los `stats.json`; el peso de un único `policy.pt` no se detalla.
- GPU recomendadas: no se especifican; siendo un actor de difusión state-based de tamaño reducido, es compatible con GPU de consumo, pero no hay datos publicados de VRAM.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño del repositorio, pero no hay confirmación en la información disponible.
- Opciones de despliegue: es un checkpoint PyTorch, no un modelo de lenguaje; se carga directamente desde Python con `torch.load` (los `.pt` son pickles y deben cargarse solo en un entorno de confianza). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Al ser un actor de difusión, la latencia depende del número de pasos de difusión configurados, dato no publicado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r03-auto-plain-il-n1-idql | no disponible | no aplica | 64,64 % medio (5 seeds, 8000 rollouts cada una) | MIT | Hugging Face |
| Otros comparadores de la celda `iterative-IL comparator` (mismo proyecto Mulligan) | no disponible | no aplica | no disponible en esta ficha | no disponible | presumiblemente en la organizacion `mulligan` |
| Otro agente IDQL de la misma tarea en rondas anteriores (R0, R1, R2) | no disponible | no aplica | no disponible en la información proporcionada | no disponible | no disponible |

No hay datos publicados en la información proporcionada sobre modelos comparables externos al proyecto Mulligan; la comparativa más fiable se hará frente a los otros brazos de la misma campaña, que residen en el mismo repositorio de código y organización de Hugging Face.

## Limitaciones y advertencias

- Solo control robótico en simulación: no admite texto, visión ni otras modalidades; no es utilizable como modelo de propósito general.
- Dominio estrecho: entrenado específicamente para `sim-square-narrow`; generalizará mal a tareas, robots o geometrías distintas sin reentrenamiento.
- Tasa de éxito moderada: alrededor del 65 % sobre la rejilla de evaluación; no es un agente fiable para ejecución real sin capa de seguridad o supervisión.
- Riesgo de alucinación en sentido literal no aplica, pero sí existe riesgo de acciones fuera de distribución cuando la observación cae fuera de la distribución de entrenamiento.
- Licencia MIT: uso comercial permitido, pero los checkpoints son pickles de PyTorch; cargarlos solo en entornos de confianza.
- Restricciones de reproducibilidad: los ficheros de configuración referenciados (`release/run-configs/...__seed-N.json`) están en el repositorio de código, no en el repo de Hugging Face; reproducir exige clonar el código.
- Número de parámetros, arquitectura exacta del actor (profundidad, ancho, pasos de difusión) y configuración del critico no están publicados en la información disponible.
- Los datasets de entrenamiento contienen rollouts de políticas previas; si se reutilizan para fines distintos conviene revisar su procedencia y su licencia de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-plain-il-n1-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código (repositorio Mulligan): https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Panel de evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleoperación): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts (c01): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts (c02): https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts
- Dataset de rollouts (c03): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-plain-il-n1-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
