# learner1119/dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-s43-100k

## Resumen

`learner1119/dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-s43-100k` es un checkpoint de una política de difusión (Diffusion Policy) entrenada durante 100.000 pasos para una tarea robótica concreta: la tarea "square" sobre 45 layouts reales del conjunto de datos `posco_r2s_v7_d0ng_m45_square_joint27`. El modelo pertenece a la familia de métodos de imitación por difusión, en los que una red neuronal generativa aprende a producir trayectorias de acción (en este caso, 27 articulaciones, según el sufijo `joint27`) condicionadas por una única observación (`POSCO_DP_N_OBS=1`).

El repositorio lo publica el usuario `learner1119` y ocupa 2,1 GB, un tamaño coherente con un checkpoint de red de difusión con pesos en precisión completa o media. No se trata de un modelo de lenguaje: no hay pipeline declarado, ni idiomas, ni licencia, ni model card con capacidades textuales. Su relevancia es acotada al ámbito de la robótica de manipulación y la experimentación con políticas de imitación, y sirve como artefacto reproducible de un experimento concreto (semilla 43) más que como modelo de propósito general.

La información pública disponible es muy limitada: la model card se reduce a tres líneas que documentan el método, los datos y el script de entrenamiento. Todo lo que no aparece explícitamente en esa información se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de imitación generativa por difusión); detalles de la red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionada por 1 observación, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 2,1 GB; el formato concreto no se indica) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red generativa que modela la distribución de acciones futuras condicionada por la observación actual, y que en inferencia genera trayectorias mediante un proceso de denoising iterativo. La model card indica que se entrenó con `POSCO_DP_N_OBS=1`, es decir, con una sola observación como entrada, y que la acción corresponde a 27 articulaciones (`joint27`), lo que sugiere un robot con ese número de grados de libertad o un espacio de acción conjunto de 27 dimensiones.

El entrenamiento se realizó durante 100.000 pasos (`100k`) con semilla 43 (`s43`) sobre el conjunto `posco_r2s_v7_d0ng_m45_square_joint27`, compuesto por 45 layouts reales de la tarea "square". El sufijo `d0ng` se describe en la model card como "stops removed + GRP path diversity", es decir, datos sin paradas intermedias y con diversidad de trayectorias GRP. El código de entrenamiento referenciado es `posco_act/code posco_act_task_train.py`, lanzado desde `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`, lo que sugiere ejecución en hardware B200. No se documentan el número de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación de trayectorias de acción para control robótico en la tarea "square" (27 articulaciones).
- Condicionamiento por una única observación (`POSCO_DP_N_OBS=1`), adecuado para políticas reactivas de un solo paso de observación.
- Imitación de demostraciones reales sobre 45 layouts distintos, con diversidad de trayectorias y sin paradas intermedias.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- No se documenta modo de pensamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Manipulación robótica en tarea "square": el modelo genera comandos de 27 articulaciones condicionados por una observación, adecuado para tareas de inserción o colocación reproducidas a partir de demostraciones reales.
- Evaluación de políticas de imitación por difusión: sirve como checkpoint de referencia (semilla 43, 100k pasos) para comparar variantes de datos (`d0ng` frente a otras) y de número de observaciones.
- Reproducción de experimentos: al estar documentados el script de entrenamiento y el dataset, permite replicar el entrenamiento y analizar la sensibilidad a la semilla y al número de pasos.
- Investigación en diversidad de trayectorias: el conjunto con "GRP path diversity" y sin paradas permite estudiar cómo la política generaliza entre 45 layouts reales.
- Punto de partida para fine-tuning en tareas de inserción: el checkpoint puede servir como inicialización para adaptar la política a nuevos layouts o variantes de la tarea "square".
- Análisis de robustez reactiva: al usar una sola observación, es útil para estudiar el rendimiento de políticas sin memoria en entornos donde la observación actual es suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 2,1 GB, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos.
- GPU recomendadas: no disponible; el script de entrenamiento referenciado (`queue_v9.sh`) apunta a hardware B200, pero no se especifica el requisito de inferencia.
- Cabe en GPU de consumo: no disponible; con 2,1 GB de pesos es plausible en GPUs de consumo con suficiente VRAM, pero no se confirma.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría (políticas de difusión para la tarea "square" con 27 articulaciones). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre 45 layouts reales de una única tarea, es esperable una generalización limitada fuera de esa distribución, aunque no se documenta explícitamente.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en políticas de imitación el riesgo equivalente es producir trayectorias fuera de distribución.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje); la política está condicionada por una sola observación.
- Restricciones de licencia para uso comercial: no disponible; la licencia no está declarada, por lo que no puede asumirse uso comercial.
- Caveats para producción: es un checkpoint de investigación con 0 descargas y 0 likes, sin pipeline declarado ni documentación de evaluación; no debe desplegarse en producción sin validación propia.
- La model card es mínima y no incluye métricas de éxito, tasas de error ni condiciones de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ng-m45-square-joint27-s43-100k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
