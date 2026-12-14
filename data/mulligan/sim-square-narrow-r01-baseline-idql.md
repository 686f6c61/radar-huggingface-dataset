# mulligan/sim-square-narrow-r01-baseline-idql

## Resumen

`mulligan/sim-square-narrow-r01-baseline-idql` es un agente de robótica basado en estados (state-based) entrenado con el algoritmo IDQL (Implicit Q-Learning) para la tarea de simulación `sim-square-narrow`. Lo publica la organización `mulligan` dentro de su campaña de evaluación comparativa "Policy Arena", orientada a comparar políticas de control robótico en entornos simulados. El modelo no es un modelo de lenguaje: es un checkpoint de política (policy) que mapea observaciones del entorno a acciones de control.

El agente combina un actor de difusión (diffusion actor) con un crítico escalar IQL, y se distribuye como un checkpoint de PyTorch (`policy.pt`) acompañado de ficheros `stats.json` con normalizadores. El repositorio incluye cinco semillas de entrenamiento (seed-1 a seed-5), cada una en su propia carpeta, todas entrenadas hasta el paso 150001. El tamaño total del repositorio es de 1.4 GB.

Su relevancia radica en que forma parte de una infraestructura reproducible de evaluación de políticas robóticas: los datos de entrenamiento (teleoperación, rollouts de política base y DAgger) y los resultados de evaluación están publicados como datasets en Hugging Face, y las configuraciones de ejecución permiten reentrenar cada checkpoint. La licencia MIT facilita su reutilización tanto en investigación como en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion actor) con crítico escalar IQL (Implicit Q-Learning); política state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch (`policy.pt`, pickle de PyTorch) y normalizadores en `stats.json` |

## Arquitectura y entrenamiento

El agente sigue el paradigma IDQL: un actor de difusión que modela la distribución de acciones y un crítico escalar entrenado con IQL (Implicit Q-Learning) para estimar valores de acción sin necesidad de muestrear acciones fuera de la distribución del dataset. La política es state-based, es decir, consume observaciones de estado del entorno en lugar de imágenes o datos multimodales. El entrenamiento alcanza el paso 150001 en las cinco semillas publicadas (seed-1 a seed-5), y la configuración de cada ejecución está referenciada en los ficheros `release/run-configs/sim-square-narrow-r01-baseline-idql__seed-*.json` del repositorio de código de Mulligan.

Los datos de entrenamiento provienen de tres datasets publicados en la organización `mulligan`: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación), `sim-square-narrow-c01-baseline-policy-rollouts` (rollouts de la política base) y `sim-square-narrow-c01-dagger-baseline` (datos de DAgger). La celda de campaña asociada es `square_narrow_r1_baseline_uniform_no_cf_human_only`, lo que indica una configuración baseline con muestreo uniforme y datos exclusivamente humanos. No se dispone de información sobre el número total de tokens, episodios o transiciones de entrenamiento, ni sobre el uso de RLHF o DPO (no aplica en este dominio).

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`: genera acciones de control a partir de observaciones de estado del entorno.
- Política state-based: no procesa imágenes ni texto; opera sobre vectores de estado.
- Aprendizaje por imitación y refuerzo offline: entrenada con datos de teleoperación, rollouts de política y DAgger mediante IDQL.
- Actor de difusión: modela distribuciones multimodales de acciones, lo que permite representar comportamientos diversos en tareas de manipulación.
- Evaluación reproducible: cinco semillas independientes con checkpoints separados y resultados por rollout publicados.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento (no es un modelo de lenguaje).

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: el modelo sirve como referencia baseline para comparar algoritmos de imitación y RL offline (IDQL frente a IQL, CQL, TD3+BC, etc.) en la tarea `sim-square-narrow`, gracias a sus cinco semillas y a los resultados de evaluación publicados.
- Evaluación comparativa de políticas en robótica: integrado en Policy Arena, permite contrastar el rendimiento de distintas celdas de campaña (baseline, DAgger, teleoperación) sobre una rejilla común de estados iniciales held-out.
- Reproducción de experimentos: las configuraciones de ejecución referenciadas permiten reentrenar cada checkpoint desde cero con las recetas del repositorio de código de Mulligan, lo que facilita la verificación de resultados.
- Desarrollo de pipelines de simulación a realidad: el agente puede usarse como política inicial en entornos simulados de manipulación antes de transferir el control a un robot físico, aunque no hay datos publicados de transferencia real.
- Generación de datos sintéticos de entrenamiento: los rollouts de la política pueden alimentar datasets de DAgger o de evaluación para iterar sobre nuevas versiones del agente.
- Benchmarking de infraestructura de entrenamiento: el tamaño del repositorio (1.4 GB) y el formato de checkpoint permiten probar pipelines de carga, normalización y ejecución de políticas en entornos de simulación.
- Análisis de robustez entre semillas: la varianza de éxito entre las cinco semillas (6479 a 6997 éxitos sobre 8000) permite estudiar la estabilidad del entrenamiento con IDQL.

## Benchmarks y rendimiento

Evaluación sobre una rejilla de estados iniciales held-out (dataset `sim-square-narrow-r00-r03-eval`), con 8000 rollouts por semilla:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 6479/8000 | 80,99 % |
| seed-2 | 8000 | 6922/8000 | 86,53 % |
| seed-3 | 8000 | 6672/8000 | 83,40 % |
| seed-4 | 8000 | 6872/8000 | 85,90 % |
| seed-5 | 8000 | 6997/8000 | 87,46 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1.4 GB e incluye cinco checkpoints de PyTorch y normalizadores; el tamaño de un único checkpoint no se detalla.
- GPU recomendadas: no disponible. Al ser una política state-based de pequeño tamaño relativo, es probable que quepa en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible (sin datos de memoria por checkpoint).
- Opciones de despliegue: carga directa de checkpoints de PyTorch (`policy.pt`) en un entorno de simulación; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una campaña interna de Mulligan (Policy Arena) con celdas baseline, DAgger y teleoperación, pero no se han publicado métricas de modelos alternativos de terceros en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-baseline-idql | no disponible | no aplica | 80,99–87,46 % de éxito (5 semillas) | MIT | Hugging Face (mulligan) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con datos de teleoperación humana y rollouts de una política base, la política hereda las limitaciones de distribución de esos datos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización fuera de la distribución de estados observados en entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto. Su alcance se limita a la tarea `sim-square-narrow` y a observaciones de estado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal como advierte la model card.
- El modelo es state-based: no soporta entradas visuales ni multimodales, lo que limita su aplicación directa a entornos donde solo hay imágenes.
- La evaluación se realiza en simulación sobre una rejilla de estados iniciales held-out; no hay evidencia publicada de transferencia a robots físicos.
- La variabilidad entre semillas (80,99 % a 87,46 %) indica que el rendimiento depende del entrenamiento y conviene reportar la media y la desviación, no una sola semilla.
- No se dispone de información sobre el número de parámetros, la arquitectura exacta del actor de difusión ni los hiperparámetros de entrenamiento en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio de Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de entrenamiento (teleoperación): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de entrenamiento (rollouts de política base): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset de entrenamiento (DAgger): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
