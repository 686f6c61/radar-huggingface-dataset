# mulligan/sim-square-narrow-r02-mining-no-cf-idql

## Resumen

`mulligan/sim-square-narrow-r02-mining-no-cf-idql` es un agente de control robótico basado en estados (state-based) entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión). Lo publica el proyecto Mulligan, asociado al artículo arXiv:2610.05882 y al repositorio de código `ankile/mulligan`, como parte de una campaña experimental de gran escala sobre tareas de manipulación simulada. El checkpoint corresponde a la tarea `sim-square-narrow`, en su ronda R2, brazo `mulligan-no-cf` y celda de campaña `square_narrow_r2_mulligan_no_cf_human_only`.

El modelo resuelve una tarea concreta de robótica simulada: inserción o encaje de una pieza cuadrada en un espacio estrecho (`square-narrow`), aprendida a partir de datos de teleoperación y de rollouts de política generados mediante DAgger. No es un modelo de lenguaje ni un modelo fundacional multimodal: es una política de control que mapea observaciones de estado a acciones continuas. Su relevancia radica en que forma parte de un conjunto reproducible de checkpoints (cinco semillas) con configuraciones de entrenamiento y datasets publicados, lo que permite auditar y comparar métodos de aprendizaje por refuerzo offline en robótica.

El repositorio ocupa 1,4 GB e incluye un checkpoint PyTorch (`policy.pt`) más ficheros de normalización (`stats.json`) por cada una de las cinco semillas (1 a 5), entrenadas hasta el paso 150001.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, Implicit Q-Learning con actor de difusión); política state-based |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) + `stats.json` (normalizadores) |
| Pipeline | robotics |
| Tarea | sim-square-narrow |
| Ronda / brazo | R2 / mulligan-no-cf |
| Celda de campana | `square_narrow_r2_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El modelo implementa IDQL: un crítico escalar entrenado con IQL (Implicit Q-Learning) que estima valores Q sin requerir consultas al entorno, y un actor de difusión que genera acciones condicionadas al estado y ponderadas por el crítico. La política es state-based, es decir, consume observaciones de estado del entorno simulado en lugar de imágenes, lo que reduce el coste computacional y de datos frente a políticas visuales.

El entrenamiento se realizó sobre cinco datasets publicados en la organización `mulligan`: `sim-square-narrow-c00-teleop-sobol` (teleoperación), `sim-square-narrow-c01-dagger-mulligan-no-cf` y `sim-square-narrow-c02-dagger-mulligan-no-cf` (datos DAgger), más `sim-square-narrow-c01-sobol-policy-rollouts` y `sim-square-narrow-c02-mulligan-policy-rollouts` (rollouts de política). El sufijo `no-cf` indica que el brazo no emplea corrección o filtrado adicional (counterfactual) en la recogida de datos. Se entrenaron cinco semillas independientes hasta el paso 150001, con configuraciones de ejecución referenciadas en `release/run-configs/` del repositorio de código. No se dispone de información sobre el número total de transiciones, la composición exacta de los datasets ni el uso de técnicas adicionales como RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Control robótico state-based para la tarea `sim-square-narrow` (inserción de pieza cuadrada en un hueco estrecho) en entorno simulado.
- Política de acciones continuas generada mediante actor de difusión condicionado al estado.
- Aprendizaje por refuerzo offline con crítico IQL para ponderar acciones sin interacción online durante el entrenamiento.
- Reproducibilidad mediante cinco semillas y configuraciones de ejecución publicadas.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión, audio ni tool calling.
- No dispone de modo de razonamiento (thinking) ni de capacidades multilingües.
- No es un agente conversacional ni soporta multi-step reasoning en el sentido de los LLM; su "razonamiento" es la planificación implícita de la política sobre el espacio de estados de la tarea.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: el checkpoint sirve como referencia reproducible (cinco semillas, paso 150001) para comparar IDQL frente a otros métodos en la tarea `sim-square-narrow`, usando la misma campaña y datasets.
- Investigación en aprendizaje por imitación con DAgger: los datos `dagger-mulligan-no-cf` y los rollouts de política permiten estudiar el efecto de la agregación de datos sobre el rendimiento de la política final.
- Reproducción de experimentos del artículo arXiv:2610.05882: las configuraciones en `release/run-configs/` permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Benchmarking en robótica simulada: el modelo puede integrarse en pipelines de evaluación automática (por ejemplo, el conjunto `sim-square-narrow-r00-r03-eval`) para medir tasas de éxito en la tarea de inserción.
- Estudio de políticas de difusión en control continuo: el actor de difusión permite analizar la calidad y diversidad de las acciones generadas frente a políticas gaussianas o deterministas.
- Punto de partida para fine-tuning en tareas de manipulación estrecha: al estar disponible con licencia MIT y en formato PyTorch, puede reentrenarse o adaptarse a variantes de la tarea `square-narrow` con datos propios.
- Auditoría de reproducibilidad: los SHA-256 en `release.json` permiten verificar la integridad de los checkpoints en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, retornos medios ni comparaciones numéricas con otros métodos; únicamente referencia el conjunto de evaluación `sim-square-narrow-r00-r03-eval` y el sitio Policy Arena (`arena.mulligan.page`) para consultar evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,4 GB, por lo que un checkpoint individual (política de difusión state-based) es previsiblemente pequeño, pero no se confirma el tamaño por semilla.
- GPU recomendadas: no disponible. Al ser una política state-based de control continuo, es probable que funcione en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado; no hay especificación de VRAM mínima en la información disponible.
- Opciones de despliegue: carga directa como checkpoint PyTorch (`policy.pt`) con los normalizadores `stats.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El checkpoint pertenece a una campaña interna del proyecto Mulligan (rondas R0 a R3, brazos `mulligan-no-cf` y variantes), pero no se publican métricas que permitan una comparación cuantitativa con alternativas como IQL puro, CQL o políticas de imitación. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea `sim-square-narrow` en simulación; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Es una política state-based: no procesa imágenes ni observaciones visuales, lo que limita su aplicación directa en escenarios donde solo hay percepción visual.
- Los ficheros `.pt` son pickles de PyTorch; la propia model card advierte de cargarlos únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- No hay métricas de rendimiento publicadas en la model card; el rendimiento real debe consultarse en Policy Arena o en el conjunto de evaluación referenciado.
- El brazo `no-cf` implica ausencia de corrección/filtrado contrafactual en los datos, lo que puede reducir la cobertura de estados frente a variantes con corrección.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía alguna; el autor no ofrece soporte ni mantenimiento.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es lingüístico; estos apartados no aplican.
- El checkpoint corresponde al paso 150001 de una ronda concreta (R2); versiones posteriores o anteriores pueden tener comportamiento distinto y no están cubiertas por esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mining-no-cf-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
