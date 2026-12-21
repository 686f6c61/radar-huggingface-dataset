# learner1119/dp1obs-posco-r2s-v7-tp-m45-square-joint27-s44-100k

## Resumen

`dp1obs-posco-r2s-v7-tp-m45-square-joint27-s44-100k` es un checkpoint de Diffusion Policy entrenado por el usuario `learner1119`, orientado a control robótico en la tarea "square" del conjunto de datos `posco_r2s_v7_tp_m45_square_joint27`. No es un modelo de lenguaje: se trata de una política de difusión para aprendizaje por imitación (behavior cloning) que mapea observaciones del entorno a acciones de control, con una única observación de entrada (`POSCO_DP_N_OBS=1`) y 100.000 pasos de entrenamiento (100k) con semilla 44.

El modelo se entrenó sobre 45 layouts reales de la tarea "square", con datos de replay de teleoperación en la escena real2sim (`tp = teleop replay in the real2sim scene`). El repositorio ocupa 2,1 GB, coherente con los pesos de una política de difusión con red de puntuación de tamaño medio, aunque el autor no publica detalles de arquitectura ni número de parámetros.

Su relevancia es acotada: se trata de un artefacto de experimentación interna (0 descargas, 0 likes, licencia no especificada) útil como referencia para reproducir pipelines de entrenamiento de Diffusion Policy en tareas de manipulación robótica, no como modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para aprendizaje por imitacion); detalles de red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de acciones, no de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 2,1 GB; formato de fichero no especificado) |

## Arquitectura y entrenamiento

La model card indica que se trata de una Diffusion Policy entrenada durante 100k pasos (`Diffusion Policy 100k`) con una sola observación de entrada (`POSCO_DP_N_OBS=1`) y semilla 44. El pipeline de entrenamiento es `posco_act_task_train.py`, dentro del repositorio `posco_act/code`, lanzado desde el script `temp/v7_collect_20261219/b200/queue_v9.sh` (el nombre sugiere ejecución en GPU B200). La política opera sobre la tarea "square" del dataset `posco_r2s_v7_tp_m45_square_joint27`, que contiene 45 layouts reales en la escena real2sim, con datos de teleoperación reproducida (`tp`).

No se detalla en la información disponible la arquitectura concreta del denoiser (tipo UNet o transformer), el número de pasos de difusión, la dimensión de las observaciones ni el esquema de acción (juntas o espacio cartesiano). El sufijo `joint27` sugiere un espacio de acción de 27 dimensiones articulares, pero el autor no lo confirma explícitamente. Tampoco se especifica el número de tokens ni las técnicas de regularización empleadas.

## Capacidades

- Generación de trayectorias de acción para manipulación robótica en la tarea "square" mediante difusión iterativa.
- Aprendizaje por imitación a partir de 45 layouts reales de teleoperación en escena real2sim.
- Condicionamiento sobre una única observación por paso (`POSCO_DP_N_OBS=1`).
- Ejecución en el ecosistema `posco_act` del autor (script `posco_act_task_train.py`).
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo: es exclusivamente una política de control.
- No se documentan modos especiales (thinking, visión, audio) ni soporte de function calling.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: sirve como checkpoint de referencia para validar el pipeline `posco_act_task_train.py` en la tarea "square" y comparar variantes de semilla o número de pasos.
- Benchmark interno de aprendizaje por imitación: con 100k pasos y 45 layouts, permite medir la tasa de éxito de la política frente a checkpoints anteriores de la misma serie (`v7`, `s44`).
- Estudio de sensibilidad a la semilla: el sufijo `s44` identifica la semilla, lo que facilita comparar varianza de entrenamiento entre ejecuciones.
- Simulación real2sim de teleoperación: útil para evaluar cómo se trasladan políticas entrenadas con replay de teleoperación a la escena simulada.
- Base para fine-tuning en tareas de manipulación similares: al estar entrenado sobre layouts "square", puede servir de inicialización para variantes con más observaciones o distinto número de layouts.
- Análisis de espacio de acción articular: si el sufijo `joint27` corresponde a 27 dimensiones de junta, el checkpoint permite inspeccionar la distribución de acciones generadas en el espacio articular.
- Investigación sobre escalado de datos: con solo 45 layouts, es un caso de estudio de rendimiento en regímenes de datos reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que da una cota superior del espacio en disco de los pesos; la VRAM real depende de la arquitectura del denoiser y del número de pasos de difusión, no especificados.
- GPU recomendadas: no disponible. El script de entrenamiento (`queue_v9.sh`) apunta a una GPU B200, pero no se documenta el hardware de inferencia.
- Compatibilidad con GPU de consumo: no confirmada; con 2,1 GB de pesos es plausible que quepa en GPUs de consumo medias, pero no hay datos publicados.
- Opciones de despliegue: integración mediante el código `posco_act` del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-tp-m45-square-joint27-s44-100k | Diffusion Policy (control) | no disponible | no aplica | no disponible | no disponible | Hugging Face, 0 descargas |
| Diffusion Policy (Cheng et al., 2023) | Diffusion Policy (control) | no disponible | no aplica | resultados en robomimic/PushT, no comparables directamente | código abierto (repo oficial) | GitHub oficial |
| ACT (Zhao et al., 2023) | Transformer de imitación (control) | no disponible | no aplica | resultados en tareas ALOHA | código abierto | GitHub oficial |

La comparación cuantitativa no es posible: no hay benchmarks publicados para este checkpoint y las alternativas pertenecen a entornos y tareas distintos.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Entrenado con solo 45 layouts de una única tarea ("square"): la generalización a otras tareas, objetos o escenas es muy limitada.
- Una sola observación de entrada (`POSCO_DP_N_OBS=1`): no aprovecha historial ni contexto multimodal.
- Repositorio sin descargas ni likes y con documentación mínima: no hay evidencia pública de validación ni de tasa de éxito.
- El sufijo `joint27` sugiere un espacio de acción articular de 27 dimensiones, pero no está confirmado; integrarlo en otro entorno requiere verificar la interfaz de acciones.
- Riesgo de sobreajuste a la escena real2sim y al esquema de teleoperación concreto del dataset.
- No hay información sobre sesgos, alucinación (no aplica a un modelo de control) ni restricciones adicionales de uso.
- El checkpoint está fechado en diciembre de 2026 y no se documenta mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-tp-m45-square-joint27-s44-100k
- Repositorio de código mencionado en la model card: `posco_act/code` (script `posco_act_task_train.py`); no se proporciona URL.
- Script de entrenamiento mencionado: `temp/v7_collect_20261219/b200/queue_v9.sh`; no se proporciona URL.
- Dataset asociado mencionado: `learner1119 posco_r2s_v7_tp_m45_square_joint27`; no se proporciona URL.
