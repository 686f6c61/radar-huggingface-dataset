# mseo3/klear8b-planswap-rl-v13-s10

## Resumen

klear8b-planswap-rl-v13-s10 es un checkpoint de ajuste por refuerzo (RL) construido sobre la familia Qwen3, con 8.190.735.360 parámetros (8,19 mil millones) según los safetensors del repositorio. Lo publica el usuario mseo3 y se trata de una conversión a bf16 del guardado en fp32 de un experimento de RL denominado "plan-swap point RL v13", fechado en diciembre de 2026. No es un modelo base entrenado desde cero, sino una etapa de un pipeline de RL de investigación sobre razonamiento matemático.

El modelo parte del checkpoint RL v12 (mseo3/klear8b-planswap-rfdpo-v1-s60) y aplica una única etapa de entrenamiento con GRPO sobre puntos de entrenamiento DAPO-Math. La innovación central es el "plan swap": se fuerza al modelo a ejecutar un plan distinto del suyo (propio, SKIP o ajeno) y se puntúa la calidad del paso forzado y de la continuación de la solución, con recompensas basadas en etiquetas de un juez de fin de paso y en la corrección de la respuesta final.

Es relevante como artefacto de investigación: documenta con precisión hiperparámetros, esquema de recompensas y procedencia del checkpoint, aunque no incluye model card orientada a uso general, ni benchmarks, ni licencia declarada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tag del repositorio); detalles de capas y atención no disponibles |
| Parámetros totales | 8.190.735.360 (8,19 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el entrenamiento usa un presupuesto de respuesta de 30.463 tokens |
| Tipos de cuantización | pesos en bf16 (copia exacta por cast desde fp32); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 16,4 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3 con 8,19 mil millones de parámetros, aunque la model card no detalla número de capas, dimensiones ocultas ni variantes de atención. El checkpoint publicado es una copia en bf16 mediante cast exacto desde un guardado en fp32, que puede no conservarse. El archivo MANIFEST.md5, subido en último lugar, lista el resto de ficheros del repositorio.

El entrenamiento es una etapa de RL con GRPO sobre puntos de entrenamiento de DAPO-Math, partiendo del checkpoint RL v12 (también referencia de KL y ancla de cierre, con optimizador nuevo). Cada punto corresponde a la línea de plan k de rollouts de RL v7 s60, antes de cualquier plan repetido, con plan forzado propio, SKIP (el siguiente propio) o FOREIGN (de otro problema), en posición temprana, media o tardía. Por punto se generan 8 muestras: 4 de 8 continúan hasta el final de la solución dentro de un presupuesto de 30.463 tokens y el resto se detienen tras el paso forzado. La puntuación del paso combina la etiqueta de fin de paso de un juez (DONE 1, OVER 0,5, UNDER 0,25, OFF 0) con el resultado en los tokens de continuación (haber terminado dentro del presupuesto y que la respuesta final en caja coincida con la verdad de referencia, con GRPO entre las muestras continuadas y escalado por longitud min(1, 1100/n) por token). Se aplica una penalización de repetición local por token (-1 por token, máximo 1100 por muestra) sobre líneas de plan reabiertas (iguales o con Jaccard de palabras > 0,8) y sobre sus cuerpos cuando repiten párrafos anteriores. La KL es 0,001 (low_var_kl) respecto al inicio, con pérdida media por token, 64 puntos por paso y lr 5e-6. El checkpoint corresponde al paso global 10.

## Capacidades

- Generación de texto y razonamiento matemático: el entrenamiento se centra en problemas de matemáticas con respuesta final en caja y planificación explícita por pasos.
- Planificación estructurada: el modelo produce líneas de plan y pasos de solución, y el RL entrena la ejecución de planes propios, omitidos o ajenos.
- Seguimiento de instrucciones de plan: capacidad entrenada explícitamente para respetar un plan forzado y cerrar el paso correctamente (etiquetas DONE/OVER/UNDER/OFF).
- Razonamiento multi-paso con presupuesto largo: las muestras de entrenamiento permiten respuestas de hasta 30.463 tokens.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible; las etiquetas think no se mencionan en la model card.

## Casos de uso

- Investigación en RL para razonamiento: reproducir o extender el esquema de plan-swap con recompensas de juez de fin de paso y verificación de respuesta final, usando este checkpoint como punto de partida o referencia.
- Evaluación de seguimiento de planes: medir si el modelo ejecuta correctamente un plan impuesto (propio, SKIP o ajeno) en posición temprana, media o tardía, con el mismo juez de fin de paso del entrenamiento.
- Generación de soluciones matemáticas con plan explícito: solicitar al modelo una línea de plan seguida de pasos y respuesta final en caja, aprovechando el formato con el que fue entrenado.
- Análisis de repetición y divagación: estudiar el efecto de la penalización de repetición sobre líneas de plan reabiertas y párrafos repetidos, comparando con el checkpoint RL v12.
- Baseline para comparativas de RL: usar el modelo como referencia de una etapa de RL v13 frente a versiones anteriores (v12, v7) en tareas DAPO-Math.
- Estudio de calibración de presupuesto: analizar el comportamiento del modelo con respuestas cercanas al límite de 30.463 tokens y su tasa de terminación dentro del presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB o más según longitud de contexto.
- Cuantizaciones de menor precisión (GGUF, AWQ, GPTQ): no documentadas por el autor; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 ajustado, y GPUs de 16 GB solo con cuantización no oficial.
- Despliegue: vLLM, TGI o llama.cpp/Ollama (estos últimos requieren conversión previa a GGUF, no incluida en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v13-s10 | 8,19 mil millones | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint de RL de investigación |
| Qwen3 (base de 8B, referencia) | ~8 mil millones | no disponible en esta ficha | según versión de Qwen3 | Hugging Face | Modelo base de la familia indicada por el tag |
| mseo3/klear8b-planswap-rfdpo-v1-s60 (RL v12) | no disponible | no disponible | no disponible | Hugging Face | Checkpoint de partida y ancla de KL |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No hay licencia declarada: el uso comercial y la redistribución quedan sin marco legal explícito.
- No hay model card orientada a uso general ni evaluación de sesgos; el modelo está entrenado para un formato muy específico (plan + pasos + respuesta en caja) y puede degradarse fuera de él.
- Riesgo de alucinación no evaluado; el entrenamiento premia la corrección frente a la verdad de referencia de DAPO-Math, pero no se documentan métricas de fidelidad.
- Idiomas soportados no disponibles; el entrenamiento se centra en problemas matemáticos, presumiblemente en inglés.
- El checkpoint es una copia bf16 de un guardado fp32 que puede no conservarse; pequeñas diferencias numéricas respecto al original son posibles.
- Solo se publica el paso global 10 de una etapa de RL; no hay garantía de estabilidad más allá de ese punto.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- El presupuesto de respuesta de 30.463 tokens implica costes de inferencia elevados en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v13-s10
- Checkpoint de partida (RL v12): https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60
- Commit de referencia del checkpoint de partida: 73d70df8376770b759ab360424facb12187c00fd
- Paper, blog, repositorio o demo adicionales: no disponibles
