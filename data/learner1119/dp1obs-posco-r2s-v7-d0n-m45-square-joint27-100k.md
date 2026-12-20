# learner1119/dp1obs-posco-r2s-v7-d0n-m45-square-joint27-100k

## Resumen

`dp1obs-posco-r2s-v7-d0n-m45-square-joint27-100k` es un checkpoint de Diffusion Policy (DP) publicado por el usuario `learner1119` en Hugging Face. No es un modelo de lenguaje: es una política de control robótico entrenada sobre datos de demostración (45 layouts reales de la tarea "square", variante v7, con el planificador `d0n` sin paradas), con semilla 42 y 100k pasos de entrenamiento.

La variante destacada es "1 obs": la política observa únicamente la imagen y el estado del frame actual (`n_obs_steps=1`), con un horizonte de predicción de 32 pasos, todos ellos ejecutables. El resto de la configuración es idéntica al modelo base `dp-posco-r2s-v7-d0n-m45-square-joint27-100k`.

Su relevancia es acotada: se trata de un artefacto de experimentación reproducible (0 descargas, 0 likes, repositorio de 2,1 GB) útil para quien quiera reproducir o comparar políticas de difusión con observación única frente a variantes multi-frame en tareas de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control robótico) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; `n_obs_steps=1`, horizonte de acción de 32 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 2,1 GB; se infiere checkpoint de PyTorch, no confirmado) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy: un modelo generativo de difusión que produce secuencias de acciones condicionadas por observaciones (imagen y estado) del entorno. En esta variante concreta, la condición usa una sola observación (`POSCO_DP_N_OBS=1`, `n_obs_steps 1`) y genera un horizonte de 32 pasos, todos ejecutables.

El entrenamiento se realizó con el código `posco_act/code posco_act_task_train.py` con `POSCO_DP_N_OBS=1` (rama temporal `rim_v6-fork temp/v7_dp1obs_20261220`), sobre el dataset `learner1119 posco_r2s_v7_d0n_m45_square_joint27`: 45 layouts reales de la tarea "square" en su versión v7, con el planificador `d0n` (sin paradas), semilla 42 y 100k pasos. No se dispone de información sobre número de tokens (no aplica), composición detallada del dataset, ni uso de técnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación de secuencias de acción robóticas de 32 pasos a partir de una única observación (imagen y estado).
- Ejecución directa de todos los pasos del horizonte predicho (sin descarte de pasos).
- Control visuomotor en la tarea "square" (manipulación tipo inserción/ensamblaje, según la nomenclatura del dataset).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión descriptiva, tool calling, agentes, capacidades multilingües ni modos especiales de pensamiento.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: permite replicar el entrenamiento con `posco_act_task_train.py` y `POSCO_DP_N_OBS=1` sobre los 45 layouts del dataset para validar resultados.
- Comparativa de observación única frente a multi-frame: sirve para medir el impacto de reducir `n_obs_steps` a 1 sobre el éxito de la política en la tarea "square".
- Evaluación de ejecución completa del horizonte: al ser todos los 32 pasos ejecutables, es adecuado para probar control en lazo abierto durante 32 pasos antes de reobservar.
- Investigación en planificación sin paradas: el planificador `d0n` (sin stops) permite estudiar el comportamiento de la política cuando no se interrumpe la ejecución.
- Base para fine-tuning en tareas de inserción: al estar entrenado en 45 layouts reales de "square", puede servir como inicialización para variantes con más layouts o distinta geometría.
- Benchmark interno de políticas de difusión: útil como punto de referencia en estudios comparativos dentro del mismo entorno y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 2,1 GB; el tamaño real de pesos y la memoria de inferencia no se detallan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el único artefacto referenciado es el código de entrenamiento `posco_act/code posco_act_task_train.py`, sin mención a servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-d0n-m45-square-joint27-100k | Diffusion Policy | 1 (`n_obs_steps=1`) | 32 pasos, todos ejecutables | no disponible | Hugging Face (0 descargas) |
| dp-posco-r2s-v7-d0n-m45-square-joint27-100k | Diffusion Policy | no disponible (variante base) | no disponible | no disponible | Referenciado en la model card |
| Otras Diffusion Policy (p. ej. Diffusion Policy original de Chi et al.) | Diffusion Policy | configurable | configurable | no disponible en esta ficha | Literatura académica |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse con 45 layouts reales de una única tarea ("square"), la política probablemente generaliza mal fuera de esa distribución.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones incorrectas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; la observación se limita a una única imagen y estado (`n_obs_steps=1`), lo que puede degradar el rendimiento frente a variantes multi-frame.
- Restricciones de licencia: la licencia no está especificada, por lo que no se puede asumir uso comercial permitido.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, fue creado y actualizado el 2026-12-20, y no incluye pipeline declarado; no hay evidencia de validación en producción. La model card no documenta métricas de éxito ni condiciones de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0n-m45-square-joint27-100k
- Código de entrenamiento referenciado: `posco_act/code posco_act_task_train.py` (rama `rim_v6-fork temp/v7_dp1obs_20261220`), sin URL pública proporcionada.
- Dataset referenciado: `learner1119 posco_r2s_v7_d0n_m45_square_joint27`, sin URL pública proporcionada.
