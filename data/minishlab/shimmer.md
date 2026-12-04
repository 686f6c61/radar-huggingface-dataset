# minishlab/shimmer

## Resumen

shimmer es un modelo de recuperación dispersa (sparse retrieval) desarrollado por Minish, pensado como sustituto directo de BM25 en sistemas de búsqueda y recuperación de información. A diferencia de los modelos densos o de los learned sparse basados en transformers, shimmer no ejecuta ninguna red neuronal durante la inferencia: es una tabla estática de pesos sobre un vocabulario propio de 30.000 tokens, derivada de las embeddings estáticas del modelo blink-8M del mismo autor.

El modelo tiene 182.585 parámetros totales (la model card cita 76.000, cifra que corresponde presumiblemente a los pesos efectivos tras poda o a una cuenta distinta de la reportada en safetensors) y ocupa unos 851 KB en disco, con el repositorio completo en torno a 1,5 MB. Cada documento se indexa mediante tokenizador y una consulta sobre la tabla dispersa, lo que permite procesar cientos de miles de documentos por segundo; las consultas no requieren codificación porque se ponderan con una constante por token.

Su relevancia actual reside en que supera a BM25 en la mayoría de benchmarks sin usar estadísticas del corpus, lo que lo hace robusto ante cambios en la distribución documental y útil cuando importa más la superposición semántica que la coincidencia exacta de términos. Está publicado bajo licencia MIT y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de recuperación dispersa estático (static embeddings de blink-8M, sin transformer en inferencia) |
| Parametros totales | 182.585 (según safetensors); la model card cita 76.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos estáticos en safetensors; no requiere cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 30.000 tokens |
| Tamano en disco | ~851 KB (modelo); ~1,5 MB el repositorio completo |
| Modelo base | minishlab/blink-8M |

## Arquitectura y entrenamiento

shimmer no es un transformer ni un modelo generativo: es un modelo de recuperación dispersa construido a partir de las embeddings estáticas de blink-8M. Cada token del vocabulario de 30.000 entradas tiene asociado un peso (impacto) que se almacena en la propia tabla del modelo, de modo que la representación de un documento depende únicamente de su texto y no de estadísticas del corpus ni de un índice externo. Los documentos se indexan con tokenizador y búsqueda dispersa, y las consultas se ponderan con una constante por token, lo que elimina la necesidad de codificar la query.

Los pesos pueden almacenarse como impactos en cualquier índice invertido, lo que facilita su integración en infraestructuras de búsqueda existentes. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO; indica únicamente que el modelo se deriva de blink-8M y que se evalúa frente a BM25 (bm25s, Lucene BM25 con k1=0,9 y b=0,4 sobre palabras inglesas con stemming y sin stopwords, valores por defecto de Pyserini).

## Capacidades

- Recuperación de información dispersa: genera representaciones dispersas sobre 30.000 tokens para documentos y consultas.
- Sustituto directo de BM25: misma interfaz de recuperación, sin estadísticas del corpus.
- Indexación de alto rendimiento: cientos de miles de documentos por segundo.
- Consultas sin codificación: ponderación por token constante, sin paso de encoder.
- Representación independiente del corpus: la representación de un documento solo depende de su texto.
- Compatibilidad con índices invertidos: los pesos pueden almacenarse como impactos.
- Integración con Sentence Transformers mediante `SparseEncoder`.
- Integración con model2vec mediante `SparseStaticModel`.
- Capacidades multilingües: no disponibles (solo inglés).
- Tool calling, agentes, razonamiento, visión o audio: no disponibles (no es un modelo generativo).

## Casos de uso

- Búsqueda documental a gran escala: indexar corpus de millones de documentos a cientos de miles por segundo y servirlos con un índice invertido, sin necesidad de GPU ni de encoder en línea.
- Sustitución de BM25 en pipelines existentes: al ser un reemplazo directo, se puede integrar donde ya funciona BM25 y obtener mejoras en nDCG@10 sin cambiar la arquitectura de recuperación.
- Recuperación en dominios con distribución cambiante: al no depender de estadísticas del corpus, mantiene el rendimiento cuando la distribución documental varía mucho entre consultas o colecciones.
- Búsqueda semántica ligera en entornos con recursos limitados: con 851 KB de pesos cabe en dispositivos embebidos, edge o funciones serverless donde un modelo denso de 150M no es viable.
- Primera etapa de un pipeline RAG: usar shimmer como retriever inicial rápido y barato, reservando modelos densos o cross-encoders para el reranking.
- Búsqueda en dominios especializados: los resultados en LegalPinCite (51,5), Finance (65,0) y BRIGHT-Pro (38,6) lo hacen adecuado para recuperación en dominios técnicos donde BM25 flaquea.
- Recuperación con limitaciones de memoria: al no requerir GPU ni índice de embeddings, se puede desplegar en entornos con RAM y CPU restringidas.

## Benchmarks y rendimiento

Resultados de la model card (todas las puntuaciones ×100):

| Dataset | Métrica | blink-8M | BM25 | shimmer |
|---|---|---:|---:|---:|
| BEIR-15 | nDCG@10 | 37,7 | 41,3 | **42,3** |
| Decon-BEIR | nDCG@10 | 46,7 | 49,8 | **50,0** |
| RTEB (eng, beta) | nDCG@10 | 30,8 | 32,2 | **39,4** |
| MTEB(eng, v2) retrieval | nDCG@10 | 38,9 | 43,2 | **44,0** |
| BRIGHT | nDCG@10 | 10,5 | 14,2 | **17,4** |
| BrowseComp-Plus (evidence) | nDCG@10 | 2,1 | 1,7 | **8,8** |
| MIRACL-en | nDCG@10 | 25,1 | **34,6** | 34,1 |
| MIRACL-en | R@100 | 69,3 | **81,2** | 80,4 |

