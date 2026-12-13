# Autobrik/ecse552-act-idm-A

## Resumen

Autobrik/ecse552-act-idm-A es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) entrenado para el proyecto de la asignatura ECSE 552 de la Universidad McGill, titulado *Learning to Manipulate a New Object from Action-Free Videos*. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) que mapea observaciones visuales a acciones de control de un brazo robótico, publicado en Hugging Face con pipeline `robotics` y licencia MIT.

El modelo emplea la implementación original de ACT de tonyzhaozh/act sin modificaciones en la arquitectura, pero adaptada al dominio del proyecto: solo utiliza imágenes (el estado del robot se pone a cero), las 7 dimensiones de acción propias se rellenan con ceros hasta las 14 del ACT original, y se trabaja con episodios de longitud variable con chunks de 20 acciones a 10 Hz (equivalente a 2 segundos, frente a los 100 a 50 Hz del ACT de referencia). Las acciones son objetivos articulares absolutos.

Es relevante en el contexto de investigación en manipulación robótica y aprendizaje por imitación, en particular para estudiar si es posible entrenar políticas a partir de vídeos sin acciones (action-free videos) mediante etiquetado pseudo-supervisado. El repositorio incluye múltiples ejecuciones organizadas por número de demostraciones y semilla, con checkpoints, estadísticas de normalización y registros de procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), implementación original de tonyzhaozh/act sin modificar |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre secuencias de observaciones y chunks de 20 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica; no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.ckpt`): `policy_best.ckpt`, `policy_last.ckpt`, `selected.ckpt` |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer con encoder visual (ResNet) y decoder de acciones con chunking, tal como se publica en el repositorio original de tonyzhaozh. Las modificaciones respecto al ACT canónico son de adaptación al dominio: entrada exclusivamente de imágenes con el vector de estado del robot a cero, acciones de 7 dimensiones rellenadas con ceros hasta 14, episodios de longitud variable y un horizonte de chunk de 20 acciones a 10 Hz (2 segundos de ejecución). Las salidas son objetivos articulares absolutos.

El entrenamiento se realizó sobre el dataset Autobrik/ecse552-ocbench-block en la revisión `d78127c54822c93b135ceb3aac5ae56e9f9030fa`, con la configuración `configs/act_idm_A.toml` y el adaptador `src/action_free/act_original.py` del repositorio del proyecto. El modelo forma parte de una familia de ejecuciones que abarcan varias colecciones de datos: la colección "oracle" (d) y colecciones con objetivos pseudo-etiquetados para (b)/(c), detalladas en el campo `data.collections` de cada `act_run.json`. Cada directorio `n<demos>/seed<k>/` contiene el checkpoint de mejor pérdida de validación, el último checkpoint, el checkpoint seleccionado (el mejor de los dos según rollouts de validación en el dominio fuente) y artefactos de reproducibilidad (`dataset_stats.pkl`, `history.json` con pérdidas por época y `provenance.json`). No se dispone de información sobre el número total de tokens, composición detallada del dataset ni uso de RLHF/DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales (política visuomotora).
- Predicción de chunks de 20 acciones a 10 Hz (2 segundos de trayectoria) como objetivos articulares absolutos.
- Aprendizaje por imitación a partir de demostraciones, incluyendo escenarios con objetivos pseudo-etiquetados derivados de vídeos sin acciones.
- Operación con episodios de longitud variable.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües, de visión general, audio ni modo de razonamiento extendido (thinking).
- Ejecución en CPU o GPU mediante la API `action_free.act_original.ActPolicy("n300/seed0/selected.ckpt", device)`.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducción de experimentos del proyecto ECSE 552 comparando ejecuciones por número de demostraciones y semilla, usando los checkpoints y `history.json` para analizar curvas de pérdida.
- Manipulación de un objeto nuevo a partir de vídeos sin acciones: el checkpoint permite evaluar la calidad de políticas entrenadas con objetivos pseudo-etiquetados frente a la colección oracle, midiendo la brecha de rendimiento en rollouts de test.
- Control de un brazo robótico de laboratorio con objetivos articulares absolutos: integración en un bucle de control a 10 Hz que consuma chunks de 20 acciones y los ejecute secuencialmente.
- Estudio de ablaciones sobre el número de demostraciones: la estructura `n<demos>/seed<k>/` permite comparar sistemáticamente el efecto del tamaño del dataset de demostraciones en el éxito de la política.
- Reproducibilidad y auditoría de experimentos: los ficheros `provenance.json`, `act_run.json` y `selection.json` permiten reconstruir la configuración exacta, la partición de datos y el criterio de selección de checkpoint.
- Docencia y formación: uso como ejemplo práctico de ACT y de pipelines de imitación en cursos de robótica y aprendizaje automático, dado que la licencia MIT facilita su reutilización.
- Baseline para métodos de etiquetado pseudo-supervisado: sirve como referencia frente a enfoques que aprenden directamente de vídeos sin acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de éxito en tareas, tasas de finalización ni comparaciones numéricas con otros métodos; solo se documenta la existencia de rollouts de validación en el dominio fuente usados para la selección de checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 2,0 GB, lo que da una cota superior aproximada del peso de los checkpoints, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponible en la información proporcionada; al ser un modelo de robótica de tamaño moderado, es plausible su ejecución en GPU de consumo, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del repositorio sugiere que podría caber en GPUs consumer con suficiente memoria, pero no se aportan datos.
- Opciones de despliegue: carga mediante la API del proyecto `action_free.act_original.ActPolicy(...)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El control opera a 10 Hz con chunks de 20 acciones, pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autobrik/ecse552-act-idm-A | ACT (Action Chunking Transformer) | no disponible | no aplica (chunks de 20 acciones a 10 Hz) | MIT | Hugging Face, repo de 2,0 GB |
| ACT original (tonyzhaozh/act) | ACT | no disponible | chunks de 100 acciones a 50 Hz | MIT | GitHub |
| Alternativas de imitación robótica (p. ej. Diffusion Policy) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este checkpoint y otras políticas de imitación en la información proporcionada.

## Limitaciones y advertencias

- Modelo de robótica, no de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades conversacionales.
- Entrenado exclusivamente sobre el dataset Autobrik/ecse552-ocbench-block; su generalización a otros objetos, entornos o robots no está validada.
- El estado del robot se pone a cero en la entrada, por lo que la política depende únicamente de la información visual; esto puede degradar el rendimiento en situaciones donde la propriocepción sea crítica.
- Las acciones son objetivos articulares absolutos específicos de la configuración del robot del proyecto; no son transferibles directamente a otras cinemáticas sin reentrenamiento o calibración.
- Riesgo de sobreajuste a las condiciones de recogida de datos (iluminación, cámara, posiciones iniciales); no se documentan evaluaciones de robustez.
- No se han publicado métricas de éxito ni análisis de sesgos; no hay información sobre fallos sistemáticos.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y de validación fuera del entorno del proyecto desaconseja su uso en producción sin una evaluación propia.
- El repositorio contiene múltiples ejecuciones y checkpoints; es necesario seleccionar explícitamente el adecuado (`selected.ckpt` frente a `policy_best.ckpt` o `policy_last.ckpt`) según el criterio documentado en `selection.json`.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Autobrik/ecse552-act-idm-A
- Dataset: https://huggingface.co/datasets/Autobrik/ecse552-ocbench-block
- Repositorio del proyecto: https://github.com/BrikHMP18/ecse-552-project
- ACT original: https://github.com/tonyzhaozh/act
