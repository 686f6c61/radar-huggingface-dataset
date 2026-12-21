# learner1119/dp1obs-posco-r2s-v7-tp-m45-square-joint27-100k

## Resumen

`dp1obs-posco-r2s-v7-tp-m45-square-joint27-100k` es un checkpoint de Diffusion Policy entrenado por el usuario `learner1119` para una tarea de manipulacion robotica concreta: la tarea "square" del conjunto `posco_r2s_v7_tp_m45_square_joint27`. No es un modelo de lenguaje, sino una politica de control (policy) basada en difusion de acciones, entrenada durante 100.000 pasos con una unica observacion (`POSCO_DP_N_OBS=1`) y semilla 42.

El modelo se ha entrenado con datos de 45 layouts reales, donde "tp" indica replay de teleoperacion en la escena real2sim. El repositorio ocupa 2,1 GB y contiene los pesos del checkpoint, pero la model card no documenta arquitectura, hiperparametros, licencia ni resultados de evaluacion.

Su relevancia es limitada fuera del contexto del proyecto: se trata de un artefacto de investigacion privado o experimental, sin descargas ni likes, y sin informacion publica sobre rendimiento. Resulta util unicamente como referencia para reproducir el pipeline `posco_act_task_train.py` en tareas de robotica con Diffusion Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (no se detalla el backbone) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de politica robotica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 2,1 GB; no se especifica el formato) |

## Arquitectura y entrenamiento

Segun la model card, el modelo sigue el paradigma Diffusion Policy aplicado a control robotico. Se ha entrenado con 100.000 pasos, una sola observacion por paso (`POSCO_DP_N_OBS=1`) y semilla 42. El script de entrenamiento es `posco_act_task_train.py` del directorio `posco_act/code`, lanzado mediante `temp/v7_collect_20261219/b200/queue_v9.sh`.

Los datos proceden del conjunto `learner1119 posco_r2s_v7_tp_m45_square_joint27`: 45 layouts reales de la tarea "square" en la version v7, con teleoperacion replay en la escena real2sim. No se indican el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. Tampoco se documenta la arquitectura interna de la red de difusion (tipo de U-Net, transformer o MLP), el numero de pasos de denoising ni la dimension del espacio de acciones.

## Capacidades

- Generacion de trayectorias de accion para control robotico mediante difusion (policy de imitacion).
- Ejecucion de la tarea "square" en el entorno real2sim descrito en la model card.
- Condicionamiento con una unica observacion por paso (`POSCO_DP_N_OBS=1`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta soporte multilingue.
- No se documentan capacidades especiales como thinking mode, audio o vision.

## Casos de uso

- Reproduccion del entrenamiento de Diffusion Policy: usar el checkpoint como referencia para validar el pipeline `posco_act_task_train.py` con `POSCO_DP_N_OBS=1` y semilla 42 en la tarea "square".
- Investigacion en imitacion robotica real2sim: comparar el efecto de entrenar con 45 layouts reales y replay de teleoperacion frente a otros conjuntos de datos.
- Evaluacion de politicas con una sola observacion: analizar el rendimiento de Diffusion Policy cuando el agente solo dispone de una observacion por paso.
- Base para fine-tuning en tareas de manipulacion "square": partir de este checkpoint de 100k pasos y ajustar con datos adicionales del mismo entorno.
- Analisis de reproducibilidad: comprobar que el script y la configuracion documentados producen un checkpoint equivalente en tamano (2,1 GB) y comportamiento.
- Estudio de escalado de pasos de entrenamiento: comparar checkpoints de 100k pasos frente a otros intermedios del mismo proyecto para medir convergencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que sugiere que los pesos caben en GPUs de consumo, pero no se especifica el pico de memoria en ejecucion.
- GPU recomendadas: no disponible. La ruta de lanzamiento `b200/queue_v9.sh` sugiere que el entrenamiento se ejecuto en NVIDIA B200, pero no se confirma.
- Cabe en GPU de consumo: no confirmado; por tamano del checkpoint (2,1 GB) es plausible, pero no hay datos de inferencia.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de politica robotica).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no menciona modelos comparables ni resultados frente a otras politicas de Diffusion Policy, ACT, VLA ni baselines del mismo proyecto.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea ("square") y un unico entorno real2sim; no generaliza a otras tareas sin reentrenamiento.
- Entrenado con solo 45 layouts reales, lo que limita la diversidad de escenarios cubiertos.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribucion.
- Sin documentacion de arquitectura, hiperparametros ni evaluacion: el comportamiento real del checkpoint no es verificable a partir de la informacion publicada.
- Repositorio sin descargas ni likes y creado en 2026-12-20: no hay evidencia publica de validacion por terceros.
- Riesgo de sobreajuste a la semilla 42 y a la configuracion concreta (`POSCO_DP_N_OBS=1`).
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Posible dependencia de la version exacta del codigo `posco_act` y del script `queue_v9.sh` para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-tp-m45-square-joint27-100k
- Codigo de entrenamiento citado en la model card: `posco_act/code posco_act_task_train.py` (no se proporciona URL)
- Script de lanzamiento citado: `temp/v7_collect_20261219/b200/queue_v9.sh` (no se proporciona URL)
- Dataset citado: `learner1119 posco_r2s_v7_tp_m45_square_joint27` (no se proporciona URL)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
