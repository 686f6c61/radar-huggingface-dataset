# iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B

## Resumen

Sentence-Qwen2.5-Bi-EN-0.5B es un modelo de embeddings de frases en ingles desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores, en el marco del proyecto MIREI) que convierte texto en vectores densos de 896 dimensiones para tareas de similitud semantica y recuperacion de informacion. Parte del checkpoint Qwen2.5-0.5B y se afina mediante aprendizaje contrastivo supervisado sobre subconjuntos supervisados de sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora, NQ, SQuAD y TriviaQA).

El modelo emplea una arquitectura decoder-only de tipo Qwen2.5 con 494 millones de parametros totales (357 millones sin contar embeddings) y una ventana de contexto de 32.768 tokens, lo que permite codificar documentos largos sin truncamiento agresivo. Usa pooling medio sobre las representaciones del ultimo token y similitud coseno, con el tokenizador byte-level BPE de Qwen2.5 (vocabulario de 151.936 entradas).

Su relevancia radica en que demuestra que un decoder pequeno afinado de forma supervisada puede superar a encoders dedicados del mismo rango de tamano en MTEB (eng, v2): alcanza un promedio de 57,19 frente a 53,66 de ModernBERT-0.5B o 52,12 de Llama-Bi-0.5B. Se distribuye bajo licencia MIT, lo que facilita su uso comercial, y esta integrado en el ecosistema sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only, RoPE) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en bfloat16 recomendado) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 896 (mean pooling) |
| Tokenizador | Qwen2.5 byte-level BPE, vocabulario 151.936 |
| Metrica de similitud | Coseno |
| Parametros sin embeddings | 357M |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen2.5 de 0,5B parametros con codificacion posicional RoPE. Sobre el checkpoint base iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B-PT (un checkpoint debilmente supervisado) se aplica un afinamiento con aprendizaje contrastivo supervisado usando los subconjuntos supervisados de sentence-transformers/embedding-training-data: AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA. El resultado se agrega mediante mean pooling sobre las representaciones y se normaliza para usar similitud coseno.

La innovacion principal del trabajo (paper arXiv:2611.41554, "What Makes Decoder-Based Sentence Embeddings Strong? Rethinking Encoder and Decoder Architectures for Sentence Embeddings") es el analisis sistematico de por que los decoders producen embeddings de frases competitivos frente a encoders del mismo tamano, comparando variantes Encoder/Decoder/Decoder-PT y distintas fuentes preentrenadas (Mistral, Qwen2.5 entrenado desde cero, InstructLM-500M). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO; el pipeline es de aprendizaje contrastivo supervisado, no de alineamiento generativo.

## Capacidades

- Generacion de embeddings de frases en ingles de 896 dimensiones para similitud semantica y recuperacion.
- Codificacion de secuencias de hasta 32.768 tokens, adecuada para documentos largos y pasajes extensos.
- Recuperacion densa (dense retrieval) query-documento con similitud coseno.
- Clasificacion de textos y clustering semantico mediante representaciones normalizadas.
- Reranking de candidatos recuperados en pipelines de dos etapas.
- Deteccion de duplicados y parafrasis (entrenado con Quora duplicate questions y AllNLI).
- Integracion nativa con sentence-transformers (encode, similarity) y compatibilidad con text-embeddings-inference.
- Soporte de flash-attention 2 para inferencia acelerada.
- No soporta tool calling, agentes, vision, audio ni modo thinking: es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales o articulos de hasta 32.768 tokens por fragmento y recuperar por similitud coseno, aprovechando la ventana larga para reducir la perdida de contexto en el chunking.
- Motor de preguntas y respuestas sobre corpus internos (RAG): codificar preguntas y pasajes de SQuAD/NQ-style para recuperar evidencia antes de pasarla a un LLM generativo; el modelo fue entrenado con esos mismos dominios.
- Deduplicacion de tickets de soporte: comparar embeddings de incidencias entrantes con el historico para agrupar casos equivalentes, usando el entrenamiento en Quora duplicate questions.
- Clustering de resenas o feedback de usuarios: agrupar opiniones por tematica con embeddings normalizados y metodos como k-means o HDBSCAN, apoyandose en la puntuacion MTEB-Clustering de 45,15 (la mejor de su serie).
- Reranking en pipelines de busqueda en dos etapas: recuperar candidatos con BM25 y reordenarlos con similitud coseno del modelo, dado su rendimiento en MTEB-Reranking (45,23).
- Clasificacion de textos por similitud a prototipos: usar embeddings como features en clasificadores ligeros (regresion logistica, SVM) para moderacion o enrutamiento de contenido, con MTEB-Classification de 71,92.
- Deteccion de parafrasis y similitud entre frases: comparar pares con la metrica de similitud integrada de sentence-transformers, con MTEB-STS de 79,48.

