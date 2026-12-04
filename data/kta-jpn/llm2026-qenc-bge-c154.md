# Kta-jpn/llm2026-qenc-bge-c154

## Resumen

llm2026-qenc-bge-c154 es un modelo de recuperacion de informacion (retrieval) derivado de BAAI/bge-m3, publicado por el usuario Kta-jpn. No es un modelo generativo: se trata de la torre de consulta (query tower) de un sistema bi-encoder entrenado con objetivos InfoNCE sobre un indice congelado. Su funcion es convertir consultas en embeddings densos que se comparan, mediante similitud coseno o producto escalar, contra embeddings de documentos precalculados.

El modelo parte de la revision 5617a9f61b028005a4858fdac845db406aefb181 de BGE-M3 y se distribuye como pesos fusionados autonomos (sin `adapter_config.json`), lo que implica que la arquitectura es identica a la del modelo base XLM-RoBERTa de 567,75 millones de parametros. El sufijo C154 sugiere una variante o checkpoint concreto dentro de una competicion de pipelines de recuperacion, con datos de entrenamiento mayoritariamente japoneses.

Su relevancia es acotada pero clara: sirve como componente de busqueda semantica en sistemas RAG o motores de recuperacion sobre corpus japoneses, y su licencia CC BY-SA 4.0 permite reutilizacion con atribucion y compartir-al-igual. Con 33 descargas y cero likes, es un artefacto de investigacion mas que un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer bi-direccional), heredada de BAAI/bge-m3 |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BGE-M3 soporta hasta 8192 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF ni ONNX publicados) |
| Idiomas soportados | no disponibles oficialmente; los datos de entrenamiento son predominantemente japoneses con presencia de TyDi QA multilingue |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (pesos fusionados, repo de 1,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de BGE-M3: un encoder XLM-RoBERTa con pooling sobre el token [CLS] y normalizacion L2 de los embeddings resultantes. El modelo se distribuye como pesos fusionados autonomos, sin configuracion de adaptador LoRA, por lo que la inferencia es la de un transformer encoder estandar de 567,75 millones de parametros.

El entrenamiento sigue un esquema de InfoNCE con indice congelado (frozen-index), es decir, la torre de documentos permanece fija y solo se optimiza la torre de consulta. Los datos provienen de fuentes japonesas y multilingues: NIILC QA, auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos distribuidos de Wikipedia japonesa, ademas de datos sinteticos generados con Qwen/Qwen3.5-0.8B. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (en un bi-encoder de retrieval no serian el mecanismo habitual). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings densos de consulta para recuperacion semantica (dense retrieval).
- Busqueda en corpus japoneses: el entrenamiento esta orientado a QA y Wikipedia en japones.
- Cobertura multilingue parcial heredada de XLM-RoBERTa y de TyDi QA, sin garantias documentadas.
- Alineacion con la torre de documentos de BGE-M3, lo que permite reutilizar indices precalculados con ese modelo.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo causal.
- No dispone de modo thinking, vision ni audio.
- No se documentan capacidades de reranking ni de recuperacion multi-vector (sparse o ColBERT) para este checkpoint concreto.

## Casos de uso

- Busqueda semantica en documentacion tecnica japonesa: se indexan los documentos con la torre de documentos de BGE-M3 y se codifican las consultas con este modelo para recuperar los fragmentos mas relevantes por similitud coseno.
- Componente de recuperacion en pipelines RAG sobre Wikipedia japonesa: el modelo genera el embedding de la pregunta del usuario y el sistema recupera los pasajes antes de pasarlos a un LLM generativo.
- Atencion al cliente en japones: permite enrutar consultas de usuarios hacia articulos de ayuda o FAQ previamente indexados, reduciendo la dependencia de coincidencia lexica exacta.
- Duplicados y near-duplicates en corpus japoneses: comparando embeddings de pares de documentos se detectan contenidos casi identicos para deduplicacion de datasets.
- Evaluacion de sistemas de retrieval: sirve como baseline de query tower en experimentos academicos o competiciones, dado su origen en un pipeline de competicion (C154).
- Clasificacion y clustering no supervisado de textos japoneses: los embeddings de [CLS] pueden alimentar un k-NN o un algoritmo de clustering para agrupar documentos por tematica.
- Filtrado previo en motores de busqueda hibridos: combinado con BM25, aporta el canal denso para consultas parafraseadas o con vocabulario distinto al del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo de pesos, mas activaciones y buffers; en la practica, 3-4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,2 GB de pesos; 2-3 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L4 para alto throughput por lotes; RTX 4090, RTX 3090 o RTX 4060 Ti para desarrollo.
- Cabe en GPU de consumo: si, en cualquier tarjeta moderna con 4 GB o mas (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: Hugging Face `transformers` con `AutoModel`, `sentence-transformers` (si se envuelve como SentenceTransformer), Text Embeddings Inference (TEI) para servir embeddings, o exportacion manual a ONNX. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no son opciones directas sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; en un encoder de 568 M parametros en fp16 sobre una L4 se puede esperar un throughput del orden de cientos a miles de consultas por segundo con batching, pero no hay medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm2026-qenc-bge-c154 | 567,75 M | no disponible | Query tower bi-encoder | CC BY-SA 4.0 | Hugging Face (33 descargas) |
| BAAI/bge-m3 | 567,75 M | 8192 tokens | Bi-encoder multilingue (denso, sparse y multi-vector) | MIT | Hugging Face, ampliamente adoptado |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | Bi-encoder multilingue | MIT | Hugging Face |
| cl-nagoya/ruri-base | 111 M | 512 tokens | Bi-encoder japones | Apache-2.0 | Hugging Face |

Frente a BGE-M3 original, este checkpoint pierde las cabeceras sparse y multi-vector y la documentacion de contexto, pero puede ofrecer mejor alineacion con un indice concreto entrenado en un pipeline especifico. Frente a ruri-base, especializado en japones con menos parametros, la comparacion de rendimiento no puede establecerse sin benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo embeddings. Usarlo como LLM seria un error de uso.
- Sesgos conocidos: no documentados, pero el entrenamiento esta dominado por datos japoneses de QA y Wikipedia, lo que puede degradar el rendimiento en otros idiomas o dominios especializados.
- Riesgo de alucinacion: no aplica directamente al no generar texto, pero un retrieval deficiente puede inducir alucinaciones en el LLM que consuma los pasajes recuperados.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva no esta confirmada para este checkpoint y los idiomas soportados no estan declarados oficialmente.
- Restricciones de licencia: CC BY-SA 4.0 obliga a atribucion y a compartir las obras derivadas bajo la misma licencia; esto puede ser incompatible con productos propietarios que no quieran liberar sus adaptaciones.
- Caveat de produccion: con 33 descargas y sin benchmarks ni model card detallada, no hay evidencia de calidad; conviene evaluarlo contra BGE-M3 original en el corpus concreto antes de desplegarlo.
- El modelo base BGE-M3 se publica bajo MIT, pero este derivado cambia a CC BY-SA 4.0, lo que anade obligaciones de copyleft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kta-jpn/llm2026-qenc-bge-c154
- Modelo base BGE-M3: https://huggingface.co/BAAI/bge-m3
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset de competicion: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Modelo generador de datos sinteticos: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
