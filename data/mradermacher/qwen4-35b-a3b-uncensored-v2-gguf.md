# mradermacher/Qwen4-35B-A3B-Uncensored-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-GGUF es una conversión a formato GGUF del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v2, publicada por el usuario mradermacher, conocido en la comunidad por distribuir cuantizaciones estáticas de modelos abiertos. El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token, aunque esta información no está confirmada en la documentación proporcionada.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, fue creado y actualizado el mismo día (5 de diciembre de 2026) y no incluye model card propia más allá de los metadatos de cuantización. El dato real de parámetros en safetensors (446 571 248, unos 447 millones) contradice el nombre del modelo, lo que apunta a que el repositorio podría contener únicamente los pesos cuantizados de un subconjunto o una conversión incompleta.

Se trata, por tanto, de un artefacto de cuantización que hereda las características del modelo base de InterpreticAI, del cual no se dispone de información técnica verificable en esta ficha. Cualquier uso en producción debería ir precedido de una validación directa del repositorio y del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B; no confirmado en la documentación) |
| Parametros totales | 35B según nombre del modelo; 446 571 248 según safetensors del repo |
| Parametros activos | ~3B según nomenclatura A3B (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base InterpreticAI/Qwen4-35B-A3B-Uncensored-v2. La nomenclatura "A3B" es habitual en modelos MoE que indican parámetros activos por token (en este caso, 3000 millones), y "35B" indicaría el total, pero no hay confirmación documental en la información proporcionada. Tampoco se conocen los datos de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo "Uncensored" sugiere un ajuste fino orientado a reducir los rechazos del modelo base, pero se desconoce el método exacto.

En cuanto a la conversión, los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que corresponde al flujo estándar de cuantización de llama.cpp a partir de pesos en formato Hugging Face. El repositorio ocupa 1,5 GB, un tamaño coherente con cuantizaciones de un modelo de unos pocos miles de millones de parámetros, no con un MoE de 35B, lo que refuerza la discrepancia entre el nombre y el contenido real.

## Capacidades

- Generación de texto autoregresiva (capacidad heredada del modelo base, no verificada).
- Razonamiento y respuesta a instrucciones (presumiblemente, sin confirmación).
- Generación de código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Al ser una versión "uncensored", se espera una menor tasa de rechazos ante peticiones sensibles, aunque este comportamiento no está documentado ni evaluado.

## Casos de uso

- Inferencia local en equipos de consumo: el formato GGUF y las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo con llama.cpp u Ollama en GPUs de gama media, siempre que el tamaño real del artefacto (1,5 GB) sea representativo del modelo.
- Experimentación con modelos sin filtros de contenido: útil en entornos de investigación controlados para estudiar el comportamiento de modelos "uncensored" y sus riesgos asociados.
- Prototipado rápido de chatbots: la disponibilidad de múltiples niveles de cuantización facilita probar distintos compromisos calidad/velocidad antes de invertir en infraestructura.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes (desde x-f16 hasta Q2_K e IQ4_XS), lo que permite medir la degradación de calidad según el nivel de compresión en tareas concretas.
- Despliegue en CPU: las cuantizaciones Q3_K_S o Q2_K pueden ejecutarse en CPU con llama.cpp para tareas de generación de baja latencia y bajo volumen.
- Integración en pipelines de generación de texto offline: para procesamiento por lotes en local sin dependencia de APIs externas, sujeto a validación previa del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con fiabilidad, dado que el tamaño real del modelo es ambiguo (1,5 GB de repo frente a un supuesto MoE de 35B). Si el artefacto corresponde a un modelo de ~447M de parámetros, cabría en GPUs con 2-4 GB de VRAM en Q4_K_M; si se tratase realmente de un MoE de 35B, requeriría del orden de 20-24 GB en Q4_K_M.
- GPU recomendadas: no disponible. Para un modelo de ~447M, cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) sería suficiente; para un MoE de 35B, se necesitarían A100 40GB, H100 o RTX 4090 con cuantización agresiva.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, pero no verificable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información verificable sobre el modelo base ni sobre alternativas comparables de la misma categoría (MoE de ~35B con ~3B activos y variante "uncensored") en la documentación proporcionada.

## Limitaciones y advertencias

- Discrepancia crítica entre el nombre del modelo (35B-A3B) y el recuento real de parámetros en safetensors (447M): el artefacto podría no corresponder al modelo que sugiere su nombre.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Sin model card propia: no se documentan datos de entrenamiento, licencia, idiomas ni evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio original de InterpreticAI.
- Riesgo elevado de alucinación y de comportamiento impredecible al tratarse de una variante "uncensored" sin evaluación publicada.
- Posibles sesgos y contenido dañino no mitigado, derivado del ajuste para eliminar rechazos.
- Sin garantías de soporte ni mantenimiento: la conversión fue publicada en un único día sin actualizaciones posteriores.
- No recomendado para producción sin una validación exhaustiva del modelo base y de la integridad de los pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Modelo base referenciado: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
