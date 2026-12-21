# learner1119/dp1obs-posco-r2s-v7-dg-m45-square-joint27-100k

## Resumen

`learner1119/dp1obs-posco-r2s-v7-dg-m45-square-joint27-100k` es un checkpoint de una política de difusión (Diffusion Policy) entrenada durante 100k pasos para una tarea robótica concreta: la tarea "square" del conjunto posco_r2s_v7_dg_m45_square_joint27, con 45 layouts reales y una única observación como entrada (`POSCO_DP_N_OBS=1`). Lo publica el usuario learner1119 en Hugging Face, con semilla 42, y el repositorio ocupa 2,1 GB.

El modelo no es un modelo de lenguaje: es una política de control para robótica basada en difusión (generación iterativa de acciones condicionada por observaciones), entrenada con el código `posco_act_task_train.py` del proyecto posco_act. Su relevancia es acotada: se trata de un artefacto experimental de investigación, no de un modelo generalista, y la model card no aporta información sobre licencia, idiomas ni pipeline.

El nombre del repositorio codifica la configuración del experimento: `dp1obs` (Diffusion Policy con 1 observación), `posco-r2s-v7` (variante del dataset/entorno), `dg` (planificador + diversidad de trayectorias GRP, con paradas conservadas), `m45` (45 layouts reales), `square-joint27` (tarea square, 27 articulaciones) y `100k` (pasos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para control robotico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: politica de control, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 2,1 GB; el formato concreto no se indica) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red neuronal que genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones del entorno. En concreto, la configuración declarada es `POSCO_DP_N_OBS=1`, es decir, una sola observación como entrada por paso de decisión. El nombre indica una tarea de 27 articulaciones (`joint27`) en el escenario `square` de la suite `posco_r2s_v7`.

El entrenamiento se realizó durante 100k pasos con semilla 42 sobre 45 layouts reales del dataset `posco_r2s_v7_dg_m45_square_joint27`. La variante `dg` incorpora un planificador y diversidad de trayectorias mediante GRP (con paradas conservadas), lo que sugiere que los datos de demostración provienen de un generador de trayectorias con diversidad controlada. El código de entrenamiento es `posco_act/code posco_act_task_train.py`, lanzado mediante `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`, lo que indica que el entrenamiento se ejecutó en hardware B200. No se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO (no aplican a este tipo de modelo).

## Capacidades

- Generación de acciones de control robótico mediante difusión condicionada por observaciones (1 observación de entrada).
- Control de una tarea concreta: `square` sobre un robot de 27 articulaciones (`joint27`).
- Planificación con diversidad de trayectorias (componente `dg`: planificador + GRP con paradas conservadas).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingües, de visión general ni de audio; su modalidad es la observación propia del entorno robótico.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje por imitación robótica: el checkpoint sirve como punto de partida para reproducir o comparar experimentos de Diffusion Policy en la tarea `square` con 45 layouts reales y semilla 42.
- Evaluación de políticas de difusión con una sola observación: permite medir el impacto de reducir la observación a `N_OBS=1` frente a configuraciones con más observaciones en el mismo entorno.
- Estudio de diversidad de trayectorias: la componente `dg` (planificador + GRP con paradas conservadas) permite analizar cómo la diversidad de datos de demostración afecta a la política entrenada.
- Benchmark interno de posco_act: el modelo se puede usar como referencia de 100k pasos en la suite `posco_r2s_v7` para comparar con checkpoints de más pasos o de otras variantes.
- Depuración de pipelines de entrenamiento: el nombre del repo documenta la configuración exacta (`POSCO_DP_N_OBS=1`, `queue_v9.sh`, semilla 42), lo que facilita reproducir el entrenamiento en un cluster con B200.
- Base para fine-tuning específico: al ser un checkpoint de 2,1 GB, puede reentrenarse o adaptarse a variantes de la tarea `square` con nuevos layouts, siempre que se disponga del código `posco_act_task_train.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 2,1 GB, lo que da una cota superior aproximada del tamaño de los pesos, pero no se especifica la arquitectura ni el formato).
- GPU recomendadas: no disponible. El entrenamiento se lanzó en B200 según la ruta `temp/v7_collect_20261219/b200/queue_v9.sh`, pero no se detallan los requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; con 2,1 GB de repo es plausible que quepa en GPUs de consumo medias, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a una política de difusión; el despliegue sería mediante el código de `posco_act`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-dg-m45-square-joint27-100k | no disponible | no disponible (no aplica) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de Diffusion Policy | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han identificado alternativas concretas con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con 45 layouts reales de una única tarea (`square`), es probable que la política generalice mal fuera de esa distribución, pero no hay datos que lo confirmen.
- Riesgo de alucinación: no aplica en el sentido de un LLM; el riesgo equivalente es generar trayectorias no válidas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia para uso comercial: la licencia no está declarada, por lo que no se puede asumir uso comercial permitido.
- Caveats para producción: es un artefacto experimental de investigación con 0 descargas y 0 likes, sin model card detallada sobre métricas de éxito, seguridad ni robustez. El entrenamiento depende de un código específico (`posco_act_task_train.py`) y de una configuración concreta (`POSCO_DP_N_OBS=1`). No se especifica el formato de pesos ni el pipeline de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-dg-m45-square-joint27-100k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
