# mulligan/sim-square-broad-r03-mining-no-cf-divl

## Resumen

`mulligan/sim-square-broad-r03-mining-no-cf-divl` es un agente de control robótico basado en estado (state-based), no un modelo de lenguaje. Forma parte del proyecto Mulligan, un banco de experimentos de aprendizaje por refuerzo para robótica que publica políticas entrenadas junto con sus configuraciones de ejecución, semillas y conjuntos de datos de evaluación. El modelo combina un actor de difusión congelado, heredado del checkpoint `sim-square-broad-r03-mulligan-no-cf-idql`, con un crítico distribucional DIVL entrenado específicamente en esta variante.

La tarea objetivo es `sim-square-broad`, un escenario de manipulación en simulación con espacio de acciones amplio. El repositorio contiene cinco checkpoints, uno por semilla (1 a 5), todos en el paso de entrenamiento 250001, con un tamaño total de 1,4 GB en formato PyTorch (`policy.pt` y `stats.json`).

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una ablación concreta (arm `mulligan-no-cf`, campaña `square_broad_r3_mulligan_no_cf_human_only`) dentro de una comparativa más amplia de métodos de RL para robótica. No es un modelo de propósito general ni sustituye a un LLM o a un modelo de visión-lenguaje-acción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado de `sim-square-broad-r03-mulligan-no-cf-idql`) más crítico distribucional DIVL; agente state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) más `stats.json` y `release.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El agente se compone de dos piezas. La primera es un actor de difusión congelado, tomado tal cual del checkpoint `sim-square-broad-r03-mulligan-no-cf-idql`; la segunda es un crítico con formulación distribucional DIVL que se entrena en esta variante. La política opera sobre observaciones de estado del simulador, no sobre píxeles ni texto, y produce acciones continuas para la tarea `sim-square-broad`.

El entrenamiento se realizó en cinco semillas independientes, cada una con su propio fichero de configuración en `release/run-configs/sim-square-broad-r03-mulligan-no-cf-divl__seed-N.json`, todas detenidas en el paso 250001. Los datos provienen de una mezcla de teleoperación con SOBOL (`sim-square-broad-c00-teleop-sobol`), iteraciones de DAgger con la política Mulligan sin contrafactuales (`c01`, `c02`, `c03`) y rollouts de política de las rondas `c01`, `c02` y `c03`. El sufijo `no-cf` indica la ausencia de contrafactuales en el pipeline de recogida de datos. No se detalla en la información disponible el número total de transiciones, la composición exacta del dataset ni si hubo ajuste fino posterior con RLHF o DPO, algo por otra parte impropio de este tipo de política.

## Capacidades

- Control robótico por imitación y refuerzo en el entorno simulado `sim-square-broad`.
- Generación de acciones continuas a partir de observaciones de estado, mediante muestreo del actor de difusión.
- Estimación de valor distribucional a través del crítico DIVL, utilizable para evaluación o para entrenamiento posterior.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuración de ejecución publicada.
- Evaluación sobre una rejilla de estados iniciales retenidos, con resultados por rollout en el dataset `sim-square-broad-r00-r03-eval`.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento; no es un modelo generativo de texto.

## Casos de uso

- Reproducción de experimentos de RL robótico: cargar `policy.pt` con la configuración de la semilla correspondiente y replicar el paso 250001 para verificar los resultados publicados en la rejilla de evaluación.
- Ablación controlada de contrafactuales: comparar esta variante `no-cf` con su contraparte con contrafactuales para aislar el efecto de esa decisión de diseño en la tasa de éxito.
- Línea base en investigación de DAgger: usar los checkpoints como referencia frente a nuevas rondas de agregación de datos en la misma tarea.
- Estudio de estabilidad entre semillas: las cinco semillas permiten medir varianza de la política sin reentrenar, algo útil para dimensionar intervalos de confianza en publicaciones.
- Evaluación de críticos distribucionales: el crítico DIVL puede analizarse por separado para estudiar calibración de valores en tareas de manipulación con espacio de acciones amplio.
- Docencia y divulgación en RL aplicado: el tamaño reducido del repositorio (1,4 GB) y la licencia MIT facilitan su uso en cursos y talleres sobre políticas de difusión.
- Integración en pipelines de simulación a gran escala: al ser state-based y ligero, puede ejecutarse en paralelo en muchos entornos simulados sin necesidad de GPU de gama alta.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la rejilla de estados iniciales retenidos del dataset `sim-square-broad-r00-r03-eval`, con 32 episodios por semilla y 30000 rollouts agregados por semilla:

| Semilla | Episodios | Éxitos / total | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 26194 / 30000 | 87,31 % |
| seed-2 | 32 | 26110 / 30000 | 87,03 % |
| seed-3 | 32 | 25564 / 30000 | 85,21 % |
| seed-4 | 32 | 25392 / 30000 | 84,64 % |
| seed-5 | 32 | 25772 / 30000 | 85,91 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es un LLM. Tampoco se ofrecen comparaciones numéricas con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB y cada checkpoint individual es una fracción de ese tamaño, por lo que cabe holgadamente en cualquier GPU consumer reciente.
- GPU recomendadas: no se especifican; por el tamaño, una RTX 3060 o superior es suficiente para inferencia de una sola política. Para barridos masivos en paralelo conviene una A100 o H100.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del artefacto.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Dependen del coste de muestreo del actor de difusión y del simulador empleado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r03-mining-no-cf-divl` | Política de difusión + crítico DIVL | no disponible | no aplica | MIT | Hugging Face |
| `mulligan/sim-square-broad-r03-mulligan-no-cf-idql` | Política de difusión + crítico IDQL (actor origen) | no disponible | no aplica | MIT | Hugging Face |
| Políticas de imitación tipo ACT o Diffusion Policy | Política de imitación | variable | no aplica | variable | Repositorios públicos |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el único contraste fiable es con el checkpoint `idql` del que procede el actor congelado.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) y de un único entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades conversacionales.
- Los `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal como advierte la model card.
- No se documentan sesgos, pero al entrenarse con teleoperación humana y rollouts de política puede heredar sesgos de la distribución de demostraciones.
- Riesgo de alucinación no aplica en el sentido habitual; sí existe riesgo de acciones fuera de distribución ante estados iniciales no vistos.
- La licencia MIT permite uso comercial, pero no hay garantías de rendimiento fuera del simulador ni validación en hardware real documentada.
- La ausencia de contrafactuales (`no-cf`) puede limitar la cobertura de estados en comparación con variantes que sí los incorporan.
- No se publican detalles sobre el número de parámetros, la arquitectura interna exacta ni los hiperparámetros de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mining-no-cf-divl
- Checkpoint de origen del actor: https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan-no-cf
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
