# mulligan/sim-square-broad-r02-sobol-free-cf-divl

## Resumen

`sim-square-broad-r02-sobol-free-cf-divl` es un agente de control para robótica basado en estado (state-based), publicado por el autor `mulligan` dentro del proyecto Mulligan, una plataforma de entrenamiento y evaluación de políticas de control. No es un modelo de lenguaje: es un checkpoint de política (actor congelado más crítico) entrenado para resolver la tarea de manipulación simulada `sim-square-broad`. El repositorio contiene cinco carpetas (`seed-1` a `seed-5`), una por semilla de entrenamiento, con los ficheros `policy.pt` y `stats.json`.

La arquitectura combina un actor de difusión congelado, heredado del checkpoint `sim-square-broad-r02-sobol-with-cf-idql`, con un crítico DIVL (Distributional Implicit Value Learning) entrenado en esta ronda. El entrenamiento se realizó hasta el paso 250001 y se apoya en un pipeline de datos que incluye teleoperación, DAgger con correcciones humanas y rollouts de políticas previas. El tamaño total del repositorio es de 1,4 GB.

Su relevancia es acotada pero clara: sirve como referencia reproducible para evaluar si un crítico distributional mejora la selección de acciones sobre un actor de difusión fijo en una tarea de manipulación concreta, con cinco semillas independientes y un conjunto de evaluación held-out de 32 estados iniciales por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado + crítico DIVL (distributional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (agente state-based, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), más `stats.json` y `release.json` |
| Tarea | `sim-square-broad` (manipulación simulada) |
| Ronda del modelo | R2 |
| Brazo experimental | `sobol-with-cf` |
| Celda de campaña | `square_broad_r2_sobol_with_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un agente de control con dos componentes: un actor de difusión congelado, tomado del checkpoint `sim-square-broad-r02-sobol-with-cf-idql`, y un crítico DIVL entrenado en esta ronda. El actor genera acciones mediante un proceso de difusión; el crítico distributional estima la distribución de retornos y se usa para seleccionar o puntuar acciones. El hecho de que el actor esté congelado aísla el efecto del crítico: cualquier diferencia de rendimiento respecto al modelo padre es atribuible al nuevo crítico y a la receta de entrenamiento.

Los datos de entrenamiento provienen de cinco datasets: teleoperación con muestreo Sobol (`c00-teleop-sobol`), DAgger con correcciones humanas en dos rondas (`c01-dagger-sobol-with-cf` y `c02-dagger-sobol-with-cf`) y rollouts de políticas en dos rondas (`c01-sobol-policy-rollouts` y `c02-mulligan-policy-rollouts`). La composición exacta en número de transiciones no está disponible en la información proporcionada. El entrenamiento se ejecutó hasta el paso 250001 en cada una de las cinco semillas, con configuraciones de ejecución referenciadas en el repositorio de código de Mulligan (`release/run-configs/...`), que permiten reproducir cada checkpoint.

## Capacidades

- Control de un robot simulado en la tarea `sim-square-broad`, con observaciones de estado y acciones continuas.
- Selección de acciones guiada por un crítico distributional, que modela la incertidumbre del retorno en lugar de un valor escalar.
- Reproducibilidad por semilla: cinco checkpoints independientes con la misma receta.
- Evaluación estandarizada sobre una rejilla de estados iniciales held-out.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación comparativa de críticos: usar los cinco checkpoints como línea base DIVL frente a variantes IDQL u otros críticos sobre el mismo actor congelado, midiendo la tasa de éxito en la rejilla held-out.
- Reproducción de experimentos: las configuraciones de ejecución referenciadas permiten reentrenar cada semilla y verificar la variabilidad entre semillas en la tarea `sim-square-broad`.
- Estudio de estabilidad entre semillas: con cinco semillas y 30000 rollouts de evaluación por semilla, es posible analizar la dispersión del rendimiento y detectar si el crítico introduce varianza excesiva.
- Investigación en aprendizaje por imitación con DAgger: los datasets de correcciones humanas permiten analizar cómo la incorporación de correcciones en dos rondas afecta a la política final.
- Punto de partida para fine-tuning del crítico: al mantener el actor congelado, se puede sustituir o reentrenar únicamente el crítico con nuevos datos sin tocar el generador de acciones.
- Integración en pipelines de simulación: el formato `.pt` permite cargar la política en entornos PyTorch para despliegue en simuladores o en bancos de pruebas de robótica antes de transferir a hardware.

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre una rejilla de estados iniciales held-out, con 32 estados por semilla y 30000 rollouts de evaluación por semilla.

| Semilla | Estados iniciales (N) | Éxitos / rollouts | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 23130 / 30000 | 77,10 % |
| seed-2 | 32 | 24382 / 30000 | 81,27 % |
| seed-3 | 32 | 23530 / 30000 | 78,43 % |
| seed-4 | 32 | 23249 / 30000 | 77,50 % |
| seed-5 | 32 | 22979 / 30000 | 76,60 % |

La media de las cinco semillas es del 78,18 % y el rango va del 76,60 % al 81,27 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 1,4 GB para cinco semillas, lo que sugiere un checkpoint individual del orden de cientos de MB, pero no se especifica el número de parámetros.
- GPU recomendadas: no disponible. Al ser una política de control con actor de difusión, se espera que quepa en GPUs de consumo, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño de fichero, pero no está confirmado en la información disponible.
- Opciones de despliegue: carga directa en PyTorch (`.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Crítico | Semillas | Licencia | Tasa de éxito reportada |
|---|---|---|---|---|---|---|
| `sim-square-broad-r02-sobol-free-cf-divl` (este) | sim-square-broad | Difusión congelado | DIVL | 5 | MIT | 76,60–81,27 % |
| `sim-square-broad-r02-sobol-with-cf-idql` | sim-square-broad | Difusión | IDQL | no disponible | MIT | no disponible |
| Otros checkpoints de la campaña Mulligan | sim-square-broad | no disponible | no disponible | no disponible | MIT | no disponible |

La comparación directa más relevante es con el modelo padre `sim-square-broad-r02-sobol-with-cf-idql`, del que procede el actor congelado; la model card no incluye sus métricas de evaluación en la información proporcionada.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-broad`) y de un entorno simulado; no hay evidencia de transferencia a otros dominios o a hardware real.
- El actor está congelado: el modelo no puede mejorar la política generadora de acciones, solo la selección mediante el crítico.
- Los `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- La varianza entre semillas es apreciable (76,60 % a 81,27 %), por lo que conviene evaluar con varias semillas antes de extraer conclusiones.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo generativo de texto.
- La licencia MIT permite uso comercial, pero no se especifican patentes ni restricciones adicionales sobre los datasets de origen.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-sobol-free-cf-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r02-sobol-with-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger ronda 1: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
- Dataset de rollouts ronda 1: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger ronda 2: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-sobol-with-cf
- Dataset de rollouts ronda 2: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
