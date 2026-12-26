# mulligan/sim-square-broad-r03-auto-iql-n32-divl

## Resumen

`mulligan/sim-square-broad-r03-auto-iql-n32-divl` es un agente de control robótico basado en estado (state-based) publicado dentro del proyecto Mulligan, una campaña de experimentos reproducibles sobre aprendizaje por refuerzo offline y online para manipulación robótica. El modelo combina un actor de difusión congelado, heredado del checkpoint `sim-square-broad-r03-auto-iql-n32-idql`, con un crítico distribuional entrenado mediante DIVL (Distributional Implicit Q-Learning con valor léxico o *lexicographic* según la nomenclatura del proyecto, no detallada en la model card).

La tarea objetivo es `sim-square-broad`, un entorno de simulación de manipulación tipo *square* con variación amplia de estados iniciales. El repositorio contiene cinco checkpoints independientes, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 250001, con un tamaño total de 1,4 GB. El interés práctico reside en que el proyecto publica junto al modelo los datasets de rollouts, las configuraciones exactas de entrenamiento y las evaluaciones por rollout, lo que permite reproducir y auditar el pipeline completo de RL offline con críticos distribuionales.

No es un modelo de lenguaje ni un modelo multimodal: es una política de robótica que consume observaciones del estado del entorno y produce acciones de control. Por tanto, las métricas de idioma, contexto o cuantización de LLM no aplican y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente state-based con actor de difusión congelado y crítico distribuional DIVL (arquitectura de red no detallada en la información disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control basada en estado, no en secuencias de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, `stats.json`), pickles de PyTorch; hashes SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente de aprendizaje por refuerzo para control robótico en simulación. Según la model card, se compone de un actor de difusión congelado procedente del modelo padre `sim-square-broad-r03-auto-iql-n32-idql` y de un crítico distribuional DIVL que se entrena sobre ese actor fijo. El paquete publicado incluye `policy.pt` y `stats.json`, es decir, los pesos de la política y las estadísticas de normalización asociadas.

El entrenamiento se realizó sobre cuatro datasets: la línea base de teleoperación `sim-square-broad-c00-teleop-baseline` y tres conjuntos de rollouts generados automáticamente por políticas IQL con 32 muestras (`c01`, `c02` y `c03`, con el sufijo `auto-iql-n32-policy-rollouts`). El brazo experimental es `auto-iql-n32`, la celda de campaña `square_broad_r3_auto_iql_n32` y la ronda R3. Se publican cinco semillas (1 a 5), cada una en su propia carpeta, todas evaluadas en el paso 250001. La model card no detalla el número de tokens, la composición exacta de los datos ni si se emplearon técnicas adicionales como RLHF o DPO, que en este contexto no aplican.

## Capacidades

- Control de manipulación robótica en el entorno simulado `sim-square-broad` a partir de observaciones de estado.
- Política de difusión para generación de acciones continuas, heredada congelada del checkpoint `idql`.
- Crítico distribuional DIVL para estimación de valor y soporte a la selección de acciones.
- Evaluación reproducible por semilla: cinco checkpoints independientes con configuraciones de ejecución publicadas.
- Trazabilidad completa: datasets de entrenamiento, datasets de evaluación por rollout y hashes de ficheros.
- No dispone de generación de texto, razonamiento simbólico, código, visión, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Investigación en RL offline: usar el modelo como referencia reproducible para comparar críticos distribuionales frente a críticos escalares en la misma tarea y con los mismos datos.
- Reproducción de experimentos: las cinco semillas y las configuraciones `release/run-configs/*.json` permiten replicar el entrenamiento y medir la varianza entre ejecuciones.
- Evaluación comparativa en Policy Arena: el modelo está pensado para compararse con otros brazos de la campaña Mulligan en la misma rejilla de estados iniciales.
- Generación de datos sintéticos de política: el agente puede ejecutarse en simulación para producir nuevos rollouts etiquetados que alimenten rondas posteriores de entrenamiento.
- Estudio de estabilidad de políticas de difusión: al mantener el actor congelado y variar solo el crítico, sirve para aislar el efecto del estimador de valor.
- Auditoría de pipelines de RL: los hashes en `release.json` y los datasets de evaluación permiten verificar integridad y resultados sin reentrenar.
- Base para transferencia a entornos reales: como política state-based en un entorno simulado de manipulación, puede servir de inicialización para experimentos de sim-a-real, aunque no se documenta dicha transferencia.

## Benchmarks y rendimiento

La model card publica resultados de evaluación sobre la rejilla de estados iniciales reservada (`sim-square-broad-r00-r03-eval`), con 30 000 rollouts por semilla y N=32:

| Semilla | Rollouts evaluados | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 30 000 | 17 339 | 57,80 % |
| seed-2 | 30 000 | 18 312 | 61,04 % |
| seed-3 | 30 000 | 17 601 | 58,67 % |
| seed-4 | 30 000 | 17 285 | 57,62 % |
| seed-5 | 30 000 | 18 028 | 60,09 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponibles; el modelo es una política de control en PyTorch y no se documentan requisitos de aceleración.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga directa de `policy.pt` y `stats.json` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mulligan/sim-square-broad-r03-auto-iql-n32-divl` (este modelo) | Agente state-based, actor de difusión congelado + crítico DIVL | 57,6 %–61,0 % de éxito en 30 000 rollouts por semilla | MIT | Hugging Face, 5 semillas |
| `mulligan/sim-square-broad-r03-auto-iql-n32-idql` | Agente state-based con crítico IDQL (modelo padre del actor) | No disponible en la información proporcionada | MIT (según el ecosistema Mulligan) | Hugging Face |
| Otros brazos de la campaña Mulligan (`sim-square-broad-r03-*`) | Agentes state-based con distintas variantes de crítico | No disponible en la información proporcionada | MIT | Hugging Face, organización `mulligan` |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea `sim-square-broad`; no generaliza a otras tareas sin reentrenamiento.
- Los `.pt` son pickles de PyTorch: solo deben cargarse en entornos de confianza, tal como advierte la model card.
- La tasa de éxito se sitúa entre el 57,6 % y el 61,0 %, es decir, entre el 39 % y el 42 % de los rollouts fallan; no es apto para despliegue en producción sin mitigaciones.
- La varianza entre semillas es de aproximadamente 3,4 puntos porcentuales (del 57,62 % al 61,04 %), lo que debe tenerse en cuenta al comparar brazos experimentales.
- No se documentan sesgos, límites de contexto ni restricciones de idioma porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero no se documenta ningún tipo de garantía ni soporte.
- No se detalla la arquitectura de red del actor ni del crítico, lo que dificulta estimar requisitos de cómputo y latencia.
- La evaluación se realiza en simulación; no hay evidencia publicada de transferencia a hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-n32-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-n32-idql
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Rollouts IQL (c01): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Rollouts IQL (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-n32-policy-rollouts
- Rollouts IQL (c03): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
