# ash-myth/mmarco-reranker-ml-lecture-rag

## Resumen

`ash-myth/mmarco-reranker-ml-lecture-rag` es un cross-encoder de reordenación (reranker) para pipelines de generación aumentada por recuperación (RAG), afinado a partir del modelo base `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`. Lo desarrolla el usuario `ash-myth` y está orientado a la reordenación de fragmentos recuperados en consultas sobre apuntes de clases de machine learning en inglés, hindi e hinglish.

El modelo se entrenó con 632 pares de negativos duros (hard negatives) extraídos exclusivamente del split `train` del dataset `ash-myth/multilingual-ml-lecture-rag-bench`. La evaluación publicada en la model card (360 consultas balanceadas de held-out) muestra que el modelo afinado obtiene métricas inferiores a las del modelo base en los tres idiomas evaluados, por lo que su utilidad práctica debe valorarse con cautela.

Es relevante como caso de estudio de un pipeline RAG multilingüe con negativos minados, pero los resultados publicados indican que el ajuste no ha mejorado al modelo base en esta tarea concreta. El repo ocupa 0,5 GB y los metadatos del Hub reportan 117.641.089 parámetros de pesos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (mMiniLMv2-L12-H384) |
| Parámetros totales | 117.641.089 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), hindi (hi), hinglish |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` |
| Tamaño del repo | 0,5 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de tipo transformer, derivado de `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, que a su vez se apoya en la familia XLM-RoBERTa con destilación MiniLM (12 capas, dimensión oculta 384). Un cross-encoder procesa conjuntamente la consulta y el documento candidato y produce una puntuación de relevancia, lo que lo hace adecuado para la fase de reordenación de un pipeline RAG de dos etapas (recuperación inicial con un bi-encoder y reordenación posterior con el cross-encoder).

El entrenamiento se realizó sobre 632 pares de negativos duros minados estrictamente del split `train` del dataset `ash-myth/multilingual-ml-lecture-rag-bench`. La model card no detalla hiperparámetros, función de pérdida, número de épocas ni composición exacta del dataset de entrenamiento. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un cross-encoder de reordenación.

## Capacidades

- Reordenación de documentos candidatos en pipelines RAG mediante puntuación conjunta consulta-documento.
- Soporte multilingüe limitado a inglés, hindi e hinglish según la model card y los tags.
- Procesamiento de pares consulta-documento propios de un cross-encoder (no genera texto libre).
- Integración en arquitecturas de recuperación de dos etapas (bi-encoder + cross-encoder).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reordenación de fragmentos en un RAG sobre apuntes de clases de machine learning: el modelo puntúa pares consulta-fragmento recuperados por un bi-encoder y reordena los candidatos antes de pasarlos al generador, aprovechando su entrenamiento específico sobre el dataset de apuntes.
- Búsqueda semántica multilingüe en inglés y hindi: al estar afinado sobre consultas en ambos idiomas y hinglish, puede emplearse en sistemas de recuperación para audiencias mixtas, aunque las métricas publicadas sugieren que el modelo base rinde mejor.
- Evaluación comparativa de pipelines RAG: sirve como referencia reproducible para medir el efecto de añadir negativos duros en el ajuste de un cross-encoder, dado que la model card publica métricas base y afinadas.
- Filtrado de candidatos en sistemas de preguntas y respuestas sobre documentación técnica: el cross-encoder reduce el número de fragmentos irrelevantes antes de la generación, lo que puede disminuir el coste de contexto del LLM.
- Prototipado de sistemas de recuperación para contenido educativo en hinglish: el tag específico de hinglish y el entrenamiento sobre el dataset de apuntes lo orientan a este nicho concreto.
- Investigación sobre minado de negativos duros: el modelo y su dataset asociado permiten reproducir experimentos de ajuste con 632 pares de hard negatives y comparar el impacto en hit@1, hit@3 y mrr@10.

## Benchmarks y rendimiento

La model card publica resultados de evaluación sobre 360 consultas balanceadas de held-out. Los valores son métricas de recuperación (hit@1, hit@3, mrr@10) por idioma, comparando el modelo base con el afinado:

| Idioma | Modelo | n | hit@1 | hit@3 | mrr@10 |
|---|---|---|---|---|---|
| en | Base | 105 | 0,2381 | 0,4667 | 0,3774 |
| en | Fine-tuned | 105 | 0,1524 | 0,3905 | 0,2954 |
| hinglish | Base | 141 | 0,2695 | 0,4965 | 0,4085 |
| hinglish | Fine-tuned | 141 | 0,1915 | 0,4326 | 0,3473 |
| hi | Base | 114 | 0,2281 | 0,3947 | 0,3530 |
| hi | Fine-tuned | 114 | 0,1140 | 0,3509 | 0,2709 |

En los tres idiomas el modelo afinado obtiene métricas inferiores al modelo base en hit@1, hit@3 y mrr@10. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza de cross-encoder de reordenación del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 117,6 millones de parámetros y pesos en safetensors (repo de 0,5 GB), la huella en fp32 sería de aproximadamente 470 MB y en fp16 de aproximadamente 235 MB, estimación derivada del tamaño de parámetros y no de datos publicados por el autor.
- GPU recomendadas: no disponible; por tamaño, el modelo es compatible con GPUs de consumo.
- Cabe en GPU de consumo: sí, por el tamaño de parámetros (117,6 M), aunque no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: no disponible; al ser un cross-encoder con pesos safetensors, es desplegable con frameworks de inferencia de transformers, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ash-myth/mmarco-reranker-ml-lecture-rag` | 117,6 M | No disponible | hit@1 en: 0,1524; hinglish: 0,1915; hi: 0,1140 | No disponible | Hugging Face |
| `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (base) | No disponible en la información | No disponible | hit@1 en: 0,2381; hinglish: 0,2695; hi: 0,2281 | No disponible | Hugging Face |
| Otros cross-encoders multilingües de la familia mMARCO | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos publicados es frente a su propio modelo base, que supera al afinado en todas las métricas e idiomas evaluados.

## Limitaciones y advertencias

- El modelo afinado rinde peor que su modelo base en las métricas publicadas (hit@1, hit@3, mrr@10) en inglés, hindi e hinglish, lo que sugiere que el ajuste con 632 pares de negativos duros no ha sido beneficioso en esta configuración.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base y del dataset antes de desplegarlo.
- El entrenamiento se realizó sobre un dataset muy específico (apuntes de clases de ML) y con solo 632 pares, lo que limita la generalización a otros dominios.
- La longitud de contexto no está documentada; en cross-encoders basados en XLM-RoBERTa suele estar limitada, pero no se confirma en la información disponible.
- Riesgo de sesgos y de alucinación no evaluado en la model card; al ser un reranker no genera texto, pero sus puntuaciones pueden reflejar sesgos del dataset de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que puede complicar el despliegue en entornos con requisitos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/ash-myth/mmarco-reranker-ml-lecture-rag
- Dataset asociado: https://huggingface.co/datasets/ash-myth/multilingual-ml-lecture-rag-bench
- Modelo base: `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (referenciado en la model card, sin URL explícita en la información proporcionada)
