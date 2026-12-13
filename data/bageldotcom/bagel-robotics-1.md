# bageldotcom/Bagel-Robotics-1

## Resumen

Bagel-Robotics-1 es un modelo world-action de pesos abiertos desarrollado por Bagel Labs para manipulación robótica bimanual. Dada una instrucción de tarea, tres vistas de cámara y el estado actual del robot, el modelo predice cómo mover ambos brazos y pinzas. Se trata de un modelo de política (policy) orientado a robótica, no de un modelo de lenguaje general, y se distribuye con la pipeline `robotics` en Hugging Face.

El modelo se posiciona como un sistema de "IA física" que combina percepción visual multivista con generación de acciones motoras de alta frecuencia. Según la model card, a fecha de 20 de noviembre de 2026 ocupaba el tercer puesto entre modelos independientes en el benchmark RoboDojo-Sim, con un primer puesto empatado en la dimensión de Generalization Standard (46,44% de éxito) y un segundo puesto en Memory (57,21/100 de puntuación parcial).

La relevancia actual del modelo reside en su enfoque de compresión y despliegue eficiente (etiqueta `model-compression`), su evaluación estandarizada en RoboDojo y la publicación de checkpoints concretos (como `cp1000`) junto con un adaptador de inferencia reproducible. El repositorio ocupa 29,0 GB y la licencia es una licencia de investigación propia de Bagel Labs (bagel-labs-research-license-1.0), no una licencia de código abierto estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model para manipulación robótica bimanual (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye etiqueta `model-compression`) |
| Idiomas soportados | en (inglés) |
| Licencia | bagel-labs-research-license-1.0 (other) |
| Formato de pesos | no disponible (repo de 29,0 GB; checkpoint `cp1000` referenciado) |

## Arquitectura y entrenamiento

La model card describe Bagel-Robotics-1 como un "world-action model" para manipulación bimanual: recibe una instrucción de tarea en lenguaje natural, tres vistas de cámara y el estado actual del robot, y produce las acciones de ambos brazos y pinzas. No se detallan en la información disponible el tipo de backbone (transformer, MoE, híbrido), el número de parámetros ni la composición exacta del dataset de entrenamiento. La model card enlaza a un documento de método (`docs/METHOD.md`) en el repositorio de GitHub, pero su contenido no está incluido en la información proporcionada.

El entrenamiento y la evaluación se apoyan en el dataset y benchmark RoboDojo (`RoboDojo-Benchmark/RoboDojo`). La evaluación se realiza mediante un adaptador sobre RoboDojo (`f57e163`) y XPolicyLab (`6baccd5`), con entornos de simulación configurables (por ejemplo `arx_x5`, tipo de acción `ee`). El modelo incluye la etiqueta `model-compression`, lo que sugiere que se han aplicado técnicas de compresión para reducir el coste de despliegue, aunque no se especifican los métodos concretos. No se dispone de información sobre número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Manipulación robótica bimanual: predice movimientos coordinados de ambos brazos y pinzas a partir de una instrucción de tarea.
- Percepción visual multivista: procesa tres vistas de cámara simultáneamente junto con el estado del robot.
- Seguimiento de instrucciones en lenguaje natural (en inglés) para especificar tareas de manipulación.
- Ejecución de tareas de largo horizonte con componente de memoria (evaluado en la dimensión Memory de RoboDojo-Sim).
- Generalización a configuraciones de tarea no vistas (dimensión Generalization Standard).
- Despliegue en simulación mediante adaptador reproducible (RoboDojo + XPolicyLab).
- Evaluación y reproducción de episodios con checkpoints concretos (por ejemplo `cp1000`).
- No se documentan capacidades de tool calling, agentes de texto, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación bimanual en laboratorio: el modelo coordina ambos brazos de un robot ARX X5 para tareas como `build_tower`, lo que permite prototipar políticas bimanuales sin diseñar controladores a medida.
- Evaluación comparativa de políticas robóticas: al integrarse en RoboDojo-Sim mediante el adaptador oficial, sirve como referencia reproducible para comparar nuevas políticas frente a un baseline con ranking publicado.
- Tareas de ensamblaje con soporte mutuo: la coordinación de pinzas permite levantar objetos que requieren dos puntos de agarre, como tableros colocados sobre soportes.
- Colocación precisa de objetos (tube placement): el modelo coloca tubos con tapa en posición vertical dentro de una gradilla, un caso de manipulación fina con restricciones de orientación.
- Automatización de tareas de laboratorio químico o biológico: la demo de preparación de café y colocación de tubos sugiere aplicaciones en entornos de laboratorio con objetos pequeños y frágiles.
- Investigación en IA física: el checkpoint abierto y el adaptador permiten reproducir experimentos, hacer fine-tuning sobre RoboDojo y estudiar la generalización y la memoria en políticas visomotoras.
- Despliegue en robot real: la model card muestra comparaciones simulación-real en el robot de laboratorio de Bagel, lo que indica viabilidad de transferencia sim-to-real para tareas similares.

