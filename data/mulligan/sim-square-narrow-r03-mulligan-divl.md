# mulligan/sim-square-narrow-r03-mulligan-divl

## Resumen

`mulligan/sim-square-narrow-r03-mulligan-divl` es un agente robótico basado en estado (state-based) publicado por el proyecto Mulligan, orientado a la tarea de simulación `sim-square-narrow`. No es un modelo de lenguaje: se trata de una política de control entrenada mediante aprendizaje por refuerzo que combina un actor de difusión congelado (heredado del checkpoint `sim-square-narrow-r03-mulligan-idql`) con un crítico distribuido DIVL. El repositorio contiene cinco checkpoints, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 150001.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación reproducible dentro de una campaña de experimentos de robótica simulada, no de un modelo de propósito general. El interés técnico está en la receta de entrenamiento (DAgger iterativo sobre rollouts de política más datos de teleoperación SoBol) y en las evaluaciones publicadas sobre una rejilla de estados iniciales reservada, con tasas de éxito superiores al 95 % en las cinco semillas.

El tamaño del repositorio es de 1,4 GB y la licencia es MIT. No se dispone de información sobre idiomas, arquitectura interna detallada ni requisitos de hardware más allá de lo que se deduce del formato de pesos (PyTorch pickle).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (procedente de `sim-square-narrow-r03-mulligan-idql`) más crítico distribuido DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el agente consume observaciones de estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`, `stats.json`) |
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R3 |
| Brazo (arm) | `mulligan` |
| Celda de campana | `square_narrow_r3_mulligan_with_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El agente es un sistema de dos componentes: un actor de difusión congelado que genera acciones y un crítico distribuido DIVL (distributional implicit Q-learning, por las siglas del nombre del checkpoint) que estima la distribución de retornos. El actor no se reentrena en esta ronda: se toma prestado del checkpoint `sim-square-narrow-r03-mulligan-idql` y se mantiene fijo, de modo que el entrenamiento de esta ronda se concentra en el crítico. El agente opera sobre observaciones de estado, no sobre píxeles ni texto.

Los datos de entrenamiento provienen de siete conjuntos de datos del proyecto: teleoperación SoBol (`sim-square-narrow-c00-teleop-sobol`), datos DAgger de Mulligan en tres iteraciones (`c01`, `c02`, `c03`) y rollouts de política SoBol y Mulligan (`c01-sobol-policy-rollouts`, `c02-mulligan-policy-rollouts`, `c03-mulligan-policy-rollouts`). La receta combina por tanto demostraciones humanas con datos de intervención DAgger y rollouts de políticas, un esquema clásico de entrenamiento iterativo fuera de distribución. El número total de tokens o transiciones no está disponible en la información proporcionada. Las configuraciones de ejecución por semilla se referencian como `release/run-configs/sim-square-narrow-r03-mulligan-divl__seed-{1..5}.json` en el repositorio de código de Mulligan, que permite reproducir cada checkpoint.

## Capacidades

- Control robótico basado en estado para la tarea simulada `sim-square-narrow`.
- Generación de acciones mediante un actor de difusión congelado.
- Estimación de retornos mediante un crítico distribuido DIVL.
- Ejecución determinista por semilla: se publican cinco checkpoints independientes (seeds 1 a 5).
- Evaluación sobre una rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`).
- Entrenamiento fuera de política con datos DAgger y rollouts de política.
- No dispone de capacidades de generación de texto, visión, audio, tool calling, agentes conversacionales ni razonamiento multilingüe.

## Casos de uso

- Reproducción de experimentos de RL en robótica simulada: cargar cada uno de los cinco checkpoints (`seed-1` a `seed-5`) junto con su configuración de ejecución en el repositorio de Mulligan para replicar el paso 150001 y comparar la varianza entre semillas.
- Evaluación comparativa de políticas en la tarea `sim-square-narrow`: usar el agente como brazo `mulligan` frente a otros brazos de la campaña R3 sobre la misma rejilla de estados iniciales reservada.
- Análisis de la contribución del crítico DIVL con actor congelado: mantener fijo el actor de `sim-square-narrow-r03-mulligan-idql` y sustituir únicamente el crítico para aislar su efecto en la tasa de éxito.
- Estudio de recetas DAgger iterativas: los siete datasets de entrenamiento (teleoperación, DAgger c01–c03 y rollouts de política) permiten analizar cómo evoluciona el rendimiento al añadir datos de intervención entre iteraciones.
- Línea base para investigación en aprendizaje por refuerzo offline/off-policy: el agente sirve como referencia reproducible con licencia MIT para comparar nuevos algoritmos de crítico o de actor en la misma tarea.
- Integración en pipelines de simulación para generación de datos: ejecutar la política en el simulador para producir nuevos rollouts etiquetados que alimenten iteraciones posteriores de entrenamiento.

## Benchmarks y rendimiento

Evaluaciones sobre la rejilla de estados iniciales reservada `sim-square-narrow-r00-r03-eval` (N = 32 por semilla, 8000 rollouts por semilla):

| Dataset | Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|---|
| sim-square-narrow-r00-r03-eval | seed-1 | 32 | 7618/8000 | 95,23 % |
| sim-square-narrow-r00-r03-eval | seed-2 | 32 | 7749/8000 | 96,86 % |
| sim-square-narrow-r00-r03-eval | seed-3 | 32 | 7711/8000 | 96,39 % |
| sim-square-narrow-r00-r03-eval | seed-4 | 32 | 7755/8000 | 96,94 % |
| sim-square-narrow-r00-r03-eval | seed-5 | 32 | 7739/8000 | 96,74 % |

La tasa de éxito media entre semillas es del 96,43 %, con un rango de 95,23 % a 96,94 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el agente es una política pequeña basada en estado y en principio podría ejecutarse en CPU o en GPU de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: carga directa de los ficheros `policy.pt` y `stats.json` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r03-mulligan-divl` | Agente RL (actor de difusion + critico DIVL) | `sim-square-narrow` | no disponible | no aplica | 95,23–96,94 % de exito (5 semillas) | MIT |
| `mulligan/sim-square-narrow-r03-mulligan-idql` | Agente RL (actor de difusion, referencia del actor congelado) | `sim-square-narrow` | no disponible | no aplica | no disponible en esta ficha | MIT (segun el proyecto) |
| Otros brazos de la campana R3 de Mulligan | Agentes RL | `sim-square-narrow` | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de modelos comparables fuera del proyecto Mulligan en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea simulada `sim-square-narrow`; no es transferible a otras tareas ni a robótica real sin reentrenamiento.
- Es un agente basado en estado: no procesa imágenes, texto ni audio, y no tiene capacidades de lenguaje.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza, tal como advierte la propia model card.
- El repositorio registra el SHA-256 de cada fichero en `release.json`; conviene verificarlo antes de su uso.
- Las evaluaciones se realizan sobre una rejilla de estados iniciales reservada de N = 32 por semilla; el rendimiento fuera de esa distribución no está caracterizado.
- No se dispone de información sobre sesgos, robustez ante perturbaciones ni comportamiento en condiciones fuera de distribución.
- La licencia MIT permite uso comercial, pero el alcance práctico del modelo está limitado a la tarea para la que fue entrenado.
- No se han publicado requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-divl
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Checkpoint del actor congelado: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset de rollouts SoBol c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Dataset de rollouts Mulligan c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
- Dataset de rollouts Mulligan c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
