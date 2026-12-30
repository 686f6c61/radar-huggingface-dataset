# Beling86/Swift-Qwen4-35B-A3B-DFlash2-BF16

## Resumen
Swift-Qwen4-35B-A3B-DFlash2-BF16 es un modelo borrador (speculative drafter) en precisión completa BF16, desarrollado por el usuario Beling86 y publicado en Hugging Face. No es un modelo generativo independiente: es un drafter DFlash2 alineado con el objetivo `ukisai/Swift-Qwen4-35B-A3B`, re-destilado directamente para servir de apoyo de decodificación especulativa a la variante cuantizada `Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8`.

El modelo tiene 5 capas, 395.158.784 parámetros en los pesos y una dimensión oculta H=2048 con dimensión de feed-forward I=6144. Ocupa un repositorio de 0,8 GB (la model card indica 754 MB) y está pensado para integrarse en vLLM mediante `--speculative-config` con `method: "dflash"`, de modo que el modelo de 35B totales / 3B activos pueda generar varios tokens por paso y reducir la latencia de inferencia.

Su relevancia ahora es práctica: la decodificación especulativa es uno de los mecanismos estándar para acelerar el serving de modelos MoE grandes sin cambiar el modelo objetivo. Este repositorio proporciona un drafter ya destilado y validado con métricas de aceptación publicadas, listo para usar con el checkpoint cuantizado del mismo autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Capas de atención tipo transformer (5 capas, H=2048, I=6144) como drafter especulativo DFlash2 para el objetivo `Swift-Qwen4-35B-A3B` |
| Parametros totales | 395.158.784 parámetros en los pesos del repositorio (≈ 0,4B) |
| Parametros activos | No disponible (el modelo base es MoE 35B-A3B; el drafter es denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos en `bfloat16`); diseñado para operar junto a un objetivo W8A8 INT8 con PLE FP8 y `lm_head` W8A16 |
| Idiomas soportados | No disponible |
| Licencia | `other` |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento
El modelo es un drafter DFlash2 que extrae representaciones de cinco capas del objetivo, especificadas en `target_layer_ids=[19, 23, 27, 31, 35]`. Conserva las dimensiones H=2048 e I=6144 y se ha re-destilado directamente sobre el checkpoint cuantizado `Swift-Qwen4-35B-A3B-W8A8-INT8` (`H_2048`/`H_512` W8A8, PLE en FP8 y `lm_head` en W8A16), de modo que el drafter se alinea con la distribución de logits que el objetivo realmente produce en producción, no con la del modelo en BF16.

El proceso de destilación usó 160 bloques de 1024 tokens en total, de los cuales 136 bloques fueron de entrenamiento y 24 de validación (conjunto held-out de 24 × 1024). Los tokens se capturaron haciendo streaming por el objetivo congelado con `BS=4`, registrando los taps exactos de `block_input` y las 16 log-probabilidades máximas del objetivo en FP32. El entrenamiento consistió en 1.600 pasos en BF16 con una pérdida combinada `0.85 * KL + 0.15 * CE`, `blocks_per_step=16`, LR coseno con `lr_fc=5e-5` y `lr_layers=1.5e-5`, y sin pérdida de cuantización en los pesos.

## Capacidades
- Decodificación especulativa tipo DFlash2 con aceptación de bloques (`rejection_sample_method: block`) en vLLM.
- Predicción de múltiples posiciones por paso (`K=2` y `K=4` en las métricas reportadas).
- Integración con objetivos cuantizados W8A8 INT8 + PLE FP8 + `lm_head` W8A16.
- Alineación de bloques de 1024 tokens (`block_input`) con el objetivo.
- No es un modelo de chat: no dispone de generación autónoma, tool calling, visión ni capacidades agénticas propias.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Acelerar serving en producción de un Qwen4 35B-A3B cuantizado: el drafter se carga junto al objetivo en vLLM con `{"method":"dflash","num_speculative_tokens":2}` para reducir la latencia por token en cargas de chat y completado.
- Despliegue en GPUs de memoria ajustada: al ser un drafter de 5 capas y unos 395M de parámetros, el coste añadido de memoria frente al objetivo es pequeño, lo que permite combinar el objetivo W8A8 INT8 con el drafter BF16 sin salir del presupuesto de VRAM.
- Evaluación de aceptación en pipelines de QA: usar las métricas `al_k2` y `al_k4` con el conjunto held-out de 24 × 1024 para verificar que el drafter mantiene su tasa de aceptación tras cambios en el objetivo o en el entorno de vLLM.
- Experimentos de investigación en decodificación especulativa: el repositorio documenta la receta exacta (taps, pérdida, hiperparámetros), lo que permite reproducir y comparar políticas de destilación de drafters sobre objetivos cuantizados.
- Benchmarking de latencia y throughput: comparar el servido con y sin `--speculative-config` sobre el mismo checkpoint objetivo para medir la ganancia real en tokens por segundo.
- Composición con modelos de razonamiento: usar el drafter para acelerar respuestas largas en tareas que requieran generación extensa (resúmenes, extracción estructurada) donde la reducción de pasos de decodificación compensa el coste del drafter.

