# kindlingai/embeddinggemma-2-exlr8-mixed-k

## Resumen

EmbeddingGemma 2 (exlr8) es una versión cuantizada mediante la técnica exlr8-v4 (codebook de pares exacto en fp16) del modelo `google/embeddinggemma-2`, publicada por el usuario kindlingai. Se trata de un modelo de extracción de características (feature-extraction) orientado a la generación de embeddings, con cuatro torres (texto, visión, audio y global) que cubren 467 matrices cuantizadas más embeddings de vocabulario con escalado por fila en FP8. La cuantización permite reducir el tamaño del repositorio a 2,7 GB manteniendo el comportamiento del modelo original en BF16.

La relevancia de esta ficha radica en que ofrece tres niveles de compresión (K4, K3 y K2) con métricas de recuperación publicadas frente a la versión BF16, lo que permite evaluar el compromiso entre tamaño y precisión. El modelo base, EmbeddingGemma 2, está diseñado para tareas de retrieval, similitud semántica y búsqueda multimodal, y esta variante cuantizada facilita su despliegue en entornos con restricciones de memoria.

La información disponible no incluye el número de parámetros del modelo base ni la longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (cuatro torres: texto, visión, audio y global), cuantizado con exlr8-v4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8-v4 con codebook de pares fp16 (variantes K4, K3 y K2); embeddings de vocabulario en FP8 con escalado por fila |
| Idiomas soportados | no disponible (los benchmarks incluyen árabe, chino, hindi y alemán, además de inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 2,7 GB con checksums SHA-256 por archivo) |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada de `google/embeddinggemma-2` (revisión fuente `f9972ac22e696a105c482202646979e33e4b5a1e`), que conserva las cuatro torres del modelo original: texto, visión, audio y global. La cuantización afecta a 467 matrices mediante la técnica exlr8-v4, que emplea un codebook de pares en fp16 exacto (`pmul1x-f16`), y a los embeddings de vocabulario, que se almacenan en FP8 con escalado por fila.

El proceso de calibración utilizó 60 conjuntos de datos multimodales con 3,70 millones de tokens de texto, 4,00 millones de parches de visión y 321 000 fotogramas de audio, verificando 323 de 323 sitios Hessian. La integridad se comprueba mediante checksums `xxhash64` por bloque en las 467 matrices y checksums SHA-256 por archivo en el directorio `hashes/`. El codificador utilizado fue `exlr8enc` v0.1.36 con el perfil `embedding_gemma2`, codebook `pmul1x-f16`, refinamiento `64,32,96`, damping 0.025 y ancho GSS 3. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de embeddings para tareas de recuperación (retrieval) y similitud semántica, con ramas K4, K3 y K2 que ofrecen distintos niveles de compresión.
- Procesamiento multimodal: las cuatro torres cubren texto, visión, audio y una representación global.
- Soporte multilingüe evaluado en árabe, chino, hindi y alemán, además de inglés.
- Recuperación de código evaluada en Python, Java y Go (conjuntos CSN).
- Evaluación de similitud semántica mediante STS-B (correlación Spearman).
- No se indica soporte de tool calling, agentes, modo de razonamiento ni otras capacidades generativas, dado que la tarea declarada es feature-extraction.

## Casos de uso

- Búsqueda semántica en producción: el modelo genera embeddings para indexar y recuperar documentos; la rama K4 mantiene un solapamiento top-10 del 89,7 % con BF16, lo que la hace adecuada cuando se busca reducir memoria sin perder precisión.
- Recuperación de código fuente: los resultados en CSN Python (0,9539 en K4), Java (0,9167) y Go (0,9674) permiten usarlo en sistemas de búsqueda de fragmentos de código en repositorios.
- Búsqueda multimodal: al incluir torres de visión y audio, puede indexar imágenes y audio junto con texto para recuperación cruzada.
- Sistemas de recomendación basados en similitud: los embeddings de 768 dimensiones (según la métrica de coseno multimodal retenida) permiten calcular similitud entre ítems.
- Clasificación y agrupamiento de documentos: los embeddings sirven como entrada para clustering o clasificación downstream en pipelines de análisis.
- Recuperación multilingüe: los resultados en XPQA (árabe, chino, hindi, alemán) lo hacen apto para búsqueda en corpus multilingües.
- Despliegue con restricciones de memoria: la variante K2 reduce el tamaño a costa de precisión (caída media de 0,0383), útil en entornos muy limitados donde prima el ahorro de memoria.

