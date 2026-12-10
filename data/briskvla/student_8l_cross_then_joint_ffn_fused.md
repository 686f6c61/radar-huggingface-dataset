# briskVLA/student_8L_cross_then_joint_ffn_fused

## Resumen

BriskVLA/student_8L_cross_then_joint_ffn_fused es un checkpoint de un modelo de vision-lenguaje-accion (VLA) para robótica, desarrollado por briskVLA. Se trata de un modelo "estudiante" destilado a partir del modelo base lerobot/smolvla_libero, que es una variante de SmolVLA ajustada para el benchmark LIBERO de manipulación robótica. El modelo resuelve el problema de generar trayectorias de acción (chunks de acciones) a partir de observaciones visuales e instrucciones en lenguaje natural, y es relevante como ejemplo de compresión por destilación de un VLA para reducir coste computacional en inferencia robótica.

El modelo emplea una arquitectura de tipo action expert con profundidad reducida: 8 capas de experto seleccionadas del modelo profesor (índices [1, 3, 5, 7, 8, 10, 12, 14]), con un layout canónico cross_then_joint y fusión de FFN. El experto tiene 84,51 millones de parámetros y el checkpoint completo 436.313.056 parámetros. El entrenamiento de destilación se realizó durante 5000 pasos con batch de 8, optimizando una combinación de pérdidas de velocidad, hidden y output, con un mejor chunk_mse_teacher de 0,1545 en el paso 4000.

La relevancia de este checkpoint es doble: por un lado, demuestra una metodología de destilación y compresión de VLAs para robótica (de un profesor SmolVLA a un estudiante de menor profundidad), y por otro, sirve como punto de partida para compresiones adicionales (por ejemplo, de 8L a 4L) y para evaluación en LIBERO. Es un modelo de investigación, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action expert de tipo transformer con profundidad reducida (8 capas), layout cross_then_joint, FFN fusionada, derivado de SmolVLA |
| Parametros totales | 436.313.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Rol | student (destilado) |
| Modelo profesor | lerobot/smolvla_libero @ a24f1f380461 |
| Capas del experto | 8L ([1, 3, 5, 7, 8, 10, 12, 14]) |
| Layout canonico | cross_then_joint |
| Anchura FFN del experto | 4096 |
| Parametros del experto | 84,51M |
| Pasos de entrenamiento / batch | 5000 pasos, batch 8 |
| Pesos de perdida | velocity=1.0, hidden=0.1, output=1.0, gt=0.0 |
| Mapa hidden | uniform |
| Mejor val chunk_mse_teacher | 0,1545 (paso 4000) |
| Val chunk_mse_gt en el mejor punto | 0,1873 |
| Tamano del repo | 0,9 GB |
| Libreria | lerobot |

## Arquitectura y entrenamiento

El modelo es un action expert de tipo transformer con profundidad reducida, construido a partir del profesor lerobot/smolvla_libero. Se seleccionan 8 capas del experto del profesor (índices [1, 3, 5, 7, 8, 10, 12, 14]) y se aplica un layout canónico cross_then_joint con fusión de FFN, lo que da lugar a un experto de 84,51M de parámetros y un checkpoint total de 436.313.056 parámetros. La arquitectura sigue el paradigma VLA de SmolVLA: un codificador visual-lenguaje que alimenta un experto de acciones que predice chunks de acciones.

El entrenamiento es un proceso de destilación del profesor durante 5000 pasos con batch de 8, optimizando una pérdida compuesta con pesos velocity=1.0, hidden=0.1, output=1.0 y gt=0.0, con un mapa hidden uniforme. El mejor resultado de validación se alcanzó en el paso 4000, con un chunk_mse_teacher de 0,1545 y un chunk_mse_gt de 0,1873. El modelo está pensado para evaluación en LIBERO con K=10 y K=1, y como base para compresiones adicionales (por ejemplo, de 8L a 4L mediante fusión de FFN y selección alterna de capas).

## Capacidades

- Generación de chunks de acciones para manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de robots en entornos de tipo LIBERO (tareas de manipulación con instrucciones).
- Destilación: puede usarse como estudiante para continuar el entrenamiento o como fuente para compresiones adicionales.
- Evaluación de latencia y despliegue mediante scripts de lerobot.
- No se dispone de información sobre tool calling, agentes, multilingüismo, visión general, audio o modo de razonamiento.

## Casos de uso

- Evaluación de manipulación robótica en LIBERO: el modelo se evalúa con K=10 y K=1 mediante el script run_eval.sh, lo que permite medir la tasa de éxito en tareas de manipulación con instrucciones.
- Medición de latencia para despliegue en robot: el script latency.py permite cuantificar el tiempo de inferencia del checkpoint, útil para decidir si cumple requisitos de control en tiempo real.
- Destilación adicional: el checkpoint puede usarse como estudiante para continuar el entrenamiento con distill_student.py, por ejemplo para ajustar a nuevos datos o tareas.
- Compresión de 8L a 4L: mediante build_student.py con --group 2 --keep alternate --ffn fuse se puede generar un estudiante de 4 capas a partir de este checkpoint, reduciendo coste computacional.
- Investigación en compresión de VLAs: sirve como punto de comparación para estudiar el efecto de la profundidad reducida y la fusión de FFN en el rendimiento de manipulación.
- Base para experimentos de destilación profesor-estudiante: al estar alineado con el profesor smolvla_libero, permite reproducir y extender la metodología de destilación en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de validación de destilación: chunk_mse_teacher de 0,1545 y chunk_mse_gt de 0,1873 en el paso 4000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 436,3M de parámetros y pesos en safetensors (repo de 0,9 GB), la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, aunque no se confirma en la información.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño (menos de 0,5B de parámetros) es plausible en GPUs de consumo, pero no se aporta dato oficial.
- Opciones de despliegue: librería lerobot; scripts de evaluación, latencia y destilación del proyecto briskvla.
- Latencia y throughput: no disponible; existe un script latency.py para medirlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| briskVLA/student_8L_cross_then_joint_ffn_fused | 436,3M (experto 84,51M) | no disponible | chunk_mse_teacher 0,1545 (val) | no disponible | Hugging Face |
| lerobot/smolvla_libero (profesor) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros estudiantes briskVLA (p. ej. 4L) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables para establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Modelo de investigación para robótica; no es un modelo de propósito general ni un chatbot.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- El rendimiento está ligado al benchmark LIBERO y al profesor smolvla_libero; la generalización a otros entornos robóticos no está documentada.
- El checkpoint tiene 0 descargas y 0 likes, por lo que no hay evidencia de validación por la comunidad.
- Las métricas reportadas son de validación de destilación (MSE), no tasas de éxito en tareas; la evaluación real requiere ejecutar run_eval.sh.

## Enlaces

- Hugging Face: https://huggingface.co/briskVLA/student_8L_cross_then_joint_ffn_fused
- Modelo base/profesor: https://huggingface.co/lerobot/smolvla_libero
- Run de entrenamiento en W&B: https://wandb.ai/djonnala-carnegie-mellon-university/briskVLA/runs/184bc9ad