Comparativa frente a modelos learned sparse y densos (Tabla 2 del paper SparseUP, nDCG@10 salvo indicación):

| Dataset | DenseOn | LateOn | SlideOn | SparseUP | SparseUP-v2 | shimmer |
|---|---:|---:|---:|---:|---:|---:|
| BEIR-15 | 56,2 | 57,2 | 56,7 | 54,5 | **57,2** | 42,3 |
| Decon-BEIR | 57,9 | 59,1 | 58,4 | 57,5 | **59,5** | 50,0 |
| CURE-en | 56,5 | 61,3 | 60,8 | 56,0 | **62,1** | 41,2 |
| LegalPinCite-par | 46,3 | 54,7 | 48,2 | **55,2** | 52,3 | 51,5 |
| Finance | 59,8 | 59,2 | 62,6 | 63,4 | **66,7** | 65,0 |
| ChemTEB | 76,4 | 75,1 | **76,8** | 70,8 | 72,5 | 60,2 |
| BRIGHT-Pro | 29,6 | 36,1 | 47,4 | 34,5 | **49,4** | 38,6 |
| LoTTE Forum (S@5) | **82,7** | 81,5 | 78,0 | 75,5 | 80,6 | 51,5 |
| LoTTE Search (S@5) | 83,4 | **83,9** | 81,1 | 78,2 | 82,1 | 54,0 |
| FreshStack (α-nDCG@10) | 19,6 | **24,5** | 15,6 | 23,3 | 22,8 | 22,5 |
| MIRACL-en | 55,4 | **64,3** | 60,9 | 56,7 | 60,7 | 34,1 |
| MLDR-en | 41,7 | **71,6** | 58,7 | 57,9 | 61,9 | 30,7 |
| LIMIT (R@2) | 0,8 | 74,2 | 12,2 | 8,1 | 28,2 | **80,9** |

shimmer supera a DenseOn en LegalPinCite, Finance, BRIGHT-Pro, FreshStack y LIMIT, y a SparseUP en Finance, BRIGHT-Pro y LIMIT. Los modelos de la comparativa son transformers de 150M parámetros entrenados con datos de recuperación, mientras shimmer no ejecuta ningún modelo en inferencia.

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos ocupan ~851 KB y la inferencia es una multiplicación dispersa sobre CPU.
- GPU recomendadas: no aplica; funciona en CPU. Cualquier GPU sirve si se desea, pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo: sí, y también en dispositivos embebidos y entornos serverless.
- Opciones de despliegue: `model2vec[sparse]` con `SparseStaticModel`, `sentence-transformers` con `SparseEncoder`, o cualquier índice invertido que admita impactos por token.
- Latencia y throughput: indexación de cientos de miles de documentos por segundo; las consultas no requieren codificación, por lo que la latencia se reduce a la búsqueda en el índice invertido.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shimmer | Sparse estático | 182.585 (safetensors) | No disponible | MIT | Hugging Face |
| BM25 | Sparse léxico (baseline) | No aplica | No aplica | Dominio público / variantes | Amplia |
| blink-8M | Dense estático | ~8M | No disponible | No disponible en la información | Hugging Face |
| SparseUP-v2 | Learned sparse (transformer) | ~150M | No disponible | No disponible en la información | Paper |

shimmer ofrece menor rendimiento absoluto que los learned sparse de 150M, pero opera sin modelo en inferencia y con un tamaño tres órdenes de magnitud menor. Frente a BM25, mejora en BEIR-15, Decon-BEIR, RTEB, MTEB retrieval, BRIGHT y BrowseComp-Plus, y queda ligeramente por debajo en MIRACL-en.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- No es un modelo generativo: no genera texto, no razona, no hace tool calling ni procesa visión o audio.
- Rendimiento por debajo de learned sparse y densos en la mayoría de benchmarks de recuperación (BEIR-15, Decon-BEIR, CURE-en, ChemTEB, LoTTE, MIRACL-en, MLDR-en).
- Dependencia del tokenizador y del vocabulario de 30.000 tokens: términos fuera de vocabulario pueden representarse de forma subóptima.
- No usa estadísticas del corpus, lo que es una ventaja en distribuciones cambiantes pero puede ser una desventaja cuando las estadísticas globales aportan señal (por ejemplo, en MIRACL-en).
- La model card no documenta sesgos conocidos ni datos de entrenamiento, por lo que no se puede auditar la composición del dataset.
- Licencia MIT: permite uso comercial sin restricciones conocidas, pero conviene verificar la licencia del modelo base blink-8M, no indicada en la información disponible.
- No se han publicado datos sobre latencia ni throughput concretos más allá de la cifra de indexación.
- El número de parámetros difiere entre la model card (76k) y safetensors (182.585); conviene verificar cuál corresponde a los pesos efectivos.

## Enlaces

- Hugging Face: https://huggingface.co/minishlab/shimmer
- Modelo base blink-8M: https://huggingface.co/minishlab/blink-8M
- Repositorio model2vec: https://github.com/MinishLab/model2vec
- Repositorio sentence-transformers: https://github.com/huggingface/sentence-transformers
- Paper SparseUP: no disponible en la información proporcionada
- Paper RTEB: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
