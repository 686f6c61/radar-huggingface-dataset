# mulligan/sim-square-narrow-r00-baseline-divl

## Resumen

`mulligan/sim-square-narrow-r00-baseline-divl` es un agente robótico basado en estado (state-based agent) publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política entrenada para la tarea de simulación `sim-square-narrow`, una variante estrecha de una tarea de manipulación tipo "square" en un simulador robótico. El checkpoint combina un actor de difusión congelado (heredado de `sim-square-narrow-r00-baseline-idql`) con un crítico distribucional DIVL (distributional implicit value learning), según indica la model card.

El modelo corresponde a la ronda R0 y al brazo `baseline`, con cinco semillas de entrenamiento (seed-1 a seed-5) entrenadas hasta el paso 150001. Se distribuye con pesos en ficheros `policy.pt` (pickles de PyTorch) y un `stats.json` por semilla, con un tamaño total de repositorio de 1,4 GB. La licencia es MIT y los datos de entrenamiento provienen del dataset `sim-square-narrow-c00-teleop-baseline`.

Es relevante para investigadores en aprendizaje por refuerzo robótico porque proporciona una línea base reproducible con configuraciones de ejecución publicadas, semillas múltiples y evaluaciones sobre una rejilla de estados iniciales held-out, lo que permite comparar variantes (por ejemplo, frente a IDQL) en condiciones controladas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado y crítico distribucional DIVL (agente basado en estado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa de PyTorch, sin cuantización publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch), más `stats.json` por semilla |

## Arquitectura y entrenamiento

La model card describe el modelo como un agente basado en estado que combina un actor de difusión congelado —tomado del modelo `sim-square-narrow-r00-baseline-idql`— con un crítico distribucional DIVL. El entrenamiento se llevó a cabo hasta el paso 150001 sobre el dataset de teleoperación `sim-square-narrow-c00-teleop-baseline`, con cinco semillas independientes (seed-1 a seed-5) y configuraciones de ejecución publicadas en el repositorio de código del proyecto. La celda de campaña es `square_narrow_r0_baseline_uniform`, correspondiente a la ronda R0 y al brazo baseline.

No se dispone de detalles adicionales en la información proporcionada sobre el número de tokens, la composición exacta del dataset, el uso de RLHF/DPO (no aplica a un agente robótico) ni innovaciones técnicas más allá de la combinación actor de difusión congelado y crítico DIVL. Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos confiables; el `release.json` registra el SHA-256 de cada fichero.

## Capacidades

- Ejecución de políticas de manipulación robótica basadas en estado para la tarea `sim-square-narrow`.
- Aprendizaje por refuerzo offline/online con crítico distribucional DIVL (evaluación de valor de políticas).
- Actor de difusión congelado para generación de acciones multimodales.
- Reproducibilidad en cinco semillas con configuraciones de ejecución publicadas.
- Evaluación sobre rejilla de estados iniciales held-out con resultados por rollout en el dataset enlazado.
- No dispone de generación de texto, código, matemáticas, visión, tool calling, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Investigación en RL offline para robótica: el modelo sirve como línea base `baseline` de la ronda R0 para comparar variantes de crítico o de actor en la tarea `sim-square-narrow`, gracias a sus cinco semillas y configuraciones reproducibles.
- Reentrenamiento y reproducción de experimentos: las recetas del repositorio de código permiten reentrenar cada checkpoint a partir del dataset `sim-square-narrow-c00-teleop-baseline`, útil para validar resultados del paper arXiv:2610.05882.
- Evaluación comparativa en Policy Arena: el modelo puede someterse a las evaluaciones públicas del proyecto Mulligan para contrastar su tasa de éxito frente a otros brazos y rondas.
- Estudio de métodos distribucionales de valor: el crítico DIVL permite analizar cómo la representación distribuida del valor afecta al rendimiento de la política en tareas de manipulación estrecha.
- Análisis de sensibilidad a semillas: los cinco checkpoints permiten medir la varianza entre semillas en la rejilla de evaluación held-out (por ejemplo, entre 5455/8000 y 5860/8000 éxitos según la semilla).
- Integración en pipelines de simulación: al ser un agente basado en estado con pesos PyTorch, puede cargarse en bucles de simulación propios para pruebas de robustez o ablaciones de observaciones.

## Benchmarks y rendimiento

La model card publica resultados de evaluación sobre la rejilla de estados iniciales held-out del dataset `sim-square-narrow-r00-r03-eval` (N=32 por semilla):

| Semilla | Dataset | N | Éxitos |
|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 5509/8000 |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 5727/8000 |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 5860/8000 |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 5768/8000 |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 5455/8000 |

La tasa de éxito media se sitúa aproximadamente entre el 68,2 % y el 73,3 % según la semilla. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,4 GB con cinco semillas, por lo que una sola semilla debería ocupar una fracción de ese tamaño, pero no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un agente basado en estado con pesos PyTorch, es probable que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: carga directa con PyTorch (los ficheros `policy.pt` son pickles); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r00-baseline-divl (este) | Actor de difusión + crítico DIVL | sim-square-narrow | 5 | MIT | Hugging Face |
| [sim-square-narrow-r00-baseline-idql](https://huggingface.co/mulligan/sim-square-narrow-r00-baseline-idql) | IDQL (actor de difusión) | sim-square-narrow | no disponible | MIT (según proyecto) | Hugging Face |
| Otras variantes Mulligan de la campaña `square_narrow_r0` | no disponible | sim-square-narrow | no disponible | MIT | organización `mulligan` en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero al ser una política aprendida puede fallar en estados fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantías; consultar el texto completo de la licencia.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos confiables; se recomienda verificar los SHA-256 de `release.json` antes de cargarlos.
- El modelo está especializado en una única tarea (`sim-square-narrow`) y no es transferible sin reentrenamiento a otras tareas de manipulación.
- La información pública es escasa: no se documentan parámetros, arquitectura detallada del actor ni detalles del crítico DIVL más allá de la descripción de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r00-baseline-divl
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Modelo base (actor congelado): https://huggingface.co/mulligan/sim-square-narrow-r00-baseline-idql
