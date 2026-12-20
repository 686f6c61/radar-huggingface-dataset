# learner1119/dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-100k

## Resumen

`dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-100k` es un checkpoint de Diffusion Policy entrenado con 100 000 pasos y una sola observacion (`POSCO_DP_N_OBS=1`), publicado por el usuario `learner1119` en Hugging Face. No es un modelo de lenguaje: es una politica de control para robotica basada en difusion, orientada a la tarea `square` del conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`, que contiene 45 layouts reales.

La variante `d0ngn` corresponde, segun la model card, a "stops removed + GRP + state noise with a label that returns to the path", es decir, una configuracion de datos con paradas eliminadas, GRP y ruido de estado etiquetado para retornar a la trayectoria. El entrenamiento se realizo con semilla 42 mediante el script `posco_act_task_train.py` del repositorio `posco_act/code`, dentro de un pipeline de recoleccion fechado en diciembre de 2026 y ejecutado sobre hardware identificado como `b200`.

El repo ocupa 2,1 GB y no incluye pipeline, licencia ni idiomas declarados. Su interes es acotado: sirve como referencia reproducible de un experimento concreto de imitation learning con diffusion policies y como punto de partida para quien trabaje con el mismo dataset y protocolo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica generativa por difusion para control robotico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observacion de 1 paso, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 2,1 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red generativa que produce secuencias de acciones condicionadas por observaciones, mediante un proceso de difusion (denoising iterativo). La model card no detalla el backbone concreto (por ejemplo, U-Net o transformer), el numero de pasos de difusion, la dimension de la accion ni la horizonte de prediccion.

Los datos de entrenamiento son 45 layouts reales de la tarea `square` dentro del conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`. La configuracion `d0ngn` aplica tres transformaciones: eliminacion de paradas (`stops removed`), GRP y ruido de estado con una etiqueta que devuelve el estado a la trayectoria. El entrenamiento fue de 100 000 pasos con semilla 42, ejecutado con `POSCO_DP_N_OBS=1` a traves de `posco_act_task_train.py` y la cola `temp/v7_collect_20261219/b200/queue_v9.sh`. No se documentan datos sobre tokens, composicion del dataset ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generacion de trayectorias de accion para la tarea robotica `square` condicionadas por una unica observacion.
- Control por imitacion (imitation learning) entrenado sobre 45 layouts reales.
- Tolerancia al ruido de estado gracias a la configuracion `d0ngn` (state noise con etiqueta de retorno a la trayectoria).
- Ejecucion de politicas con paradas eliminadas, orientada a movimientos continuos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de Diffusion Policy: el checkpoint permite repetir el entrenamiento con semilla 42 y comparar curvas de aprendizaje frente a otras variantes del mismo dataset.
- Control de un manipulador en la tarea `square`: la politica puede desplegarse en bucle cerrado recibiendo una observacion por paso y emitiendo la accion correspondiente.
- Estudio de robustez al ruido de estado: la configuracion `d0ngn` permite evaluar como afecta el ruido de estado etiquetado al exito de la tarea frente a variantes sin ruido.
- Analisis de generalizacion a layouts: con 45 layouts reales, el modelo sirve para medir la capacidad de generalizar a configuraciones no vistas de la tarea `square`.
- Baseline para comparativas de imitation learning: puede usarse como linea base frente a ACT u otras politicas entrenadas sobre el mismo conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`.
- Integracion en pipelines de recoleccion y entrenamiento: el script `posco_act_task_train.py` y la cola `queue_v9.sh` documentan el flujo completo, util para automatizar nuevos entrenamientos con `POSCO_DP_N_OBS=1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 2,1 GB, lo que da una cota superior del espacio en disco de los pesos, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible. El entrenamiento se ejecuto en hardware identificado como `b200` (NVIDIA B200), segun la ruta de la cola de entrenamiento.
- Cabe en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a una Diffusion Policy.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otras politicas de control ni con variantes del mismo dataset.

## Limitaciones y advertencias

- Entrenado exclusivamente para la tarea `square` y el conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`; no se espera transferencia a otras tareas sin reentrenamiento.
- Dataset muy reducido (45 layouts reales), lo que limita la generalizacion a configuraciones no vistas.
- La configuracion `d0ngn` elimina las paradas, por lo que el comportamiento en tareas que requieran pausas no esta cubierto.
- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor.
- No se documentan sesgos, tasas de exito ni metricas de evaluacion; cualquier uso en produccion requiere evaluacion propia.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No es un modelo de lenguaje: no soporta texto, codigo, vision general ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-100k
- Repositorio de codigo citado en la model card: `posco_act/code` (script `posco_act_task_train.py`); no se proporciona URL.
- Cola de entrenamiento citada: `temp/v7_collect_20261219/b200/queue_v9.sh`; no se proporciona URL.
