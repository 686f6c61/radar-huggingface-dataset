# learner1119/act-posco-r2s-v6-tp-round-joint27-80k

## Resumen

`act-posco-r2s-v6-tp-round-joint27-80k` es un checkpoint de política robótica entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4, publicado por el usuario `learner1119`. No es un modelo de lenguaje ni un modelo fundacional generativo: es una política de imitación de una sola tarea ("one-task policy") que aprende a coger el saggar redondo con el brazo y la mano izquierdos y depositarlo en la bandeja izquierda, en el contexto del proyecto POSCO v6 (comparativa TP vs MP vs GRP).

El modelo se entrena sobre episodios de teleoperación real reproducidos en un modelo MuJoCo de real2sim (`posco_square_round_tray_tp_real2sim_mujoco_v6`), con layouts v6 y cámaras de cabeza y muñeca renderizadas en MuJoCo. El espacio de acción es `joint27`: 7 articulaciones del brazo operativo más 20 de la mano, con objetivos articulares absolutos.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (semilla 42, 80.000 pasos, checkpoint cada 10.000) más que de un modelo para uso general. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (política robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint por paso, con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder orientado a imitación visomotora que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de compounding y suaviza la ejecución. En este checkpoint el chunk es de 30 pasos, con normalización media/desviación estándar, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32 e imágenes de entrada de 192 x 336 píxeles provenientes de dos cámaras (cabeza y muñeca activa).

Los datos proceden de los episodios de teleoperación real del 12-09, reproducidos en el simulador MuJoCo de real2sim, junto con los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) y los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de evaluación. El entrenamiento se ejecutó durante 80.000 pasos con semilla 42 en una única NVIDIA B200, guardando un checkpoint cada 10.000 pasos mediante el script `posco_act_task_train.py`.

## Capacidades

- Manipulación robótica de una sola tarea: agarre del saggar redondo con brazo y mano izquierdos y colocación en la bandeja izquierda.
- Control articular absoluto de 27 grados de libertad (7 del brazo más 20 de la mano).
- Predicción de chunks de acción de 30 pasos para ejecución suavizada.
- Percepción visual desde dos cámaras (cabeza y muñeca) renderizadas en MuJoCo.
- Generalización limitada a los layouts de entrenamiento v6 y a los 10 layouts reales reservados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, visión general ni audio.

## Casos de uso

- Evaluación de políticas de imitación en simulación: sirve como referencia reproducible para comparar TP, MP y GRP dentro del proyecto POSCO v6, con checkpoints intermedios cada 10.000 pasos.
- Validación de pipelines real2sim: permite comprobar si una política entrenada sobre episodios reales reproducidos en MuJoCo transfiere correctamente al modelo `posco_square_round_tray_tp_real2sim_mujoco_v6`.
- Estudio de agarre con mano antropomórfica: el espacio `joint27` (20 articulaciones de mano) permite analizar estrategias de prensión del saggar redondo.
- Benchmark de generalización a layouts: los 10 layouts reales por tarea reservados permiten medir la robustez ante variaciones de posición y orientación de bandejas y pieza.
- Reproducción de experimentos: la semilla fija (42) y la configuración documentada (AdamW 5e-5, batch 32, 80.000 pasos) permiten replicar el entrenamiento en hardware equivalente.
- Base para fine-tuning en tareas de pick-and-place similares: al ser un checkpoint ACT estándar de LeRobot, puede reutilizarse como inicialización para tareas de manipulación con el mismo espacio de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,2 GB) sugiere un modelo compacto que probablemente cabe en GPUs de consumo, pero no se confirma en la información proporcionada.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80.000 pasos.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del checkpoint es plausible en RTX 4090 o superiores, sin datos oficiales.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt` con pesos y estadísticas); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-tp-round-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT de LeRobot | ACT | no disponible | configurable | Apache 2.0 (LeRobot) | Hugging Face |
| Diffusion Policy | Diffusion | no disponible | horizonte configurable | variable | Hugging Face / repos |
| Modelos comparables del proyecto POSCO v6 (MP, GRP) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de brazo distintas de la entrenada.
- Entrenada sobre datos real2sim (episodios reales reproducidos en MuJoCo); el gap sim-a-real no está cuantificado en la información disponible.
- Evaluación limitada a 10 layouts reales por tarea reservados; no hay métricas publicadas de éxito.
- Sin licencia declarada: el uso comercial queda en un limbo legal hasta que el autor especifique términos.
- Sin descargas ni validación comunitaria: no hay evidencia externa de reproducibilidad.
- Dependencia estricta de LeRobot 0.4.4 y del script `posco_act_task_train.py` para cargar pesos y estadísticas de normalización.
- Riesgo de sobreajuste a los layouts v6 y a las condiciones de render de MuJoCo (iluminación, cámaras sintéticas).
- No apta para entrada de texto, razonamiento ni tareas cognitivas; cualquier uso fuera de manipulación robótica es inadecuado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-tp-round-joint27-80k
- LeRobot (librería): https://github.com/huggingface/lerobot
- Paper ACT (Action Chunking with Transformers): no disponible en la información proporcionada
- Modelo MuJoCo real2sim `posco_square_round_tray_tp_real2sim_mujoco_v6`: no disponible como enlace directo
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace directo
