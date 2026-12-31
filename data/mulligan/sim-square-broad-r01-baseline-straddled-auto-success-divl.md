# mulligan/sim-square-broad-r01-baseline-straddled-auto-success-divl

## Resumen

`mulligan/sim-square-broad-r01-baseline-straddled-auto-success-divl` es un agente robótico basado en estado que forma parte del proyecto Mulligan (arXiv:2610.05882), una iniciativa de investigación sobre aprendizaje por refuerzo y agentes de control para tareas de manipulación simulada. El modelo combina un actor difusor congelado (heredado del checkpoint `sim-square-broad-r01-baseline-straddled-auto-success-idql`) con un crítico distribucional DIVL, y se entrena sobre tres conjuntos de datos de teleoperación, rollouts de política base y DAgger.

La ficha corresponde a la ronda R1 del brazo `baseline-straddled-auto-success` dentro de la celda de campaña `square_broad_r1_baseline_uniform_no_cf_straddled_auto_success`, con cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 250001. El repositorio ocupa 1,4 GB e incluye los pesos `policy.pt` y el fichero `stats.json` por semilla.

Su relevancia es metodológica: sirve como línea base reproducible para comparar variantes de agentes DIVL en la tarea `sim-square-broad`, con evaluaciones públicas en Policy Arena y resultados por rollout en el dataset `sim-square-broad-r00-r03-eval`. No es un modelo de lenguaje ni un modelo multimodal de propósito general, sino una política de control para robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor difusor congelado y critico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (agente basado en estado, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de control robótico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, `stats.json`), pickles de PyTorch |

## Arquitectura y entrenamiento

El modelo es un agente de control robótico basado en estado. La política (actor) es un modelo difusor congelado procedente del checkpoint `sim-square-broad-r01-baseline-straddled-auto-success-idql`, mientras que el crítico emplea una formulación distribucional DIVL (Distributional Implicit Value Learning, según la nomenclatura del proyecto). El entrenamiento se realiza por refuerzo con datos procedentes de tres fuentes: teleoperación base (`sim-square-broad-c00-teleop-baseline`), rollouts de la política base (`sim-square-broad-c01-baseline-policy-rollouts`) y datos de DAgger (`sim-square-broad-c01-dagger-baseline`).

Se publican cinco checkpoints independientes, uno por semilla (seed-1 a seed-5), todos entrenados hasta el paso 250001. Cada carpeta incluye su configuración de ejecución en `release/run-configs/` del repositorio de código de Mulligan, y las recetas permiten reentrenar cada checkpoint. El repositorio registra el SHA-256 de cada fichero en `release.json`. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni detalles de la función de recompensa o del proceso de optimización.

## Capacidades

- Control robótico basado en estado para la tarea `sim-square-broad` (manipulación simulada).
- Política de acción generada mediante actor difusor congelado.
- Estimación de valor mediante crítico distribucional DIVL.
- Evaluación reproducible en rejilla de estados iniciales held-out (N=32 por semilla, 30 000 rollouts por semilla en el dataset de evaluación).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.
- No se documenta soporte multilingüe (no aplica).

## Casos de uso

- Línea base reproducible para investigación en RL robótico: el modelo sirve como referencia (`baseline-straddled-auto-success`) frente a la cual comparar variantes de agentes DIVL en la tarea `sim-square-broad`, gracias a sus cinco semillas y a las evaluaciones públicas en Policy Arena.
- Evaluación comparativa de algoritmos de crítico: al mantener el actor congelado y variar solo el crítico DIVL, permite aislar el efecto del componente de valor en el rendimiento de la política.
- Reproducción de experimentos: las configuraciones de ejecución en `release/run-configs/` y las recetas del repositorio de código permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Análisis de robustez por semilla: los cinco checkpoints (seed-1 a seed-5) permiten estudiar la varianza entre semillas en la tasa de éxito (entre 18 212/30 000 y 18 857/30 000 en la evaluación held-out).
- Punto de partida para fine-tuning o DAgger adicional: al ser un agente basado en estado con datos de DAgger asociados, puede usarse como inicialización para campañas posteriores de recogida de datos y refinamiento.
- Integración en pipelines de simulación para benchmarking: el formato PyTorch (`policy.pt`, `stats.json`) permite cargar la política en entornos de simulación compatibles con el framework de Mulligan para evaluar generalización en nuevas rejillas de estados iniciales.

## Benchmarks y rendimiento

Evaluaciones en rejilla de estados iniciales held-out (dataset `sim-square-broad-r00-r03-eval`, N=32 por semilla, 30 000 rollouts por semilla):

| Semilla | N | Éxitos / Total | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 18 667 / 30 000 | 62,22 % |
| seed-2 | 32 | 18 358 / 30 000 | 61,19 % |
| seed-3 | 32 | 18 607 / 30 000 | 62,02 % |
| seed-4 | 32 | 18 212 / 30 000 | 60,71 % |
| seed-5 | 32 | 18 857 / 30 000 | 62,86 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 1,4 GB, lo que sugiere que cada checkpoint individual es de tamaño reducido y probablemente cabe en GPU consumer, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada explícitamente; por el tamaño del repositorio (1,4 GB para cinco semillas más metadatos), es plausible que cada checkpoint quepa en GPUs consumer, pero no se documenta.
- Opciones de despliegue: carga directa de `policy.pt` y `stats.json` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de control).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-broad-r01-baseline-straddled-auto-success-divl` (este) | Agente RL robótico (actor difusor + crítico DIVL) | no disponible | no aplica | 60,71 %–62,86 % éxito en eval held-out | MIT | Hugging Face |
| `sim-square-broad-r01-baseline-straddled-auto-success-idql` | Agente RL robótico (actor origen, congelado aquí) | no disponible | no aplica | no disponible en esta ficha | MIT (según proyecto) | Hugging Face |
| Otras variantes de la campaña `square_broad_r1` | Agentes RL robóticos | no disponible | no aplica | no disponible | MIT (según proyecto) | Hugging Face (organización `mulligan`) |

No se dispone de datos suficientes para comparar con modelos externos al proyecto Mulligan.

## Limitaciones y advertencias

- Es un agente de control robótico específico para la tarea `sim-square-broad`; no es un modelo de lenguaje ni multimodal y no debe evaluarse con benchmarks de NLP.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, según advierte la propia model card.
- El actor está congelado y procede de otro checkpoint (`...-idql`); el rendimiento depende de la calidad de ese actor y no se puede atribuir únicamente al crítico DIVL.
- La tasa de éxito en evaluación held-out se sitúa en torno al 61–63 %, lo que implica una tasa de fallo cercana al 38 %; no es un modelo apto para despliegue en producción sin validación adicional.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de modelo.
- La licencia MIT permite uso comercial, pero no se documentan garantías ni soporte.
- No se especifican detalles de la función de recompensa, del entorno de simulación ni de la distribución de estados iniciales, lo que limita la reproducibilidad fuera del framework de Mulligan.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; es un artefacto de investigación reciente (creado en septiembre de 2026), no un modelo consolidado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/mulligan/sim-square-broad-r01-baseline-straddled-auto-success-divl
- Hugging Face (actor origen): https://huggingface.co/mulligan/sim-square-broad-r01-baseline-straddled-auto-success-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts base: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
