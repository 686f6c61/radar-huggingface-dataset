# mulligan/sim-square-narrow-r03-baseline-repair-r3roll-divl

## Resumen

`mulligan/sim-square-narrow-r03-baseline-repair-r3roll-divl` es un agente de control robótico basado en estado (state-based) publicado por el usuario `mulligan` dentro del proyecto Mulligan, una plataforma de entrenamiento y evaluación de políticas para tareas de manipulación simulada. El modelo resuelve la tarea `sim-square-narrow`, un entorno de simulación en el que un agente debe manipular un objeto cuadrado en un espacio estrecho, y se distribuye como un conjunto de cinco checkpoints (uno por semilla: `seed-1` a `seed-5`) más un fichero de estadísticas (`stats.json`).

Técnicamente no es un modelo de lenguaje: combina un actor de difusión congelado, heredado del checkpoint `sim-square-narrow-r03-baseline-with-c03-rollouts-idql`, con un crítico distribucional DIVL (Distributional Implicit Q-Learning o variante similar de aprendizaje por refuerzo offline). La ronda de entrenamiento es R3, el brazo experimental es `baseline-with-c03-rollouts` y el paso de entrenamiento alcanzado es 150001. El repositorio ocupa 1,4 GB y se publica bajo licencia MIT.

Su relevancia radica en que documenta de forma reproducible una receta completa de RL offline con datos de teleoperación, rollouts de política base y datasets DAgger, con evaluación en una rejilla de estados iniciales retenidos y resultados por semilla. Es material útil para investigadores que comparan algoritmos de RL offline en robótica simulada, no para aplicaciones de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de control basado en estado: actor de difusión congelado (heredado de `sim-square-narrow-r03-baseline-with-c03-rollouts-idql`) y crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el agente opera sobre observaciones de estado del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompañado de `stats.json` y `release.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El agente es un sistema de aprendizaje por refuerzo offline para robótica simulada. El componente de política (actor) es un modelo de difusión congelado procedente del checkpoint `sim-square-narrow-r03-baseline-with-c03-rollouts-idql`; sobre él se entrena un crítico distribucional DIVL, que modela la distribución de retornos en lugar de un valor escalar. El entrenamiento se detiene en el paso 150001 y se repite con cinco semillas independientes (1 a 5), cada una con su propio directorio de checkpoint y su fichero de configuración de ejecución (`release/run-configs/...__seed-N.json`).

Los datos de entrenamiento provienen de siete conjuntos: teleoperación base (`sim-square-narrow-c00-teleop-baseline`), rollouts de política base y datasets DAgger para las campañas c01, c02 y c03 (`sim-square-narrow-c01-baseline-policy-rollouts`, `sim-square-narrow-c01-dagger-baseline`, `sim-square-narrow-c02-baseline-policy-rollouts`, `sim-square-narrow-c02-dagger-baseline`, `sim-square-narrow-c03-baseline-policy-rollouts`, `sim-square-narrow-c03-dagger-baseline`). La celda de campaña se identifica como `square_narrow_r3_baseline_uniform_no_cf_human_only_with_c03_rollouts`, lo que sugiere un muestreo uniforme sin contrafactuales y con datos humanos más rollouts de c03. No se especifican en la información disponible el número de tokens, el volumen de transiciones ni detalles de la función de pérdida.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`: genera acciones a partir de observaciones de estado del entorno.
- Aprendizaje por refuerzo offline con crítico distribucional DIVL sobre un actor de difusión congelado.
- Evaluación reproducible por semilla: cinco checkpoints independientes permiten medir varianza entre ejecuciones.
- Integración con el ecosistema Mulligan: datasets, configuraciones de ejecución y evaluaciones enlazadas desde la model card.
- No dispone de capacidades de generación de texto, visión, audio, tool calling, agentes multi-paso ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en RL offline para robótica: el checkpoint sirve como línea base reproducible para comparar algoritmos de crítico (DIVL frente a IDQL u otras variantes) sobre el mismo actor congelado y los mismos datos.
- Evaluación de políticas en entornos simulados: se puede cargar cada uno de los cinco checkpoints y medir la tasa de éxito en la rejilla de estados iniciales retenidos de `sim-square-narrow-r00-r03-eval`.
- Análisis de varianza entre semillas: al disponer de cinco semillas con resultados de evaluación (7566, 7655, 7526, 7579 y 7632 éxitos sobre 8000), es posible estudiar la estabilidad del entrenamiento.
- Reproducción de experimentos: las configuraciones de ejecución y las recetas del repositorio de código de Mulligan permiten reentrenar cada checkpoint.
- Estudio de estrategias de aumento de datos con DAgger: los datasets c01, c02 y c03 con rollouts y DAgger permiten analizar el impacto de la agregación iterativa en el rendimiento final.
- Benchmarking de agentes de manipulación en espacios estrechos: la tarea `sim-square-narrow` actúa como entorno de referencia para comparar políticas de control en condiciones de holgura reducida.

## Benchmarks y rendimiento

Evaluación en la rejilla de estados iniciales retenidos del dataset `sim-square-narrow-r00-r03-eval` (N = 32 por semilla):

| Semilla | Dataset | N | Éxitos |
|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 7566/8000 |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 7655/8000 |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 7526/8000 |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 7579/8000 |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 7632/8000 |

La tasa de éxito por semilla se sitúa entre el 94,1 % (seed-3) y el 95,7 % (seed-2). No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 1,4 GB, pero no se detalla el tamaño de cada checkpoint individual ni el consumo en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch (los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de agente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r03-baseline-repair-r3roll-divl` | Agente RL offline (actor de difusión + crítico DIVL) | no disponible | no aplica | 7526–7655 éxitos sobre 8000 en `sim-square-narrow-r00-r03-eval` | MIT | Hugging Face |
| `mulligan/sim-square-narrow-r03-baseline-with-c03-rollouts-idql` | Agente RL offline (actor de difusión + crítico IDQL) | no disponible | no aplica | no disponible en la información proporcionada | MIT (según el ecosistema Mulligan) | Hugging Face |
| Otros agentes de la campaña `sim-square-narrow` de Mulligan | Agentes RL offline | no disponible | no aplica | no disponible | MIT | Hugging Face (organización `mulligan`) |

No se dispone de datos suficientes para comparar con alternativas externas al ecosistema Mulligan.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea `sim-square-narrow` en simulación; no es transferible sin reentrenamiento a otras tareas ni a entornos reales.
- Los ficheros `.pt` son pickles de PyTorch: cargarlos implica ejecución de código arbitrario y solo deben abrirse en entornos de confianza.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a un agente de control; en su lugar, el riesgo principal es el sobreajuste a la distribución de estados iniciales de entrenamiento y la falta de generalización fuera de la rejilla evaluada.
- La evaluación se realiza sobre una rejilla de estados iniciales retenidos con N = 32 por semilla; no se reportan intervalos de confianza ni evaluación en entornos con perturbaciones.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica con 0 descargas y 0 likes en el momento de la consulta.
- El crítico DIVL se entrena sobre un actor congelado; no se especifica si el agente incluye el crítico en el despliegue o solo el actor.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-repair-r3roll-divl
- Actor congelado de origen: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-with-c03-rollouts-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-baseline-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
- Organización en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
