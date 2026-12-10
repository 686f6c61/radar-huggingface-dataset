# kindredbluespirit/roboeval-sol-draft

## Resumen

RoboEval solution draft — ACT baselines es un repositorio de politicas de control robotorio entrenadas mediante clonacion de comportamiento (behaviour cloning, BC) para el CoRL 2026 RoboEval Diagnostic Bimanual Challenge (Track 2). Lo desarrolla el usuario de Hugging Face kindredbluespirit y no es un modelo de lenguaje, sino un conjunto de checkpoints ACT (Action Chunking Transformer) por familia de tarea, acompanados de los rollouts y logs de evaluacion que los miden. El objetivo declarado es establecer el techo alcanzable con clonacion de comportamiento sobre las demostraciones liberadas, antes de pasar a etapas con datos generados y RL.

El repositorio cubre dos familias de tareas manipulativas bimanuales, LiftPot y RotateValve, con un checkpoint independiente por familia despachado segun `episode.family`. La evaluacion se hizo con el evaluador oficial sobre semillas de desarrollo (2000-2049), 50 episodios por familia, obteniendo un RDS medio de 0,567. El autor advierte explicitamente que se trata de la etapa BC y no de un envio a competicion, y que las semillas oficiales (1000-1049) nunca se ejecutaron.

El interes actual del repositorio es metodologico: documenta un barrido de pasos de entrenamiento que muestra que el limite es la cobertura de los datos de demostracion, no el presupuesto de optimizacion. Es material de referencia para quien afronte tareas bimanuales con pocas demostraciones y quiera calibrar cuanto rinde ACT antes de invertir en generacion de datos o RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de 16 acciones, `n_action_steps` 16 |
| Tipos de cuantizacion | no disponible (checkpoints safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints LeRobot 0.4.4 con pre/post-procesadores) |

## Arquitectura y entrenamiento

Cada familia usa una politica ACT independiente con chunk de 16 acciones y `n_action_steps` 16, entrenada con batch 32 durante 30k pasos en precision mixta (AMP) sobre una unica RTX 3090, con un coste aproximado de 1,7 horas por familia. La entrada son tres camaras (`head`, `left_wrist`, `right_wrist`) y el estado/accion en espacio de efector final; las claves del dataset se reescribieron a `observation.state` / `action` a nivel de metadatos. No hay modelo multi-tarea ni cabeza compartida entre familias.

Los datos provienen del dataset `helen9975/roboeval_ee_delta_20hz_scaled`, usando todas las variantes de cada familia: LiftPot con 421 episodios y 39.183 frames, RotateValve con 225 episodios y 52.191 frames. No se aplico RL en esta etapa. El barrido de pasos sobre LiftPot (10k, 20k, 30k, 60k) muestra un comportamiento no monotonico: 0,46 de exito a 10k, 0,36 a 20k, 0,64 a 30k y 0,62 a 60k, con RDS de 0,458, 0,378, 0,609 y 0,601 respectivamente. El autor senala que 30k y 60k son indistinguibles y que todos los episodios fallidos terminan por `budget`, con 15 de 19 que nunca alcanzan la etapa 3 (sin agarre, o agarre sin elevacion).

## Capacidades

- Control manipulativo bimanual por familia de tarea: politicas separadas para LiftPot y RotateValve, sin generalizacion cruzada.
- Prediccion de acciones en espacio de efector final a partir de tres vistas de camara y estado del robot.
- Ejecucion por chunks de 16 acciones, lo que reduce la frecuencia efectiva de replanificacion.
- Evaluacion reproducible mediante el evaluador oficial del challenge sobre semillas de desarrollo.
- Adaptador de inferencia (`policy.py`) con despacho por familia declarado en `metadata.yaml`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No incluye vision general ni comprension semantica de escenas; las camaras se usan solo como entrada de politica.

## Casos de uso

- Linea base para el challenge RoboEval Track 2: sirve para fijar el numero de referencia de clonacion de comportamiento antes de introducir datos generados o GRPO, tal como plantea el autor.
- Calibracion de presupuesto de entrenamiento: el barrido de 10k a 60k pasos permite decidir cuanto entrenar sin ganancia marginal, evitando gasto de GPU innecesario.
- Diagnostico de cuellos de botella por etapa: los logs por episodio identifican que 15 de 19 fallos no llegan a la etapa 3, lo que orienta la recoleccion de datos hacia agarre y elevacion.
- Prototipado rapido de politicas bimanuales: con 1,7 horas por familia en una RTX 3090, es viable iterar sobre preprocesado y claves del dataset antes de escalar.
- Referencia para comparar esquemas de camaras: el autor usa tres camaras frente a las cinco de la entrada de referencia, lo que permite medir el coste de esa reduccion.
- Auditoria de seguridad y coordinacion: las metricas de safety (0,981 y 0,956) y coord (0,835 y 0,775) sirven para evaluar si una politica es desplegable en entornos con presencia humana.
- Reproducibilidad de evaluacion: los JSON por episodio y las acciones `.npz` permiten reanalizar fallos sin reejecutar simulacion.

