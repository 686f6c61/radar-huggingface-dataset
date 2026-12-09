# DAGroup-PKU/ViGAR

## Resumen

ViGAR (Visual Goal-conditioned Action Reasoning) es un modelo de mundo-acción para manipulación robótica desarrollado por la Peking University en colaboración con AgiBot y CocoMatrix. Aborda el problema de la manipulación robótica composicional y de horizonte largo: en lugar de aprender una política monolítica que falle al generalizar a tareas nuevas, ViGAR combina un planificador de subobjetivos con una política mundo-acción que razona en contexto sobre metas visuales. El modelo se apoya en el runtime de NVIDIA Cosmos y en el framework de entrenamiento VeOmni, e incorpora componentes derivados de Wan2.2 y Qwen3-VL.

La relevancia del modelo radica en su enfoque de descomposición de tareas: el planificador divide una instrucción de horizonte largo en subobjetivos, y la política ejecuta cada subtarea condicionada por una meta visual, lo que permite aprendizaje en contexto sobre tareas no vistas durante el entrenamiento. En octubre de 2026 el modelo alcanzó la posición número 3 en la clasificación de RoboTwin 2.0, un benchmark de simulación de manipulación bimanual.

El repositorio ocupa 126,7 GB e incluye checkpoints de política y planificador, código de entrenamiento y evaluación sobre RoboTwin, y datos anotados por subtareas. El modelo está publicado bajo licencia OpenMDW-1.1 para los materiales derivados de Cosmos, mientras que el código original del proyecto usa licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo mundo-acción con planificador de subobjetivos y política visual condicionada por meta; runtime basado en NVIDIA Cosmos, componentes Wan2.2 y Qwen3-VL |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto multilingüe) |
| Licencia | OpenMDW-1.1 (materiales de modelo derivados de Cosmos); código del proyecto MIT |
| Formato de pesos | no disponible (librería pytorch; pesos descargables vía repositorio) |

## Arquitectura y entrenamiento

ViGAR se estructura en dos componentes desacoplados que se ejecutan en procesos separados. Por un lado, un planificador de subobjetivos que descompone instrucciones de horizonte largo en subtareas; por otro, una política mundo-acción que, condicionada por una meta visual, genera acciones para cada subtarea. La política se sirve con VeOmni sobre un runtime de Cosmos empaquetado, mientras que los procesos del planificador seleccionan su propio runtime de Cosmos mediante `PYTHONPATH`. Esta separación permite escalar y depurar cada componente de forma independiente respecto al simulador.

El entrenamiento se realizó sobre datos de RoboTwin con anotaciones de subtareas, lo que habilita el aprendizaje en contexto sobre tareas no vistas mediante descomposición en subtareas. El modelo incorpora componentes de Wan2.2 y Qwen3-VL, aunque la model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Está pendiente de publicación un dataset de 900 horas de robot real con anotaciones de subtareas.

## Capacidades

- Manipulación robótica de horizonte largo mediante descomposición en subtareas.
- Planificación de subobjetivos a partir de instrucciones de tarea.
- Política condicionada por meta visual (visual goal-conditioned).
- Aprendizaje en contexto sobre tareas no vistas durante el entrenamiento.
- Razonamiento composicional sobre secuencias de acciones.
- Evaluación en simulación bimanual sobre RoboTwin 2.0.
- Integración con simulador y servicios de política/planificador para evaluación en bucle cerrado.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, audio ni tool calling al uso; el modelo es específico de robótica.

## Casos de uso

- Manipulación bimanual en simulación: evaluación de políticas sobre las tareas de RoboTwin 2.0, usando el pipeline de evaluación en bucle cerrado incluido en el repositorio.
- Descomposición de tareas de horizonte largo: el planificador divide una instrucción compleja en subobjetivos que la política ejecuta secuencialmente, útil en entornos con cadenas de acciones largas.
- Generalización a tareas no vistas: el aprendizaje en contexto permite adaptar la política a nuevas metas visuales sin reentrenamiento, adecuado para laboratorios que necesitan prototipar tareas rápidamente.
- Investigación en modelos mundo-acción: base para experimentos sobre representaciones de mundo y acción en robótica, con código de entrenamiento y evaluación disponible.
- Reentrenamiento sobre datos propios: el repositorio incluye utilidades de anotación, generación de metas y conversión de acciones para adaptar el modelo a nuevos conjuntos de datos.
- Prototipado de planificadores de subobjetivos: el planificador se ejecuta como proceso independiente, lo que permite sustituirlo o compararlo con alternativas sin tocar la política.
- Transferencia a robot real: a la espera de la publicación del dataset de 900 horas con anotaciones de subtareas, el modelo sirve como referencia para pipelines de simulación a realidad.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| RoboTwin 2.0 Leaderboard | Posición número 3 (a 11 de octubre de 2026) |

