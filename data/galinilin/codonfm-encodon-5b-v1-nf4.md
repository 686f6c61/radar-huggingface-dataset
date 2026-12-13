# galinilin/CodonFM-Encodon-5B-v1-nf4

## Resumen

CodonFM Encodon 5B es un modelo de lenguaje enmascarado (masked language model) de 4.850 millones de parámetros desarrollado por NVIDIA en colaboración con el Arc Institute. Está especializado en genómica: procesa ADN codificante de proteínas codón a codón (tripletes de nucleótidos), lo que le permite distinguir codones sinónimos que codifican el mismo aminoácido, algo que los modelos basados en nucleótidos no capturan. Su tarea principal es la predicción de efectos de variantes (variant effect prediction) y la generación de embeddings de secuencias codificantes.

La relevancia de esta ficha concreta radica en que se trata de una cuantización NF4 (4 bits, bitsandbytes) del modelo original publicado por NVIDIA en fp32 (19,4 GB). El repositorio de galinilin reduce la descarga a 2,5 GB y permite ejecutar el modelo en cualquier GPU CUDA con 8 GB de VRAM, con una pérdida de rendimiento medida que queda dentro del ruido estadístico respecto al original. Esto democratiza el acceso a un modelo genómico de gran tamaño en hardware de consumo.

