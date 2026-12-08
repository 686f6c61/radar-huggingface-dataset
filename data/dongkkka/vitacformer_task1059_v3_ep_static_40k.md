# Dongkkka/vitacformer_task1059_v3_ep_static_40k

## Resumen

`Dongkkka/vitacformer_task1059_v3_ep_static_40k` es un checkpoint de política robótica (policy checkpoint) para control de manipulación táctil, desarrollado por el usuario Dongkkka en el contexto de la competición IJCAI 2027 y del trabajo Current-Anchored Thermal De-Drifting (CATD). El modelo implementa la arquitectura `vitacformer` (versión `vitacformer_sh5_v2_1_right_persistence`) y está entrenado específicamente para la tarea `Task_001059_BGF_right_hand_tape` sobre el robot ROBOTIS AI Worker SH5 Rev1.

A diferencia de un modelo de lenguaje, este artefacto es una política de imitación (imitation learning policy) que mapea observaciones multimodales —imágenes RGB, estado propioceptivo e histórico táctil— a secuencias de acciones de 54 dimensiones, emitidas en chunks de 100 pasos a 30 FPS. Su relevancia radica en que aborda el problema del drift térmico en sensores táctiles mediante un preprocesamiento CATD v2 con anclaje a cero, y en que garantiza una separación cronológica estricta entre entrenamiento y test para evitar fugas de datos.

El checkpoint tiene un tamaño de repositorio de 0,8 GB, se distribuye bajo licencia Apache 2.0 y está diseñado para ser consumido por el stack de inferencia `cyclo_intelligence`. No se trata de un modelo generativo de propósito general: no soporta lenguaje natural ni tool calling, y su ámbito de aplicación se limita al control robótico de la tarea concreta para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `vitacformer` (variante `vitacformer_pr53`, version `vitacformer_sh5_v2_1_right_persistence`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; historico de estado de 6 pasos (stride 3) e historico tactil de 18 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robotico, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,8 GB; compatible con `cyclo_intelligence`) |

Especificaciones adicionales del contrato de datos verificado:

| Parametro | Valor |
|---|---|
| Dimension de accion (`action_dim`) | 54 |
| Chunk de accion (`action_chunk`) | 100 pasos |
| Dimension de estado (`state_dim`) | 54 |
| Historico de estado (`state_history`) | 6 |
| Stride de estado (`state_stride`) | 3 |
| Historico tactil (`tactile_history`) | 18 |
| Dimension tactil cruda (`tactile_raw_dim`) | 90 |
| Dimension tactil representada (`tactile_rep_dim`) | 180 |
| Taxeles por mano (`tactile_taxels_per_hand`) | 45 |
| Orden tactil (`tactile_order`) | left[5,3,3], right[5,3,3] |
| Resolucion de imagen | 188 x 336 |
| Clave de imagen | `observation.images.rgb.cam_left_head` |
| FPS | 30 |
| Baseline tactil | ya corregida por episodio a partir de las primeras 20 muestras crudas a 100 Hz |

## Arquitectura y entrenamiento

La arquitectura es `vitacformer`, una variante de política visomotora que combina un codificador visual tipo Vision Transformer con un transformador de decisión que fusiona observaciones RGB (188x336), estado propioceptivo de 54 dimensiones e histórico táctil. El modelo emite chunks de acción de 100 pasos con dimensión 54, lo que permite un control a 30 FPS con planificación a corto plazo. La variante concreta es `vitacformer_sh5_v2_1_right_persistence`, orientada a la persistencia del estado de la mano derecha en el robot SH5.

El entrenamiento se realizó exclusivamente sobre el split cronológico `chron 15..82` (68 episodios, 30.513 frames), dejando el split OOD de alta temperatura `chron 0..14` (15 episodios) como test con 0,0 % de fuga de datos. El preprocesamiento táctil emplea el frontend CATD v2 con anclaje a cero (`Dongkkka/task1059_paperstudy_catd_frontend`), que corrige el drift térmico de los sensores. Se aplicó una paridad anti-colapso con `proprio_dropout=0.25` idéntico en las condiciones `catd`, `raw` y `no_tactile`, y se completó la convergencia con un scheduler de learning rate coseno. El checkpoint se publica limpio, sin optimizador, scheduler ni checkpoints intermedios, para ser 100 % compatible con la inferencia de `cyclo_intelligence`.

## Capacidades

