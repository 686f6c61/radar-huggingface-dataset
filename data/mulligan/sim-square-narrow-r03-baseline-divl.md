# mulligan/sim-square-narrow-r03-baseline-divl

## Resumen

`mulligan/sim-square-narrow-r03-baseline-divl` es un agente robótico basado en estado (state-based) publicado por el proyecto Mulligan, entrenado para la tarea de simulación `sim-square-narrow`. No es un modelo de lenguaje: es una política de control que combina un actor de difusión congelado, heredado del checkpoint `sim-square-narrow-r03-baseline-idql`, con un crítico distribuicional DIVL (Distributional Inverse/Value Learning, segun la nomenclatura del propio autor). El artefacto publicado contiene los pesos de la política en `policy.pt` junto con estadísticas de normalización en `stats.json`.

El modelo pertenece a la ronda R3 de una campaña experimental denominada `square_narrow_r3_baseline_uniform_no_cf_human_only`, y se distribuye con cinco checkpoints independientes, uno por semilla (seeds 1 a 5), todos ellos en el paso de entrenamiento 150001. Su relevancia es acotada: se trata de un baseline de investigación dentro de un ecosistema cerrado de simulación robótica, no de un modelo de propósito general, y su interés radica en servir como referencia reproducible para comparar métodos de aprendizaje por refuerzo y imitación en la tarea `sim-square-narrow`.

El repositorio ocupa 1,4 GB y no registra descargas ni valoraciones en el momento de la consulta. La licencia es MIT y los pesos se distribuyen en formato PyTorch pickle (`.pt`), lo que exige cargarlos únicamente en entornos de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión (actor congelado) con crítico distribuicional DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el agente opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; los pesos son `policy.pt` en precisión nativa de PyTorch) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) más `stats.json`; un directorio por semilla (seed-1 a seed-5) |

## Arquitectura y entrenamiento

La arquitectura es un agente de control basado en estado con dos componentes diferenciados: un actor de difusión congelado, procedente del modelo `sim-square-narrow-r03-baseline-idql`, y un crítico distribuicional DIVL entrenado en esta ronda. El actor genera acciones mediante un proceso de difusión, mientras que el crítico estima una distribución de retornos en lugar de un valor escalar, lo que en la literatura de RL suele mejorar la estabilidad del aprendizaje. El repositorio incluye cinco semillas entrenadas hasta el paso 150001, lo que permite evaluar la varianza entre ejecuciones.

