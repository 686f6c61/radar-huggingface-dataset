# ggufvault/all-MiniLM-L6-v2-GGUF

## Resumen

`ggufvault/all-MiniLM-L6-v2-GGUF` es una reedición en formato GGUF del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, publicada por el usuario ggufvault el 13 de diciembre de 2026. No es un modelo nuevo: reproduce el encoder BERT de 22,56 millones de parámetros (versión MiniLM-L6-H384-uncased) en cinco niveles de precisión (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) para poder ejecutarlo con llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El problema que resuelve es de despliegue: el modelo original se distribuye en safetensors para la librería `sentence-transformers`, mientras que esta variante ofrece pesos GGUF listos para un servidor de embeddings local con pooling por media, útil en canalizaciones de RAG y búsqueda semántica donde no se quiere depender de un runtime de PyTorch ni de APIs externas.

Es relevante por su tamaño minúsculo (el repositorio completo ocupa 0,1 GB y el fichero Q4_K_M apenas 0,02 GB) y su licencia Apache 2.0, que permite uso comercial sin restricciones reseñables. Se trata de un encoder de 512 tokens de contexto, solo entrenado para inglés, que genera vectores de 384 dimensiones; no es un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (MiniLM-L6-H384-uncased), transformer de 6 capas y dimensión oculta 384 |
| Parametros totales | 22.565.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio base en safetensors/PyTorch; el modelo original tambien dispone de ONNX, TensorFlow, Rust y OpenVINO) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer tipo BERT con 6 capas, 384 dimensiones de representación y atención bidireccional, derivado de `nreimers/MiniLM-L6-H384-uncased` mediante destilación de conocimiento. El modelo produce un vector de 384 dimensiones por secuencia; las cabezas de pooling no forman parte del GGUF y deben configurarse en el runtime (la model card indica `--pooling mean`). La cuantización es directa a GGUF mediante las rutinas de llama.cpp, con los cinco niveles en precisión K-quant o flotante de 16 bits; no se mencionan calibraciones adicionales ni fine-tuning posterior por parte de ggufvault.

El entrenamiento original de all-MiniLM-L6-v2 se realizó sobre más de mil millones de pares de frases, con conjuntos como `s2orc`, `flax-sentence-embeddings/stackexchange_xml`, `ms_marco`, `gooaq`, `yahoo_answers_topics` y `code_search_net`, según los metadatos declarados. La model card de esta reedición no documenta el número exacto de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO, algo esperable al tratarse de un modelo destilado de embeddings. No se indica ninguna innovación técnica específica de la cuantización más allá del propio formato GGUF y de las recomendaciones de pooling.

## Capacidades

- Generación de embeddings de frases y párrafos con clipping a 512 tokens; salida de 384 dimensiones.
- Similitud semántica coseno entre textos, base para búsqueda vectorial y recuperación de documentos.
- Extracción de características (`pipeline: feature-extraction`) para clasificación posterior con un clasificador ligero.
- Clustering y deduplicación de textos mediante agrupación de vectores.
- Entrenamiento con pares de recuperación (`ms_marco`, `gooaq`), lo que favorece el uso en RAG.
- Ejecución en llama.cpp, Ollama, LM Studio, Jan y Open WebUI vía ficheros GGUF.
- No dispone de generación de texto, tool calling, modo de razonamiento, capacidad multimodal ni agentes multi-paso; es un encoder, no un decoder.

## Casos de uso

- Búsqueda semántica en una base documental: servir los embeddings locales con `llama-server --embeddings --pooling mean` y almacenar los vectores resultantes en una base vectorial como FAISS o pgvector para recuperar fragmentos relevantes.
- Canalización RAG autocontenida: indexar documentación técnica con las variantes GGUF y consultar desde una API interna sin depender de PyTorch ni de servicios en la nube.
- Motor de embeddings dentro de un contenedor Ollama: usar `ollama run hf.co/ggufvault/all-MiniLM-L6-v2-GGUF:Q4_K_M` para alimentar una aplicación de preguntas y respuestas sobre normativa o manuales.
- Clasificación y deduplicación de tickets o correos: agrupar mensajes por similitud semántica y enrutarlos a departamentos o detectar duplicados antes de crear incidencias.
- Recuperación sobre código: el modelo se entrenó con `code_search_net`, por lo que puede indexar docstrings y fragmentos de código para un buscador interno de librerías.
- Evaluación rápida de calidad de prompts y datasets: generar embeddings de pares de frases para medir similitud y detectar pares mal etiquetados.
- Despliegue en entornos con recursos mínimos: aprovecha el peso de 0,02 GB en Q4_K_M para servidores sin GPU y CPU AVX2, reduciendo coste operativo frente a un encoder de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta reedición no incluye métricas de MTEB, Spearman de similitud ni comparaciones numéricas frente a otros modelos; solo describe los ficheros y su tamaño.

