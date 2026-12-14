# alphaedge-ai/multilingual-e5-large-instruct-bak-16384

## Resumen

`multilingual-e5-large-instruct-bak-16384` es una versión recortada (trimmed) del modelo de embeddings `intfloat/multilingual-e5-large-instruct`, especializada para el idioma bashkir (código ISO `ba`). El autor del derivado es `alphaedge-ai`, mientras que el modelo original procede de Microsoft Research. El problema que resuelve es el sobredimensionamiento del vocabulario multilingüe original: se reduce de 250.037 a 16.384 tokens, lo que recorta el modelo un 42,73 % en parámetros (de 559.890.432 a 320.665.600) y deja el repositorio en unos 0,6 GB.

La arquitectura subyacente es XLM-RoBERTa (encoder transformer), tal como hereda del modelo base E5, y el modelo se distribuye como sentence-transformers para tareas de similitud semántica y recuperación. La ventana de contexto efectiva del base es de 512 tokens; no se documenta una ampliación en esta variante pese al sufijo `16384` del nombre, que hace referencia al tamaño del vocabulario, no al contexto.

Es relevante para quien necesite desplegar búsqueda semántica o RAG en bashkir con un footprint de memoria notablemente menor que el E5 large completo, a costa de perder cobertura en el resto de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), derivado de intfloat/multilingual-e5-large-instruct |
| Parametros totales | 320.665.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base E5 soporta 512 tokens) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (se puede convertir a GGUF/ONNX por herramientas externas) |
| Idiomas soportados | bashkir (`ba`) como idioma objetivo del recorte; cobertura residual de otros idiomas muy mermada |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa heredado de `multilingual-e5-large-instruct`, que a su vez se entrena con pares de texto y objetivos de contraste para producir embeddings densos utilizables en similitud semántica y recuperación. La innovación de esta variante no está en el entrenamiento sino en el recorte de vocabulario: se minaron 179.964 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original son relevantes para bashkir y eliminar el resto, reduciendo el vocabulario un 93,44 %. El modelo resultante conserva los pesos del encoder salvo la capa de embeddings, que se reconstruye con el vocabulario reducido.

No se documenta en la model card ningún proceso adicional de RLHF, DPO ni fine-tuning específico sobre bashkir: el recorte se aplica sobre el modelo ya entrenado. El modelo base E5 incorpora instrucciones en el prompt (de ahí el sufijo `-instruct`) y distingue entre `encode_query` y `encode_document`, algo que se mantiene en esta variante.

## Capacidades

- Generación de embeddings densos para similitud semántica y ranking de documentos en bashkir.
- Recuperación de información (retrieval) bilingüe limitada: consulta y documento pueden estar en bashkir, pero la cobertura en otros idiomas es marginal.
- Codificación separada de consultas y documentos mediante `encode_query` / `encode_document`.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face (tag `endpoints_compatible`).
- Integración directa con `sentence-transformers` y ecosistemas de búsqueda vectorial (FAISS, Qdrant, Milvus, pgvector).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en bashkir: indexar un corpus de documentos en bashkir y recuperar los pasajes más relevantes para una consulta, aprovechando el vocabulario recortado para reducir el índice y la RAM necesaria.
- RAG ligero sobre documentación en bashkir: usar el modelo como retriever en un pipeline RAG donde el generador sea otro modelo; el bajo footprint (0,6 GB) permite ejecutarlo junto al generador en la misma GPU.
- Deduplicación de contenidos en bashkir: calcular similitudes entre pares de textos para eliminar duplicados en un corpus, con un coste de cómputo inferior al E5 large completo.
- Clasificación por similitud zero-shot: comparar embeddings de textos con embeddings de etiquetas descriptivas para categorizar contenido sin entrenamiento adicional.
- Moderación o filtrado temático: detectar si un texto en bashkir se aproxima a una lista de temas prohibidos mediante similitud coseno con prototipos.
- Despliegue en entornos con recursos limitados: servir un endpoint de embeddings en una GPU consumer (por ejemplo, RTX 3060) o incluso en CPU, dado el tamaño reducido del repositorio.
- Búsqueda multilingüe residual: si el corpus mezcla bashkir con ruso (lengua de contacto habitual), el modelo puede mantener cierta capacidad, aunque la model card advierte que el rendimiento en otros idiomas puede degradarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,3 GB (320 M parámetros × 4 bytes); en FP16/BF16, unos 0,65 GB.
- VRAM estimada en INT8: aproximadamente 0,35 GB; en INT4, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, T4, L4 son suficientes. A100/H100 no son necesarias salvo para altísimo throughput por lotes.
- Cabe holgadamente en GPU consumer e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` (referencia), `text-embeddings-inference` (soportado por tag), ONNX Runtime, y exportación a GGUF para `llama.cpp`/`Ollama` mediante conversión externa (no oficial).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 320 M parámetros, se espera un throughput alto por lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-large-instruct-bak-16384 | 320.665.600 | no disponible (base: 512) | bashkir (objetivo) | MIT | Hugging Face |
| intfloat/multilingual-e5-large-instruct | 559.890.432 | 512 | multilingüe (~100 idiomas) | MIT | Hugging Face |
| intfloat/multilingual-e5-base | ~278 M | 512 | multilingüe | MIT | Hugging Face |
| BAAI/bge-m3 | ~568 M | 8192 | multilingüe | MIT | Hugging Face |

Frente al E5 large original, esta variante reduce parámetros un 42,73 % pero pierde cobertura multilingüe; frente a `bge-m3`, ofrece menor contexto y menor alcance idiomático. No se dispone de métricas comparativas publicadas para esta variante.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no usados en bashkir: el rendimiento en otros idiomas puede degradarse notablemente, según advierte la propia model card.
- El sufijo `16384` del nombre alude al tamaño del vocabulario, no a la longitud de contexto; no debe interpretarse como una ventana de 16.384 tokens.
- Riesgo de alucinación no aplica en sentido generativo (es un encoder), pero sí de recuperaciones irrelevantes si el corpus mezcla idiomas no cubiertos.
- Sesgos: hereda los sesgos del corpus FineWeb-2 usado para el minado de tokens y del modelo base E5; no se documenta auditoría de sesgos.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- Solo 23 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado; no hay evidencia comunitaria de calidad.
- No es un modelo generativo: no sirve para chat, tool calling ni agentes.
- El tag de idioma `ba` restringe la expectativa de uso; para producción multilingüe se recomienda el E5 large original o `bge-m3`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-large-instruct-bak-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
- Repositorio de sentence-transformers: https://github.com/UKPLab/sentence-transformers