El entrenamiento se realizó sobre seis conjuntos de datos del propio proyecto Mulligan: `sim-square-narrow-c00-teleop-baseline` (teleoperación humana), `sim-square-narrow-c01-baseline-policy-rollouts`, `sim-square-narrow-c01-dagger-baseline`, `sim-square-narrow-c02-baseline-policy-rollouts`, `sim-square-narrow-c02-dagger-baseline` y `sim-square-narrow-c03-dagger-baseline`. La nomenclatura indica una mezcla de datos de teleoperación, rollouts de políticas base y datos agregados mediante DAgger (Dataset Aggregation), una técnica de imitación iterativa que corrige la distribución de estados visitados por la política. La celda de campaña `square_narrow_r3_baseline_uniform_no_cf_human_only` sugiere un muestreo uniforme y ausencia de *counterfactuals*, restringido a datos humanos. No se documenta el número total de tokens, episodios ni la composición exacta de cada dataset.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`, con observaciones basadas en estado (no en imagen).
- Generación de acciones mediante política de difusión con actor congelado.
- Estimación distribuicional de retornos mediante el crítico DIVL.
- Ejecución determinista o estocástica según la configuración de muestreo del actor de difusión (no documentada en la model card).
- Evaluación reproducible sobre una rejilla de estados iniciales *held-out*.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, capacidades de agente conversacional ni soporte multilingüe.

## Casos de uso

- **Referencia base para experimentos de RL en robótica**: el modelo sirve como línea base (`baseline`) contra la que comparar variantes de la campaña R3 (por ejemplo, métodos con *counterfactuals* o con datos sintéticos), gracias a sus cinco semillas y a su evaluación sobre una rejilla fija de estados iniciales.
- **Reproducción de resultados de investigación**: los ficheros `release.json` con hashes SHA-256 y los run-configs del repositorio de Mulligan permiten reconstruir el entrenamiento y verificar las métricas publicadas en Policy Arena.
- **Estudio de la varianza entre semillas**: los cinco checkpoints (seeds 1 a 5) permiten analizar la dispersión de éxito entre ejecuciones, que en la evaluación oscila entre 7448/8000 y 7645/8000.
- **Punto de partida para fine-tuning con DAgger**: al estar entrenado sobre datos de teleoperación y DAgger, el checkpoint puede servir como inicialización para nuevas rondas de agregación de datos en la misma tarea.
- **Integración en pipelines de simulación**: el agente puede cargarse en un entorno de simulación compatible con la tarea `sim-square-narrow` para generar rollouts de política que alimenten datasets de entrenamiento posteriores.
- **Auditoría de metodología de evaluación**: los resultados por rollout en el dataset `sim-square-narrow-r00-r03-eval` permiten reproducir el cálculo de tasas de éxito y detectar posibles sesgos en la rejilla de evaluación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los de la evaluación sobre la rejilla de estados iniciales *held-out* del dataset `sim-square-narrow-r00-r03-eval` (N = 32 por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 7554/8000 | 94,43 % |
| seed-2 | 32 | 7645/8000 | 95,56 % |
| seed-3 | 32 | 7595/8000 | 94,94 % |
| seed-4 | 32 | 7455/8000 | 93,19 % |
| seed-5 | 32 | 7448/8000 | 93,10 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje. Tampoco se proporcionan métricas de retorno, longitud de episodio ni comparativas numéricas con otras variantes de la campaña.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints más estadísticas; el tamaño de un único `policy.pt` no se detalla, pero por el tamaño total es plausible que cada checkpoint sea de decenas o cientos de megabytes.
- **GPU recomendadas**: no disponible. Al ser un agente de control basado en estado con actor de difusión, es probable que pueda ejecutarse en GPU de consumo, pero no se documenta.
- **Compatibilidad con GPU de consumo**: no confirmada en la información proporcionada.
- **Opciones de despliegue**: carga directa con PyTorch (`torch.load` sobre `policy.pt`, en entorno de confianza por ser pickle). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles. La inferencia de un actor de difusión implica múltiples pasos de denoising por acción, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r03-baseline-divl` | Actor de difusión + crítico DIVL | `sim-square-narrow` | 5 | MIT | Hugging Face |
| `mulligan/sim-square-narrow-r03-baseline-idql` | Actor de difusión (origen del actor congelado) | `sim-square-narrow` | no disponible | no disponible | Hugging Face |
| Otras variantes de la campaña R3 de Mulligan | no disponible | `sim-square-narrow` | no disponible | no disponible | Hugging Face (organización `mulligan`) |

No se dispone de información suficiente para comparar parámetros, contexto o rendimiento con alternativas externas al proyecto Mulligan. La comparativa más directa es con el modelo del que proviene el actor congelado (`sim-square-narrow-r03-baseline-idql`), pero no se han proporcionado sus métricas ni especificaciones.

## Limitaciones y advertencias

- **Modelo de nicho**: no es un modelo de lenguaje ni un modelo multimodal; no debe evaluarse con benchmarks de NLP ni usarse para tareas de texto, código o visión.
- **Riesgo de alucinación**: no aplica en el sentido habitual, pero sí existe riesgo de generalización deficiente fuera de la distribución de estados de la tarea `sim-square-narrow`.
- **Dependencia del entorno**: el agente requiere el simulador y la definición exacta de la tarea `sim-square-narrow`; no se documenta compatibilidad con otros entornos.
- **Formato pickle**: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte la propia model card.
- **Datos de entrenamiento limitados**: la celda `human_only` y la ausencia de *counterfactuals* restringen la cobertura de estados; el rendimiento fuera de la rejilla de evaluación puede degradarse.
- **Varianza entre semillas**: la tasa de éxito varía entre el 93,10 % y el 95,56 %, una dispersión de más de dos puntos porcentuales que conviene tener en cuenta al comparar con otras variantes.
- **Licencia MIT**: permite uso comercial y modificación, pero no se documentan garantías ni soporte.
- **Documentación incompleta**: no se publican parámetros, arquitectura detallada del crítico, hiperparámetros de difusión ni tiempos de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-divl
- Actor congelado de origen: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