## Benchmarks y rendimiento
Métricas de validación publicadas en la model card (24 × 1024 tokens held-out, comparando el drafter en `step=0` frente al destilado en `step=1600`):

| Metrica | Stock BF16 (step=0) | Distilled BF16 (step=1600) | Ganancia |
|---|---:|---:|---:|
| `al_k2` (K=2 en vivo) | 1,6562 | 1,7083 | +0,0521 (+3,15%) |
| `al_k4` (K=4) | 1,8104 | 1,8687 | +0,0583 (+3,22%) |
| Precision por posicion (%) | [45,0, 29,2, 20,8, 14,8] | [48,5, 30,6, 22,3, 14,4] | +3,5% en pos 1, +1,4% en pos 2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que se trata de un drafter y no de un modelo de evaluación general.

## Requisitos de hardware
- VRAM para el drafter: 754 MB según la model card (repositorio de 0,8 GB) en BF16, más el estado de activación de 5 capas con H=2048 e I=6144, que añade una cantidad reducida de memoria.
- El drafter no puede sustituir al objetivo: el requisito real es la VRAM del objetivo `Swift-Qwen4-35B-A3B-W8A8-INT8` (35B totales, 3B activos, W8A8) más el drafter.
- GPU recomendadas: no disponibles explícitamente; por tamaño del drafter cabría en cualquier GPU consumer, pero el servido efectivo depende del objetivo cuantizado.
- Opciones de despliegue: vLLM con `--speculative-config '{"method":"dflash","model":"...","num_speculative_tokens":2,"rejection_sample_method":"block","kv_cache_dtype":"auto"}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican números absolutos, solo las métricas de aceptación de la tabla anterior.

## Comparativa con modelos similares
No se dispone de información en la búsqueda proporcionada sobre otros drafters especulativos comparables, ni sobre sus métricas de aceptación o sus requisitos.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Swift-Qwen4-35B-A3B-DFlash2-BF16 | Drafter DFlash2 BF16 | 395.158.784 | No disponible | other | Hugging Face |
| Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8 | Objetivo cuantizado W8A8 | 35B totales (3B activos) | No disponible | other | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | Modelo base | 35B totales (3B activos) | No disponible | other | Hugging Face |

## Limitaciones y advertencias
- Es un artefacto de decodificación especulativa: su salida no es texto utilizable por sí misma y no debe servirse como modelo de chat.
- Está calibrado específicamente para el objetivo W8A8 INT8 del mismo autor; usarlo con otro checkpoint o con otra cuantización puede degradar la tasa de aceptación.
- La validación se hizo sobre un conjunto pequeño (24 × 1024 tokens), por lo que las métricas de aceptación tienen margen de variabilidad en dominios distintos.
- Licencia `other`: es necesario revisar los términos antes de cualquier uso comercial o redistribución.
- Idiomas soportados y comportamiento multilingüe: no disponibles.
- La adopción es nula en el momento de la ficha (0 descargas, 0 likes) y el repositorio se creó el 30 de diciembre de 2026, sin una comunidad que haya validado su estabilidad en producción.
- No hay información sobre sesgos ni sobre tasa de alucinación del drafter; aunque el drafter depende del objetivo, una validación incorrecta en vLLM puede degradar la calidad de la salida.

## Enlaces
- Hugging Face: https://huggingface.co/Beling86/Swift-Qwen4-35B-A3B-DFlash2-BF16
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Objetivo cuantizado: https://huggingface.co/Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