## Benchmarks y rendimiento

| Tarea | BF16 | K4 (main) | Δ K4 | K3 (k3) | Δ K3 | K2 (k2) | Δ K2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| SciFact | 0,8514 | 0,8544 | +0,0030 | 0,8489 | -0,0025 | 0,7460 | -0,1054 |
| NFCorpus | 0,3691 | 0,3639 | -0,0052 | 0,3653 | -0,0038 | 0,3272 | -0,0419 |
| ArguAna | 0,5887 | 0,5949 | +0,0063 | 0,6010 | +0,0123 | 0,5957 | +0,0070 |
| XPQA Arabic | 0,4657 | 0,4719 | +0,0062 | 0,4611 | -0,0046 | 0,3841 | -0,0816 |
| XPQA Chinese | 0,6307 | 0,6387 | +0,0081 | 0,6399 | +0,0093 | 0,5993 | -0,0314 |
| XPQA Hindi | 0,7437 | 0,7460 | +0,0023 | 0,7467 | +0,0030 | 0,7200 | -0,0237 |
| XPQA German | 0,7526 | 0,7497 | -0,0029 | 0,7411 | -0,0116 | 0,6779 | -0,0748 |
| CSN Python | 0,9550 | 0,9539 | -0,0011 | 0,9541 | -0,0010 | 0,9398 | -0,0153 |
| CSN Java | 0,9163 | 0,9167 | +0,0004 | 0,9146 | -0,0017 | 0,8971 | -0,0191 |
| CSN Go | 0,9667 | 0,9674 | +0,0007 | 0,9651 | -0,0015 | 0,9504 | -0,0163 |
| STS-B (Spearman) | 0,8750 | 0,8740 | -0,0009 | 0,8705 | -0,0044 | 0,8563 | -0,0186 |
| Media Δ | | | +0,0015 | | -0,0006 | | -0,0383 |
| Solapamiento top-10 con BF16 (media retrieval) | | 89,7 % | | 81,3 % | | 62,7 % | |
| Coseno multimodal retenido (1 188 filas, 768-d) | | 0,9946 | | 0,9801 | | 0,9302 | |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,7 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria más el overhead del runtime; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 2,7 GB sugiere que podría caber en GPUs de consumo con 8 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: no se especifican en la model card; el codificador `exlr8` incluye un loader propio con paridad de decodificación, por lo que se requiere soporte de exlr8 para cargar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 (exlr8) K4 | no disponible | no disponible | Media Δ +0,0015 vs BF16 | no disponible | Hugging Face (kindlingai) |
| EmbeddingGemma 2 (BF16) | no disponible | no disponible | Referencia (base) | no disponible | Hugging Face (google) |
| EmbeddingGemma 2 (exlr8) K2 | no disponible | no disponible | Media Δ -0,0383 vs BF16 | no disponible | Hugging Face (kindlingai) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está indicada, por lo que no se puede confirmar si permite uso comercial; es necesario consultar el modelo base `google/embeddinggemma-2` para conocer las restricciones.
- La variante K2 presenta una caída media de precisión de 0,0383 frente a BF16 y un solapamiento top-10 del 62,7 %, lo que la hace poco adecuada para tareas sensibles a la precisión.
- SciFact en K2 cae 0,1054 puntos, lo que indica degradación notable en algunos dominios.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma más allá de los idiomas evaluados.
- El uso requiere compatibilidad con el formato exlr8 y su loader específico; no se garantiza compatibilidad con herramientas estándar de inferencia.
- La verificación de integridad depende de los checksums incluidos en el repositorio; se recomienda validarlos antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/embeddinggemma-2-exlr8-mixed-k
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio exlr8: https://github.com/kindlingai/exlr8
