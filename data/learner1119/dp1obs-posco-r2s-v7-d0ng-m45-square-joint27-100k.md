# learner1119/dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-100k

## Resumen

`dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-100k` es un checkpoint de Diffusion Policy entrenado por el usuario `learner1119` para una tarea de manipulacion robotica denominada "square" en el conjunto de datos `posco_r2s_v7_d0ng_m45_square_joint27`. No es un modelo de lenguaje: es una politica de difusion (Diffusion Policy) que genera trayectorias de accion a partir de una unica observacion (imagen y estado del frame actual, `n_obs_steps=1`) con un horizonte de prediccion de 32 pasos, todos ellos ejecutables.

El entrenamiento se realizo durante 100.000 pasos (de ahi el sufijo `100k`) sobre 45 layouts reales, con la variante `d0ng` que elimina las paradas y aplica diversidad de trayectorias mediante un proceso gaussiano (sigma 0.15 rad, length scale 1 s, anulacion a traves del agarre). La semilla utilizada fue 42 y el codigo de entrenamiento es `posco_act_task_train.py` con `POSCO_DP_N_OBS=1`.

Su relevancia radica en que demuestra una politica de difusion de una sola observacion con horizonte ejecutable completo, lo que reduce la latencia de inferencia y simplifica el bucle de control en entornos de robotica manipulativa. El repositorio ocupa 2.1 GB y no incluye informacion sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para robotica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (n_obs_steps = 1, horizonte = 32 pasos de accion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 2.1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de Diffusion Policy: una red neuronal que aprende a generar secuencias de acciones robotizadas mediante un proceso de difusion condicionado por observaciones. En esta variante concreta, la politica consume una unica observacion compuesta por la imagen y el estado del frame actual (`n_obs_steps=1`) y produce un horizonte de 32 pasos de accion, todos ellos ejecutables directamente en el entorno.

El entrenamiento se realizo durante 100.000 pasos sobre el dataset `posco_r2s_v7_d0ng_m45_square_joint27`, compuesto por 45 layouts reales de la tarea "square" en su version v7. La configuracion `d0ng` implica la eliminacion de paradas en las trayectorias y la introduccion de diversidad de caminos mediante un proceso gaussiano con sigma de 0.15 rad, length scale de 1 s y anulacion a traves del agarre. La semilla empleada fue 42 y el script de entrenamiento es `posco_act_task_train.py` con la variable `POSCO_DP_N_OBS=1` en la rama `rim_v6-fork temp/v7_dp1obs_20261220`.

## Capacidades

- Generacion de trayectorias de accion robotica para la tarea "square" de manipulacion.
- Prediccion de un horizonte completo de 32 pasos de accion ejecutables en una sola pasada.
- Condicionamiento con una unica observacion (imagen y estado del frame actual).
- Ejecucion en bucle cerrado con re-planificacion en cada frame.
- Diversidad de trayectorias aprendida mediante proceso gaussiano (variante `d0ng`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Control de robot manipulador en tarea "square": el modelo genera las 32 acciones del horizonte a partir de la imagen y el estado actual, permitiendo ejecutar el agarre y la colocacion en un unico ciclo de planificacion.
- Investigacion en Diffusion Policy: sirve como referencia reproducible (semilla 42, script y configuracion documentados) para estudiar el efecto de `n_obs_steps=1` frente a politicas con historial de observaciones.
- Evaluacion de diversidad de trayectorias: la variante `d0ng` con proceso gaussiano permite analizar como la diversidad de caminos afecta a la robustez del agarre en 45 layouts reales.
- Benchmarking de politicas de una sola observacion: util para comparar latencia y tasa de exito frente a politicas que requieren multiples observaciones.
- Generacion de datos sinteticos de trayectorias: las 32 acciones por paso pueden emplearse para aumentar datasets de manipulacion en la tarea "square".
- Integracion en pipelines de robotica con control en bucle cerrado: al ser un horizonte completamente ejecutable, se puede desplegar en un bucle de control que re-planifica cada frame sin necesidad de interpolacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 2.1 GB, lo que sugiere que el checkpoint cabe en GPUs de consumo, pero no se especifica el desglose).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el tamano del repositorio (2.1 GB) es compatible con GPUs de consumo medias, pero no se confirma.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una politica de difusion, el despliegue tipico seria via el codigo de entrenamiento `posco_act_task_train.py`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo especifico de robotica: no es un modelo de lenguaje ni de proposito general; solo genera acciones para la tarea "square" en el entorno `posco_r2s_v7`.
- Entrenado sobre 45 layouts reales: la generalizacion a layouts no vistos no esta documentada.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion.
- Sin datos de benchmarks: no hay evidencia publicada de tasa de exito ni de robustez.
- Dependencia del codigo de entrenamiento: el despliegue requiere el script `posco_act_task_train.py` y la configuracion `POSCO_DP_N_OBS=1`.
- Riesgo de sobreajuste a la semilla y al dataset concreto (semilla 42, 45 layouts).
- No se documentan sesgos, idiomas ni restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-100k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
