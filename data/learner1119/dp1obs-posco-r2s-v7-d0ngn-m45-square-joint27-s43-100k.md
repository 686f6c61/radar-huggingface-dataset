# learner1119/dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-s43-100k

## Resumen

`dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-s43-100k` es un checkpoint de Diffusion Policy entrenado por el usuario `learner1119` para una tarea de manipulacion robotica denominada `square` (tarea de encaje de cuadrado, tipica de entornos tipo RoboSuite/robomimic) sobre el dataset `posco_r2s_v7_d0ngn_m45_square_joint27`, compuesto por 45 layouts reales. No es un modelo de lenguaje: es una politica de imitacion basada en difusion que genera trayectorias de accion condicionadas por observaciones, con 1 observacion por paso (`POSCO_DP_N_OBS=1`) y un horizonte de entrenamiento de 100.000 pasos (`100k`).

El nombre codifica la configuracion experimental: `v7` (version del pipeline de datos), `d0ngn` (variante de preprocesado que elimina paradas, aplica GRP y anade ruido de estado con una etiqueta que devuelve a la trayectoria), `m45` (45 layouts reales), `square` (tarea), `joint27` (espacio de acciones/articulaciones de 27 dimensiones), `s43` (semilla 43) y `100k` (pasos de entrenamiento). El repositorio ocupa 2,1 GB, coherente con un checkpoint de red de difusion con pesos en precision completa o mixta.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una politica de difusion entrenada con pocos datos reales (45 layouts) y una receta de preprocesado especifica, util para quienes investigan imitacion en robotica con datasets pequenos y quieren comparar configuraciones de observacion y ruido de estado. No hay informacion publicada sobre arquitectura exacta, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de imitacion generativa basada en difusion); backbone concreto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de observacion `N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 2,1 GB; probablemente safetensors o pickle, sin confirmar) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red denoiser aprende a revertir un proceso de difusion para generar secuencias de accion condicionadas por observaciones del entorno. El checkpoint corresponde a 100.000 pasos de entrenamiento (`100k`) con semilla 43, sobre el dataset `posco_r2s_v7_d0ngn_m45_square_joint27` (45 layouts reales de la tarea `square`). La configuracion de entrenamiento usa `POSCO_DP_N_OBS=1`, es decir, una unica observacion como condicion, y un espacio de accion de 27 dimensiones (`joint27`).

El preprocesado `d0ngn` aplica tres transformaciones: eliminacion de paradas (stops removed), GRP y ruido de estado con una etiqueta que devuelve a la trayectoria. El codigo de entrenamiento referenciado es `posco_act/code posco_act_task_train.py` dentro del proyecto `posco_act`, lanzado mediante `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`. No se dispone de informacion sobre el numero de tokens (no aplica), composicion del dataset mas alla de los 45 layouts, ni sobre si hubo ajuste por RLHF/DPO (no aplica en imitacion).

## Capacidades

- Generacion de trayectorias de accion para la tarea robotica `square` condicionadas por una observacion.
- Imitacion de politicas a partir de 45 layouts reales, con capacidad de generalizacion limitada a la distribucion del dataset.
- Manejo de espacio de acciones de 27 dimensiones (`joint27`).
- Entrenamiento con ruido de estado y etiqueta de retorno a trayectoria (`d0ngn`), orientado a robustez frente a perturbaciones en la observacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Evaluacion reproducible de Diffusion Policy con pocos datos: usar el checkpoint como linea base para comparar recetas de preprocesado (`d0ngn` frente a variantes sin ruido de estado) en la tarea `square` con 45 layouts.
- Investigacion en imitacion robotica con datasets pequenos: analizar el efecto de `N_OBS=1` frente a configuraciones con multiples observaciones en el rendimiento de la politica.
- Estudio de robustez ante ruido de estado: el preprocesado `d0ngn` anade ruido con etiqueta de retorno a trayectoria, por lo que el checkpoint sirve para medir tolerancia a perturbaciones en la observacion.
- Reproduccion de experimentos: el nombre del modelo y la referencia a `queue_v9.sh` permiten reconstruir la configuracion exacta (semilla 43, 100k pasos, `joint27`) para replicar resultados.
- Punto de partida para fine-tuning en tareas de encaje geometrico similares: al estar entrenado en `square`, puede servir como inicializacion para tareas de la misma familia con espacio de accion de 27 dimensiones.
- Analisis de sensibilidad a la semilla: comparar `s43` con otras semillas del mismo pipeline para estimar varianza de entrenamiento en imitacion con datos escasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 2,1 GB sugiere pesos en precision completa o mixta, pero no se confirma el tamano del modelo ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible. El script de lanzamiento referencia `b200/queue_v9.sh`, lo que sugiere entrenamiento en GPU NVIDIA B200, pero no se especifica hardware de inferencia.
- Cabe en consumer GPU: no disponible; sin datos de parametros ni de cuantizacion no puede confirmarse.
- Opciones de despliegue: no disponible (no es un modelo de lenguaje; no aplica vLLM, llama.cpp, Ollama ni TGI de forma directa). Requiere el codigo `posco_act` para cargar y ejecutar la politica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (Diffusion Policy para la tarea `square` con `joint27` y 45 layouts) ni datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal; su unico proposito es generar acciones para la tarea `square`.
- Entrenado con solo 45 layouts reales, lo que limita la generalizacion fuera de la distribucion del dataset `posco_r2s_v7_d0ngn_m45_square_joint27`.
- Licencia no disponible: no puede asumirse uso comercial sin confirmacion del autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exito en la tarea ni comparacion con lineas base.
- Arquitectura y tamano del backbone no disponibles: dificulta estimar requisitos de computo y memoria.
- El preprocesado `d0ngn` introduce ruido de estado y etiqueta de retorno a trayectoria; el comportamiento fuera de ese regimen de entrenamiento no esta caracterizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni informes de uso en produccion.
- Riesgo de sobreajuste a la semilla 43 y a la configuracion `N_OBS=1`; no se reporta varianza entre semillas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-s43-100k
- Codigo de entrenamiento referenciado en la model card: `posco_act/code posco_act_task_train.py` (sin URL publica en la informacion disponible)
- Script de lanzamiento referenciado: `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh` (sin URL publica en la informacion disponible)
