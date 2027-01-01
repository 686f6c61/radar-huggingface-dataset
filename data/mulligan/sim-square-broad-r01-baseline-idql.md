# mulligan/sim-square-broad-r01-baseline-idql

## Resumen

`sim-square-broad-r01-baseline-idql` es un agente de control robótico basado en estados (state-based) publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882). Implementa el algoritmo IDQL (Implicit Q-Learning con actor de difusión), en el que un actor generativo de tipo diffusion model se combina con un crítico escalar IQL para seleccionar acciones a partir de observaciones del entorno. El checkpoint distribuido corresponde a la ronda R1, brazo "baseline", de la tarea de simulación `sim-square-broad`.

El repositorio incluye cinco carpetas (`seed-1` a `seed-5`) con un checkpoint PyTorch (`policy.pt`) y normalizadores (`stats.json`) por semilla, todos entrenados hasta el paso 250.001. En la evaluación sobre una rejilla de estados iniciales no vista (`sim-square-broad-r00-r03-eval`), cada semilla alcanza entre 19.076 y 19.414 éxitos sobre 30.000 rollouts, lo que sitúa la tasa de éxito en torno al 63,6-64,7 %. Es relevante como línea base reproducible y abierta (licencia MIT) para comparar métodos de imitation learning y offline RL en robótica simulada.

No es un modelo de lenguaje: no procesa ni genera texto, no tiene ventana de contexto en el sentido habitual y sus "parámetros" corresponden a redes neuronales de política y crítica cuyo recuento no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política basada en estados, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` para normalizadores |

## Arquitectura y entrenamiento

El modelo es un agente IDQL compuesto por dos componentes: un actor de difusión que modela la distribución de acciones condicionada al estado y un crítico escalar entrenado con Implicit Q-Learning (IQL). En inferencia, el actor genera muestras de acción y el crítico puntúa las candidatas para seleccionar la acción final, un esquema típico de offline RL que evita consultar el entorno durante el aprendizaje. La información disponible no detalla el número de capas, dimensión de las representaciones ni pasos de difusión.

El entrenamiento se realizó sobre tres conjuntos de datos publicados en la organización `mulligan`: `sim-square-broad-c00-teleop-baseline` (teleoperación), `sim-square-broad-c01-baseline-policy-rollouts` (rollouts de la política base) y `sim-square-broad-c01-dagger-baseline` (datos de DAgger). La celda de campaña es `square_broad_r1_baseline_uniform_no_cf_human_only`, con cinco semillas independientes y 250.001 pasos de entrenamiento por semilla. No se especifica el número total de transiciones, la composición exacta del dataset ni si hubo fases adicionales de ajuste.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` a partir de observaciones de estado.
- Selección de acciones mediante muestreo con actor de difusión y reranking con crítico IQL.
- Reproducibilidad multi-semilla: cinco checkpoints entrenados con semillas 1 a 5.
- Evaluación sistemática sobre rejilla de estados iniciales no vistos (30.000 rollouts por semilla).
- No soporta tool calling, function calling, agentes conversacionales ni razonamiento multi-paso textual.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Línea base para investigación en offline RL robótico: permite comparar nuevos algoritmos (IQL, CQL, TD3+BC, diffusion policies) contra un resultado reproducible con cinco semillas y 30.000 rollouts por semilla.
- Estudio de DAgger y teleoperación: al estar entrenado con datos de teleoperación, rollouts base y DAgger, sirve para analizar el efecto de cada fuente de datos en la tasa de éxito.
- Evaluación en simulador antes de transferencia a real: el agente se puede cargar en el simulador de la tarea `sim-square-broad` y medir éxito sobre estados iniciales no vistos antes de plantear despliegues físicos.
- Análisis de varianza entre semillas: los resultados por semilla (19.076 a 19.414 éxitos sobre 30.000) permiten estudiar estabilidad del entrenamiento y sensibilidad a la inicialización.
- Benchmarking de infraestructura de inferencia robótica: los checkpoints PyTorch y los normalizadores `stats.json` permiten medir latencia de muestreo del actor de difusión en GPU consumer.
- Referencia en publicaciones y revisiones: al estar bajo licencia MIT y con hashes SHA-256 en `release.json`, es adecuado como baseline citable en artículos sobre manipulación simulada.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales no vistos `sim-square-broad-r00-r03-eval`:

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30.000 | 19.369 | 64,56 % |
| seed-2 | 30.000 | 19.414 | 64,71 % |
| seed-3 | 30.000 | 19.385 | 64,62 % |
| seed-4 | 30.000 | 19.076 | 63,59 % |
| seed-5 | 30.000 | 19.337 | 64,46 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje. No se proporcionan comparaciones con otros algoritmos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,4 GB, lo que incluye cinco checkpoints y normalizadores.
- GPU recomendadas: no disponible; al ser un actor de difusión de tamaño moderado, es previsible que quepa en GPU consumer (RTX 3060, RTX 4090), aunque no hay datos confirmados.
- Compatibilidad con GPU consumer: no confirmada explícitamente; el tamaño del repo sugiere que sí es viable.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` + `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia conceptual, este agente se situaría frente a otras políticas de imitación y offline RL para la misma tarea `sim-square-broad` (por ejemplo, políticas de difusión puras o agentes IQL sin actor de difusión), pero no hay cifras publicadas en la model card para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con datos de teleoperación humana y rollouts de una política base, puede heredar sesgos de esas trayectorias.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero el agente puede producir acciones fuera de distribución en estados no vistos.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre vectores de estado, no sobre texto.
- Restricciones de licencia: MIT, uso comercial permitido con atribución; los `.pt` son pickles de PyTorch y la model card advierte de cargarlos solo en entornos de confianza.
- Caveat de producción: el modelo está entrenado para la tarea simulada `sim-square-broad`; no hay evidencia de transferencia a un robot físico.
- Los checkpoints están asociados a configuraciones de ejecución del repositorio de código (`release/run-configs/...`); para reproducir el entrenamiento es necesario consultar dicho repositorio.
- No se documentan tiempos de inferencia ni requisitos de hardware, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-baseline-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
