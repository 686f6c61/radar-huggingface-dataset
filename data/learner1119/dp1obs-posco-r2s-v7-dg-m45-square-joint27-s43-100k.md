# learner1119/dp1obs-posco-r2s-v7-dg-m45-square-joint27-s43-100k

## Resumen

`learner1119/dp1obs-posco-r2s-v7-dg-m45-square-joint27-s43-100k` es un checkpoint de Diffusion Policy entrenado durante 100.000 pasos por el usuario `learner1119`. No es un modelo de lenguaje: se trata de una política de imitación para control robótico basada en difusión, entrenada sobre un conjunto de 45 disposiciones reales (`45 real layouts`) de una tarea tipo `square` con articulación en la posición 27 (`square_joint27`), dentro de la familia de experimentos `posco_r2s_v7`.

El checkpoint se generó con el script `posco_act_task_train.py` del repositorio `posco_act/code`, configurado con una única observación (`POSCO_DP_N_OBS=1`), semilla 43 y datos procedentes del planner y de la ruta de diversidad GRP (`dg = the planner + GRP path diversity`, con paradas conservadas). El repositorio ocupa 2,1 GB, coherente con pesos de una política de difusión de tamaño medio.

Su relevancia es acotada: es un artefacto experimental de investigación con cero descargas y cero likes, sin model card extendida, sin licencia declarada y sin idiomas especificados. Resulta útil únicamente como referencia reproducible de un experimento concreto de entrenamiento de Diffusion Policy sobre la tarea `square` con 45 layouts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para control robótico) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 1 observacion, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 2,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una política que genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones del entorno. En este caso la configuración usa una sola observación por paso (`POSCO_DP_N_OBS=1`), frente a variantes con historial de observaciones. El entrenamiento se ejecutó durante 100.000 pasos (`100k`) con semilla 43, mediante el script `posco_act_task_train.py` del código `posco_act/code`, lanzado desde el flujo `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`.

Los datos de entrenamiento provienen del conjunto `learner1119 posco_r2s_v7_dg_m45_square_joint27`, compuesto por 45 disposiciones reales de la tarea `square` en su versión v7, con articulación en la posición 27. La etiqueta `dg` indica que las trayectorias se generaron con el planner y la ruta de diversidad GRP, conservando las paradas (`stops kept`). No se dispone de información sobre el número de tokens, composición del dataset, ni sobre si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación de trayectorias de acción para control robótico mediante difusión condicionada por observaciones.
- Ejecución de la tarea `square` con articulación en la posición 27, entrenada sobre 45 layouts reales.
- Política de una sola observación (`POSCO_DP_N_OBS=1`), sin historial multi-paso.
- Integración con el pipeline de entrenamiento `posco_act/code` (`posco_act_task_train.py`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, soporte de agentes ni capacidades multilingües.
- No dispone de modo de razonamiento explícito (etiquetas think) ni de entradas de audio.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: el checkpoint permite replicar el entrenamiento de 100k pasos con semilla 43 sobre los 45 layouts de `square_joint27`, usando `posco_act_task_train.py` y la configuración `POSCO_DP_N_OBS=1`.
- Comparación de configuraciones de observación: sirve como referencia frente a variantes con múltiples observaciones (`POSCO_DP_N_OBS` mayor) para medir el efecto del historial en la tarea `square`.
- Evaluación de estrategias de generación de datos: al estar etiquetado como `dg` (planner + GRP con paradas conservadas), permite comparar el rendimiento de políticas entrenadas con datos de planner frente a otras fuentes de trayectorias.
- Estudio de la articulación 27 en la tarea `square`: el sufijo `joint27` identifica una configuración articular concreta, útil para analizar el comportamiento de la política en esa articulación.
- Base para fine-tuning en tareas robóticas relacionadas: los pesos pueden servir de inicialización para entrenar políticas en variantes de `square` con más layouts o con otra configuración de observaciones.
- Análisis de robustez frente a diversidad de layouts: con 45 disposiciones reales, el checkpoint permite estudiar cómo generaliza la política a layouts no vistos dentro de la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que sugiere que los pesos caben en GPUs de consumo, pero no se especifica el tamaño exacto del modelo ni el pico de memoria durante la difusión.
- GPU recomendadas: no disponible. El flujo de entrenamiento referencia una ruta `b200/queue_v9.sh`, lo que indica que el entrenamiento se ejecutó en GPUs NVIDIA B200; no se detalla el hardware mínimo de inferencia.
- Cabe en GPU de consumo: probablemente sí por el tamaño del repositorio (2,1 GB), pero no confirmado en la información disponible.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de difusión); el despliegue se haría a través del código `posco_act/code`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Dentro de la propia familia `posco_r2s_v7` existen variantes identificadas por sufijos como `dg`, `m45`, `joint27` y `s43`, pero no se detallan sus resultados ni sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse sobre 45 layouts reales de una única tarea (`square`), la política puede sobreajustarse a esas disposiciones y generalizar mal a layouts fuera de la distribución.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es generar trayectorias inválidas o inseguras fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; la política usa una sola observación (`POSCO_DP_N_OBS=1`), lo que limita su capacidad de reaccionar a historial.
- Restricciones de licencia: la licencia no está declarada (`no disponible`), por lo que no se puede asumir uso comercial permitido.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin model card extendida ni benchmarks publicados; es un artefacto experimental de investigación, no un modelo validado para despliegue en producción.
- Dependencia del código: el checkpoint está ligado a `posco_act/code` y a la configuración `POSCO_DP_N_OBS=1`; sin ese código y esa configuración no es directamente utilizable.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-dg-m45-square-joint27-s43-100k
- Repositorio de código referenciado: `posco_act/code` (script `posco_act_task_train.py`); no se proporciona URL.
- Flujo de entrenamiento referenciado: `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`; no se proporciona URL.
- Dataset referenciado: `learner1119 posco_r2s_v7_dg_m45_square_joint27`; no se proporciona URL.
