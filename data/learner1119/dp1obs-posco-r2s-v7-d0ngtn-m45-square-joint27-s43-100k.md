# learner1119/dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-100k

## Resumen

El modelo `learner1119/dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-100k` es una política de difusión (Diffusion Policy) entrenada para control robótico, publicada por el usuario `learner1119` en Hugging Face. No es un modelo de lenguaje: se trata de un checkpoint de aprendizaje por imitación orientado a la tarea "square" del conjunto de datos `posco_r2s_v7_d0ngtn_m45_square_joint27`, con 45 disposiciones reales y 27 juntas (joint27) como espacio de acción.

El entrenamiento se realizó durante 100 000 pasos con una sola observación de entrada (`POSCO_DP_N_OBS=1`), semilla 43, mediante el script `posco_act_task_train.py` del repositorio de código `posco_act`. La variante `d0ngtn` indica que los datos de entrenamiento se procesaron eliminando paradas, aplicando GRP, escalado temporal aleatorio por fase y ruido de estado con etiqueta de retorno.

Es relevante porque los checkpoints de Diffusion Policy son el estándar de facto para manipulación robótica por imitación, y este ejemplo documenta una configuración concreta y reproducible (tarea, número de juntas, número de observaciones y semilla) que puede servir como referencia para experimentos comparativos en robótica. El repositorio ocupa 2,1 GB y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusión para generación de acciones en robótica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 1 observación, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 2,1 GB; el formato concreto no se especifica) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, una arquitectura que genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones del entorno. El espacio de acción corresponde a 27 juntas (`joint27`), y la política consume una única observación por paso (`POSCO_DP_N_OBS=1`). El entrenamiento se ejecutó con el script `posco_act_task_train.py` del proyecto `posco_act` (referencia `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`), durante 100 000 pasos y con semilla 43.

Los datos provienen del conjunto `posco_r2s_v7_d0ngtn_m45_square_joint27`: 45 disposiciones reales para la tarea "square" en su versión v7. El sufijo `d0ngtn` documenta el preprocesado aplicado: eliminación de paradas, GRP, escalado temporal aleatorio por fase y ruido de estado con etiqueta de retorno. No se especifica el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación de trayectorias de acción para control robótico de 27 juntas.
- Aprendizaje por imitación a partir de demostraciones (45 disposiciones reales de la tarea "square").
- Condicionamiento con una única observación del entorno (`POSCO_DP_N_OBS=1`).
- Robustez ante ruido de estado y variaciones temporales gracias al preprocesado `d0ngtn`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni capacidades de visión o audio documentadas.

## Casos de uso

- Control de brazo robótico en tarea de manipulación "square": la política genera comandos de 27 juntas condicionados por la observación actual, adecuada para entornos de laboratorio con el mismo setup de recogida de datos.
- Evaluación comparativa de Diffusion Policy: al fijar semilla (43), pasos (100k) y configuración de observaciones (1), sirve como punto de referencia reproducible frente a otras variantes del proyecto `posco_act`.
- Reproducción de experimentos de aprendizaje por imitación: el checkpoint permite reproducir el entrenamiento descrito en la model card y validar el efecto del preprocesado `d0ngtn` (eliminación de paradas, GRP, escalado temporal, ruido de estado).
- Investigación en robustez a ruido de estado: al haberse entrenado con ruido de estado etiquetado con retorno, es útil para estudiar la degradación de políticas de difusión bajo perturbaciones.
- Transferencia a tareas con espacio de acción de 27 juntas: puede servir como inicialización o referencia para tareas con el mismo espacio articular.
- Benchmark interno de pipelines de entrenamiento: permite medir tiempos y consumo de recursos del script `posco_act_task_train.py` con `POSCO_DP_N_OBS=1` en el hardware de destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que sugiere que el checkpoint puede cargarse en GPUs de gama media, pero no se especifica el consumo real.
- GPU recomendadas: no disponible. La referencia `b200/queue_v9.sh` en la model card sugiere que el entrenamiento se ejecutó en GPUs NVIDIA B200, aunque no se confirma.
- Compatibilidad con GPU de consumo: no disponible; no hay datos que confirmen si cabe en RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: no disponible. Al ser una Diffusion Policy, el despliegue típico sería mediante el código `posco_act` y un entorno de simulación o robot real, pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo pertenece a la familia de checkpoints del proyecto `posco_act` (variantes `rim_v6-fork`, `v7_collect_20261219`, `queue_v9`), pero no se detallan sus características para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-100k | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse con solo 45 disposiciones reales, la política puede sobreajustarse a esas configuraciones concretas.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede generar trayectorias fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica; la política consume una única observación (`POSCO_DP_N_OBS=1`) y no procesa texto.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: el modelo está ligado a la tarea "square" y al espacio de 27 juntas; no hay documentación sobre su rendimiento en robot real, latencia ni estabilidad. El repositorio no tiene descargas ni likes, lo que indica que no ha sido validado por la comunidad. La ausencia de datos de benchmark impide garantizar su comportamiento fuera del entorno de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-100k
- Repositorio de código referenciado: `posco_act` (script `posco_act_task_train.py`); no se proporciona URL en la información disponible.
- Dataset referenciado: `learner1119 posco_r2s_v7_d0ngtn_m45_square_joint27`; no se proporciona URL en la información disponible.
