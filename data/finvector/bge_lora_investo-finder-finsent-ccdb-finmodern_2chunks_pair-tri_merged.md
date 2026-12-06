# finvector/bge_lora_investo-finder-finsent-ccdb-finmodern_2chunks_pair-tri_merged

## Resumen

Este repositorio contiene un modelo de embeddings de frases derivado de BGE-M3, publicado por el usuario finvector bajo el identificador `bge_lora_investo-finder-finsent-ccdb-finmodern_2chunks_pair-tri_merged`. Se trata de un ajuste fino mediante LoRA (posteriormente fusionado, de ahí el sufijo "merged") sobre la arquitectura XLM-RoBERTa-large que emplea BGE-M3, orientado a tareas de similitud semántica y recuperación de información en el dominio financiero (el nombre sugiere un caso de uso de "finder" de sentimiento financiero sobre datos CCDB y FinModern, con troceado en dos fragmentos y emparejamiento triple).

El modelo base, BGE-M3, es un embedding multilingual desarrollado por BAAI que destaca por su triple funcionalidad: recuperación densa, multi-vector (estilo ColBERT) y dispersa (estilo BM25), además de soportar más de 100 idiomas y secuencias de hasta 8192 tokens. Este ajuste concreto hereda esas capacidades arquitectónicas (dimensión de embedding de 1024, contexto de 8192 tokens) pero incorpora una especialización de dominio mediante el entrenamiento LoRA fusionado.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de nicho, sin descargas ni interacciones en el momento de la consulta, pensado para pipelines de recuperación aumentada (RAG) en el sector financiero. No debe confundirse con el modelo oficial BAAI/bge-m3, cuyos resultados de benchmarks sí están ampliamente documentados; los de este ajuste concreto no lo están.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large, base de BGE-M3) con ajuste LoRA fusionado |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (heredado de BGE-M3) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible vía herramientas estándar, no documentada por el autor) |
| Idiomas soportados | no disponible en la model card de este ajuste; el modelo base BGE-M3 soporta más de 100 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de BGE-M3, que a su vez extiende XLM-RoBERTa-large a una longitud máxima de secuencia de 8192 tokens mediante preentrenamiento con RetroMAE. Sobre esa base, BGE-M3 aplica un ajuste fino unificado que produce simultáneamente representaciones densas (un vector de 1024 dimensiones por texto), multi-vector (una representación por token, estilo ColBERT) y dispersas (pesos léxicos por token, comparables a BM25). Este repositorio concreto parte de ese modelo y aplica un ajuste LoRA sobre un conjunto de datos financiero no detallado en la model card, cuyos pesos se han fusionado posteriormente en el checkpoint final.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de alineación adicionales (RLHF/DPO no aplican habitualmente a modelos de embedding). El nombre del repositorio sugiere el uso de datos de dominio financiero ("investo-finder-finsent", "ccdb", "finmodern") con una estrategia de pares y troceado en dos fragmentos ("2chunks_pair-tri"), pero no se aportan métricas ni detalles del proceso. La model card incluida es la genérica de BGE-M3, no una descripción específica de este ajuste.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para similitud semántica y recuperación.
- Recuperación multi-vector (representación por token) heredada de la arquitectura BGE-M3, útil para re-ranking fino.
- Recuperación dispersa (pesos léxicos por token) que permite combinar búsqueda semántica y léxica en un solo modelo.
- Procesamiento de secuencias largas de hasta 8192 tokens, adecuado para documentos extensos.
- Capacidad multilingüe potencial heredada del modelo base (más de 100 idiomas), aunque no verificada en este ajuste.
- Especialización de dominio financiero mediante el ajuste LoRA fusionado (sin métricas públicas que lo cuantifiquen).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embedding, no generativo.

## Casos de uso

