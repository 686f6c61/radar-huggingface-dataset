# Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF es una compilación de cuantizaciones GGUF de pesos modificados del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con capacidades de vision-lenguaje desarrollado originalmente por el equipo Qwen. La versión que nos ocupa la publica el usuario Abiray, que parte de la cuantización GSQ-RCO de ISTA-DASLab y le aplica una copia escalada del delta de abliteration (eliminación de direcciones de rechazo) de OpenUncensored, horneando las modificaciones directamente en los pesos GGUF.

El modelo resuelve el problema de disponer de una variante sin censura (uncensored) que funcione en el ecosistema estándar de llama.cpp, KoboldCpp, LM Studio y Ollama sin necesidad de forks personalizados ni vectores de control en tiempo de ejecución. La abliteration se aplica únicamente a 78 de los 911 tensores de cada shard principal, concretamente a las proyecciones de salida de atención QSA (capas 8-33), a las proyecciones de salida Gated DeltaNet y a las proyecciones down de expertos compartidos y enrutados, mientras que el resto de tensores se copian byte a byte del modelo base.

Es relevante ahora porque ofrece cuantizaciones de 2 y 3 bits (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) que caben en GPUs de consumo con 12-16 GiB de VRAM, manteniendo una perplejidad en WikiText-2 entre 7.15 y 7.59 y una tasa de coincidencia top-1 respecto al modelo stock de entre el 86 % y el 90 %. El repositorio acumula más de 35.000 descargas, lo que indica un interés notable por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención QSA, capas Gated DeltaNet (SSM) y cabeza MTP de decodificación especulativa; vision-lenguaje (image-text-to-text) |
| Parametros totales | 20.480.458.752 (20,48 mil millones, dato de safetensors) |
| Parametros activos | 3 mil millones (A3B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (shards de 2 partes, con shard de engram ngram Q8_0 aparte) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 20,48 mil millones de parámetros totales y 3 mil millones activos, que combina atención QSA con capas Gated DeltaNet (un mecanismo de espacio de estados) y una cabeza MTP (multi-token prediction) para decodificación especulativa. Incluye además capacidades de visión, ya que el pipeline declarado es image-text-to-text. La cuantización GSQ-RCO de ISTA-DASLab aplica rejillas de cuantización optimizadas (GSQ) con tipos mixtos Q4_K a Q8_0 según el tensor.

El proceso de construcción de esta variante parte de los shards GSQ-RCO de ISTA-DASLab y aplica una interpolación en BF16 de la forma W_stock + alpha * (W_uncensored - W_stock) sobre 78 tensores de las capas 8-33: 6 proyecciones de salida de atención QSA con alpha = 0,40 (fuerza efectiva 0,60 frente al 1,50 de OpenUncensored), 20 proyecciones de salida Gated DeltaNet con alpha = 0,85, 26 proyecciones down de expertos compartidos con alpha = 0,85 (mantenidas en Q8_0) y 26 proyecciones down de expertos enrutados con alpha = 0,85, cuantizadas con llama-quantize usando una matriz de importancia limpiada de mradermacher. Los 833 tensores restantes (capas 0-7 y 34-39, routers MoE, expertos gate/up, atención Q/K/V, token_embd en BF16 y la cabeza MTP blk.40 en Q4_K) se copian byte a byte y se verifican mediante SHA-256 por tensor. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo Thinking-On y Thinking-Off (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidad de visión heredada del modelo base.
- Generación de código y matemáticas, presumiblemente heredada del modelo base Qwen4 (no se detalla en la información disponible).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Decodificación especulativa mediante la cabeza MTP blk.40 incluida en los shards.
- Comportamiento sin censura (abliterated): la model card reporta que las pruebas manuales con prompts rechazados por el modelo stock pasan en casi todos los casos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo la abliteration afecta a la coherencia y a la tasa de rechazo, con métricas de KLD y top-1 documentadas frente al modelo stock, lo que facilita experimentos controlados sobre direcciones de rechazo.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo que el modelo stock rechazaría, ejecutándose en llama.cpp o KoboldCpp sobre una GPU de consumo con 12-16 GiB de VRAM.
- Despliegue local en GPUs de consumo: las cuantizaciones IQ2_S (11,92 GiB estimados) e IQ3_S (15,20 GiB estimados) permiten ejecutar un MoE de 20,48 mil millones de parámetros en tarjetas como RTX 4090 o RTX 4080, con la cabeza MTP habilitando decodificación especulativa para mejorar el throughput.
- Evaluación de cuantizaciones de baja precisión: los datos de perplejidad y KLD por cuantización permiten comparar el impacto de GSQ-RCO frente a imatrix estándar en un MoE con capas SSM, útil para investigadores que estudian técnicas de cuantización.
- Asistentes conversacionales personalizados: al cargarse en Ollama o LM Studio sin forks, se puede integrar como backend de un chatbot local con contexto multi-turno, aunque la longitud de contexto no está documentada.
- Análisis de imágenes en local: gracias al pipeline image-text-to-text, puede usarse para descripción de imágenes o extracción de información visual en entornos sin conexión, siempre que la cuantización de 2-3 bits preserve suficiente calidad multimodal (no verificado en la información disponible).
- Pruebas de robustez y red-teaming: útil para evaluar clasificadores de seguridad o filtros de contenido, ya que genera respuestas que los modelos alineados rechazan.

## Benchmarks y rendimiento

La model card proporciona mediciones de perplejidad en WikiText-2 (8 chunks, n_ctx=512) y KLD frente al shard stock de ISTA-DASLab correspondiente, con ambos emparejados al shard de engram ngram Q8_0:

| Cuantización | Tamano de archivo | GPU estimada | PPL stock | PPL esta build | Delta PPL | KLD medio vs stock | Mismo top-1 |
|---|---|---|---|---|---|---|---|
| IQ2_S | 13,81 GB | 11,92 GiB | 7,6046 | 7,5858 | -0,0189 | 0,10923 | 86,77 % |
| Q2_K_XL | 15,39 GB | 13,39 GiB | 7,4028 | 7,2802 | -0,1226 | 0,10937 | 86,13 % |
| IQ3_XXS | 16,34 GB | 14,27 GiB | 7,2937 | 7,1134 | -0,1803 | 0,10117 | 88,14 % |
| IQ3_S | 17,34 GB | 15,20 GiB | 7,1670 | 7,1537 | -0,0133 | 0,08727 | 89,71 % |

Control de abliteration cero sobre IQ3_S (frente al stock IQ3_S):

| Condición IQ3_S | PPL | KLD medio | Mismo top-1 |
|---|---|---|---|
| Control alpha = 0,0 | 7,2971 | 0,06491 | 90,98 % |
| Esta release (0,40 QSA / 0,85 GDN+MoE) | 7,1537 | 0,08727 | 89,71 % |
| Delta neto de abliteration | -0,1434 | +0,02236 | -1,27 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,92 GiB (IQ2_S), 13,39 GiB (Q2_K_XL), 14,27 GiB (IQ3_XXS) y 15,20 GiB (IQ3_S), según la estimación de la model card que excluye token_embd (1,02 GB en RAM) e incluye la cabeza MTP (~0,49 GB). El uso real de VRAM depende de la longitud de contexto y de la precisión de la caché KV.
- GPU recomendadas: RTX 4090 (24 GB) para todas las cuantizaciones con margen para contexto; RTX 4080 o RTX 3090 (16-24 GB) para IQ2_S e IQ3_S; GPUs de 12 GB probablemente solo para IQ2_S con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y modelos con 16 GB o más; en 12 GB solo la cuantización IQ2_S y con limitaciones de contexto.
- Opciones de despliegue: llama.cpp, KoboldCpp, LM Studio y Ollama, sin fork personalizado ni vector de control en tiempo de ejecución. Requiere emparejar el shard 1 con un shard 00002-of-00002 renombrado o enlazado simbólicamente, y usar el shard de engram ngram Q8_0 cuando haya RAM suficiente.
- Latencia y throughput: no disponibles; la cabeza MTP de decodificación especulativa debería mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF | 20,48 B totales / 3 B activos | no disponible | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S | apache-2.0 | Abliterated, GSQ-RCO, visión |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 20,48 B totales / 3 B activos | no disponible | GSQ-RCO (2/3 bits) | apache-2.0 | Base stock sin modificar, cuantización GSQ |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 20,48 B totales / 3 B activos | no disponible | no disponible | no disponible | Abliteration a fuerza 1,50, 2/100 rechazos (Thinking Off) |
| mradermacher/Qwen4-35B-A3B-i1-GGUF | 20,48 B totales / 3 B activos | no disponible | imatrix i1 | no disponible | Cuantización imatrix estándar |

## Limitaciones y advertencias

- La abliteration puede degradar la coherencia en casos límite: la model card admite que pueden aparecer vacilaciones o rechazos suaves ocasionales en prompts extremos, aunque en la mayoría de casos la salida final sigue adelante.
- No se ha ejecutado un benchmark automático formal de 100 prompts para medir la tasa de rechazo de esta build concreta; solo hay pruebas manuales.
- El delta neto de abliteration añade +0,022 de KLD medio y reduce el top-1 en un 1,27 % respecto al control sin abliteration, lo que implica una pérdida medible de fidelidad respecto al modelo stock.
- La mayor parte del KLD bruto (0,06491 en IQ3_S) proviene de mezclar tensores IQ4_XS estándar con tensores GSQ en las 26 capas ffn_down_exps editadas, no de la abliteration en sí.
- Las cuantizaciones de 2 bits (IQ2_S, Q2_K_XL) tienen un top-1 del 86 % frente al stock, lo que puede afectar tareas sensibles a la precisión como matemáticas o código.
- La longitud de contexto no está documentada; el uso real de VRAM depende de ella y de la precisión de la caché KV.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe uniforme.
- El modelo está diseñado explícitamente para eludir rechazos de seguridad; no es adecuado para aplicaciones de producción que requieran filtrado de contenido alineado.
- La licencia apache-2.0 permite uso comercial, pero el comportamiento sin censura traslada al desplegador la responsabilidad legal sobre el contenido generado.
- Requiere emparejar manualmente los shards (00001-of-00002 con 00002-of-00002 renombrado o enlazado) y usar el shard de engram ngram Q8_0 para un rendimiento óptimo.

## Enlaces

- Hugging Face: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo base (Qwen original): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo uncensored de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante imatrix i1 del mismo autor: https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Matriz de importancia de mradermacher: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- Shard de engram ngram Q8_0: https://huggingface.co/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
