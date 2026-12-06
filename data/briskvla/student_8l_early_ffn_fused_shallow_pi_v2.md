# briskVLA/student_8L_early_ffn_fused_shallow_pi_v2

## Resumen

BriskVLA `student_8L_early_ffn_fused_shallow_pi_v2` es un checkpoint de tipo *vision-language-action* (VLA) para robótica, derivado por destilación del modelo `lerobot/smolvla_libero`. Lo desarrolla el usuario briskVLA y se publica bajo la librería LeRobot. Su función concreta es actuar como *student* de un *teacher* mayor: reproduce el comportamiento de SmolVLA en tareas de manipulación del benchmark LIBERO con un experto de acción de solo 8 capas, lo que reduce el coste de inferencia en entornos robóticos donde la latencia importa.

El modelo no es un LLM de propósito general: es un experto de acción (action expert) acoplado a la arquitectura SmolVLA, con 84,51 M de parámetros en el experto y 436,31 M de parámetros totales en el checkpoint (safetensors). Trabaja sobre observaciones visuales y estados del robot para producir *action chunks* (secuencias de acciones), y se entrena mediante destilación con pérdidas ponderadas sobre velocidad, estado oculto y *ground truth*.

Es relevante ahora porque ejemplifica una línea de trabajo práctica en robótica open source: comprimir VLAs grandes en variantes de menor profundidad y anchura de FFN (aquí FFN de 4096 y layout *early*) manteniendo un rendimiento razonable frente al profesor, con el objetivo de desplegar políticas en hardware más modesto. La información pública disponible es escasa (0 descargas, 0 likes, sin licencia declarada, sin benchmarks publicados en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLA basada en transformer, action expert de 8 capas con FFN fusionada) |
| Parametros totales | 436.313.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto libre) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El checkpoint es un *student* destilado del *teacher* `lerobot/smolvla_libero` (commit `a24f1f380461`). El experto de acción conserva 8 capas (`[0, 1, 2, 3, 4, 5, 6, 7]`) con un layout canónico *early* y una FFN de anchura 4096, sumando 84,51 M de parámetros en el experto. La destilación se realizó durante 5000 pasos con batch de 8, usando una combinación de pérdidas con pesos `velocity=1.0`, `hidden=0.1`, `output=0.0` y `gt=1.0`, y un mapa de estados ocultos `same_depth` (el student aprende de capas del teacher a la misma profundidad).

El mejor checkpoint se alcanzó en el paso 5000, con `chunk_mse_teacher = 0.2913` y `chunk_mse_gt = 0.3499` en validación. La nomenclatura del repositorio (`ffn_fused`, `shallow_pi_v2`) sugiere una variante con FFN fusionada y una política *shallow* (poco profunda) de segunda iteración, pero la model card no detalla la composición del dataset de entrenamiento ni el número de tokens o episodios utilizados. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de *action chunks* condicionada por observaciones visuales y estado del robot, orientada a control de manipulación.
- Ejecución de políticas de imitación entrenadas sobre el benchmark LIBERO.
- Destilación adicional: el propio checkpoint puede usarse como fuente para comprimir más (por ejemplo, de 8L a 4L) mediante los scripts `distill_student.py` y `build_student.py`.
- Evaluación integrada con LeRobot mediante `run_eval.sh` (K=10 y K=1) y medición de latencia con `latency.py`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo *thinking*.

## Casos de uso

- Evaluación de políticas VLA en LIBERO: usar el checkpoint como student para medir éxito y latencia frente al teacher en tareas estándar de manipulación, aprovechando los scripts de evaluación incluidos.
- Destilación iterativa: emplear este modelo como punto de partida para comprimir de 8L a 4L con `build_student.py` (grupo 2, `keep alternate`, `ffn fuse`), reduciendo aún más el coste computacional.
- Investigación en compresión de VLAs: comparar el rendimiento del student (8L, FFN 4096) frente al teacher para estudiar el compromiso entre profundidad, anchura de FFN y calidad de la política.
- Despliegue en robótica de bajo presupuesto: al tener solo 84,51 M de parámetros en el experto, es candidato para inferencia en GPUs de consumo o incluso en plataformas embebidas con acelerador, siempre que se valide la latencia real.
- Reproducción de experimentos: el run de W&B (`caf77be1`) y los scripts permiten reproducir el entrenamiento y las métricas de validación reportadas.
- Fine-tuning sobre dominios propios: continuar el entrenamiento con `distill_student.py` para adaptar la política a un entorno distinto de LIBERO, partiendo de un student ya destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de validación de la destilación: `chunk_mse_teacher = 0.2913` y `chunk_mse_gt = 0.3499` en el paso 5000. No hay tasas de éxito en LIBERO ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 436,31 M de parámetros totales y pesos en safetensors (repo de 0,9 GB), en FP32 ocuparía aproximadamente 1,7 GB y en FP16/BF16 alrededor de 0,9 GB, sin contar activaciones ni buffers de visión.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo (RTX 3060/4060 en adelante) en precisión reducida; no se documenta soporte para A100/H100 ni requisitos mínimos.
- Cabe en GPU de consumo: probablemente sí por tamaño de pesos, pero no hay confirmación oficial ni mediciones de latencia publicadas.
- Opciones de despliegue: LeRobot (librería nativa) y los scripts `run_eval.sh` y `latency.py` del proyecto briskVLA. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son entornos de LLM de texto, no de políticas VLA).
- Latencia y throughput: no disponibles; el autor proporciona un script para medirlos, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| briskVLA student_8L_early_ffn_fused_shallow_pi_v2 | 436,31 M totales (84,51 M experto) | no disponible | chunk_mse_teacher 0,2913 (val) | no disponible | Hugging Face (0 descargas) |
| lerobot/smolvla_libero (teacher) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes BriskVLA (p. ej. 4L) | no disponible | no disponible | no disponible | no disponible | referenciadas en scripts, sin datos |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría (otros VLAs para LIBERO como OpenVLA u Octo), ya que la información proporcionada no incluye sus cifras.

## Limitaciones y advertencias

- Modelo especializado en LIBERO y manipulación robótica; no es un modelo de lenguaje general ni debe usarse para generación de texto libre.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Sin benchmarks de tasa de éxito publicados: las únicas métricas son de error de destilación (MSE), no de rendimiento en tarea.
- Riesgo de degradación frente al teacher: el student de 8 capas puede perder capacidades en escenarios no cubiertos por el dataset de destilación.
- Sin información sobre sesgos, composición del dataset ni cobertura de idiomas; al ser un modelo de acciones, el riesgo de sesgo se traslada al comportamiento del robot en entornos no vistos.
- Riesgo de alucinación en el sentido de acciones no válidas o inseguras fuera de distribución; requiere validación en el entorno físico antes de uso real.
- Repositorio con 0 descargas y 0 likes: ecosistema de validación mínimo, sin garantías de mantenimiento.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/briskVLA/student_8L_early_ffn_fused_shallow_pi_v2
- Modelo base (teacher): https://huggingface.co/lerobot/smolvla_libero
- Run de entrenamiento en W&B: https://wandb.ai/djonnala-carnegie-mellon-university/briskVLA/runs/caf77be1
- Librería LeRobot: https://github.com/huggingface/lerobot
