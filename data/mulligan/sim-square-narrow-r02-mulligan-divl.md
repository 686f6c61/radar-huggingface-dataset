# mulligan/sim-square-narrow-r02-mulligan-divl

## Resumen

`sim-square-narrow-r02-mulligan-divl` es un agente de control robótico basado en estado publicado por el proyecto Mulligan en Hugging Face. Se trata de un checkpoint de la ronda R2 del brazo "mulligan" para la tarea de simulación `sim-square-narrow`, entrenado con un actor de difusión congelado (heredado de `sim-square-narrow-r02-mulligan-idql`) y un crítico DIVL de tipo distribucional. El repositorio contiene cinco checkpoints independientes, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 150001.

El modelo no es un modelo de lenguaje: es una política (policy) para robótica simulada, empaquetada como `policy.pt` y `stats.json` en cada carpeta de semilla, con un tamaño total de repositorio de 1,4 GB. Su relevancia radica en que forma parte de una campaña sistemática de evaluación reproducible (Policy Arena) con datos de teleoperación, DAgger y rollouts de política, lo que permite comparar variantes de algoritmos de aprendizaje por refuerzo y imitación bajo las mismas condiciones.

La licencia es MIT y el pipeline declarado en Hugging Face es `robotics`. No se dispone de información sobre idiomas, arquitectura de red detallada ni hiperparámetros más allá de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado de `sim-square-narrow-r02-mulligan-idql`) más crítico DIVL distribucional; arquitectura de red no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de política basado en estado, no de secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json`; un directorio por semilla (`seed-1` a `seed-5`) |

## Arquitectura y entrenamiento

El modelo es un agente de control basado en estado. La política combina un actor de difusión congelado, tomado del checkpoint `sim-square-narrow-r02-mulligan-idql`, con un crítico DIVL distribucional. El entrenamiento se realizó durante 150001 pasos en la celda de campaña `square_narrow_r2_mulligan_with_cf_human_only`, con cinco semillas independientes (1 a 5), cada una con su propio fichero de configuración de ejecución (`release/run-configs/sim-square-narrow-r02-mulligan-divl__seed-N.json`).

Los datos de entrenamiento provienen de cinco conjuntos del proyecto Mulligan: `sim-square-narrow-c00-teleop-sobol` (teleoperación), `sim-square-narrow-c01-dagger-mulligan` y `sim-square-narrow-c02-dagger-mulligan` (DAgger), y los rollouts de política `sim-square-narrow-c01-sobol-policy-rollouts` y `sim-square-narrow-c02-mulligan-policy-rollouts`. No se detalla el número de transiciones ni la composición exacta de las mezclas. La procedencia de cada fichero se registra mediante SHA-256 en `release.json`.

## Capacidades

- Control de política en el entorno simulado `sim-square-narrow` a partir de observaciones de estado.
- Política de actor de difusión congelada, lo que implica generación de acciones mediante un proceso de difusión preentrenado y no actualizado en esta ronda.
- Estimación de valor mediante un crítico DIVL distribucional, orientado a aprendizaje por refuerzo con estimaciones de retorno distribucionales.
- Evaluación reproducible sobre una rejilla de estados iniciales retenidos (held-out initial-state grid).
- Cinco checkpoints por semilla para medir varianza entre ejecuciones.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multilingüe.

## Casos de uso

- Evaluación comparativa de algoritmos de RL e imitación: los cinco checkpoints por semilla permiten medir la varianza del algoritmo DIVL frente a otras variantes de la campaña bajo la misma rejilla de estados iniciales retenidos.
- Investigación en aprendizaje por refuerzo con actores de difusión: sirve como referencia de un esquema en el que el actor permanece congelado y solo se entrena el crítico, útil para estudiar la estabilidad del entrenamiento.
- Reproducción de experimentos: los ficheros de configuración de ejecución y el `release.json` con SHA-256 permiten reconstruir exactamente cada checkpoint en el repositorio de código de Mulligan.
- Benchmarking de políticas robóticas en simulación: la tarea `sim-square-narrow` y los datasets de evaluación asociados permiten comparar políticas de forma estandarizada dentro de Policy Arena.
- Análisis de datos de DAgger y teleoperación: los checkpoints pueden usarse para estudiar cómo influyen las distintas fuentes de datos (teleoperación, DAgger, rollouts de política) en el rendimiento final.
- Integración en pipelines de simulación para robótica: el formato `.pt` y `stats.json` permite cargar la política en entornos PyTorch para ejecutar rollouts en el simulador.

## Benchmarks y rendimiento

Los resultados de evaluación publicados en la model card corresponden al conjunto `sim-square-narrow-r00-r03-eval` (rejilla de estados iniciales retenidos, N=32 por semilla):

| Semilla | Dataset | N | Éxitos |
|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 7656/8000 |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 7690/8000 |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 7555/8000 |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 7661/8000 |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 7550/8000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,4 GB repartido en cinco checkpoints, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible; al ser una política de robótica simulada en PyTorch, puede ejecutarse en GPU consumer o incluso en CPU, aunque no se especifican requisitos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño reducido por checkpoint, aunque no se confirma en la documentación.
- Opciones de despliegue: carga directa en PyTorch (`.pt` y `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r02-mulligan-divl | Política robótica (actor difusión + crítico DIVL) | no disponible | no aplica | 7550-7690/8000 éxitos por semilla | MIT | Hugging Face |
| sim-square-narrow-r02-mulligan-idql | Política robótica (actor de difusión, origen del actor congelado) | no disponible | no aplica | no disponible en la información proporcionada | MIT (presumible, no confirmado) | Hugging Face |
| Otras variantes de la campaña Mulligan R2 | Políticas robóticas de la misma campaña | no disponible | no aplica | no disponible | MIT (presumible) | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otras organizaciones en la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una política entrenada en simulación, su transferencia a entornos reales no está garantizada ni documentada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero existe riesgo de generalización deficiente fuera de la distribución de estados de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, los ficheros `.pt` son pickles de PyTorch y la model card advierte explícitamente de cargarlos solo en entornos de confianza.
- Caveat para producción: el actor está congelado y proviene de otro checkpoint (`sim-square-narrow-r02-mulligan-idql`); cualquier cambio en el entorno o en la distribución de estados requiere reevaluación. Los resultados de éxito se reportan sobre una rejilla concreta de estados iniciales y no garantizan rendimiento fuera de ella.
- El modelo depende de configuraciones de ejecución alojadas en el repositorio de código de Mulligan, no incluidas en el repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-divl
- Actor de origen (idql): https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