## Benchmarks y rendimiento

Resultados publicados en la model card para RoboDojo-Sim (a 20 de noviembre de 2026):

| Benchmark / dimensión | Resultado | Ranking |
|---|---|---|
| Generalization Standard | 46,44% de éxito | Empatado en 1.ª posición |
| Memory | 57,21/100 de puntuación parcial | 2.ª posición |
| Overall (media de cinco dimensiones) | Puntuación parcial media | 3.ª posición entre modelos independientes |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje o código (MMLU, HumanEval, GSM8K) ni comparativas numéricas con modelos concretos en las otras dimensiones de RoboDojo-Sim.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible; la evaluación oficial requiere Linux con GPU CUDA.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: adaptador oficial sobre RoboDojo (`scripts/robodojo.sh eval`) con XPolicyLab; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de política robótica).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 29,0 GB, lo que da una idea del orden de magnitud del almacenamiento necesario para el checkpoint completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bagel-Robotics-1 | no disponible | no disponible | 3.º en RoboDojo-Sim (overall); 1.º empatado en Generalization Standard | bagel-labs-research-license-1.0 | Pesos abiertos en Hugging Face |
| Otros modelos del leaderboard RoboDojo-Sim | no disponible | no disponible | Rankings públicos en el leaderboard | no disponible | no disponible |

No se dispone en la información proporcionada de datos concretos de modelos alternativos comparables (parámetros, contexto, licencia) para establecer una comparativa cuantitativa. El leaderboard de RoboDojo-Sim es la referencia indicada por el autor para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: bagel-labs-research-license-1.0 no es una licencia de código abierto estándar; debe revisarse el texto completo antes de cualquier uso comercial.
- Idioma: el modelo solo declara soporte de inglés (`en`); las instrucciones en otros idiomas no están soportadas oficialmente.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Alucinación y errores de ejecución: al ser un modelo de política, los fallos se manifiestan como acciones incorrectas o agarres fallidos; la tasa de éxito en Generalization Standard es del 46,44%, lo que implica una proporción significativa de fallos.
- Limitaciones de contexto y memoria: la puntuación de memoria es parcial (57,21/100), lo que sugiere degradación en tareas de largo horizonte.
- Dependencia de infraestructura: la reproducción requiere versiones concretas de RoboDojo y XPolicyLab, Linux y GPU CUDA; no hay soporte documentado para otros entornos.
- Madurez: el modelo tiene 0 descargas en el momento de la consulta y fue creado en noviembre de 2026; el ecosistema de herramientas y la validación externa son limitados.
- No se documentan garantías de seguridad para operación en robots reales; la transferencia sim-to-real mostrada es cualitativa (vídeos), sin métricas de éxito en el mundo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bageldotcom/Bagel-Robotics-1
- Licencia: https://huggingface.co/bageldotcom/Bagel-Robotics-1/blob/main/LICENSE.md
- Implementación de referencia en GitHub: https://github.com/bageldotcom/Bagel-Robotics-1
- Documento de método: https://github.com/bageldotcom/Bagel-Robotics-1/blob/main/docs/METHOD.md
- Guía de evaluación: https://github.com/bageldotcom/Bagel-Robotics-1/blob/main/docs/EVALUATION.md
- Citación: https://github.com/bageldotcom/Bagel-Robotics-1/blob/main/CITATION.cff
- Leaderboard RoboDojo-Sim: https://robodojo-benchmark.com/leaderboard?bench=sim
- Rollouts de Bagel-Robotics-1: https://robodojo-benchmark.com/leaderboard/rollouts/Bagel_Robotics_1?bench=sim
- Blog de lanzamiento: https://blog.bagel.com/p/bagel-robotics-1
- Dataset RoboDojo: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
- Repositorio RoboDojo: https://github.com/RoboDojo-Benchmark/RoboDojo
- Repositorio XPolicyLab: https://github.com/XPolicyLab/XPolicyLab
- Checkpoint cp1000: https://huggingface.co/bageldotcom/Bagel-Robotics-1/blob/cp1000/COMPLETE.json
- Vídeo de la tarea build_tower: https://media.luminis-sim.com/robodojo_eval_videos/build_tower/Bagel_Robotics_1/arx_x5/0_ckpt_name=cp1000,action_type=ee/2026-11-12_16-01-20/episode_0000000_cam_head_success.mp4
