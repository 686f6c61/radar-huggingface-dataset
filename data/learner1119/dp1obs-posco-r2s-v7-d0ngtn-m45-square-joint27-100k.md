# learner1119/dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-100k

## Resumen

El modelo `dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-100k` es una política de difusión (Diffusion Policy) entrenada por el usuario `learner1119` para una tarea robótica concreta: la tarea "square" sobre el conjunto de datos `posco_r2s_v7_d0ngtn_m45_square_joint27`, compuesto por 45 layouts reales. No se trata de un modelo de lenguaje, sino de un modelo de control para robótica que genera trayectorias de acción condicionadas por una única observación (`POSCO_DP_N_OBS=1`).

El modelo se entrenó durante 100 000 pasos con semilla 42, empleando una variante del pipeline `posco_act_task_train.py` (fork `rim_v6`) y el script de recolección `queue_v9.sh` sobre el directorio `temp/v7_collect_20261219/b200`. El sufijo `d0ngtn` indica modificaciones sobre los datos: eliminación de paradas ("stops removed"), aplicación de GRP, escalado temporal aleatorio por fase y ruido de estado con etiqueta de retorno.

Es relevante para investigadores en aprendizaje por imitación y manipulación robótica que quieran reproducir o comparar políticas de difusión entrenadas sobre datos reales de la tarea "square". El repositorio ocupa 2,1 GB y no cuenta con descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para acciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionada por 1 observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 2,1 GB) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy que condiciona la generación de acciones sobre una única observación (`POSCO_DP_N_OBS=1`). El entrenamiento se realizó durante 100 000 pasos con semilla 42 sobre el conjunto `posco_r2s_v7_d0ngtn_m45_square_joint27`, formado por 45 layouts reales de la tarea "square" en su versión v7.

El dataset incorpora varias transformaciones indicadas por el sufijo `d0ngtn`: eliminación de paradas, aplicación de GRP, escalado temporal aleatorio por fase y ruido de estado con etiqueta de retorno. El código de entrenamiento corresponde a `posco_act/code posco_act_task_train.py` dentro del fork `rim_v6`, con la configuración `POSCO_DP_N_OBS=1` y el script de recolección `temp/v7_collect_20261219/b200/queue_v9.sh`. No se dispone de información sobre el número de tokens, composición del dataset ni uso de RLHF o DPO, por no ser aplicable a este tipo de modelo.

## Capacidades

- Generación de trayectorias de acción para control robótico en la tarea "square".
- Condicionamiento sobre una única observación (`POSCO_DP_N_OBS=1`).
- Entrenado con datos reales de 45 layouts, con aumentación mediante ruido de estado, escalado temporal aleatorio y etiqueta de retorno.
- No dispone de capacidades de generación de texto, código, matemáticas, visión general ni multilingüismo, al no ser un modelo de lenguaje.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación de políticas de difusión en manipulación robótica: el modelo sirve como referencia para comparar el efecto de las aumentaciones `d0ngtn` (eliminación de paradas, GRP, escalado temporal y ruido de estado) frente a configuraciones base en la tarea "square".
- Reproducción de experimentos de aprendizaje por imitación: al especificarse semilla 42, número de pasos (100 000) y script de entrenamiento, permite reproducir el pipeline `posco_act_task_train.py` con `POSCO_DP_N_OBS=1`.
- Estudio del efecto del condicionamiento con una sola observación: útil para analizar cómo se comporta una Diffusion Policy cuando se reduce la ventana de observación a un único frame.
- Generación de datos sintéticos de trayectorias: las acciones generadas pueden emplearse como referencia para análisis offline de la tarea "square" sobre los 45 layouts reales.
- Benchmark interno de ablaciones sobre aumentaciones de datos: el sufijo `d0ngtn` facilita comparar contra variantes sin eliminación de paradas o sin ruido de estado.
- Integración en pipelines de recolección y entrenamiento propios: el modelo y su configuración sirven como punto de partida para reentrenar sobre nuevos layouts de la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que da una cota superior del espacio en disco de los pesos, pero no se especifica el desglose ni el requisito de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una Diffusion Policy).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia genérica de la familia, existen implementaciones públicas de Diffusion Policy (por ejemplo, la librería `diffusion_policy` de Cheng Chi et al.), pero no se han encontrado datos en la información disponible para establecer una comparativa cuantitativa con este modelo concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-100k | no disponible | no disponible (1 observación) | no disponible | no disponible | Hugging Face, 0 descargas |
| Alternativas de Diffusion Policy | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual, pero al ser una política entrenada sobre 45 layouts reales, su generalización fuera de la distribución de entrenamiento (nuevos layouts, objetos o condiciones) no está garantizada.
- Limitaciones de contexto o idioma: el modelo condiciona sobre una única observación (`POSCO_DP_N_OBS=1`), lo que limita la información disponible en cada paso de inferencia.
- Restricciones de licencia para uso comercial: la licencia no está especificada en el repositorio, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: el repositorio no incluye pipeline declarado, idiomas, ni documentación de despliegue; el modelo está orientado a investigación y reproducción experimental, no a producción directa.
- El autor no ha publicado métricas de éxito de la tarea ni curvas de entrenamiento en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ngtn-m45-square-joint27-100k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
