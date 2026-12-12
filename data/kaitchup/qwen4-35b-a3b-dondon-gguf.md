# kaitchup/Qwen4-35B-A3B-dondon-GGUF

## Resumen

Qwen4-35B-A3B-dondon-GGUF es una cuantización de baja precisión en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el sufijo A3B de su nombre. La cuantización está pensada para su uso con llama.cpp y con kaiLLM, y emplea una asignación de precisión mixta por capa (mixed-precision) optimizada capa a capa contra el modelo de referencia en BF16.

El interés de esta ficha radica en que permite ejecutar un modelo de gran tamaño en hardware de consumo: el checkpoint más agresivo (IQ2_XXS) ocupa 7,99 GB en GPU, mientras que el más conservador (Q5_K_S) llega a 23,98 GB, siempre excluyendo la tabla Engram, el token embedding en BF16 y los pesos MTP. La model card documenta evaluaciones held-out con métricas de divergencia KL y tasas de acuerdo (EAR) frente a BF16, además de resultados en GPQA Diamond, lo que permite comparar checkpoints de cuantización con criterios cuantitativos.

La relevancia actual es doble: por un lado, demuestra que las técnicas de cuantización mixta por capa permiten conservar buena parte de la calidad del modelo original en rangos de 8 a 24 GB; por otro, incluye componentes poco habituales en GGUF, como una tabla n-gram Engram, un drafter MTP para decodificación especulativa y un codificador de visión separado (mmproj), lo que amplía el abanico de capacidades más allá de la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según el sufijo A3B del modelo base; detalles finos no disponibles |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S, Q5_K_S (GGUF de precisión mixta por capa); Engram en IQ4_NL, Q5_1, Q8_0 o BF16; MTP en Q8_0; token_embd en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 shards), más mmproj-BF16.gguf y MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de RLHF o DPO; esa información correspondería a la model card del modelo original, que no se ha proporcionado.

La innovación principal de esta publicación es el proceso de cuantización. Cada capa recibe un formato GGML de precisión mixta elegido según su presupuesto de tamaño, y las escalas y capas densas se ajustan de extremo a extremo contra el modelo BF16. El tensor `token_embd.weight` (1,02 GB) se mantiene sin cuantizar en BF16 y puede descargarse a CPU con `-ot token_embd.weight=CPU` en llama.cpp. El paquete incluye además una tabla n-gram Engram de 11,52 GB en IQ4_NL (procedente de Unsloth, intercambiable por Q5_1, Q8_0 o BF16), un drafter MTP en Q8_0 de 0,92 GB integrado en el shard 1 (con versión independiente de 2,01 GB) y un codificador de visión mmproj-BF16.gguf de 0,90 GB. El autor recomienda, para quienes puedan ejecutar kaiLLM, la variante chimachima, que según sus mediciones es más precisa y rápida en inferencia por lotes con el mismo tamaño en GPU.

## Capacidades

- Generación de texto conversacional y de instrucciones, según el pipeline text-generation y la etiqueta conversational.
- Razonamiento de varios pasos y tareas de agente, evaluadas en la model card mediante los conjuntos hc2-L (razonamiento duro y codificación agéntica) y voxel-dev (generación de código de vóxeles 3D).
- Codificación: la evaluación held-out incluye código y codificación agéntica.
- Matemáticas: incluida en la composición de evaluación de la model card.
- Capacidades de visión a través del codificador mmproj-BF16.gguf, que se distribuye por separado.
- Decodificación especulativa mediante el drafter MTP incluido (Q8_0), lo que puede acelerar la generación.
- Soporte multilingüe parcial: la evaluación incluye texto web multilingüe (hc2), aunque no se detalla la lista de idiomas.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: el checkpoint IQ2_XXS ocupa 7,99 GB en GPU, por lo que puede ejecutarse en tarjetas de 12 GB o más con llama.cpp, manteniendo según la model card un 73,2 % en GPQA Diamond y un 81,15 % de EAR@10 en hc2.
- Asistente conversacional local con contexto largo: la arquitectura MoE con 3.000 millones de parámetros activos reduce el coste computacional por token, lo que permite servir conversaciones multi-turno en una sola GPU de gama alta de consumo.
- Razonamiento y resolución de problemas en local: el checkpoint Q3_K_S (15,99 GB en GPU) alcanza un 87,6 % en GPQA Diamond, adecuado para entornos de investigación que necesiten privacidad y no puedan enviar datos a la nube.
- Generación de código en pipelines de desarrollo: el modelo se evalúa en codificación agéntica (hc2-L) y generación de código de vóxeles (voxel-dev), por lo que puede integrarse en asistentes de programación autoalojados.
- Procesamiento de documentos con imágenes: el codificador de visión mmproj-BF16.gguf permite tareas multimodales como descripción de imágenes o extracción de información de capturas y diagramas.
- Inferencia por lotes de alta precisión: el checkpoint Q5_K_S (23,98 GB en GPU) ofrece un 93,65 % de EAR@10 en hc2, apropiado para tareas de evaluación o generación masiva donde la fidelidad al modelo BF16 es prioritaria.
- Aceleración de la generación con decodificación especulativa: el drafter MTP en Q8_0 incluido permite reducir la latencia en despliegues interactivos con llama.cpp.

## Benchmarks y rendimiento

La model card proporciona evaluaciones held-out de los checkpoints de cuantización frente al modelo BF16. KL@10 y EAR@10 miden la divergencia y el acuerdo con BF16 en razonamiento, código, matemáticas, seguimiento de instrucciones, conversación, libros y texto web inglés y multilingüe (hc2), razonamiento duro y codificación agéntica (hc2-L) y generación de código de vóxeles 3D (voxel-dev). Las evaluaciones usan caché KV en BF16 y Engram en BF16.