- Búsqueda semántica en corpus financiero: indexar informes, notas de prensa y filings con embeddings densos de 1024 dimensiones y recuperar pasajes relevantes ante consultas de analistas, aprovechando la especialización del ajuste.
- Recuperación híbrida en pipelines RAG: combinar la señal densa y la dispersa del modelo para mejorar el recall en dominios con jerga técnica financiera, donde la coincidencia léxica (BM25) complementa la semántica.
- Clasificación de sentimiento financiero por similitud: comparar embeddings de fragmentos de texto con prototipos de sentimiento positivo, negativo y neutro para etiquetar noticias o comentarios de mercado.
- Deduplicación y agrupación de documentos: agrupar fragmentos de informes financieros casi idénticos mediante similitud coseno sobre los embeddings generados.
- Motor de recomendación de contenido financiero: emparejar el perfil de un usuario (representado como embedding) con artículos o informes afines.
- Re-ranking de resultados de búsqueda: usar las representaciones multi-vector para refinar el orden de los candidatos recuperados por un sistema de primera fase.
- Análisis de similitud entre pares de fragmentos ("pair") en tareas de emparejamiento pregunta-respuesta sobre documentación financiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluida corresponde al modelo base BGE-M3 y no aporta métricas específicas de este ajuste LoRA fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB (567 millones de parámetros × 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB.
- VRAM estimada en int8: aproximadamente 0,6 GB.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequeños.
- GPU recomendadas para producción con alto throughput: A10G, L4, A100 o H100, con atención de longitud completa a 8192 tokens que incrementa el consumo de memoria por lote.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` presente), vLLM con soporte de embeddings, o exportación a ONNX.
- Latencia y throughput: no disponibles; dependerán del hardware y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finvector/bge_lora_investo-finder-finsent-ccdb-finmodern_2chunks_pair-tri_merged | 567 M | 8192 | 1024 | MIT | Hugging Face (0 descargas) |
| BAAI/bge-m3 | 567 M | 8192 | 1024 | MIT | Hugging Face (ampliamente usado) |
| BAAI/bge-large-en-v1.5 | 335 M | 512 | 1024 | MIT | Hugging Face |
| intfloat/multilingual-e5-large | 560 M | 512 | 1024 | MIT | Hugging Face |

El ajuste de finvector comparte arquitectura y tamaño con BAAI/bge-m3, del que deriva; su diferencia es la especialización de dominio financiero, sin métricas públicas que la respalden. Frente a bge-large-en-v1.5 y multilingual-e5-large, ofrece mayor contexto (8192 frente a 512 tokens) a costa de un tamaño ligeramente superior. No se dispone de datos de rendimiento comparativo para este ajuste concreto.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación de este ajuste; su rendimiento real en tareas financieras es desconocido y no está validado públicamente.
- El repositorio no registra descargas ni interacciones, lo que dificulta inferir su adopción o fiabilidad en producción.
- La model card es la genérica de BGE-M3 y no documenta el dataset de ajuste, la estrategia de entrenamiento ni los hiperparámetros del LoRA fusionado.
- Al ser un modelo de embedding, no genera texto: no puede emplearse para tareas generativas ni de razonamiento.
- Riesgo de sesgo heredado del corpus de preentrenamiento de XLM-RoBERTa y de los datos financieros empleados, no auditado.
- La especialización en un dominio concreto (financiero) puede degradar el rendimiento en dominios generales respecto al modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento originales, no documentadas.
- La longitud de contexto de 8192 tokens incrementa el coste computacional en atención cuadrática; para documentos muy largos conviene trocear.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finvector/bge_lora_investo-finder-finsent-ccdb-finmodern_2chunks_pair-tri_merged
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Paper BGE-M3: https://arxiv.org/pdf/2402.03216.pdf
- Código BGE-M3: https://github.com/FlagOpen/FlagEmbedding/tree/master/FlagEmbedding/BGE_M3
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Dataset MLDR: https://huggingface.co/datasets/Shitao/MLDR
- Dataset bge-m3-data: https://huggingface.co/datasets/Shitao/bge-m3-data
- Ejemplo de recuperación híbrida en Vespa: https://github.com/vespa-engine/pyvespa/blob/master/docs/sphinx/source/examples/mother-of-all-embedding-models-cloud.ipynb
- Ejemplo de recuperación híbrida en Milvus: https://github.com/milvus-io/pymilvus/blob/master/examples/hello_hybrid_sparse_dense.py
- Paper DPR: https://arxiv.org/abs/2004.04906
