# mulligan/sim-square-narrow-r02-auto-filtered-bc-n1-idql

## Resumen

`sim-square-narrow-r02-auto-filtered-bc-n1-idql` es un agente de aprendizaje por refuerzo offline (IDQL, Implicit Q-Learning con actor de difusión) entrenado para la tarea robótica simulada `sim-square-narrow`, parte del proyecto Mulligan (arXiv:2610.05882, código en GitHub). El modelo resuelve una tarea de manipulación robótica basada en estado (*state-based*): dado el estado del entorno, predice acciones mediante un actor de difusión entrenado con un crítico escalar IQL. No es un modelo de lenguaje, sino una política de control.

El repositorio contiene cinco checkpoints (uno por semilla, seeds 1 a 5) en formato `policy.pt` (pickle de PyTorch) junto con `stats.json` para normalización de observaciones y acciones. El entrenamiento parte de tres datasets: una base de teleoperación (`c00-teleop-baseline`) y rollouts generados por políticas BC filtradas automáticamente (`c01`, `c02`). El checkpoint publicado corresponde al paso de entrenamiento 150001.

Su relevancia radica en que forma parte de una campaña comparativa de *iterative imitation learning* (comparador `iterative-IL` en la celda de campaña), con evaluaciones exhaustivas sobre una rejilla de estados iniciales held-out: entre 5528 y 5928 éxitos sobre 8000 ensayos según la semilla (~69-74 % de tasa de éxito). El repo ocupa 1,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión + crítico escalar IQL (state-based, sin visión) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt` en precisión de entrenamiento) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) + `stats.json` para normalizadores |

## Arquitectura y entrenamiento

El modelo implementa IDQL (*Implicit Diffusion Q-Learning*): un actor de difusión que modela la distribución de acciones condicionada al estado, entrenado junto a un crítico escalar de IQL que permite filtrar acciones fuera de distribución sin necesidad de consultar el entorno durante el entrenamiento. El agente es puramente *state-based*: consume el estado del simulador, no imágenes ni texto, por lo que el término "política" es más preciso que el de "modelo generativo".

El entrenamiento combina tres fuentes de datos: una línea base de teleoperación (`c00-teleop-baseline`) y dos conjuntos de rollouts generados por políticas de comportamiento filtradas automáticamente (`c01-auto-bc-n1-shared-policy-rollouts` y `c02-auto-filtered-bc-n1-policy-rollouts`). Se entrenaron cinco semillas independientes hasta el paso 150001, con configuraciones de ejecución registradas en `release/run-configs/` del repositorio de código. No se detalla en la información disponible el volumen total de transiciones, la composición exacta del dataset ni si se aplicó DPO u otras técnicas de prefrencia; el pipeline es de *imitation learning* iterativo con filtrado automático.

## Capacidades

- Control robótico simulado en la tarea `sim-square-narrow` a partir de observaciones de estado (no visión).
- Generación de acciones mediante muestreo de un actor de difusión condicionado al estado.
- Filtrado de calidad de acciones fuera de distribución mediante el crítico IQL implícito.
- Evaluación sobre rejilla de estados iniciales held-out con conjuntos de evaluación públicos enlazados (`sim-square-narrow-r00-r03-eval`).
- Multi-seed reproducible: cinco checkpoints independientes (seeds 1-5).
- No ofrece generación de texto, razonamiento simbólico, código, matemáticas ni capacidades multilingües.
- No dispone de tool calling, function calling, agentes text-based ni modo thinking.
- No es multimodal (sin visión, audio ni lenguaje).

## Casos de uso

- Entrenamiento de referencia para manipulación robótica simulada: usar el checkpoint `policy.pt` junto a `stats.json` para reproducir rollouts en el simulador de `sim-square-narrow` y validar pipelines de aprendizaje por imitación con crítico IQL.
- Evaluación comparativa de métodos iterativos de *imitation learning*: los resultados por semilla (5681, 5528, 5732, 5928 y 5698 éxitos sobre 8000) sirven como baseline cuantitativa frente a nuevas variantes BC/IQL/IDQL.
- Generación automática de datos de entrenamiento: ejecutar la política para producir rollouts filtrados por éxito y alimentar datasets iterativos (`c03`, etc., referenciados por el modelo).
- Investigación en RL offline sin interacción: el diseño IQL permite aprender de datos offline sin consultar el entorno, útil en entornos simulados con interacción cara o insegura.
- Benchmarking de robustez por semilla: los cinco checkpoints permiten medir varianza entre semillas en una misma tarea y detectar sensibilidad a la inicialización.
- Prototipado de políticas base para transferencia a entornos reales: aunque el modelo es state-based y específico del simulador, la receta de entrenamiento (IDQL + filtrado automático iterativo) es directamente transferible a otras tareas robóticas con observaciones de estado.
- Docencia y reproducción científica: uso como ejemplo reproducible de pipeline IDQL con código, configs y datasets abiertos bajo MIT y evaluación exhaustiva publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No obstante, la model card reporta evaluaciones de tasa de éxito sobre rejilla de estados iniciales held-out (conjunto `sim-square-narrow-r00-r03-eval`, N=8000 por semilla):

| Checkpoint | Dataset de evaluación | N | Exitos | Tasa de exito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 8000 | 5681 | 71,01 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 8000 | 5528 | 69,10 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 8000 | 5732 | 71,65 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 8000 | 5928 | 74,10 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 8000 | 5698 | 71,23 % |

Media ≈ 5713,4 / 8000 (71,42 %); rango 5528-5928 (69,1 %-74,1 %). No se dispone de comparación frente a otros agentes publicados.

## Requisitos de hardware

- Tamaño del repositorio: 1,4 GB (contiene cinco checkpoints `policy.pt` + `stats.json`; el tamaño por checkpoint no está desglosado).
- Inferencia: sumamente ligera. Un agente state-based de esta escala suele caber en CPU y en cualquier GPU consumer (p. ej., RTX 3060/4060, RTX 4090); VRAM estimada: no disponible, pero previsiblemente inferior a 1-2 GB por checkpoint individual.
- GPU recomendadas: no se especifican en la información; para entrenamiento con reentrenamiento de cinco semillas en paralelo se recomienda como mínimo una GPU consumer de gama alta (p. ej., RTX 4090) y, en entornos serios, A100/H100 para paralelizar entrenamiento y rollouts en el simulador.
- Cabe en GPU consumer: sí, con reservas basadas en el tamaño del repo (no hay medición explícita).
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` como pickle) y `stats.json` para normalización; no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no aplicables aquí). El código de referencia está en `github.com/ankile/mulligan`.
- Latencia y throughput: no disponibles. Dependerán del bucle de inferencia del actor de difusión y de la pasos de denoising que configure el run config.

