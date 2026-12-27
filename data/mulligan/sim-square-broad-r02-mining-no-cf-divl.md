# mulligan/sim-square-broad-r02-mining-no-cf-divl

## Resumen

`mulligan/sim-square-broad-r02-mining-no-cf-divl` es un checkpoint de agente de robotica basado en estado (state-based) publicado por el autor `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una politica de control entrenada para la tarea de simulacion `sim-square-broad`, que combina un actor de difusion congelado (heredado de la variante `idql`, del mismo proyecto y campana) con un critico DIVL de tipo distribucional. El pipeline declarado en Hugging Face es `robotics`.

Su relevancia es experimental: forma parte de la ronda R2 de una campana de comparacion de algoritmos de aprendizaje por refuerzo offline/online (`square_broad_r2_mulligan_no_cf_human_only`), con cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 250001. Los resultados de evaluacion publicados en la model card muestran tasas de exito sobre una rejilla de estados iniciales no vista de entre el 79,3 % y el 83,3 % segun la semilla.

El repositorio ocupa 1,4 GB e incluye los pesos `policy.pt` y las estadisticas de normalizacion `stats.json` por semilla, junto con un `release.json` con hashes SHA-256 de todos los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de robotica state-based: actor de difusion congelado (de la variante idql) mas critico DIVL distribucional; arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt` sin cuantizacion publicada) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompanado de `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente de control que combina dos componentes: un actor de difusion congelado, tomado del checkpoint hermano `sim-square-broad-r02-mulligan-no-cf-idql`, y un critico DIVL (distributional implicit value learning) entrenado en esta ronda. El agente opera sobre estados del simulador (`sim-square-broad`) y no sobre imagenes ni texto. La model card no detalla el numero de capas, dimensiones ocultas ni parametros del actor o del critico.

El entrenamiento se realizo hasta el paso 250001 con cinco semillas (seed-1 a seed-5), cada una con su propia carpeta y su fichero de configuracion de ejecucion en el repositorio de codigo de Mulligan. Los datos proceden de cinco datasets del proyecto: teleoperacion `sim-square-broad-c00-teleop-sobol`, los conjuntos DAgger `sim-square-broad-c01-dagger-mulligan-no-cf` y `sim-square-broad-c02-dagger-mulligan-no-cf`, y los rollouts de politica `sim-square-broad-c01-sobol-policy-rollouts` y `sim-square-broad-c02-mulligan-policy-rollouts`. No se especifica el numero total de transiciones, la composicion exacta ni si hubo fases adicionales de ajuste.

## Capacidades

- Control de robot en simulacion para la tarea `sim-square-broad` a partir del estado del entorno.
- Ejecucion de una politica determinista o estocastica (segun como se muestree el actor de difusion) en rollouts de evaluacion.
- Integracion con el flujo de entrenamiento DAgger de Mulligan, que genera datos de politica etiquetados por humanos o por el propio agente.
- Evaluacion reproducible por semilla: cada carpeta `seed-N` contiene pesos y estadisticas independientes.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, vision ni tool calling.

## Casos de uso

- Investigacion en RL offline/online para robotica: replicar la comparativa de la campana `square_broad_r2_mulligan_no_cf_human_only` ejecutando las cinco semillas y comparando la tasa de exito frente a las variantes idql y con/sin `cf`.
- Evaluacion de criticos distribucionales: usar el critico DIVL congelado para estudiar como se correlaciona su valor estimado con el exito de los rollouts en la rejilla de estados iniciales `sim-square-broad-r00-r03-eval`.
- Generacion de datos DAgger: desplegar la politica en el simulador para producir conjuntos de rollouts que alimenten rondas posteriores de entrenamiento (mismo uso que los datasets `c01` y `c02`).
- Analisis de varianza entre semillas: las cinco semillas permiten estimar la sensibilidad del algoritmo a la inicializacion, con tasas de exito que oscilan entre el 79,3 % y el 83,3 %.
- Referencia de reproduccion: los ficheros `release.json` con SHA-256 permiten verificar la integridad de los pesos en pipelines de evaluacion automatizados.
- Punto de partida para ajuste fino: al mantener el actor congelado, la politica puede usarse como inicializacion para nuevas rondas (R3 y posteriores) sin reentrenar el actor desde cero.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre la rejilla de estados iniciales no vista del dataset `sim-square-broad-r00-r03-eval` (N = 32 por semilla, 30000 rollouts por semilla):

| Semilla | Dataset | N | Exitos | Tasa de exito |
|---|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 24989/30000 | 83,30 % |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 23785/30000 | 79,28 % |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 24196/30000 | 80,65 % |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 24399/30000 | 81,33 % |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 24501/30000 | 81,67 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo pesa 1,4 GB, lo que sugiere que una copia de pesos por semilla cabe holgadamente en una GPU de consumo, aunque no se detalla el tamano de cada checkpoint.
- GPU recomendadas: no disponibles; al tratarse de un agente de robotica de simulacion, la carga principal recae en el simulador (`sim-square-broad`) y no en la inferencia de la red.
- GPU de consumo: probablemente apta para cualquier GPU con varios GB de VRAM, pero sin dato confirmado en la model card.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt`, `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-broad-r02-mulligan-no-cf-divl` (este) | Agente state-based, actor difusion congelado + critico DIVL | no disponible | no aplica | 79,3 % - 83,3 % de exito (5 semillas) | MIT | Hugging Face |
| `sim-square-broad-r02-mulligan-no-cf-idql` | Mismo proyecto y campana, actor de referencia | no disponible | no aplica | no disponible en esta ficha | MIT | Hugging Face |
| `sim-square-broad-c01/c02` rollouts y DAgger | Datasets, no modelos | no aplica | no aplica | no aplica | no disponible | Hugging Face (datasets) |

No se dispone de otros modelos comparables de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea de simulacion `sim-square-broad`; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Los pesos estan en formato PyTorch pickle (`.pt`): deben cargarse solo en entornos de confianza, tal como advierte la propia model card.
- No se detalla la arquitectura interna, el numero de parametros ni los hiperparametros; la reproducibilidad depende de los ficheros de configuracion del repositorio de codigo de Mulligan.
- La evaluacion se realiza sobre una rejilla de estados iniciales concreta (`sim-square-broad-r00-r03-eval`); el rendimiento fuera de esa distribucion no esta documentado.
- La varianza entre semillas es apreciable (del 79,3 % al 83,3 %), por lo que conviene reportar medias y desviaciones en lugar de una unica semilla.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre el simulador subyacente.
- No hay informacion sobre sesgos ni alucinacion, que no son aplicables a una politica de control; en su lugar, el riesgo principal es el fallo de la politica en estados no cubiertos por los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mining-no-cf-divl
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Checkpoint del actor de referencia: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-no-cf-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
