# mulligan/sim-square-broad-r02-mining-no-cf-divl

## Resumen

`sim-square-broad-r02-mining-no-cf-divl` es un agente de control robótico basado en estado (state-based) publicado por el proyecto Mulligan, un entorno de investigación que entrena y evalúa políticas de manipulación en simulación. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo compuesta por un actor de difusión congelado (heredado del checkpoint `sim-square-broad-r02-mulligan-no-cf-idql`) y un crítico distribucional DIVL, empaquetados en `policy.pt` y `stats.json`. El repositorio ocupa 1,4 GB e incluye cinco semillas de entrenamiento independientes.

El modelo resuelve la tarea `sim-square-broad`, una variante de manipulación en la que el agente debe ejecutar una política entrenada hasta el paso 250001 con datos de teleoperación SOBOL, DAgger y rollouts de política. Su relevancia es metodológica: forma parte de una campaña comparativa por celdas (`square_broad_r2_mulligan_no_cf_human_only`) que permite medir la reproducibilidad y la varianza entre semillas de un mismo algoritmo de RL, algo poco habitual en repositorios de robótica abiertos.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; muchos parámetros propios de un modelo generativo (contexto, cuantización, idiomas) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de RL: actor de difusión congelado + crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json` |
| Tarea | `sim-square-broad` (manipulación en simulación) |
| Ronda del modelo | R2 |
| Brazo experimental | `mulligan-no-cf` |
| Celda de campaña | `square_broad_r2_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |
| Descargas / likes | 0 / 0 |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

La política combina dos componentes. El actor es un modelo de difusión congelado, tomado tal cual del checkpoint `sim-square-broad-r02-mulligan-no-cf-idql`; no se reentrena en esta ronda. El crítico es una red DIVL (Distributional Implicit Value Learning), que estima una distribución de retorno en lugar de un valor escalar, lo que en principio mejora la estabilidad del aprendizaje en tareas de manipulación con recompensas dispersas. El agente opera sobre observaciones de estado, no sobre píxeles, y produce acciones de control directamente.

El entrenamiento usa cinco semillas independientes, cada una con su propio fichero de configuración en `release/run-configs/sim-square-broad-r02-mulligan-no-cf-divl__seed-{1..5}.json`, y se detiene en el paso 250001. La mezcla de datos proviene de cinco datasets: teleoperación SOBOL (`c00-teleop-sobol`), agregación DAgger en dos rondas (`c01-dagger-mulligan-no-cf`, `c02-dagger-mulligan-no-cf`), rollouts de la política SOBOL (`c01-sobol-policy-rollouts`) y rollouts de la propia política Mulligan (`c02-mulligan-policy-rollouts`). No se documenta el número de transiciones, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Control robótico de manipulación en simulación para la tarea `sim-square-broad`, con observaciones basadas en estado.
- Generación de acciones mediante un actor de difusión congelado, lo que permite reutilizar la política base sin reentrenar el generador de acciones.
- Estimación distribucional de valor mediante el crítico DIVL, útil para análisis de incertidumbre durante la evaluación.
- Reproducibilidad por semilla: cinco checkpoints independientes permiten medir varianza entre ejecuciones.
- Integración con el ecosistema Mulligan (Policy Arena) para comparar evaluaciones entre brazos y rondas.
- No soporta tool calling, function calling, agentes multi-paso conversacionales, capacidades multilingües ni visión. No dispone de modo thinking ni de procesamiento de audio.

## Casos de uso

- Evaluación comparativa de algoritmos de RL: el checkpoint sirve como referencia del brazo `mulligan-no-cf` frente a otros brazos de la misma celda de campaña, usando la misma rejilla de estados iniciales retenidos.
- Estudio de varianza entre semillas: con cinco semillas y 32 rollouts por semilla, se puede cuantificar la dispersión del éxito (entre 23785/30000 y 24989/30000) y decidir si una mejora es significativa.
- Punto de partida para DAgger adicional: al estar entrenado con datos DAgger de las rondas c01 y c02, es un candidato natural para generar nuevas correcciones humanas o de experto.
- Investigación sobre críticos distribucionales: el componente DIVL puede aislarse para analizar cómo la distribución de retorno afecta a la estabilidad del entrenamiento frente a críticos escalares.
- Reproducción de experimentos: los ficheros de configuración por semilla permiten relanzar exactamente cada entrenamiento en el repositorio de código de Mulligan.
- Benchmark interno de manipulación: la tarea `sim-square-broad` y su rejilla de evaluación (`sim-square-broad-r00-r03-eval`) permiten comparar políticas de distintas rondas con una métrica común de éxitos sobre 30000 rollouts por semilla.
- Análisis de robustez ante estados iniciales: la rejilla retenida de estados iniciales permite estudiar en qué regiones del espacio de estados falla la política.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales retenidos del dataset `sim-square-broad-r00-r03-eval`, con 32 rollouts por semilla:

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 24989/30000 | 83,30 % |
| seed-2 | 32 | 23785/30000 | 79,28 % |
| seed-3 | 32 | 24196/30000 | 80,65 % |
| seed-4 | 32 | 24399/30000 | 81,33 % |
| seed-5 | 32 | 24501/30000 | 81,67 % |

La media de las cinco semillas se sitúa en torno al 81,25 %, con una dispersión de aproximadamente 4 puntos porcentuales entre el mejor y el peor caso. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de los parámetros no se documenta; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints.
- GPU recomendadas: no disponible. Al ser una política de control en simulación, probablemente se ejecute en CPU o en GPU de gama media, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada; no disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Paso de entrenamiento | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-broad-r02-mining-no-cf-divl` (este) | Actor de difusión + crítico DIVL | `sim-square-broad` | 250001 | 5 | MIT | Hugging Face |
| `sim-square-broad-r02-mulligan-no-cf-idql` | Actor de difusión + crítico IDQL (origen del actor) | `sim-square-broad` | no disponible | no disponible | MIT (presumible) | Hugging Face |
| Otros brazos de la campaña `square_broad_r2` | no disponible | `sim-square-broad` | no disponible | no disponible | no disponible | Policy Arena / Hugging Face |

La comparación con alternativas externas al ecosistema Mulligan no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) y de un único brazo experimental; no es generalizable a otras tareas sin reentrenamiento.
- Los `.pt` son pickles de PyTorch: solo deben cargarse en entornos de confianza, tal como advierte la propia model card.
- La evaluación reporta 32 rollouts por semilla pero éxitos sobre 30000; conviene verificar en el dataset de evaluación cómo se contabilizan los episodios antes de comparar tasas.
- Varianza entre semillas de unos 4 puntos porcentuales: las diferencias pequeñas entre brazos pueden no ser significativas.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución; en robótica, el riesgo principal es la generalización a estados iniciales no vistos.
- Licencia MIT, por lo que el uso comercial está permitido, pero sin garantías ni soporte del autor.
- No se documentan requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar un despliegue.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mining-no-cf-divl
- Checkpoint de origen del actor: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset de rollouts SOBOL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
- Dataset de rollouts Mulligan: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