| Checkpoint | En GPU (GB) | hc2 KL@10 (menor mejor) | hc2 EAR@10 | hc2-L EAR@10 | voxel-dev EAR@10 | GPQA Diamond (%) |
|---|---:|---:|---:|---:|---:|---:|
| dondon IQ2_XXS | 7,99 | 0,3170 | 81,15 % | 80,73 % | 85,18 % | 73,2 |
| dondon IQ2_XS | 9,99 | 0,2160 | 84,83 % | 84,36 % | 88,95 % | 81,8 |
| dondon Q2_K_S | 11,98 | 0,1618 | 87,35 % | 86,79 % | 91,15 % | 83,3 |
| dondon Q3_K_S | 15,99 | 0,0942 | 90,76 % | 90,12 % | 93,88 % | 87,6 |
| dondon Q5_K_S | 23,98 | 0,0513 | 93,65 % | 93,10 % | 95,99 % | 87,9 |
| chimachima IQ2_XXS | 7,98 | 0,1991 | 85,74 % | 85,02 % | 87,63 % | 81,1 |
| chimachima IQ2_XS | 9,98 | 0,1437 | 88,28 % | 87,66 % | 90,53 % | 83,3 |
| chimachima Q2_K_S | 11,98 | 0,1081 | 90,21 % | 89,47 % | 92,49 % | 85,6 |
| chimachima Q3_K_S | 15,98 | 0,0753 | 92,20 % | 91,75 % | 94,73 % | 89,6 |
| unsloth UD-IQ1_S | 8,97 | 0,3634 | 80,97 % | 80,52 % | 87,36 % | 78,5 |

No se han publicado en la información disponible resultados del modelo base en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (excluyendo token_embd en BF16, Engram y MTP): 7,99 GB (IQ2_XXS), 9,99 GB (IQ2_XS), 11,98 GB (Q2_K_S), 15,99 GB (Q3_K_S) y 23,98 GB (Q5_K_S).
- Tamaño de descarga del shard 1 (incluye token_embd en BF16 y MTP Q8_0, excluye Engram): 9,92 GB, 11,92 GB, 13,92 GB, 17,92 GB y 25,91 GB respectivamente. El shard 2 (Engram IQ4_NL) añade 11,52 GB.
- El tensor `token_embd.weight` (1,02 GB) puede descargarse a CPU con `-ot token_embd.weight=CPU` en llama.cpp para liberar VRAM.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño, los checkpoints IQ2_XXS e IQ2_XS caben en tarjetas de 12-16 GB; Q2_K_S requiere al menos 12 GB; Q3_K_S al menos 16 GB; Q5_K_S al menos 24 GB (por ejemplo, RTX 3090/4090 o A100/H100).
- Cabe en GPU de consumo: sí, los checkpoints de menor precisión caben en tarjetas de 12 a 16 GB; los de mayor precisión requieren 24 GB o más.
- Opciones de despliegue: llama.cpp y kaiLLM (soportes oficiales declarados); el formato GGUF es compatible con otros runners basados en llama.cpp, aunque no se confirman en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que la variante chimachima es más rápida en inferencia por lotes que dondon con el mismo tamaño en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Tamaño mínimo en GPU | Notas |
|---|---|---|---|---|---|---|
| dondon IQ2_XXS (esta ficha) | 56,4 B totales / ~3 B activos | No disponible | Apache 2.0 | GGUF | 7,99 GB | GPQA Diamond 73,2 %; EAR@10 hc2 81,15 % |
| chimachima IQ2_XXS | 56,4 B totales / ~3 B activos | No disponible | Apache 2.0 | kaiPTQ (kaiLLM) | 7,98 GB | Más preciso y rápido en lote según el autor; GPQA Diamond 81,1 % |
| unsloth UD-IQ1_S | 56,4 B totales / ~3 B activos | No disponible | Apache 2.0 | GGUF | 8,97 GB | GPQA Diamond 78,5 %; EAR@10 hc2 80,97 % |
| Modelo base Qwen4-35B-A3B (BF16) | 56,4 B totales / ~3 B activos | No disponible | Apache 2.0 | safetensors | No disponible | Referencia de calidad para las métricas KL y EAR |

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión degradan la calidad respecto a BF16: incluso el mejor checkpoint (Q5_K_S) presenta una KL@10 de 0,0513 y un 93,65 % de EAR@10 en hc2, no una coincidencia perfecta.
- El checkpoint IQ2_XXS es el más agresivo y muestra la mayor divergencia (KL@10 de 0,3170) y el menor GPQA Diamond (73,2 %), por lo que no es recomendable para tareas de razonamiento exigente.
- La tabla Engram (11,52 GB en IQ4_NL) y el codificador de visión (0,90 GB) se distribuyen por separado y deben descargarse y configurarse aparte; omitirlos altera el comportamiento respecto a las evaluaciones publicadas.
- El autor advierte explícitamente de que los usuarios prueben el modelo por sí mismos antes de confiar en sus cifras.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse en su propia model card.
- El rendimiento en producción puede diferir del medido en la evaluación held-out, que emplea caché KV en BF16 y Engram en BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante chimachima (kaiPTQ): https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- GGUF de Unsloth (origen de la tabla Engram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Paper referenciado (arXiv:2505.22988): https://arxiv.org/abs/2505.22988
- Paper referenciado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
