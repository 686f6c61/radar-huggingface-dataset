# huiwon/vwam_robodojo_c1_hist2_actcon_startpos05_attn_fm_l23_c3init_fmax04_full_b64_60k

## Resumen

vwam_robodojo_c1_hist2_actcon_startpos05_attn_fm_l23_c3init_fmax04_full_b64_60k es un checkpoint de un modelo mundo-accion (world-action model) entrenado para robótica sobre el conjunto RoboDojo, publicado por el usuario de Hugging Face huiwon. El modelo pertenece a la familia RLDX-2-VWAM y se describe como la línea base C1 con un término contrastivo de distancia de acción (fred_sd_mode=action_contrast) en lugar de la auto-destilación FRED, con un peso adicional de 0,5 sobre la posición inicial de la mano en el marco de la cámara (CAMERA_ACTION_CONTRAST_START_WEIGHT=0.5, trayectoria action_start).

La arquitectura combina un difusor de vídeo y acción (video-diffusion / world-action-model) con conditioning de historia de dos latentes (History 2) y acciones EEF en el marco de cámara. El entrenamiento se realizó sobre el split completo de RoboDojo con lotes globales de 64 clips, 60.000 iteraciones y 4 GPU H200, y el repositorio ocupa 96,1 GB. La relevancia radica en que documenta un experimento reproducible de control robótico con objetivos contrastivos sobre chunks de acción, aunque no se han publicado métricas, benchmarks ni ejemplos de uso en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo mundo-accion de difusion de video y accion (video-diffusion) con conditioning historico de 2 latentes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible (chunk de accion de 32 pasos; 2 latentes de historia) |
| Tipos de cuantizacion | no disponible (el repo entrega pesos en formato de trainer, sin versiones cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | DistributedCheckpoint (torch) generado por el trainer con 4 ranks; carpetas model/ (net + net_ema), scheduler/ y trainer/; incluye config.yaml y launch_info.yaml |

## Arquitectura y entrenamiento

El modelo es un video-diffusion / world-action-model que predice simultáneamente vídeo y acción sobre un chunk de 32 pasos, con acciones EEF expresadas en el marco de cámara. El conditioning incluye dos latentes de historia (History 2) y, además, la posición inicial de la mano en el marco de la cámara. Sobre esta base se añade un término contrastivo de distancia de acción: el estudiante es el propio forward de entrenamiento de vídeo (fred_sd_student=fm), los tokens de esa capa sobre los cuatro latentes futuros pasan por una cabeza de atención con pooling que produce una fila por clip, y el profesor es net_ema sobre otro color jitter del mismo clip con el mismo sigma y ruido. El objetivo es un softmax(-distancia) sobre el lote y una cola de 8.192 (tau 0,1, beta 1, peso 1,0). La distancia se mide sobre los 32 pasos del chunk como poses relativas al inicio del chunk, con un peso de 0,5 para la distancia entre posiciones iniciales de la mano normalizada por su media.

El entrenamiento se realizó con un lote global de 64 (16 clips por rank) en 4 H200 durante 60.000 iteraciones, con una preemptión y reanudación desde el checkpoint de 12.000 pasos restaurando modelo, EMA, optimizador y scheduler. Los detalles de hiperparámetros adicionales, datos de entrenamiento totales y si hubo refuerzo o preferencias no están disponibles en la información proporcionada. La cabeza contrastiva permanece en el checkpoint pero no se usa en inferencia.

## Capacidades

- Predicción de trayectorias de acción robótica en EEF (chunk de 32 pasos) con conditioning visual y de historia de dos latentes.
- Modelado conjunto de vídeo y acción (world-action model) para planificación motora en manipulación.
- Uso del estado EMA (net_ema) para evaluación y como profesor durante el entrenamiento.
- Inferencia de evaluación configurable mediante C3_VIDEO_THEN_ACTION=2:10 y dos latentes de historia del cliente.
- Capacidad multilingüe: no disponible.
- Soporte de tool calling, agentes o razonamiento multi-paso textual: no disponible; el modelo es específico de robótica.
- Cabeza contrastiva de acción disponible en el checkpoint pero no empleada en inferencia.

## Casos de uso

- Evaluación de línea base en RoboDojo: el checkpoint se puede exportar con `vwam/eval/export_eval_camera_eef.sh` y evaluar con `eval_robodojo.sh` usando C3_VIDEO_THEN_ACTION=2:10 y los dos latentes de historia, permitiendo reproducir el baseline C1 con términos contrastivos.
- Comparación de objetivos de entrenamiento: el checkpoint permite estudiar el efecto de sustituir la auto-destilización FRED por un término contrastivo de distancia de acción con penalización de posición inicial (0,5), manteniendo el resto de hiperparámetros iguales que la línea base.
- Reanudación de entrenamientos de investigación: al incluir scheduler/ y trainer/ y config.yaml resuelto, se puede continuar el entrenamiento o ajustar hiperparámetros desde este punto sin reconstruir el pipeline.
- Control de manipulación con acciones EEF en marco de cámara: el modelo produce chunks de 32 acciones a partir de observaciones visuales e históricas, adecuado para políticas de control visual en tareas RoboDojo.
- Entrenamiento de políticas derivadas: el checkpoint puede servir como inicialización para otros experimentos de aprendizaje por imitación con world-action models.
- Estudio de sensibilidad a la posición inicial de la mano: la variante action_start con CAMERA_ACTION_CONTRAST_START_WEIGHT=0,5 permite analizar cómo el modelo responde a desplazamientos espaciales de la tarea.
- Pipeline de evaluación offline con GPU: al ser un checkpoint de 96,1 GB en formato trainer, se puede cargar en un nodo multi-GPU para generar las métricas de evaluación sin necesidad de herramientas externas de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 96,1 GB y contiene net y net_ema, lo que sugiere varios GPUs para cargar el estado completo.
- GPU de entrenamiento documentadas: 4 x NVIDIA H200 con lote global de 64 (16 clips por rank) durante 60.000 iteraciones.
- GPU recomendadas para inferencia: no disponible; por tamaño del checkpoint es previsible necesitar GPU de gama alta o multi-GPU.
- Compatibilidad con GPU de consumo: no disponible (el tamaño del repo hace improbable que quepa en una GPU de consumo individual sin técnicas de paralelismo o cuantización).
- Opciones de despliegue: scripts propios del proyecto (`vwam/eval/export_eval_camera_eef.sh`, `eval_robodojo.sh`); no se documentan soporte para vLLM, llama.cpp, Ollama o TGI, que además son herramientas orientadas a LLM y no a modelos de difusión robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwam_robodojo_c1_hist2_actcon_startpos05_... (este) | World-action model / video-diffusion robótico | no disponible | chunk de 32 acciones, 2 latentes de historia | other | HF (0 descargas, 0 likes) |
| vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k | Variante base sin peso de posición inicial | no disponible | chunk de 32 acciones, 2 latentes de historia | other | HF (referenciado en la model card) |
| Otros modelos RoboDojo / RLDX-2-VWAM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other": no se especifican términos comerciales; hay que consultar los términos del proyecto antes de cualquier uso en producción.
- Repositorio muy grande (96,1 GB) y en formato DistributedCheckpoint de PyTorch con 4 ranks, lo que complica la carga en entornos estándar y requiere el código del proyecto para interpretar las claves.
- El estado del optimizador no está incluido; solo se puede reanudar el optimizador si se dispone de otro checkpoint que lo contenga.
- La evaluación requiere una versión concreta del repositorio (rama `huiwon/actcon-20261218` en el commit 7a23ca5f o posterior); versiones anteriores no reconocen todas las claves de config.yaml.
- La cabeza contrastiva está en el checkpoint pero no debe usarse en inferencia; usarla por error alteraría la salida.
- No hay métricas, benchmarks ni información sobre rendimiento, sesgos o alucinación conductual del modelo; toda evaluación de calidad debe hacerse de forma empírica.
- No se documentan idiomas, datos de entrenamiento completos ni composición del dataset RoboDojo más allá del split completo.
- La falta de descargas y likes indica que es un artefacto de investigación reciente sin validación externa pública.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_startpos05_attn_fm_l23_c3init_fmax04_full_b64_60k
- Checkpoint base referenciado: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k
- Repositorio y scripts citados en la model card: `vwam/eval/export_eval_camera_eef.sh`, `eval_robodojo.sh` (no se proporciona URL).
