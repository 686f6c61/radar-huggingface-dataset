# learner1119/dp1obs-posco-r2s-v7-f10-m45-square-joint27-s44-100k

## Resumen

`dp1obs-posco-r2s-v7-f10-m45-square-joint27-s44-100k` es un checkpoint de Diffusion Policy entrenado por el usuario `learner1119` para una tarea de manipulacion robotica concreta: la tarea `square` del conjunto `posco_r2s_v7_f10_m45_square_joint27`. No es un modelo de lenguaje ni un modelo fundacional generativo de proposito general, sino una politica de control entrenada con el algoritmo Diffusion Policy (generacion de acciones mediante un modelo de difusion condicionado por observaciones), en su variante con una unica observacion (`POSCO_DP_N_OBS=1`).

El entrenamiento se ha realizado durante 100 000 pasos (`100k`) con semilla 44, sobre un dataset de 45 layouts reales. La variante `set 10` corresponde a `set 9` anadiendo ruido de estado acompanado de una etiqueta que retorna a la trayectoria nominal, lo que indica un esquema de aumento de datos orientado a robustez frente a perturbaciones. El repositorio ocupa 2,1 GB, coherente con los pesos de un modelo de difusion de acciones de tamano medio.

Su relevancia es acotada y de nicho: sirve como referencia reproducible de un experimento de Diffusion Policy en robotica de manipulacion, con trazabilidad de configuracion (dataset, semilla, numero de observaciones y codigo de entrenamiento). No hay informacion publica sobre licencia, idiomas ni pipeline, ni metricas de exito en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusion para generacion de acciones), 1 observacion (`POSCO_DP_N_OBS=1`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observacion de 1 paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robotico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 2,1 GB; formato de fichero no especificado) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red neuronal que aprende a denoising de trayectorias de accion condicionadas por observaciones del entorno. La configuracion concreta indica `POSCO_DP_N_OBS=1`, es decir, una sola observacion de entrada por paso de decision. El entrenamiento se ejecuto con el script `posco_act_task_train.py` del proyecto `posco_act/code`, invocado desde `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`, lo que sugiere un entorno de entrenamiento tipo cluster con nodos B200.

El dataset de partida es `learner1119 posco_r2s_v7_f10_m45_square_joint27`, con 45 layouts reales para la tarea `square` en su version `v7`. La variante `set 10` se describe como `set 9` mas ruido de estado con una etiqueta que retorna a la trayectoria; se trata, por tanto, de una estrategia de aumento de datos con perturbaciones etiquetadas. El checkpoint corresponde a 100 000 pasos de entrenamiento con semilla 44. No se dispone de informacion sobre el numero de tokens, composicion del dataset, uso de RLHF/DPO (no aplicable a este tipo de modelo) ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de acciones de control robotico mediante difusion condicionada por una observacion.
- Ejecucion de la tarea `square` del conjunto `posco_r2s_v7_f10_m45_square_joint27`.
- Tolerancia a ruido de estado gracias al esquema de aumento de datos `set 10`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingues ni de vision/audio documentadas.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Reproduccion de experimentos de Diffusion Policy: el checkpoint permite reproducir el entrenamiento con semilla 44 y comparar curvas de aprendizaje frente a otras semillas o configuraciones de `POSCO_DP_N_OBS`.
- Evaluacion de robustez frente a ruido de estado: al haberse entrenado con `set 10` (ruido de estado etiquetado), es adecuado para medir la degradacion de la politica bajo perturbaciones controladas en la tarea `square`.
- Baseline en investigacion de robotica de manipulacion: sirve como punto de partida para comparar variantes de arquitectura de difusion o de aumento de datos sobre el mismo dataset de 45 layouts.
- Estudio de ablacion de numero de observaciones: al ser la variante `N_OBS=1`, permite comparar contra variantes con mas observaciones para cuantificar el impacto en la tasa de exito.
- Integracion en pipelines de evaluacion offline: los pesos pueden cargarse en un entorno de simulacion para evaluar la politica sin necesidad de reentrenar.
- Trazabilidad de configuraciones: el nombre del checkpoint codifica dataset, tarea, version, numero de layouts, variante de ruido, semilla y pasos, lo que facilita la gestion de experimentos en un repositorio de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 2,1 GB, lo que da una cota inferior del orden de 2-3 GB en pesos, pero el consumo real depende de la arquitectura de la red de difusion y del numero de pasos de denoising.
- GPU recomendadas: no disponible. El script de entrenamiento referencia nodos B200, pero no se especifica el hardware de inferencia.
- Encaje en GPU de consumo: no confirmado; por tamano de repo es plausible en GPUs con 8 GB o mas, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no disponible (no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son servidores de LLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dp1obs-posco-r2s-v7-f10-m45-square-joint27-s44-100k` | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras variantes de Diffusion Policy del mismo autor | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |
| Diffusion Policy original (Chi et al.) | no disponible | no aplica | no disponible | no disponible | publicacion academica |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre 45 layouts reales de una unica tarea (`square`), la generalizacion a otras tareas o layouts es limitada.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la politica puede generar trayectorias fuera de distribucion ante observaciones no vistas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje. La ventana de observacion es de 1 paso (`N_OBS=1`), lo que limita la capacidad de reaccionar a historial.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes, no hay model card con metricas de exito, y el nombre codifica una configuracion muy especifica (semilla 44, 100k pasos, `set 10`). No debe considerarse un modelo validado para despliegue en robot real sin evaluacion previa en simulacion y en entorno controlado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-f10-m45-square-joint27-s44-100k
