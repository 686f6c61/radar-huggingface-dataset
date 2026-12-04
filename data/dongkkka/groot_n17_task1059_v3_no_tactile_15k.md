# Dongkkka/groot_n17_task1059_v3_no_tactile_15k

## Resumen

`Dongkkka/groot_n17_task1059_v3_no_tactile_15k` es un checkpoint de política robótica (policy checkpoint) construido sobre la arquitectura Gr00tN1d7 (referenciada en los tags como `Gr00tN1d7` y `groot`), orientado al control de manipulación con la mano derecha en el robot humanoide ROBOTIS AI Worker SH5 Rev1, concretamente en la tarea `Task_001059_BGF_right_hand_tape`. Lo publica el usuario Dongkkka como artefacto de investigación asociado a un trabajo para IJCAI 2027 sobre una técnica denominada Current-Anchored Thermal De-Drifting (CATD). No es un modelo de lenguaje: es una política visuomotora entrenada por imitación (behavior cloning) que mapea observaciones (propriocepción y, en otras variantes, señal táctil) a acciones de control.

El checkpoint corresponde a la condición `no_tactile`, es decir, una ablación en la que se entrena la política sin entrada táctil, manteniendo el resto del pipeline idéntico a las variantes `catd` y `raw` (mismo `proprio_dropout=0.25`, misma convergencia de LR cosenoidal). El modelo tiene 3.144.016.000 parámetros según los pesos en safetensors y ocupa 12,6 GB en el repositorio, distribuido en 3 shards. Su relevancia es acotada: sirve como referencia reproducible de una ablación concreta dentro de un estudio comparativo, no como modelo de propósito general.

La model card insiste en garantías de integridad del experimento: split cronológico estricto sin fuga de datos (entrenamiento solo en episodios `chron 15..82`, 68 episodios y 30.513 frames; test OOD en `chron 0..14`, 15 episodios, con 0,0 % de fuga), y compatibilidad de inferencia con el stack `cyclo_intelligence` al 100 % (sin optimizador, scheduler ni checkpoints intermedios). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (familia `groot`), política robótica visuomotora |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin salida lingüística) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards) |

## Arquitectura y entrenamiento

La arquitectura declarada es `groot`, correspondiente a la familia Gr00tN1d7, una política de control para robots humanoides. El checkpoint pertenece a la condición `no_tactile`, por lo que la entrada táctil está desactivada (el contrato verificado indica `"use_tactile": null`). El entrenamiento se realizó sobre el split cronológico `chron 15..82`, con 68 episodios y 30.513 frames, y se reservó `chron 0..14` (15 episodios) como test OOD de alta temperatura, con 0,0 % de fuga según la model card.

El autor documenta convergencia completa con LR cosenoidal y paridad anti-colapso mediante `proprio_dropout=0.25` idéntico en las variantes `catd`, `raw` y `no_tactile`, lo que permite comparaciones controladas entre condiciones. La variante `catd` utiliza un frontend de preprocesamiento táctil con anclaje a cero (`G2_L2_plus_URDF_Jac`, CATD v2), pero esta condición `no_tactile` no emplea dicha señal. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá del conteo de episodios y frames, ni si hubo etapas de RLHF/DPO (no aplicables en principio a una política de imitación).

## Capacidades

- Control de manipulación con la mano derecha en el robot ROBOTIS AI Worker SH5 Rev1 para la tarea `Task_001059_BGF_right_hand_tape`.
- Política visuomotora entrenada por imitación que mapea observaciones a acciones de control.
- Condición sin entrada táctil (`no_tactile`), útil como ablación frente a variantes con señal táctil.
- Compatibilidad de inferencia con el stack `cyclo_intelligence` (checkpoint limpio, sin optimizador ni scheduler).
- No se documentan capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling ni agentes multi-paso.
- No se documentan capacidades multilingües (no aplica).

## Casos de uso

- Reproducción de la ablación `no_tactile`: cargar este checkpoint para comparar el rendimiento de la política sin señal táctil frente a las variantes `catd` y `raw` bajo el mismo protocolo de entrenamiento y el mismo `proprio_dropout`.
- Evaluación OOD controlada: usar el split reservado `chron 0..14` (15 episodios) para medir la degradación de la política en condiciones de alta temperatura sin contaminación por fuga de datos.
- Baseline en estudios de de-drift térmico: servir como referencia sin táctil en experimentos que evalúan técnicas CATD sobre el robot SH5 Rev1.
- Despliegue en el robot ROBOTIS AI Worker SH5 Rev1: ejecutar la política en la tarea `Task_001059_BGF_right_hand_tape` mediante el stack `cyclo_intelligence`.
- Integración en pipelines de evaluación de políticas robóticas: al ser un checkpoint limpio en safetensors con 3 shards, se puede cargar directamente en frameworks de inferencia compatibles con Gr00tN1d7.
- Estudio de robustez ante dropout de propriocepción: aprovechar el `proprio_dropout=0.25` documentado para analizar la sensibilidad de la política a la pérdida de señales propioceptivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas numéricas de éxito, retorno ni comparativas cuantitativas entre las condiciones `catd`, `raw` y `no_tactile`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.144.016.000 parámetros y pesos en safetensors (12,6 GB en el repo), la inferencia en precisión nativa requiere del orden de 12-13 GB solo para pesos, más memoria para activaciones y observaciones.
- GPU recomendadas: no especificadas en la información disponible.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de pesos en precisión nativa quedaría al límite de GPUs de consumo con 16 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: stack `cyclo_intelligence` (compatibilidad declarada al 100 %). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Dongkkka/groot_n17_task1059_v3_no_tactile_15k` | 3.144.016.000 | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Variante `catd` (mismo autor, `task1059_paperstudy_catd_frontend`) | no disponible | no disponible | no disponible | no disponible | referenciada en la model card |
| Variante `raw` (mismo autor) | no disponible | no disponible | no disponible | no disponible | referenciada en la model card |

No se dispone de datos de rendimiento ni de especificaciones completas de las variantes comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de robótica específico de una única tarea (`Task_001059_BGF_right_hand_tape`) y un único robot (ROBOTIS AI Worker SH5 Rev1); no es generalizable a otras tareas sin reentrenamiento.
- Condición `no_tactile`: prescinde de la señal táctil, lo que puede degradar el rendimiento en tareas que requieran contacto fino.
- Sin métricas de rendimiento publicadas: no es posible evaluar su calidad objetiva a partir de la información disponible.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso externo.
- Riesgo de sobreajuste al split de entrenamiento (`chron 15..82`); el split OOD (`chron 0..14`) solo cubre 15 episodios.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución más allá de la licencia estándar.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma en el sentido de LLM; estos conceptos no aplican directamente a una política de control.
- Fecha de creación del repositorio (2026-12-04) posterior a la fecha actual de referencia habitual; verificar la vigencia del artefacto antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/groot_n17_task1059_v3_no_tactile_15k
- Frontend CATD referenciado: `Dongkkka/task1059_paperstudy_catd_frontend` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
