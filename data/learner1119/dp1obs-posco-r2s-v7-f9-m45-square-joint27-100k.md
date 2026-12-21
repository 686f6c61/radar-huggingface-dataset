# learner1119/dp1obs-posco-r2s-v7-f9-m45-square-joint27-100k

## Resumen

`dp1obs-posco-r2s-v7-f9-m45-square-joint27-100k` es un checkpoint de Diffusion Policy (DP) entrenado durante 100.000 pasos por el usuario `learner1119` para una tarea de manipulacion robotica denominada "square". El modelo consume 1 observacion (`POSCO_DP_N_OBS=1`) y se ha entrenado con 45 layouts reales del conjunto `posco_r2s_v7_f9_m45_square_joint27`, con una configuracion de datos v7/set 9 que describe una estrategia de aproximacion tipo embudo: waypoints por encima del agarre, en el levantamiento, por encima de la colocacion y en la retirada, unidos por curvas sin paradas, con un agarre 0,1-1,1 cm mas profundo.

La relevancia de este artefacto es acotada: no es un modelo de lenguaje ni un modelo fundacional generalista, sino un experimento de investigacion en aprendizaje por imitacion para control de robots. El repositorio ocupa 2,1 GB, lo que es coherente con pesos de una politica de difusion de tipo UNet/transformer junto con posibles ficheros de configuracion y normalizacion, aunque no se detalla el desglose.

No hay informacion publica sobre arquitectura exacta, numero de parametros, licencia, idiomas ni resultados de evaluacion. La ficha se completa marcando esos campos como "no disponible" y describiendo unicamente lo que la model card y los metadatos permiten afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica generativa por difusion para control robotico); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de control por pasos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 2,1 GB; no se especifica el formato) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: en lugar de predecir directamente una accion, aprende a generar trayectorias de accion mediante un proceso de difusion, condicionado por observaciones del entorno. En esta configuracion se utiliza una sola observacion por paso (`POSCO_DP_N_OBS=1`), lo que simplifica la entrada respecto a variantes con historial de observaciones.

El entrenamiento se realizo durante 100.000 pasos con semilla 42 sobre 45 layouts reales de la tarea "square" del conjunto `posco_r2s_v7_f9_m45_square_joint27`. La configuracion de datos v7/set 9 introduce una estrategia de aproximacion en embudo: waypoints situados por encima del agarre, en el punto de levantamiento, por encima de la colocacion y en la retirada, unidos mediante curvas sin paradas. Ademas, el agarre se profundiza entre 0,1 y 1,1 cm, la senal GRP se fija solo mientras la mano se cierra y se abre, se eliminan las paradas y se aplica una escala temporal aleatoria por fase. El codigo de entrenamiento referenciado es `posco_act/code posco_act_task_train.py`, lanzado con `POSCO_DP_N_OBS=1` desde `temp/v7_collect_20261219/b200/queue_v9.sh`. No se indica si hubo fases de RL, DPO u otros ajustes posteriores.

## Capacidades

- Generacion de trayectorias de accion para una tarea robotica concreta ("square") a partir de una unica observacion.
- Control de manipulacion con fases diferenciadas de aproximacion, agarre, levantamiento, colocacion y retirada, segun la descripcion del dataset.
- Ejecucion de politicas entrenadas mediante aprendizaje por imitacion sobre demostraciones reales (45 layouts).
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingues, vision, audio ni modos de "thinking".
- No es un modelo de proposito general: sus capacidades estan limitadas al dominio y a la tarea para la que fue entrenado.

## Casos de uso

- Investigacion en aprendizaje por imitacion: reproducir el entrenamiento de Diffusion Policy con `POSCO_DP_N_OBS=1` sobre el dataset `posco_r2s_v7_f9_m45_square_joint27` para estudiar el efecto de la estrategia de waypoints en embudo frente a trayectorias con paradas.
- Evaluacion de politicas de manipulacion en simulacion o en banco de pruebas: cargar el checkpoint de 100k pasos y medir la tasa de exito en la tarea "square" con los 45 layouts de referencia.
- Comparacion de configuraciones de datos: usar este checkpoint como linea base v7/set 9 para contrastar con variantes sin profundizacion de agarre o con paradas intermedias.
- Generacion de demostraciones sinteticas: emplear las trayectorias generadas por la politica para aumentar el dataset de entrenamiento de otros controladores.
- Analisis de robustez temporal: la escala temporal aleatoria por fase permite estudiar la sensibilidad del controlador a variaciones de velocidad de ejecucion.
- Reproduccion de experimentos: el autor documenta el script y la cola de lanzamiento (`queue_v9.sh`), lo que facilita replicar el pipeline de entrenamiento en un entorno con GPU B200, segun la ruta indicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que sugiere que la inferencia podria caber en GPUs de consumo con 8-12 GB, pero no hay datos confirmados.
- GPU recomendadas: no disponible. La ruta de entrenamiento menciona `b200`, lo que indica que el entrenamiento se ejecuto en NVIDIA B200; no se especifica hardware de inferencia.
- Cabe en GPU de consumo: no confirmado; el tamano del repo (2,1 GB) es compatible con GPUs de gama media, pero no hay mediciones.
- Opciones de despliegue: no disponible. Al ser una politica de difusion para robotica, el despliegue tipico seria mediante el codigo de `posco_act`, no mediante servidores de inferencia de LLM como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/dp1obs-posco-r2s-v7-f9-m45-square-joint27-100k` | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Diffusion Policy original (Chi et al.) | no disponible | no disponible | no disponible | no disponible | Publicacion de investigacion y codigo de referencia |
| Otros checkpoints de `learner1119` (posco_act) | no disponible | no disponible | no disponible | no disponible | No verificados en la informacion disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado para una unica tarea ("square") y 45 layouts; no generaliza a otras tareas sin reentrenamiento.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribucion; hay que contactar con el autor antes de cualquier uso fuera de investigacion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se publican metricas de exito, curvas de perdida ni evaluaciones en entorno real o simulado.
- La model card no detalla la arquitectura interna (tipo de red, dimensiones, horizonte de prediccion), lo que dificulta la reproduccion exacta.
- El nombre del modelo y las rutas (`v7`, `f9`, `m45`, `joint27`, `100k`) son cripticos y no se explican en la documentacion.
- Riesgo de sobreajuste a los 45 layouts de entrenamiento; no hay informacion sobre conjuntos de validacion.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-f9-m45-square-joint27-100k
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
