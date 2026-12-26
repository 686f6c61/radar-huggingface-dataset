# mulligan/sim-square-narrow-r02-mulligan-no-cf-idql

## Resumen

`sim-square-narrow-r02-mulligan-no-cf-idql` es un agente de robótica basado en el algoritmo IDQL (Implicit Q-Learning con actor de difusión) desarrollado por el usuario `mulligan` en el marco del proyecto Mulligan (arXiv:2610.05882). El modelo resuelve la tarea simulada `sim-square-narrow`, presumiblemente una tarea de manipulación robótica donde un agente debe insertar o manipular un objeto cuadrado en una ranura estrecha, aprendiendo a partir de datos de demostración y de rollouts de política.

El checkpoint pertenece al brazo experimental `mulligan-no-cf` de la ronda R2, entrenado en la celda de campaña `square_narrow_r2_mulligan_no_cf_human_only`, con cinco semillas independientes (seed-1 a seed-5) y un paso de entrenamiento de 150001. Se distribuye como un checkpoint PyTorch (`policy.pt`) junto con normalizadores (`stats.json`), con un tamaño de repositorio de 1.4 GB.

Su relevancia reside en que forma parte de un ecosistema reproducible de aprendizaje por refuerzo offline y por imitación para robótica, con políticas de entrenamiento, datasets de teleoperación y rollouts, y una arena de evaluación pública (Policy Arena) que permite comparar distintas variantes y rondas del mismo pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política estado-acción, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y normalizadores JSON (`stats.json`) |

## Arquitectura y entrenamiento

El modelo implementa un agente IDQL de tipo *state-based*: un actor de difusión que modela la distribución de acciones y un crítico escalar entrenado con Implicit Q-Learning (IQL). La política consume el estado del entorno (no imágenes ni texto, segun la descripcion "state-based") y genera acciones mediante muestreo de difusión, lo que permite representar distribuciones multimodales de acciones, algo relevante en tareas robóticas con múltiples estrategias válidas.

El entrenamiento se realizó sobre cinco datasets del proyecto: `sim-square-narrow-c00-teleop-sobol` (teleoperación), `sim-square-narrow-c01-dagger-mulligan-no-cf`, `sim-square-narrow-c01-sobol-policy-rollouts`, `sim-square-narrow-c02-dagger-mulligan-no-cf` y `sim-square-narrow-c02-mulligan-policy-rollouts`, combinando datos de demostración humana, datos generados por DAgger y rollouts de políticas previas. El checkpoint corresponde al paso 150001, con cinco semillas entrenadas de forma independiente. La configuración concreta de cada ejecución está en archivos JSON del repositorio de código de Mulligan (`release/run-configs/`). No se dispone de información sobre el número total de tokens, el número de episodios ni la composición exacta en proporciones de los datasets.

## Capacidades

- Generación de acciones robóticas a partir de observaciones de estado en el entorno simulado `sim-square-narrow`.
- Aprendizaje por refuerzo offline con actor de difusión y crítico IQL.
- Soporte de entrenamiento con datos mixtos de teleoperación, DAgger y rollouts de política.
- Política determinista o estocástica (muestreo de difusión) según configuración, no detallada en la model card.
- Evaluación reproducible mediante cinco semillas y configuración de ejecución publicada.
- No soporta tool calling, agentes multi-paso, lenguaje natural, visión ni audio: es una política de control robótico, no un modelo de propósito general.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: el modelo sirve como referencia reproducible para comparar IDQL frente a otros algoritmos (por ejemplo, variantes con y sin *cf*) en la tarea `sim-square-narrow`, gracias a los cinco seeds y a las configuraciones publicadas.
- Benchmarking en robótica simulada: se puede cargar `policy.pt` y ejecutar evaluaciones en el simulador para medir la tasa de éxito en la tarea de inserción, comparando los resultados con los de la Policy Arena.
- Reproducción de experimentos del artículo arXiv:2610.05882: las recetas del repositorio de código permiten reentrenar cada checkpoint y verificar la reproducibilidad de los resultados publicados.
- Desarrollo de pipelines DAgger: el modelo puede desplegarse como política inicial para generar rollouts etiquetados por un experto, alimentando iteraciones posteriores de entrenamiento.
- Estudio de robustez entre semillas: al disponer de cinco checkpoints con distinta inicialización, permite analizar la varianza del rendimiento de la política en la misma tarea.
- Integración en cadenas de evaluación automatizada: el checkpoint y los normalizadores pueden incorporarse a un arnés de evaluación que compare múltiples políticas de la organización `mulligan` sobre el mismo conjunto de episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de éxito, retorno ni comparaciones numéricas; solo indica que la evaluación puede consultarse en Policy Arena y que el dataset `sim-square-narrow-r00-r03-eval` referencia los metadatos de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 1.4 GB, lo que incluye los cinco checkpoints y los normalizadores; no se detalla el tamaño de cada checkpoint ni el tipo de precisión.
- GPU recomendadas: no disponible. Al ser una política de estado con actor de difusión, es probable que pueda ejecutarse en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Las alternativas naturales dentro del mismo ecosistema son las demás variantes del proyecto Mulligan (por ejemplo, el brazo con *cf* de la misma ronda y tarea), pero no se han incluido sus resultados en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r02-mulligan-no-cf-idql | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Otras variantes de Mulligan (R2, con cf) | no disponible | no disponible | no disponible | MIT (presumible) | Hugging Face (organizacion mulligan) |
| Otros agentes de RL offline para robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es una política específica para la tarea `sim-square-narrow` en simulación; no es un modelo de propósito general ni transferible sin reentrenamiento a otras tareas.
- Es un modelo *state-based*: no procesa imágenes, texto ni otros datos sensoriales no incluidos en el estado del entorno.
- No se han publicado métricas de rendimiento ni análisis de sesgos en la model card.
- Los archivos `.pt` son *pickles* de PyTorch; deben cargarse solo en entornos de confianza, tal y como advierte el propio autor.
- El checkpoint pertenece al brazo `mulligan-no-cf` y a la ronda R2; los resultados pueden no ser representativos de otras configuraciones del proyecto.
- La licencia MIT permite uso comercial, pero conviene verificar la procedencia y los términos de los datasets de entrenamiento asociados.
- El repositorio indica que las configuraciones de ejecución están en el repositorio de código de Mulligan; sin ellas, la carga del modelo puede requerir ajustes manuales de normalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Artículo (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset de evaluación r00-r03: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