El modelo tiene una longitud de contexto de 2.048 tokens (2.046 codones) y se distribuye bajo la NVIDIA Open Model License. La arquitectura es un transformer encoder de 24 capas con embeddings de 4.096 dimensiones, entrenado como masked language model sobre secuencias de codones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (24 capas), masked language model sobre codones |
| Parametros totales | 4.850 millones (4,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (2.046 codones) |
| Tipos de cuantizacion | NF4 (4 bits, bitsandbytes, bloques de 64, doble cuantizacion, computo fp16); existe version fp16 del mismo autor |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (cuantizacion bitsandbytes NF4), requiere `trust_remote_code=True` |
| Dimension del embedding | 4.096 |
| Tamano del repositorio | 2,5 GB |
| Memoria en GPU (pesos) | 2,3 GiB |
| Memoria pico en GPU | aproximadamente 6 GiB |
| Modelo base | nvidia/CodonFM-Encodon-5B-v1 |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 24 capas con dimensión de embedding de 4.096, entrenado como masked language model sobre secuencias de codones. El tokenizador divide la secuencia de ADN en tripletes (codones), convierte U en T y pasa la entrada a mayúsculas; no busca el marco de lectura, por lo que debe proporcionarse la secuencia codificante desde el codón de inicio. La secuencia se estructura como `<CLS> codon_1 ... codon_n <SEP>`.

Esta cuantización concreta mantiene las capas lineales de los 24 bloques encoder en NF4 (bloques de 64, doble cuantización, cómputo fp16), mientras que los embeddings, las LayerNorms y la cabeza de masked-LM permanecen en fp16. El modelo original de NVIDIA se publica como un único fichero fp32 de 19,4 GB que se ejecuta a través del repositorio CodonFM de NVIDIA (Lightning, xformers, imagen Docker). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; la model card menciona que el modelo de 80M de NVIDIA obtiene 0,31 de top-1 en las mismas posiciones, lo que sugiere que las secuencias humanas empleadas en la evaluación están probablemente en los datos de entrenamiento.

## Capacidades

- Predicción de efectos de variantes: puntúa cambios de codón comparando log p(ref) − log p(alt) con el codón enmascarado, siguiendo el procedimiento de NVIDIA.
- Masked language modeling sobre codones: rellena codones enmascarados en secuencias codificantes.
- Distinción de codones sinónimos: al operar a nivel de codón, diferencia tripletes que codifican el mismo aminoácido.
- Generación de embeddings de secuencia: extrae representaciones de última capa (CLS y media de codones) de 4.096 dimensiones para tareas downstream.
- Predicción de eficiencia de traducción: los embeddings congelados alimentan regresión ridge para predecir TE (translation efficiency).
- Procesamiento de ventanas de 2.046 codones; para secuencias más largas, NVIDIA puntúa una ventana centrada en la variante.
- No soporta tool calling, function calling, agentes ni multi-step reasoning; no es un modelo de lenguaje natural ni multimodal.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso

- Priorización de variantes en genómica clínica: puntuar variantes single-nucleotide de ClinVar con el codón enmascarado y ordenar candidatos por log p(ref) − log p(alt); el modelo alcanza AUROC de 0,9063 en missense y 0,6619 en sinónimos, adecuado como filtro previo a validación experimental.
- Análisis de variantes sinónimas: distinguir efectos funcionales entre codones que codifican el mismo aminoácido, tarea en la que los modelos a nivel de nucleótido no pueden discriminar.
- Predicción de eficiencia de traducción: usar los embeddings de última capa con regresión ridge para estimar TE de transcritos humanos (Spearman de 0,729 con CLS y 0,736 con media de codones en el conjunto CenikLab).
- Anotación funcional de secuencias codificantes: generar embeddings de 4.096 dimensiones para clustering, búsqueda de similitud o entrenamiento de clasificadores downstream sobre CDS.
- Investigación en biología computacional con hardware limitado: ejecutar el modelo en una GPU de 8 GB (por ejemplo, T4 en Colab) gracias a los 2,3 GiB de pesos y 6 GiB de pico, frente a los 19,4 GB del fp32 original.
- Detección de codones atípicos en secuencias sintéticas: evaluar la probabilidad de codones en constructos de diseño para detectar anomalías de codificación antes de síntesis.
- Reproducción de pipelines de NVIDIA: sustituir el modelo fp32 en flujos existentes del repositorio CodonFM manteniendo las métricas dentro del ruido (correlación de rangos de 0,986 en sinónimos y 0,995 en missense).

## Benchmarks y rendimiento

Puntuación zero-shot de variantes (ClinVar GRCh38, variantes single-nucleotide en transcritos MANE Select v1.5, estado de revisión de al menos una estrella, germinal; ventana de 2.046 codones centrada en la variante):

| AUROC | Sinonimos (678 P/LP, 678 B/LB) | Delta vs fp32 | Missense (500 + 500) | Delta vs fp32 |
|---|---|---|---|---|
| fp32 (original) | 0,6636 | — | 0,9048 | — |
| fp16 | 0,6636 | +0,0001 [−0,0001, +0,0002] | 0,9048 | 0,0000 [−0,0001, +0,0001] |
| NF4 (este) | 0,6619 | −0,0017 [−0,0070, +0,0035] | 0,9063 | +0,0015 [−0,0018, +0,0046] |

La correlación de rangos de NF4 con fp32 es de 0,986 (sinónimos) y 0,995 (missense). El AUROC de sinónimos coincide con la cifra de NVIDIA para este modelo (aproximadamente 0,67 en su conjunto).

Codones enmascarados (200 CDS humanas MANE Select, 15% de codones enmascarados simultáneamente, 14.613 posiciones):

| | Top-1 | Perplejidad | KL a fp32 (media / percentil 99) | Top-1 coincide con fp32 |
|---|---|---|---|---|
| fp32 | 0,811 | 1,756 | — | — |
| fp16 | 0,811 | 1,756 | 3e-6 / 3e-5 | 99,9% |
| NF4 | 0,806 | 1,787 | 0,028 / 0,37 | 94,9% |

Eficiencia de traducción desde embeddings congelados (2.000 transcritos humanos, 200 por fold, conjunto CenikLab TE, regresión ridge sobre embeddings de última capa, Spearman en cada fold retenido, media de 10 folds, SD entre folds de aproximadamente 0,03):

| Spearman | Embedding CLS | Embedding medio de codones |
|---|---|---|
| fp16 | 0,732 | 0,737 |
| NF4 | 0,729 (delta por fold −0,017 a +0,003) | 0,736 (delta por fold −0,008 a +0,002) |

Los embeddings NF4 frente a fp16 tienen coseno medio de 0,999 para CLS (mínimo 0,994) y 0,993 para el embedding medio (mínimo 0,981). fp32 no se ejecutó en esta tarea; fp16 iguala a fp32 en todas las mediciones realizadas.

## Requisitos de hardware

- VRAM estimada: 2,3 GiB para los pesos en NF4; pico de aproximadamente 6 GiB durante la inferencia.
- Cabe en cualquier GPU CUDA con 8 GB de VRAM; probado en una Colab T4 con torch 2.14.1, transformers 5.24, accelerate y bitsandbytes 0.51.
- GPU recomendadas: T4, RTX 3060/4060 y superiores; A100 y H100 para mayor throughput (no se proporcionan cifras de latencia para estas).
- El modelo fp32 original requiere 19,4 GB y no cabe en GPUs de consumo; el fp16 del mismo autor es la alternativa intermedia.
- Opciones de despliegue: transformers con `AutoModelForMaskedLM` y `trust_remote_code=True`, más bitsandbytes para la cuantización; el tokenizador es un `tokenizer.json` estándar sin código personalizado. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: la model card incluye una tabla de velocidad y memoria en T4 (media de 5 ejecuciones) para 1×512 tokens, 8×512 tokens y 1×2.048 tokens, pero los valores numéricos de esa tabla no están completos en la información proporcionada; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodonFM Encodon 5B NF4 (este) | 4,85B | 2.048 tokens (2.046 codones) | Masked LM de codones, variant effect | NVIDIA Open Model License | Hugging Face (2,5 GB) |
| CodonFM Encodon 5B fp16 | 4,85B | 2.048 tokens | Masked LM de codones, variant effect | NVIDIA Open Model License | Hugging Face (galinilin) |
| CodonFM Encodon 5B fp32 (original) | 4,85B | 2.048 tokens | Masked LM de codones, variant effect | NVIDIA Open Model License | Hugging Face (nvidia), 19,4 GB |
| CodonFM 80M (NVIDIA) | 80M | no disponible | Masked LM de codones | no disponible | mencionado en la model card |

Las tres variantes de 5B comparten arquitectura y licencia; difieren en precisión, tamaño de descarga y requisitos de VRAM. El modelo de 80M se menciona únicamente como referencia de rendimiento (top-1 de 0,31 en las mismas posiciones). No se dispone de comparación con otros modelos genómicos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de fuga de datos en evaluación: las secuencias humanas empleadas (o parientes cercanos) están muy probablemente en los datos de entrenamiento, por lo que las métricas de codones enmascarados deben leerse como acuerdo entre precisiones, no como precisión en datos retenidos.
- La cuantización NF4 introduce desviaciones medibles: KL media de 0,028 frente a fp32 en codones enmascarados, con top-1 coincidente del 94,9%; para aplicaciones que requieran máxima fidelidad, usar fp16 o fp32.
- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo genómico, el sesgo de composición del dataset de entrenamiento (posible sobrerrepresentación humana) puede afectar a otras especies.
- Limitación de contexto: ventana de 2.046 codones; secuencias más largas requieren puntuar ventanas centradas en la variante, lo que puede perder dependencias de largo alcance.
- El tokenizador no detecta el marco de lectura: es obligatorio pasar la secuencia codificante desde el codón de inicio; un desplazamiento del marco produce resultados inválidos.
- Restricciones de licencia: NVIDIA Open Model License; revisar los términos para uso comercial antes de desplegar en producción.
- No es un modelo de lenguaje natural: no debe emplearse para generación de texto, código, agentes ni tareas conversacionales.
- Requiere `trust_remote_code=True` y la dependencia bitsandbytes; la compatibilidad está probada con transformers 5.24 y torch 2.14.1, versiones que pueden no coincidir con entornos más antiguos.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/galinilin/CodonFM-Encodon-5B-v1-nf4
- Modelo base original: https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1
- Versión fp16 del mismo autor: https://huggingface.co/galinilin/CodonFM-Encodon-5B-v1-fp16
- Repositorio de código de NVIDIA: https://github.com/NVIDIA-BioNeMo/CodonFM
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Conjunto de datos TE de CenikLab: https://github.com/CenikLab/TE_classic_ML
