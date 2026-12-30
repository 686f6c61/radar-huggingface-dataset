# mulligan/sim-square-narrow-r02-auto-iql-n32-divl

## Resumen

`sim-square-narrow-r02-auto-iql-n32-divl` es un agente de control robótico basado en estado (state-based), publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política entrenada para la tarea simulada `sim-square-narrow`, en la que un agente debe actuar sobre un entorno estrecho tipo "square" a partir de observaciones del estado, no de imágenes ni de texto.

El checkpoint combina un actor de difusión congelado, heredado del modelo `sim-square-narrow-r02-auto-iql-n32-idql`, y un crítico distribu­cional DIVL (Distributional Inverse Value Learning) entrenado en la ronda R2 (campaña `square_narrow_r2_auto_iql_n32`). Se publican cinco semillas (seed-1 a seed-5) en carpetas separadas, todas en el paso de entrenamiento 150001, con pesos en `policy.pt` y estadísticas en `stats.json`.

Su relevancia es metodológica: forma parte de un estudio comparativo de recetas de aprendizaje por refuerzo offline/imitation (IQL automático, IDQL, DIVL) sobre una misma tarea y con evaluaciones exhaustivas en rejilla de estados iniciales retenidos (8000 rollouts por semilla), lo que permite medir varianza entre semillas y comparar variantes de crítico con el mismo actor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de `sim-square-narrow-r02-auto-iql-n32-idql`) mas critico distribu­cional DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: politica de control por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json`; `release.json` con SHA-256 de cada fichero |

Datos adicionales de la ficha: tarea `sim-square-narrow`, ronda de modelo R2, brazo `auto-iql-n32`, celda de campaña `square_narrow_r2_auto_iql_n32`, semillas 1 a 5, paso de entrenamiento 150001, tamaño del repo 1.4 GB, pipeline `robotics`.

## Arquitectura y entrenamiento

El modelo es un agente de control para el entorno simulado `sim-square-narrow`. Mantiene congelado el actor de difusión del checkpoint `sim-square-narrow-r02-auto-iql-n32-idql` y añade un crítico distribu­cional DIVL, entrenado en la ronda R2. Cada semilla (1 a 5) tiene su propia carpeta con `policy.pt` y `stats.json`, y su configuración de ejecución está referenciada en el repositorio de código de Mulligan (`release/run-configs/sim-square-narrow-r02-auto-iql-n32-divl__seed-<n>.json`).

El entrenamiento se realizó sobre tres conjuntos de datos: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación), `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` y `sim-square-narrow-c02-auto-iql-n32-policy-rollouts` (rollouts de políticas IQL automáticas con n=32). El número de tokens o transiciones, la composición exacta del dataset y los detalles del algoritmo DIVL no están disponibles en la información proporcionada. La procedencia se documenta con hashes SHA-256 en `release.json`, y las recetas de reentrenamiento están en el repositorio de código de Mulligan.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`, a partir de observaciones de estado (no imágenes ni texto).
- Política estocástica con actor de difusión congelado, combinada con un crítico distribu­cional DIVL para la selección de acciones.
- Evaluación reproducible: cinco semillas independientes con checkpoint en el paso 150001.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión ni audio.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües.

## Casos de uso

- Evaluación comparativa de recetas de RL/imitation offline: el checkpoint sirve para medir el efecto de sustituir el crítico por una variante DIVL manteniendo el actor congelado, con cinco semillas para estimar varianza.
- Reproducción de experimentos: las configuraciones de ejecución y las recetas del repositorio permiten reentrenar cada semilla y comparar resultados frente a los publicados.
- Investigación en aprendizaje por refuerzo offline con críticos distribu­cionales: el modelo es un punto de datos concreto para estudiar DIVL frente a IDQL e IQL automático en la misma tarea.
- Selección de acciones en bucle cerrado en el simulador: la política puede desplegarse en el entorno `sim-square-narrow` para generar rollouts que alimenten nuevas rondas de entrenamiento.
- Generación de datos de política para destilación o DAgger: los rollouts de la política entrenada se pueden usar como datos adicionales en rondas posteriores (como ya se hizo con `c01` y `c02`).
- Análisis de robustez entre semillas: las cinco semillas permiten estudiar la sensibilidad del resultado a la inicialización y al muestreo, con 8000 rollouts de evaluación por semilla.
- Referencia en publicaciones y benchmarks internos: sirve como línea base en la arena de evaluación del proyecto (Policy Arena) para comparar futuras variantes de la tarea `sim-square-narrow`.

## Benchmarks y rendimiento

Evaluación en rejilla de estados iniciales retenidos, dataset `sim-square-narrow-r00-r03-eval`, con N=32 por semilla y 8000 rollouts totales por semilla:

| Semilla | Dataset | N | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 6243/8000 | 78,04 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 6310/8000 | 78,88 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 6415/8000 | 80,19 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 6214/8000 | 77,68 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 6156/8000 | 76,95 % |

La tasa media entre semillas es aproximadamente 78,35 %, con un rango de 76,95 % a 80,19 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 1.4 GB para las cinco semillas, lo que sugiere checkpoints pequeños, pero no se especifican parámetros ni memoria en tiempo de ejecución.
- GPU recomendadas: no disponible. No se indica hardware de referencia para inferencia ni para entrenamiento.
- Compatibilidad con GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: los pesos son PyTorch pickles (`policy.pt`), por lo que se cargan con PyTorch en un entorno confiable. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de control).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Semillas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-narrow-r02-auto-iql-n32-divl` (este) | sim-square-narrow | Actor de difusión congelado + crítico DIVL | 5 | no aplica | MIT | Hugging Face |
| `sim-square-narrow-r02-auto-iql-n32-idql` | sim-square-narrow | Actor de difusión + crítico IDQL | no disponible | no aplica | MIT | Hugging Face (citado como origen del actor) |
| Otras variantes de la ronda R2 del proyecto Mulligan | sim-square-narrow | no disponible | no disponible | no aplica | MIT | no disponible |

No se han identificado en la información disponible otros modelos comparables fuera del proyecto Mulligan; la comparación con variantes de la misma ronda (IQL automático, IDQL) requiere consultar la arena de evaluación del proyecto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No hay información sobre sesgos de la política ni sobre su comportamiento fuera de la distribución de estados vista en entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de los LLM; en su lugar existe riesgo de acciones fuera de distribución que degraden el éxito de la tarea.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni imágenes y no tiene capacidades multilingües; está restringido a la tarea y al entorno `sim-square-narrow`. La generalización a otros entornos no está documentada.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificación con atribución y aviso de licencia; no se han indicado restricciones adicionales.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos confiables, ya que la deserialización de pickles puede ejecutar código arbitrario. La integridad se puede verificar con los SHA-256 de `release.json`.
- Los resultados de evaluación provienen de un simulador y de una rejilla de estados iniciales retenidos; no hay evidencia de transferencia a robot real en la información disponible.
- La varianza entre semillas es apreciable (76,95 % a 80,19 %), por lo que conviene reportar la media y la dispersión en lugar de una sola semilla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-n32-divl
- Actor congelado de origen: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-n32-idql
- Organización en Hugging Face: https://huggingface.co/mulligan
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Arena de evaluación: https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts
