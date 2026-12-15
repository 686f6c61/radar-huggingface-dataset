# mulligan/sim-square-narrow-r02-baseline-divl

## Resumen

`mulligan/sim-square-narrow-r02-baseline-divl` es un agente de control robótico basado en estado, publicado por el proyecto Mulligan, que combina un actor de difusión congelado (heredado del modelo `sim-square-narrow-r02-baseline-idql`) con un crítico distribuido DIVL. El modelo está entrenado específicamente para la tarea de simulación `sim-square-narrow`, un entorno de manipulación robótica en el que el agente debe resolver una tarea de tipo "square narrow" (encajar una pieza cuadrada en un hueco estrecho) a partir de observaciones de estado, no de píxeles.

El repositorio contiene cinco checkpoints, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 150001, con un tamaño total de 1,4 GB. Cada checkpoint se compone de `policy.pt` y `stats.json`. El modelo se entrenó con datos de teleoperación y rollouts de política (incluyendo DAgger) de la organización `mulligan`, y se evaluó sobre una rejilla de estados iniciales held-out con tasas de éxito del 91,6 % al 93,3 % según la semilla.

Su relevancia radica en que es un artefacto de investigación reproducible y abierto (licencia MIT) para el estudio de métodos de aprendizaje por refuerzo offline/online con críticos distribuidos (DIVL) en robótica simulada, con evaluación pública y trazabilidad de datos y configuraciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente de control basado en estado con actor de difusión congelado y crítico distribuido DIVL |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: agente de control, no LLM) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json` |
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R2 |
| Brazo (arm) | baseline |
| Celda de campaña | `square_narrow_r2_baseline_uniform_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente es un modelo de política basado en estado (no procesa imágenes ni texto) que utiliza un actor de difusión congelado, procedente del modelo `sim-square-narrow-r02-baseline-idql`, y un crítico distribuido DIVL (Distributional Implicit Q-Learning o variante distribuida de IVL/DIVL, según la nomenclatura del proyecto). El actor congelado actúa como generador de acciones y el crítico DIVL se entrena para estimar la distribución de retornos, lo que permite aplicar métodos de aprendizaje por refuerzo con regularización sobre datos offline.

El entrenamiento se realizó sobre cinco conjuntos de datos de la organización `mulligan`: teleoperación base (`sim-square-narrow-c00-teleop-baseline`), rollouts de política base en dos campañas (`c01-baseline-policy-rollouts` y `c02-baseline-policy-rollouts`) y datos de DAgger en ambas campañas (`c01-dagger-baseline` y `c02-dagger-baseline`). La celda de campaña indica `uniform_no_cf_human_only`, lo que sugiere muestreo uniforme sin contrafactuales y con datos exclusivamente humanos/teleoperados como base. No se dispone de más detalles sobre hiperparámetros, número de tokens, composición exacta del dataset ni si hubo RLHF/DPO (no aplica en robótica).

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` a partir de observaciones de estado.
- Generación de acciones mediante política de difusión congelada.
- Estimación de retornos mediante crítico distribuido DIVL.
- Evaluación reproducible sobre rejilla de estados iniciales held-out.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes conversacionales ni multilingüismo.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni capacidades multimodales.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: el modelo sirve como línea base reproducible para comparar métodos de crítico distribuido (DIVL) frente a alternativas como IDQL en la misma tarea y con los mismos datos.
- Evaluación comparativa en Policy Arena: el artefacto está pensado para ser evaluado en la plataforma pública del proyecto, permitiendo comparar checkpoints de distintas rondas y semillas.
- Reproducción de experimentos: los run-configs en el repositorio de Mulligan permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Estudio de robustez entre semillas: las cinco semillas permiten analizar la varianza del rendimiento (tasas de éxito entre 91,6 % y 93,3 %) y la estabilidad del entrenamiento.
- Desarrollo de pipelines de robótica simulada: el agente puede integrarse en entornos de simulación para generar rollouts y datos de DAgger que alimenten iteraciones posteriores del ciclo de entrenamiento.
- Benchmarking de manipulación en entornos estrechos: la tarea `sim-square-narrow` sirve como banco de pruebas para políticas de inserción de precisión en espacios reducidos.
- Base para destilación o inicialización: al ser un actor congelado con crítico entrenado, puede usarse como punto de partida para experimentos de fine-tuning o de destilación de políticas.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales held-out del dataset `sim-square-narrow-r00-r03-eval` (N = 32 por semilla):

| Semilla | Dataset | N | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 7330/8000 | 91,63 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 7367/8000 | 92,09 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 7364/8000 | 92,05 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 7462/8000 | 93,28 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 7370/8000 | 92,13 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un agente de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB y cada checkpoint individual es sustancialmente menor, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican; al tratarse de un agente de control basado en estado con actor de difusión, es probable que funcione en GPUs consumer (RTX 3060 o superiores) y en GPUs de datacenter (A100, H100) sin requisitos especiales.
- Cabe en GPU consumer: sí, presumiblemente, dado el tamaño reducido de los checkpoints.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| sim-square-narrow-r02-baseline-divl | Agente RL (actor difusión + crítico DIVL) | sim-square-narrow | No disponible | No aplica | 91,6–93,3 % éxito | MIT | Hugging Face |
| sim-square-narrow-r02-baseline-idql | Agente RL (IDQL) | sim-square-narrow | No disponible | No aplica | No disponible en la información | MIT (presumible) | Hugging Face |
| Otros checkpoints de Mulligan (rondas R0–R3) | Agentes RL | sim-square-narrow | No disponible | No aplica | No disponible | MIT (presumible) | Hugging Face / Policy Arena |

No se dispone de datos suficientes para comparar con modelos de otras organizaciones; la comparativa se limita a los artefactos del propio proyecto Mulligan.

## Limitaciones y advertencias

- Modelo específico para una única tarea (`sim-square-narrow`) y un único entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje ni multimodal: no tiene capacidades de texto, visión, audio ni tool calling.
- Los archivos `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- El rendimiento se ha evaluado únicamente en simulación sobre una rejilla de estados iniciales held-out; no hay evidencia de transferencia a robot real.
- La varianza entre semillas es reducida (91,6–93,3 %), pero no se reportan intervalos de confianza ni análisis de fallos.
- No se dispone de información sobre sesgos, límites de contexto (no aplica) ni restricciones de uso comercial más allá de la licencia MIT.
- La celda de campaña indica `human_only` y `no_cf`, lo que limita la diversidad de datos de entrenamiento y puede sesgar la política hacia las condiciones de la teleoperación.
- No se han publicado detalles de arquitectura (número de capas, dimensión de estado, tamaño de la red) ni hiperparámetros de entrenamiento en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-baseline-divl
- Actor congelado de referencia (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r02-baseline-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Plataforma Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
