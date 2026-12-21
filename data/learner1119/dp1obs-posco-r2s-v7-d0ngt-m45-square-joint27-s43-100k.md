# learner1119/dp1obs-posco-r2s-v7-d0ngt-m45-square-joint27-s43-100k

## Resumen

Este repositorio aloja un checkpoint de Diffusion Policy entrenado durante 100 000 pasos (semilla 43) para una tarea de manipulación robótica denominada "square" en el entorno POSCO R2S v7. El autor, learner1119, lo publica asociado a un pipeline propio (`posco_act_task_train.py`) con la variable `POSCO_DP_N_OBS=1`, lo que indica una política de difusión condicionada por una única observación por paso de decisión.

El entrenamiento se realizó sobre 45 disposiciones reales del dataset `posco_r2s_v7_d0ngt_m45_square_joint27`, una variante "d0ngt" que, según la model card, elimina las paradas (stops), incorpora GRP y aplica una escala temporal aleatoria por fase. Se trata, por tanto, de un artefacto de investigación en robótica, no de un modelo de lenguaje: no hay información sobre arquitectura de red, número de parámetros, contexto textual ni idiomas.

Su relevancia es acotada: sirve como referencia reproducible de un experimento concreto (100k pasos, semilla 43, 45 layouts) para quien reproduzca o compare políticas de difusión en esta tarea. El repositorio ocupa 2,1 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control robótico); detalles de red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política condicionada por 1 observación, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño de repo: 2,1 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una Diffusion Policy entrenada 100 000 pasos con semilla 43. La configuración de entrenamiento usa una sola observación (`POSCO_DP_N_OBS=1`) y el script `posco_act_task_train.py` del proyecto `posco_act/code`, lanzado desde `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`. No se detallan el backbone (por ejemplo, U-Net o transformer), el número de pasos de difusión, la dimensión de la acción ni el esquema de ruido.

Los datos provienen de `posco_r2s_v7_d0ngt_m45_square_joint27`: 45 disposiciones reales de la tarea "square" en la versión v7. El sufijo "d0ngt" indica, según el autor, eliminación de paradas, inclusión de GRP y escala temporal aleatoria por fase. No se especifica el número de episodios, la frecuencia de control, el espacio de acciones (el nombre sugiere 27 articulaciones) ni si hubo aumentos de datos adicionales. Tampoco se documenta el uso de RLHF, DPO ni ninguna técnica de ajuste posterior.

## Capacidades

- Generación de trayectorias de acción para la tarea robótica "square" en el entorno POSCO R2S v7.
- Política de difusión condicionada por una observación por paso de decisión (`POSCO_DP_N_OBS=1`).
- Entrenada sobre 45 disposiciones reales con variación temporal aleatoria por fase y sin paradas.
- No es un modelo de lenguaje: no hay generación de texto, razonamiento, código, matemáticas ni visión documentada.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica / no disponible.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: el checkpoint permite repetir exactamente la configuración (100k pasos, semilla 43, `POSCO_DP_N_OBS=1`) y comparar curvas de éxito frente a otras semillas o variantes del dataset.
- Evaluación de la variante "d0ngt": sirve para medir el efecto de eliminar paradas, aplicar GRP y usar escala temporal aleatoria por fase frente a los datos v7 sin esas modificaciones.
- Línea base en comparación de políticas: puede usarse como referencia frente a políticas ACT o de imitación clásicas en la misma tarea "square".
- Análisis de robustez a disposiciones: al entrenarse con 45 layouts reales, permite estudiar la generalización a disposiciones no vistas dentro del mismo entorno.
- Integración en pipelines de simulación a realidad: el checkpoint puede cargarse en el código `posco_act` para validar la transferencia de la política antes de desplegarla en hardware.
- Estudio de sensibilidad a la semilla: al estar etiquetado con semilla 43, facilita comparaciones controladas con otras semillas del mismo experimento.
- Docencia y formación en robótica: ejemplo reproducible de entrenamiento de Diffusion Policy con un dataset pequeño y un script público del propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,1 GB, lo que da una cota superior aproximada del peso en disco, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible. El nombre del script de lanzamiento incluye `b200`, lo que sugiere que el entrenamiento se ejecutó en NVIDIA B200, pero no se confirma ni se documenta el hardware de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay GGUF, vLLM, llama.cpp ni Ollama; el despliegue esperado es mediante el código `posco_act` del autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parámetros de este checkpoint, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la categoría (políticas de imitación para manipulación robótica):

| Modelo | Tipo | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| dp1obs-posco-r2s-v7-d0ngt-m45-square-joint27-s43-100k | Diffusion Policy (1 observación) | 45 layouts reales, tarea "square" v7 | no disponible | Hugging Face (repo de 2,1 GB) |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | Datasets de demostración propios | código público de investigación | Repositorio de los autores |
| ACT (Action Chunking with Transformers) | Transformer de imitación | Datasets de demostración propios | código público de investigación | Repositorio de los autores |

La comparación de parámetros, contexto y rendimiento no está disponible para este checkpoint.

## Limitaciones y advertencias

- Es un artefacto de investigación específico de una tarea ("square") y un entorno (POSCO R2S v7); no es un modelo generalista.
- Entrenado con solo 45 disposiciones reales, por lo que la generalización fuera de esa distribución no está garantizada.
- No se documenta la licencia: no se puede asumir uso comercial sin consultar al autor.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- El nombre del repositorio incluye "d0ngt", una modificación del dataset (sin paradas, con GRP y escala temporal aleatoria); los resultados no son directamente comparables con checkpoints entrenados sobre datos v7 sin esas modificaciones.
- No se especifican el formato de pesos ni las dependencias de código, lo que complica la carga del checkpoint sin el proyecto `posco_act`.
- El repositorio no registra descargas ni "likes", por lo que no hay validación externa de su funcionamiento.
- La fecha de creación indicada (2026-12-20) y la referencia a `v7_collect_20261219` deben tratarse como metadatos del autor; no se ha verificado su consistencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ngt-m45-square-joint27-s43-100k
- Código de entrenamiento citado en la model card: `posco_act/code posco_act_task_train.py` (sin URL pública en la información disponible)
- Script de lanzamiento citado: `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh` (sin URL pública en la información disponible)
- Dataset citado: `learner1119 posco_r2s_v7_d0ngt_m45_square_joint27` (sin URL pública en la información disponible)