No se han publicado en la información disponible resultados numéricos detallados (tasa de éxito por tarea, MMLU, HumanEval u otras métricas) más allá de la posición en la clasificación de RoboTwin 2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 126,7 GB, lo que sugiere requisitos elevados para cargar checkpoints completos.
- GPU recomendadas: no disponibles de forma explícita; por el uso del runtime de Cosmos y modelos de vídeo/visión, se esperan GPU de datacenter (A100, H100) para inferencia completa.
- Viabilidad en GPU de consumo: no confirmada; el tamaño del repositorio hace improbable la ejecución completa en GPU de consumo sin cuantización, que no está documentada.
- Opciones de despliegue: servicios de política y planificador incluidos en el repositorio (`evaluation/`), con VeOmni y runtime de Cosmos; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de modelos comparables de la misma categoría (modelos mundo-acción para manipulación robótica). La única referencia cuantitativa es la clasificación de RoboTwin 2.0, donde ViGAR ocupa la posición número 3, pero no se detallan los modelos que le preceden ni sus métricas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViGAR | no disponible | no disponible | Posición 3 en RoboTwin 2.0 | OpenMDW-1.1 / MIT (código) | Hugging Face, GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje general y no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K).
- Datos de entrenamiento no detallados: se desconoce el número de tokens, la composición del dataset y si hubo RLHF o DPO, lo que dificulta evaluar sesgos y robustez.
- Sesgos conocidos: no documentados; al entrenarse sobre RoboTwin, puede heredar sesgos de las tareas y entornos de simulación de ese benchmark.
- Riesgo de alucinación: no evaluado en la información disponible; en el contexto robótico se traduce en posibles subobjetivos o acciones inválidas.
- Generalización limitada a dominios no vistos: el aprendizaje en contexto se demuestra sobre tareas de RoboTwin; el rendimiento en robot real está pendiente de validación con el dataset de 900 horas aún no publicado.
- Licencia: los materiales de modelo derivados de Cosmos usan OpenMDW-1.1, con componentes empaquetados que conservan sus licencias upstream; es necesario revisar cada componente antes de uso comercial.
- Requisitos de hardware elevados: el tamaño del repositorio (126,7 GB) y la dependencia del runtime de Cosmos complican el despliegue en entornos con recursos limitados.
- Idiomas: no se documenta soporte multilingüe; las instrucciones de tarea se gestionan a través del planificador, sin datos sobre cobertura lingüística.

## Enlaces

- Hugging Face: https://huggingface.co/DAGroup-PKU/ViGAR
- Página del proyecto: https://dagroup-pku.github.io/ViGAR/
- arXiv: https://arxiv.org/abs/2610.02368
- Hugging Face Daily Paper: https://huggingface.co/papers/2610.02368
- GitHub: https://github.com/DAGroup-PKU/ViGAR
- Guía de instalación: https://github.com/DAGroup-PKU/ViGAR/blob/main/docs/installation.md
- Guía de descarga: https://github.com/DAGroup-PKU/ViGAR/blob/main/docs/download.md
- Guía de evaluación: https://github.com/DAGroup-PKU/ViGAR/blob/main/docs/evaluation.md
- Guía de entrenamiento: https://github.com/DAGroup-PKU/ViGAR/blob/main/docs/training.md
- Clasificación RoboTwin 2.0: https://robotwin-platform.github.io/leaderboard
- NVIDIA Cosmos: https://github.com/NVIDIA/cosmos
- VeOmni: https://github.com/ByteDance-Seed/VeOmni
- RoboTwin: https://github.com/RoboTwin-Platform/RoboTwin
- Wan2.2: https://github.com/Wan-Video/Wan2.2
- Qwen3-VL: https://github.com/QwenLM/Qwen3-VL