## Requisitos de hardware

- VRAM estimada: la model card indica aproximadamente 0,6 GB de RAM o VRAM mínima para cualquiera de las cinco cuantizaciones (F16 a Q4_K_M), incluyendo el espacio de trabajo del runtime.
- GPU recomendadas: cualquier GPU con 1 GB de VRAM o más es suficiente; el modelo cabe en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090 o incluso en Apple Silicon con Metal. Para lotes grandes (cientos de secuencias) la utilidad de una GPU de mayor capacidad viene determinada por el ancho de banda de memoria, no por el peso del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU discrete de los últimos diez años, y también en CPU con AVX2 o AVX512.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean -ngl 99`), Ollama (`ollama run hf.co/ggufvault/all-MiniLM-L6-v2-GGUF:Q4_K_M`), LM Studio, Jan y Open WebUI. El modelo original está disponible además en PyTorch, TensorFlow, Rust, ONNX y OpenVINO.
- Latencia y throughput estimados: no se han publicado cifras de latencia ni de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| ggufvault/all-MiniLM-L6-v2-GGUF (esta ficha) | 22,6 M | 512 | 384 (deducido del linaje L6-H384) | Ingles | Apache 2.0 | GGUF |
| sentence-transformers/all-MiniLM-L6-v2 | 22,6 M | 512 | 384 | Ingles | Apache 2.0 | PyTorch, ONNX, TF, Rust, OpenVINO |
| sentence-transformers/all-mpnet-base-v2 | 109 M | 384 | 768 | Ingles | Apache 2.0 | PyTorch |
| BAAI/bge-small-en-v1.5 | 33,4 M | 512 | 384 | Ingles | MIT | PyTorch, ONNX |

La comparativa se apoya en información pública de los modelos referidos; la model card de esta ficha no aporta métricas propias. En cuanto a rendimiento, no hay datos publicados para esta reedición GGUF, por lo que no se puede afirmar una equivalencia cuantificada frente a estos modelos.

## Limitaciones y advertencias

- Solo inglés: el modelo original se entrenó y evaluó en inglés, por lo que su rendimiento semántico en castellano u otros idiomas será sensiblemente inferior.
- Límite de 512 tokens: los textos largos se truncan; para documentos extensos hay que fragmentar o usar un modelo de mayor contexto.
- No es generativo: no produce respuestas, no admite herramientas ni razonamiento de varios pasos. Cualquier caso de uso con generación necesita un LLM adicional.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en similitud coseno cuando los textos son muy cortos o comparten vocabulario sin significado común.
- La cuantización introduce deriva en los vectores; la model card recomienda Q8_0 o Q6_K para máxima fidelidad y Q4_K_M como equilibrio, pero no se publican diferencias numéricas de similitud.
- Las etiquetas del repositorio incluyen el sufijo `endpoints_compatible`, lo que sugiere compatibilidad con la inferencia gestionada de Hugging Face; conviene verificar que el endpoint trate correctamente el modelo como encoder con pooling por media.
- La licencia Apache 2.0 del modelo no cubre las restricciones de los datasets de origen si se redistribuye el modelo entrenado; para producción conviene revisar las condiciones de los conjuntos declarados (`ms_marco`, `yahoo_answers_topics`, `stackexchange_xml`, etc.).
- Sesgos de dominio y de género típicos de un modelo entrenado con foros, buscadores y código; no se han publicado análisis de sesgo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Linaje upstream (MiniLM-L6-H384-uncased): https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q4_K_M.gguf
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
