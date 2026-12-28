# mulligan/sim-square-narrow-r02-mulligan-divl

## Resumen

`mulligan/sim-square-narrow-r02-mulligan-divl` es un agente robótico basado en estado publicado por el proyecto Mulligan (organización `mulligan` en Hugging Face), en el marco del artículo arXiv:2610.05882. El modelo resuelve la tarea de simulación `sim-square-narrow`, un entorno de manipulación robótica en el que el agente debe realizar una inserción o ajuste en una ranura estrecha a partir de observaciones de estado, no de píxeles.

Técnicamente, el checkpoint combina un actor de difusión congelado (heredado del modelo `sim-square-narrow-r02-mulligan-idql`) con un crítico distribuicional DIVL. El repositorio contiene cinco semillas de entrenamiento (`seed-1` a `seed-5`) en el paso de entrenamiento 150001, con pesos en formato PyTorch (`policy.pt`) y estadísticas asociadas (`stats.json`), sumando 1,4 GB.

Su relevancia radica en que documenta de forma reproducible un resultado de política con éxito muy alto en la tarea (en torno al 94-96 % de rollouts exitosos sobre 8000 evaluaciones por semilla) y publica tanto los datos de entrenamiento como las evaluaciones, lo que permite auditar el pipeline completo de aprendizaje por refuerzo y DAgger en robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusión congelado y crítico distribuicional DIVL (no se detalla la arquitectura interna de la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada basada en estado) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `policy.pt`; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickles `.pt`) y `stats.json`; huellas SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente de control para la tarea `sim-square-narrow` que opera sobre observaciones de estado. La model card indica que se trata de un agente basado en estado con el actor de difusión congelado del modelo padre `sim-square-narrow-r02-mulligan-idql` y un crítico distribuicional DIVL. El artefacto principal es `policy.pt`, acompañado de `stats.json`. No se especifican el número de parámetros, la profundidad de la red ni las dimensiones de las observaciones y acciones.

El entrenamiento se realizó hasta el paso 150001 en cinco semillas independientes (1 a 5), cada una con su carpeta y su fichero de configuración de ejecución en el repositorio de código de Mulligan (`release/run-configs/`). Los datos de entrenamiento proceden de cinco conjuntos publicados en la organización `mulligan`: `sim-square-narrow-c00-teleop-sobol`, `sim-square-narrow-c01-dagger-mulligan`, `sim-square-narrow-c01-sobol-policy-rollouts`, `sim-square-narrow-c02-dagger-mulligan` y `sim-square-narrow-c02-mulligan-policy-rollouts`. La combinación de teleoperación, SOBOL y DAgger sugiere un esquema iterativo de recogida de datos con intervenciones expertas y rollouts de política. La campaña se identifica como `square_narrow_r2_mulligan_with_cf_human_only` y la ronda del modelo es R2. No se detalla el número de transiciones, la composición exacta del dataset ni el uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` a partir de observaciones de estado.
- Política de acción entrenada con datos de teleoperación, SOBOL y DAgger.
- Evaluación reproducible sobre una rejilla de estados iniciales reservados (held-out) con 32 estados iniciales por semilla y 8000 rollouts por semilla.
- Cinco checkpoints independientes por semilla para medir varianza entre ejecuciones.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Investigación en aprendizaje por refuerzo fuera de línea: el checkpoint y sus configuraciones permiten reproducir el entrenamiento DIVL con actor congelado y comparar frente a IDQL u otros brazos de la campaña.
- Benchmarking de políticas robóticas: uso de los cinco checkpoints por semilla para estimar media y varianza de éxito en la tarea `sim-square-narrow` sobre la rejilla de evaluación publicada.
- Estudio de DAgger y recogida iterativa de datos: los datasets `c00`, `c01` y `c02` permiten analizar cómo cambia el rendimiento al añadir rollouts de política e intervenciones humanas.
- Evaluación comparativa en Policy Arena: el modelo está pensado para compararse con otros brazos de la misma campaña en el tablero público del proyecto.
- Línea base para transferencia sim-a-real en manipulación de precisión: la tarea de ranura estrecha es representativa de inserciones con tolerancias pequeñas, y el checkpoint sirve como referencia antes de probar en hardware.
- Auditoría de reproducibilidad: el repositorio incluye `release.json` con SHA-256 de cada fichero y configuraciones de ejecución, lo que facilita verificar que un resultado proviene exactamente de estos pesos.
- Estudio de críticos distribuicionales: el componente DIVL puede analizarse de forma aislada manteniendo el actor congelado, para medir el efecto del crítico en la selección de acciones.

## Benchmarks y rendimiento

Evaluaciones publicadas en la model card sobre la rejilla de estados iniciales reservados del dataset `sim-square-narrow-r00-r03-eval` (N = 32 estados iniciales por semilla, 8000 rollouts por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 7656/8000 | 95,70 % |
| seed-2 | 32 | 7690/8000 | 96,13 % |
| seed-3 | 32 | 7555/8000 | 94,44 % |
| seed-4 | 32 | 7661/8000 | 95,76 % |
| seed-5 | 32 | 7550/8000 | 94,38 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje. Tampoco se proporcionan comparaciones numéricas con otros brazos de la campaña en la model card; esas comparaciones están referenciadas en Policy Arena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints más ficheros auxiliares, por lo que cada checkpoint individual es sustancialmente menor, pero no se publica el tamaño por semilla.
- GPU recomendadas: no disponible. Al ser un agente basado en estado con actor de difusión, es probable que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint. Los `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r02-mulligan-divl (este) | Agente estado, actor difusión + crítico DIVL | no disponible | no disponible | 94,4-96,1 % éxito en 8000 rollouts/semilla | MIT | Hugging Face |
| sim-square-narrow-r02-mulligan-idql | Agente estado, actor difusión congelado (modelo padre) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros brazos de la campaña Mulligan R2 | Agentes estado en la misma tarea | no disponible | no disponible | Comparativa en Policy Arena | no disponible | Hugging Face |

No se dispone de datos numéricos de los modelos comparables en la información proporcionada; la comparación detallada entre brazos está referenciada en Policy Arena (`arena.mulligan.page`).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al entrenarse en simulación, el comportamiento puede no generalizar a condiciones físicas reales.
- Riesgo de alucinación: no aplica en el sentido de un modelo de lenguaje, pero la política puede producir acciones fuera de distribución ante estados no vistos.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje ni texto; solo observaciones de estado de la tarea `sim-square-narrow`.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar la licencia de los datasets de entrenamiento referenciados (`sim-square-narrow-c00` a `c02`), no detallada aquí.
- Los ficheros `.pt` son pickles de PyTorch: cargarlos únicamente en entornos de confianza.
- El resultado de éxito se mide en una rejilla held-out concreta (32 estados iniciales por semilla); no implica el mismo rendimiento en otras distribuciones de estados iniciales.
- No se publican detalles de arquitectura, número de parámetros ni requisitos de cómputo, lo que dificulta estimar coste de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Repositorio de código: https://github.com/ankile/mulligan
- Página del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset c00 teleop SOBOL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset c01 DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset c01 rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset c02 DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Dataset c02 rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
