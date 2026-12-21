# learner1119/dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-s44-100k

## Resumen

`learner1119/dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-s44-100k` es un checkpoint de una política de difusión (Diffusion Policy) entrenada por el usuario `learner1119` para una tarea robótica concreta: la tarea "square" de un entorno tipo PoSCo (posiblemente una variante de tarea de inserción/ensamblaje). El modelo se ha entrenado con 100 000 pasos (100k) usando una única observación (`POSCO_DP_N_OBS=1`), semilla 44, y un dataset propio denominado `posco_r2s_v7_d0ng_m45_square_joint27` que contiene 45 layouts reales.

No es un modelo de lenguaje ni un modelo multimodal de propósito general: es un modelo de control robótico basado en difusión que genera trayectorias de acción a partir de observaciones. Su relevancia radica en ser un artefacto reproducible de un pipeline de entrenamiento experimental (fork `rim_v6`, colección `v7_collect_20261219`, cola `queue_v9.sh`), útil para quien investigue políticas de difusión aplicadas a tareas de manipulación con pocos datos reales.

La información pública disponible es mínima: la model card es de una sola línea y no incluye arquitectura detallada, licencia ni idiomas. El repositorio ocupa 2,1 GB, lo que sugiere pesos en safetensors o checkpoints de entrenamiento, aunque el formato exacto no está confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control robótico); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de política; ventana de observación = 1 paso, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 2,1 GB; probablemente safetensors o checkpoint de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red neuronal que denoisa trayectorias de acción condicionadas por observaciones del entorno, en lugar de predecir acciones directamente. La model card indica explícitamente `Diffusion Policy 100k with 1 observation(s), seed 44`, lo que confirma 100 000 pasos de entrenamiento, una única observación por paso de decisión y semilla 44.

Los datos de entrenamiento provienen del dataset `posco_r2s_v7_d0ng_m45_square_joint27`, con 45 layouts reales de la tarea "square" en su versión v7. La anotación `d0ng` significa "stops removed + GRP path diversity", es decir, se eliminaron las paradas (stops) de las trayectorias y se aplicó diversidad de caminos GRP. El código de entrenamiento es `posco_act/code posco_act_task_train.py` con la variable de entorno `POSCO_DP_N_OBS=1`, lanzado desde `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`. No se especifica el número de tokens (no aplica), la composición del dataset ni si hubo técnicas de refinamiento posteriores.

## Capacidades

- Generación de trayectorias de acción para la tarea robótica "square" en el entorno PoSCo.
- Control basado en una sola observación por paso (`POSCO_DP_N_OBS=1`).
- Entrenamiento con 45 layouts reales, lo que implica capacidad de generalización limitada a variaciones cercanas a esos layouts.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión en el sentido de un modelo multimodal de propósito general.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay capacidades multilingües: no es un modelo de lenguaje.
- Capacidad especial: política de difusión con eliminación de paradas y diversidad de trayectorias GRP en el dataset de entrenamiento.

## Casos de uso

- Investigación en políticas de difusión robóticas: el checkpoint sirve como referencia reproducible (semilla 44, 100k pasos) para comparar variantes de entrenamiento con `POSCO_DP_N_OBS=1` frente a configuraciones con más observaciones.
- Evaluación de la tarea "square" en PoSCo: se puede cargar el modelo y medir la tasa de éxito en los 45 layouts reales del dataset para validar el pipeline `v7_collect_20261219`.
- Estudio del efecto de eliminar paradas (`d0ng`): al haberse entrenado sin stops y con diversidad de caminos GRP, es adecuado para analizar si la política aprende trayectorias más continuas y diversas.
- Reproducción de experimentos de la cola `queue_v9.sh`: el checkpoint permite reanudar o comparar resultados de la cola de entrenamiento del fork `rim_v6`.
- Base para fine-tuning en tareas de ensamblaje/inserción similares: al ser un checkpoint de 100k pasos sobre 45 layouts, puede servir como inicialización para datasets propios de manipulación con pocos datos.
- Análisis de robustez con una sola observación: útil para estudiar el límite de rendimiento cuando el agente solo dispone de una observación por paso de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 2,1 GB, lo que sugiere que la inferencia podría caber en GPUs consumer, pero no hay confirmación del tamaño real de los pesos ni de la arquitectura.
- GPU recomendadas: no disponible. El path de entrenamiento menciona `b200`, lo que indica que el entrenamiento se lanzó en NVIDIA B200, pero no se especifica el hardware mínimo de inferencia.
- Cabe en GPU consumer: probablemente sí dado el tamaño de 2,1 GB, aunque no está confirmado.
- Opciones de despliegue: no disponible. Al ser una política de difusión robótica, el despliegue típico sería mediante el código de entrenamiento `posco_act_task_train.py` y el entorno PoSCo, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-s44-100k | Diffusion Policy (robótica) | no disponible | no aplica (1 observación) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras variantes de Diffusion Policy en PoSCo | Diffusion Policy (robótica) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Modelos de política robótica comparables (p. ej. ACT, RT-1) | Políticas de imitación / transformers | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con solo 45 layouts reales, es esperable un sesgo hacia esas configuraciones, pero no está documentado.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; en políticas de difusión el riesgo equivalente es generar trayectorias fuera de distribución.
- Limitaciones de contexto o idioma: no aplica idioma; la ventana de observación es de 1 paso (`POSCO_DP_N_OBS=1`), lo que limita la capacidad de reaccionar a historiales largos.
- Restricciones de licencia para uso comercial: la licencia es "no disponible", por lo que no se puede asumir uso comercial permitido.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, la model card es de una línea y no hay documentación de evaluación; no debe considerarse listo para producción sin validación propia. El formato de pesos y las dependencias exactas del entorno PoSCo no están confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-s44-100k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