## Benchmarks y rendimiento

Evaluador oficial, semillas de desarrollo 2000-2049, 50 episodios por familia:

| Familia | Exito | tp | RDS | outcome | safety | efficiency | coord |
|---|---:|---:|---:|---:|---:|---:|---:|
| LiftPot | 0,60 | 0,65 | 0,583 | 0,613 | 0,981 | 0,859 | 0,835 |
| RotateValve | 0,52 | 0,80 | 0,551 | 0,603 | 0,956 | 0,749 | 0,775 |
| Media | no disponible | no disponible | 0,567 | no disponible | no disponible | no disponible | no disponible |

Barrido de pasos de entrenamiento en LiftPot (mismos datos):

| Pasos | Exito | RDS |
|---|---:|---:|
| 10k | 0,46 | 0,458 |
| 20k | 0,36 | 0,378 |
| 30k | 0,64 | 0,609 |
| 60k | 0,62 | 0,601 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores. Las semillas oficiales (1000-1049) no se ejecutaron.

## Requisitos de hardware

- Entrenamiento: una RTX 3090 (24 GB) por familia, AMP, batch 32, aproximadamente 1,7 horas por familia y 30k pasos.
- Inferencia: no se especifica VRAM; por el tamano del repo (1,7 GB, incluyendo rollouts y logs) los checkpoints ACT son ligeros y previsiblemente caben en GPUs de consumo de gama media, aunque el dato no esta confirmado.
- GPU recomendadas: RTX 3090 para entrenamiento; para inferencia, cualquier GPU con suficiente VRAM para el checkpoint y las tres camaras, sin cifra publicada.
- Despliegue: el adaptador `policy.py` depende de LeRobot 0.4.4 y de las dependencias de `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Camaras | Exito / RDS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RoboEval solution draft (este) | ACT por familia | LiftPot, RotateValve | 3 | 0,60 / 0,52; RDS 0,567 | no disponible | Hugging Face |
| Entrada de referencia del challenge | no disponible | no disponible | 5 | no disponible | no disponible | no disponible |
| Otros participantes del Track 2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de modelos comparables en la informacion proporcionada; la unica referencia citada es la entrada de referencia del challenge, que usaba cinco camaras frente a las tres de este repositorio, sin resultados publicados aqui.

## Limitaciones y advertencias

- No es una submission de competicion: es la etapa de clonacion de comportamiento, y las semillas oficiales (1000-1049) nunca se ejecutaron.
- Un checkpoint por familia con despacho por `episode.family`; no hay modelo multi-tarea ni transferencia entre LiftPot y RotateValve.
- Solo tres camaras frente a las cinco de la entrada de referencia, lo que puede limitar la percepcion en tareas que requieran vistas adicionales.
- El techo lo marca la cobertura de las demostraciones: 15 de 19 fallos en LiftPot no alcanzan la etapa 3, y mas pasos de optimizacion no generan comportamiento ausente en los datos.
- El barrido muestra inestabilidad entre 10k y 20k pasos (0,46 a 0,36 de exito), por lo que la seleccion de checkpoint por perdida de validacion es arriesgada.
- Sin RL en esta etapa; el plan del autor contempla datos generados de agarre y elevacion y despues GRPO, pero no estan implementados.
- Licencia no declarada: no hay garantia de uso comercial y conviene contactar con el autor antes de reutilizar los checkpoints en produccion.
- Riesgo de sobreajuste a las condiciones de simulacion del challenge; no hay evidencia de transferencia a robot real.
- No hay informacion sobre sesgos, idiomas ni alucinacion porque no es un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindredbluespirit/roboeval-sol-draft
- Codigo, plan y notas: https://gitlab.com/kindredbluespirit/roboeval-sol-draft
- Challenge RoboEval (CoRL 2026, Track 2): https://robo-eval.github.io/challenge.html
- Dataset de entrenamiento: https://huggingface.co/datasets/helen9975/roboeval_ee_delta_20hz_scaled