- Control robótico de manipulación táctil para la tarea `Task_001059_BGF_right_hand_tape` sobre ROBOTIS AI Worker SH5 Rev1.
- Fusión multimodal de imagen RGB (188x336), estado propioceptivo (54 dimensiones, histórico de 6) e histórico táctil (18 pasos, 180 dimensiones representadas).
- Generación de chunks de acción de 100 pasos y 54 dimensiones a 30 FPS.
- Robustez frente al drift térmico de sensores táctiles gracias al frontend CATD v2 con anclaje a cero.
- Persistencia del estado de la mano derecha (variante `right_persistence`).
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas, visión general, audio ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Manipulación con cinta adhesiva en línea de montaje: la política ejecuta la tarea `Task_001059_BGF_right_hand_tape` sobre el robot SH5, usando la imagen de la cámara izquierda de cabeza y el histórico táctil para aplicar cinta con precisión.
- Investigación en aprendizaje por imitación táctil: sirve como checkpoint de referencia para reproducir experimentos CATD y comparar condiciones `catd`, `raw` y `no_tactile` con paridad de `proprio_dropout`.
- Evaluación de robustez OOD térmica: el split `chron 0..14` de alta temperatura permite medir la degradación de la política bajo condiciones de drift no vistas durante el entrenamiento.
- Benchmark de políticas visomotoras: al estar limpio de optimizador y scheduler, se integra directamente en pipelines de evaluación con `cyclo_intelligence` sin pasos de conversión.
- Despliegue en el robot AI Worker SH5 Rev1: el contrato de datos verificado (30 FPS, chunks de 100, 54 dimensiones) permite conectarlo al stack de control del robot sin reconfiguración.
- Estudio de ablación táctil: la condición `ep_static` y la paridad anti-colapso facilitan aislar la contribución del canal táctil frente al visual y propioceptivo.
- Reproducibilidad de resultados IJCAI 2027: el commit de origen (`d94788272b5f5e18a80bf62e3e5d51e7d2581d77`) y el contrato verificado permiten replicar exactamente el entorno de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara la garantía de 0,0 % de fuga de datos en el split OOD `chron 0..14`, pero no reporta tasas de éxito, error de seguimiento ni métricas de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 0,8 GB, pero no se especifica el número de parámetros ni el pico de memoria en ejecución.
- GPU recomendadas: no disponible. Al ser una política visomotora con codificador ViT sobre imágenes de 188x336 y chunks de 100 pasos, se espera que quepa en GPUs de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; probablemente sí por el tamaño del repo, pero no disponible.
- Opciones de despliegue: `cyclo_intelligence` (compatibilidad 100 % declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El modelo opera a 30 FPS según el contrato de datos, pero no se reporta latencia de inferencia por chunk.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la misma familia `vitacformer` ni políticas comparables (por ejemplo, variantes `raw` o `no_tactile` del mismo autor) con especificaciones publicadas que permitan una comparación rigurosa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo específico de tarea: solo válido para `Task_001059_BGF_right_hand_tape` sobre ROBOTIS AI Worker SH5 Rev1; no generaliza a otras tareas ni robots sin reentrenamiento.
- Sin capacidades lingüísticas: no procesa texto, no soporta tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Riesgo de drift fuera de distribución: aunque el frontend CATD mitiga el drift térmico, el split OOD `chron 0..14` no se usó en entrenamiento y el rendimiento bajo alta temperatura no se reporta.
- Dependencia del frontend CATD v2: la inferencia debe replicar el preprocesamiento con anclaje a cero y la baseline corregida por episodio a partir de las primeras 20 muestras a 100 Hz; desviarse de este contrato invalida el checkpoint.
- Dependencia de `cyclo_intelligence`: el checkpoint está limpio de optimizador y scheduler, por lo que requiere ese stack de inferencia concreto.
- Sin datos de sesgos, alucinación ni métricas de seguridad: no aplica el marco habitual de LLM, pero tampoco se documentan fallos de política ni tasas de error.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías sobre el comportamiento del robot en producción.
- Fecha de creación futura (2026-12-08): conviene verificar la integridad del artefacto y la vigencia del commit de origen antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dongkkka/vitacformer_task1059_v3_ep_static_40k
- Frontend CATD v2: https://huggingface.co/Dongkkka/task1059_paperstudy_catd_frontend
- Commit de origen: `d94788272b5f5e18a80bf62e3e5d51e7d2581d77` (no se proporciona URL directa)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
