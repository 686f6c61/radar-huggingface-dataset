# learner1119/dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-100k

## Resumen

`dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-100k` es un checkpoint de política de difusión (Diffusion Policy) entrenado por el usuario `learner1119` para una tarea robótica concreta: la tarea "square" con articulación `joint27` del conjunto de datos `posco_r2s_v7_d0ngtn_m45`. No es un modelo de lenguaje: es un modelo de control robótico que genera trayectorias de acción mediante difusión condicionada por observaciones.

El entrenamiento se ha realizado durante 100.000 pasos con una sola observación de entrada (`POSCO_DP_N_OBS=1`), semilla 44, sobre 45 layouts reales. El sufijo `d0ngtn` indica una configuración de datos concreta: eliminación de paradas, GRP, escalado temporal aleatorio por fase y ruido de estado con etiqueta de retorno. El repositorio ocupa 2,1 GB, coherente con pesos de un modelo de difusión de tamaño medio.

Su relevancia es limitada fuera de su contexto experimental: se trata de un artefacto de investigación reproducible asociado a un pipeline de entrenamiento concreto (`posco_act_task_train.py`), sin model card técnica completa, sin licencia declarada y sin métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusión para generación de acciones robóticas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por 1 observación, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño del repo: 2,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: un proceso de difusión que aprende a denoising de trayectorias de acción condicionadas por observaciones del entorno. El nombre del checkpoint indica una configuración de una sola observación (`dp1obs`), 100.000 pasos de entrenamiento (`100k`) y semilla 44 (`s44`).

El dataset de entrenamiento es `posco_r2s_v7_d0ngtn_m45_square_joint27`, con 45 layouts reales de la tarea "square" y articulación `joint27`. La variante `d0ngtn` aplica varias transformaciones: eliminación de paradas (`stops removed`), GRP, escalado temporal aleatorio por fase y ruido de estado con etiqueta de retorno. El código de entrenamiento referenciado es `posco_act_task_train.py` con la variable de entorno `POSCO_DP_N_OBS=1`, lanzado mediante el script `temp/v7_collect_20261219/b200/queue_v9.sh`. No se proporcionan detalles sobre el número de tokens, composición del dataset ni uso de RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Generación de trayectorias de acción robótica mediante difusión condicionada por observaciones.
- Control de una tarea específica: "square" con articulación `joint27`.
- Condicionamiento con una única observación por paso (`POSCO_DP_N_OBS=1`).
- Entrenado sobre 45 layouts reales, lo que sugiere cierta capacidad de generalización entre configuraciones de la tarea.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en políticas de difusión: el checkpoint sirve como referencia reproducible para comparar configuraciones de datos (`d0ngtn`) y número de observaciones en la tarea "square".
- Evaluación de generalización entre layouts: al entrenarse sobre 45 layouts reales, permite medir el rendimiento en layouts no vistos dentro del mismo dominio.
- Ablación de la variante `d0ngtn`: comparar frente a checkpoints sin eliminación de paradas, sin GRP o sin escalado temporal aleatorio.
- Reproducción de experimentos: el nombre del checkpoint y el script de entrenamiento permiten replicar el pipeline con la semilla 44.
- Integración en pipelines de simulación robótica: como política de control dentro de un entorno simulado que reproduzca la tarea "square" con `joint27`.
- Benchmark interno de métodos de difusión: punto de comparación para nuevas variantes de Diffusion Policy en el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible. El script de entrenamiento referencia `b200`, lo que sugiere que el entrenamiento se realizó en NVIDIA B200, pero no se especifica el hardware de inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, la familia Diffusion Policy (Cheng Chi et al.) es el marco general en el que se encuadra este checkpoint, pero no se aportan datos de rendimiento que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-100k | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas Diffusion Policy | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual; al ser un modelo de control, el riesgo es generar trayectorias fuera de distribución en layouts no vistos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia para uso comercial: la licencia no está declarada, por lo que no se puede asumir uso comercial permitido.
- El checkpoint está especializado en una única tarea ("square") y articulación (`joint27`); no es transferible sin reentrenamiento.
- El pipeline de inferencia y el formato exacto de pesos no están documentados en la model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto experimental sin validación externa.
- La model card es mínima y no incluye métricas de éxito, curvas de entrenamiento ni detalles de la arquitectura de red.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-100k
- Código de entrenamiento referenciado en la model card: `posco_act/code posco_act_task_train.py` (no se proporciona URL)
- Script de lanzamiento referenciado: `temp/v7_collect_20261219/b200/queue_v9.sh` (no se proporciona URL)
