# learner1119/dp1obs-posco-r2s-v7-f9-m45-square-joint27-s43-100k

## Resumen

El modelo `learner1119/dp1obs-posco-r2s-v7-f9-m45-square-joint27-s43-100k` es una política de difusión (Diffusion Policy) entrenada para una tarea robótica concreta: la tarea "square" del conjunto de datos posco_r2s_v7_f9_m45_square_joint27. Lo publica el usuario `learner1119` en Hugging Face y corresponde a un checkpoint de 100.000 pasos de entrenamiento con una única observación (`POSCO_DP_N_OBS=1`) y semilla 43.

El problema que resuelve es la generación de trayectorias de manipulación robótica (waypoints de aproximación, agarre, elevación, colocación y retirada) a partir de demostraciones reales. Los datos de entrenamiento provienen de 45 layouts reales de la tarea "square" en su versión v7, con el conjunto 9 configurado como "approach funnel": waypoints por encima del agarre, en la elevación, por encima de la colocación y en la retirada, unidos mediante curvas sin paradas, con un agarre entre 0 y 1,1 cm más profundo, la señal GRP fijada solo mientras la mano se cierra y se abre, y escala temporal aleatoria por fase.

Es relevante porque documenta un experimento reproducible de entrenamiento de políticas de difusión para manipulación robótica de precisión, con detalles explícitos del pipeline de datos y del script de entrenamiento (`posco_act_task_train.py` con `POSCO_DP_N_OBS=1`). No es un modelo de lenguaje: es un checkpoint de robótica, por lo que las fichas habituales de LLM no aplican directamente a sus especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para control robotic, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 2,1 GB) |

## Arquitectura y entrenamiento

La model card indica que se trata de una Diffusion Policy entrenada durante 100.000 pasos (`100k`), con una sola observacion (`POSCO_DP_N_OBS=1`) y semilla 43 (`s43`). El codigo de entrenamiento referenciado es `posco_act/code posco_act_task_train.py` con `POSCO_DP_N_OBS=1`, lanzado mediante `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`. La nomenclatura del identificador sugiere una politica de difusion de una observacion (`dp1obs`) sobre el dataset `posco_r2s-v7-f9-m45-square-joint27`.

Los datos de entrenamiento son 45 layouts reales de la tarea "square" en version v7, conjunto 9 ("approach funnel"). El pipeline de datos incluye: waypoints por encima del agarre, en la elevacion, por encima de la colocacion y en la retirada, dibujados por demostracion y unidos con curvas sin paradas; agarre entre 0 y 1,1 cm mas profundo; la senal GRP fijada solo mientras la mano se cierra y se abre; eliminacion de paradas; y escala temporal aleatoria por fase. No se dispone de informacion sobre el numero total de tokens, composicion del dataset, ni si hubo RLHF o DPO (no aplica a este tipo de modelo). Tampoco se detalla si se empleo decodificacion especulativa, atencion lineal u otras innovaciones tecnicas.

## Capacidades

- Generacion de trayectorias de manipulacion robotica para la tarea "square" (aproximacion, agarre, elevacion, colocacion y retirada).
- Control de agarre con profundidad calibrada (0 a 1,1 cm mas profundo que la referencia).
- Manejo de la senal GRP (grip) fijada solo durante el cierre y la apertura de la mano.
- Generacion de curvas continuas sin paradas entre waypoints.
- Soporte de escala temporal aleatoria por fase durante el entrenamiento.
- No se ha documentado soporte de tool calling, function calling, agentes, multi-step reasoning, capacidades multilingues, modo thinking, vision ni audio, ya que no es un modelo de lenguaje.

## Casos de uso

- Manipulacion robotica de la tarea "square" en laboratorio: el modelo genera trayectorias de agarre y colocacion a partir de una unica observacion, adecuado para reproducir el experimento de 45 layouts reales con la configuracion "approach funnel".
- Investigacion en Diffusion Policy: sirve como checkpoint de referencia (100k pasos, semilla 43) para comparar variantes de pipeline de datos (waypoints, curvas sin paradas, escala temporal aleatoria).
- Validacion de pipelines de recoleccion de datos: el modelo permite evaluar si el conjunto de datos v7/f9/m45 con 45 layouts reales produce politicas estables en la tarea "square".
- Reproducibilidad de experimentos: al estar documentado el script (`posco_act_task_train.py` con `POSCO_DP_N_OBS=1`) y el lanzador (`queue_v9.sh`), se puede replicar el entrenamiento con la misma semilla.
- Estudio de ablaciones sobre profundidad de agarre: el rango de 0 a 1,1 cm mas profundo permite analizar el efecto de la profundidad de agarre en el exito de la tarea.
- Analisis de la senal GRP: el modelo puede usarse para estudiar el efecto de fijar GRP solo durante el cierre y la apertura frente a otras estrategias de senalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 2,1 GB, lo que da una cota superior aproximada del espacio en disco de los pesos, pero no se especifica el consumo de VRAM en inferencia.
- GPU recomendadas: no disponible. El lanzador de entrenamiento referencia `b200` en la ruta (`temp/v7_collect_20261219/b200/queue_v9.sh`), lo que sugiere el uso de NVIDIA B200 para el entrenamiento, pero no se confirma ni se detalla el hardware de inferencia.
- Si cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo de lenguaje, estas herramientas no aplican).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un checkpoint especifico de Diffusion Policy para la tarea "square" del dataset posco_r2s_v7_f9_m45_square_joint27, y no se han encontrado alternativas equivalentes descritas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-f9-m45-square-joint27-s43-100k | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con 45 layouts reales de una unica tarea ("square"), el modelo esta especializado en ese escenario y no se ha documentado su generalizacion a otras tareas o layouts.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de generar trayectorias no validas fuera de la distribucion de entrenamiento (45 layouts, una observacion).
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje. La limitacion relevante es que solo maneja una observacion (`POSCO_DP_N_OBS=1`).
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido. Se recomienda contactar con el autor antes de cualquier uso en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no tiene pipeline declarado, no tiene idiomas declarados y no se han publicado benchmarks. La unica documentacion disponible es la model card, que describe el experimento pero no valida su rendimiento en tareas reales. El tamano del repo (2,1 GB) es elevado para un checkpoint de politica de difusion y conviene verificar su contenido antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-f9-m45-square-joint27-s43-100k
- Codigo de entrenamiento referenciado en la model card: `posco_act/code posco_act_task_train.py` (ruta local, no se proporciona URL)
- Lanzador referenciado en la model card: `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh` (ruta local, no se proporciona URL)
