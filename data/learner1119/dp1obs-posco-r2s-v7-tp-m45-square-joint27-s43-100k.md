# learner1119/dp1obs-posco-r2s-v7-tp-m45-square-joint27-s43-100k

## Resumen

`learner1119/dp1obs-posco-r2s-v7-tp-m45-square-joint27-s43-100k` es un checkpoint de política de difusión (Diffusion Policy) entrenado durante 100 000 pasos, publicado por el usuario `learner1119` en Hugging Face. No se trata de un modelo de lenguaje: es un modelo de control robótico que asigna acciones a partir de una única observación (`POSCO_DP_N_OBS=1`), entrenado con datos de la tarea "square" del conjunto `posco_r2s_v7_tp_m45_square_joint27`, que comprende 45 disposiciones reales capturadas en un escenario de real2sim.

El modelo se ha entrenado con la semilla 43 mediante el script `posco_act_task_train.py` del repositorio de código `posco_act`, en el contexto de un pipeline de recogida de datos (`v7_collect_20261219/b200/queue_v9.sh`) con repetición de teleoperación (`tp = teleop replay in the real2sim scene`). Por el nombre y la configuración, está orientado a tareas de manipulación con articulaciones (`joint27`) en robótica, probablemente con una representación de acción de 27 grados de libertad.

La relevancia es acotada: es un artefacto de investigación reproducible (semilla y configuración explícitas) más que un modelo de propósito general. La model card es mínima y no documenta licencia, idiomas, arquitectura detallada ni resultados de evaluación, por lo que su uso en producción requeriría inspeccionar el repositorio de código asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusión para generación de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: 1 observación, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El checkpoint sigue el paradigma Diffusion Policy: un modelo generativo de difusión que produce trayectorias de acción condicionadas por observaciones, en lugar de predecir una acción determinista. La configuración declarada usa una sola observación por paso de inferencia (`POSCO_DP_N_OBS=1`), lo que simplifica el historial de entrada y reduce el coste de cómputo en bucle de control.

El entrenamiento se realizó durante 100 000 pasos con semilla 43 sobre el conjunto `posco_r2s_v7_tp_m45_square_joint27`, compuesto por 45 disposiciones reales de la tarea "square" (versión v7) con repetición de teleoperación en el escenario real2sim. El script empleado es `posco_act_task_train.py` del repositorio `posco_act`, lanzado desde `temp/v7_collect_20261219/b200/queue_v9.sh`. No se documentan en la información disponible el número de tokens (no aplica), la composición detallada del dataset, ni si hubo etapas de ajuste fino o preferencias (RLHF/DPO), que en este dominio no son habituales.

## Capacidades

- Generación de acciones robóticas mediante difusión condicionada por una observación.
- Control de manipulación para tareas con articulaciones (`joint27`, 27 grados de libertad según la nomenclatura del dataset).
- Ejecución de la tarea "square" en el escenario real2sim definido por el autor.
- Reproducibilidad por semilla fija (43) y configuración explícita de entrenamiento.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general ni multilingüismo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar exactamente el entrenamiento (semilla 43, 100k pasos) y comparar curvas de recompensa o éxito frente a otras semillas y configuraciones de `POSCO_DP_N_OBS`.
- Evaluación de políticas de difusión en manipulación: sirve como línea base para medir el efecto de usar una sola observación frente a historiales más largos en la tarea "square".
- Transferencia real2sim: al entrenarse con teleoperación replicada en escena real2sim, puede emplearse para estudiar la brecha sim-a-real antes de desplegar en hardware físico.
- Estudio de escalado de datos: con 45 disposiciones reales, permite analizar cuánta diversidad de layouts es necesaria para generalizar en tareas de encaje ("square").
- Integración en pipelines de robótica de investigación: puede cargarse como política dentro de un bucle de control que consulte el modelo en cada paso con una observación.
- Comparación de arquitecturas de acción: útil como referencia de Diffusion Policy frente a enfoques tipo ACT o políticas deterministas en el mismo conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo).
- GPU recomendadas: no disponible; el nombre del script (`b200`) sugiere que el entrenamiento se lanzó en NVIDIA B200, pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta exportación a ONNX, TensorRT ni integración con frameworks de servicio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. Como referencias conceptuales de la misma categoría (políticas de difusión para manipulación robótica) podrían citarse Diffusion Policy original (Chi et al.) o ACT, pero no hay datos de parámetros, contexto ni rendimiento de este checkpoint que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-tp-m45-square-joint27-s43-100k | no disponible | 1 observación | no disponible | no disponible | Hugging Face (0 descargas) |
| Diffusion Policy (referencia) | no disponible | no disponible | no disponible | no disponible | paper/código público |
| ACT (referencia) | no disponible | no disponible | no disponible | no disponible | código público |

## Limitaciones y advertencias

- La model card es mínima: no hay licencia declarada, lo que impide determinar si el uso comercial está permitido.
- No se documentan métricas de éxito, curvas de entrenamiento ni evaluación en hardware real.
- El modelo está especializado en una única tarea ("square") y un único conjunto de datos (45 layouts), por lo que su generalización fuera de ese dominio es incierta.
- Al ser un checkpoint de investigación con 0 descargas y 0 likes, no hay evidencia comunitaria de uso ni validación externa.
- La dependencia de un script y una configuración concretos (`POSCO_DP_N_OBS=1`, `queue_v9.sh`) dificulta la reproducción sin acceso al repositorio `posco_act`.
- No se especifica el formato de pesos ni el procedimiento de carga, lo que añade fricción para integrarlo en un bucle de control.
- Riesgo de sobreajuste a los 45 layouts de entrenamiento; no hay datos sobre robustez ante perturbaciones o cambios de escena.
- No aplica la advertencia habitual de alucinación lingüística, pero sí el riesgo de acciones fuera de distribución en estados no vistos durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-tp-m45-square-joint27-s43-100k
- Repositorio de código mencionado en la model card: `posco_act` (script `posco_act_task_train.py`); no se proporciona URL en la información disponible.
- Script de lanzamiento mencionado: `temp/v7_collect_20261219/b200/queue_v9.sh`; no se proporciona URL.