## Benchmarks y rendimiento

Resultados en el subconjunto ingles de 37 tareas de MTEB (eng, v2), comparados con modelos de la misma serie:

| Modelo | Arquitectura | Parametros | MTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-Qwen2.5-Bi-EN-0.5B (este) | Qwen2.5 | 494M | 57,19 | 44,18 | 79,48 | 71,92 | 45,23 | 45,15 |
| Sentence-InstructLM-Bi-EN-0.5B | Mistral | 518M | 57,73 | 46,11 | 80,01 | 73,19 | 45,71 | 43,62 |
| Sentence-Sarashina-Bi-EN-0.5B | Llama | 661M | 56,54 | 42,62 | 78,91 | 72,45 | 45,39 | 43,35 |
| Sentence-ModernBERT-EN-0.5B | ModernBERT | 677M | 53,66 | 40,32 | 76,04 | 67,31 | 42,93 | 41,69 |
| Sentence-Llama-Bi-EN-0.5B | Llama | 661M | 52,12 | 37,31 | 74,10 | 66,28 | 42,29 | 40,63 |
| Sentence-Mistral-Bi-EN-0.5B | Mistral | 518M | 52,70 | 38,44 | 75,04 | 66,60 | 42,53 | 40,87 |
| Sentence-Qwen2.5-Scratch-Bi-EN-0.5B | Qwen2.5 | 494M | 51,73 | 36,70 | 73,86 | 65,20 | 42,00 | 40,90 |

Cada puntuacion de familia promedia todos los datasets, splits y subconjuntos de la familia; MTEB-Avg es la media macro de las cinco familias.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en bfloat16 (494M parametros) y en torno a 0,5-0,6 GB en cuantizacion de 8 bits; no se publican cifras oficiales de cuantizacion, por lo que son estimaciones derivadas del tamano.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, L4 o RTX 4090 para cargas de alto throughput.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3060, RTX 4060 y superiores; tambien en CPU para lotes pequenos.
- Opciones de despliegue: sentence-transformers (recomendado, requiere >=4.1.0), text-embeddings-inference, transformers con accelerate y flash-attn>=2.7.3; no se menciona soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisitos de software: transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0, flash-attn>=2.7.3, con trust_remote_code=True.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | MTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-Qwen2.5-Bi-EN-0.5B | Qwen2.5 | 494M | 32.768 | 57,19 | MIT | Hugging Face |
| Sentence-InstructLM-Bi-EN-0.5B | Mistral | 518M | no disponible | 57,73 | MIT (serie MIREI) | Hugging Face |
| Sentence-Sarashina-Bi-EN-0.5B | Llama | 661M | no disponible | 56,54 | MIT (serie MIREI) | Hugging Face |
| Sentence-ModernBERT-EN-0.5B | ModernBERT | 677M | no disponible | 53,66 | MIT (serie MIREI) | Hugging Face |

Frente a alternativas mas establecidas del ecosistema de embeddings (por ejemplo, all-MiniLM-L6-v2 o bge-small-en), no se dispone de resultados comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgos heredados de los datos de entrenamiento (AllNLI, MS MARCO, Quora, NQ, SQuAD, TriviaQA), con posible infrarrepresentacion de dominios especializados o variedades no estandar del ingles.
- La recuperacion densa puede fallar en dominios muy alejados de los datos de entrenamiento (juridico, biomedico, codigo); se recomienda evaluar en el dominio objetivo antes de produccion.
- El contexto maximo es de 32.768 tokens, pero el mean pooling sobre secuencias muy largas puede diluir la senal semantica; conviene validar el chunking.
- Requiere trust_remote_code=True y flash-attn para el maximo rendimiento; sin flash-attention la inferencia es mas lenta y consume mas memoria.
- Licencia MIT: permite uso comercial, pero no se ofrece garantia ni soporte oficial; el modelo tiene pocas descargas (68) y 0 likes, lo que indica baja validacion por la comunidad.
- No se han publicado datos de cuantizacion oficiales; las estimaciones de VRAM son aproximadas.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B
- Checkpoint base: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Modelo comparable (InstructLM): https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B
- Modelo comparable (ModernBERT): https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B
- Modelo comparable (Sarashina): https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B
- Licencia MIT: https://opensource.org/license/mit/