## Comparativa con modelos similares

No se dispone de comparativa contra otros agentes publicados para `sim-square-narrow` en la información proporcionada. Como contexto del propio proyecto Mulligan, se puede contrastar con las "armas" del mismo barrido (la model card menciona `auto-filtered-bc-n1`, `iterative-IL comparator`, y datasets `c00`-`c03`):

| Modelo | Tarea | Metodo | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r02-auto-filtered-bc-n1-idql (este) | sim-square-narrow | IDQL (actor difusión + crítico IQL) | 5 | MIT | Hugging Face |
| Resto de armas del Sweep Mulligan (p. ej., auto-filtered-bc, otras rondas R0-R3) | sim-square-narrow | BC / BC filtrado / IQL | no disponible | MIT (asumido) | Hugging Face org `mulligan` |
| Base BC `c00`-`c02` (políticas de comportamiento) | sim-square-narrow | Behaviour Cloning | no disponible | MIT (asumido) | Hugging Face org `mulligan` |

Para una comparativa cuantitativa con otros métodos externos (TD3+BC, CQL, IQL puro, Diffusion-QL) no hay datos en la información disponible.

## Limitaciones y advertencias

- Especialización extrema: el checkpoint solo actúa en la tarea `sim-square-narrow` bajo la distribución de estados del simulador; no es transferible fuera de ese entorno sin reentrenamiento.
- Política state-based: no consume imágenes; no puede aplicarse directamente a entornos donde no se disponga de vectores de estado del simulador.
- Varianza entre semillas moderada: el rango de éxito 69,1-74,1 % indica cierta sensibilidad a la inicialización; conviene usar varios seeds o promediar.
- Riesgo de sobreajuste a la distribución del dataset: aunque IDQL filtra acciones fuera de distribución, la política puede degradarse si la distribución de estados en despliegue difiere de las rejillas de evaluación.
- Advertencia de seguridad: los archivos `.pt` son pickles de PyTorch; solo deben cargarse en entornos de confianza (así lo indica la model card).
- Sin idiomas, sin capacidades sumarizadas o multimodales; no debe utilizarse como base de chatbots, RAG ni agentes text-based.
- Licencia MIT permitiva: uso comercial permitido, pero solo en el contexto técnico real (control simulado) y sin garantías del autor.
- Datos del dataset y configs de entrenamiento están fuera del repo de pesos; para reproducir los resultados hay que consultar el repositorio de código y los datasets de la organización `mulligan`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-filtered-bc-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en HF: https://huggingface.co/mulligan
- Dataset base teleop: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset rollouts compartidos: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset rollouts filtrados: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset rollouts c03 (referenciado): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-filtered-bc-n1-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval

Nota: los resultados de búsqueda web sobre "Mulligan" corresponden a términos homónimos (golf, terapia manual y juego de cartas) y no son relevantes para este modelo; se descartan como fuentes.
