# ggufvault/all-MiniLM-L6-v2-GGUF

## Resumen

`ggufvault/all-MiniLM-L6-v2-GGUF` es una redistribución en formato GGUF del modelo de embeddings de frases `sentence-transformers/all-MiniLM-L6-v2`, cuantizado por el usuario ggufvault con llama.cpp. Se trata de un encoder BERT de tipo MiniLM con 22.565.376 parámetros (aproximadamente 23 M), ventana de contexto de 512 tokens y salida de vectores de 384 dimensiones, pensado para extraer representaciones densas de frases y documentos.

El modelo resuelve tareas de búsqueda semántica, similitud entre frases y recuperación de información, funcionando como pieza clave en pipelines de RAG tanto en local como en servidor. La versión original se entrenó con datasets como s2orc, MS MARCO, GooAQ, Yahoo Answers Topics, StackExchange y CodeSearchNet, y esta réplica mantiene la licencia Apache 2.0.

Su relevancia práctica reside en que, al estar en GGUF (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), puede ejecutarse con llama.cpp, Ollama, LM Studio o Jan sin GPU, ocupando archivos de entre 0,02 y 0,04 GB. Es una de las opciones más ligeras para vectorizar grandes corpus en entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertModel (MiniLM de 6 capas), encoder tipo transformer |
| Parametros totales | 22.565.376 (~23 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors/ONNX/OpenVINO disponibles en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un `BertModel` tipo MiniLM de 6 capas, derivado de `nreimers/MiniLM-L6-H384-uncased` y afinado por `sentence-transformers`. Produce embeddings de 384 dimensiones con normalización y pooling medio, lo que lo hace especialmente adecuado para métricas de similitud del coseno en tareas de RAG.

Según la model card, los datos de entrenamiento del modelo base incluyen los datasets s2orc, flax-sentence-embeddings/stackexchange_xml, ms_marco, gooaq, yahoo_answers_topics y code_search_net. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo fases de RLHF/DPO; el modelo base emplea una estrategia típica de entrenamiento contrastivo para frases.

La contribución de esta versión es la cuantización a GGUF mediante llama.cpp, con cuantizaciones K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y un master F16. La model card indica que estas cuantizaciones están ajustadas para similitud coseno en RAG. No se documentan innovaciones arquitectónicas adicionales propias de esta versión.

## Capacidades

- Extracción de características y embeddings de frases y documentos (pipeline `feature-extraction`).
- Cálculo de similitud semántica entre frases (pipeline `sentence-similarity`).
- Búsqueda semántica y recuperación de información en pipelines RAG.
- Recomendación por vectores: indexación, deduplicación y clustering de textos.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de pooling medio en llama-server (`--embeddings --pooling mean`).
- Capacidades textuales en inglés únicamente (`en`).
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso; es un encoder, no un modelo generativo.

## Casos de uso

- Motor de búsqueda semántica en RAG: el modelo vectoriza chunks de documentos y consultas en 384 dimensiones para recuperar los pasajes más relevantes de un corpus; su tamaño (~23 M) permite ejecutarlo en CPU y mantener el índice en memoria.
- Deduplicación de textos: calcular embeddings de un conjunto de registros y agruparlos por similitud coseno para eliminar duplicados en bases de conocimiento o catálogos.
- Clasificación y agrupación de incidencias de soporte: generar embeddings de tickets y aplicar clustering (k-means) para detectar temas recurrentes y enrutar consultas.
- Recomendación de contenido: indexar artículos o preguntas y devolver los más similares a una consulta del usuario usando la ventana de 512 tokens.
- Búsqueda de código: el modelo base se entrenó con CodeSearchNet, por lo que puede vectorizar fragmentos de código y consultas en inglés para recuperación semántica de fragmentos en repositorios.
- Evaluación de calidad de respuestas: medir similitud semántica entre la pregunta, la respuesta generada y las fuentes para detectar desviaciones en pipelines de QA.
- Filtrado previo en pipelines de clasificación: usar los embeddings como características de entrada para modelos ligeros de clasificación en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo más pequeño ocupa 0,02 GB y la model card recomienda ~0,6 GB mínimos (incluyendo cabecera y KV-cache) para todas las cuantizaciones.
- Tamaños de archivo: F16 = 0,04 GB; Q8_0 = 0,03 GB; Q6_K, Q5_K_M y Q4_K_M = 0,02 GB.
- GPU recomendadas: no se especifican marcas concretas; al ser un modelo de 23 M, cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, incluso iGPU) y funciona en CPU con AVX2/AVX512.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean`), Ollama, LM Studio, Jan, Open WebUI; el modelo base también soporta PyTorch, TensorFlow, Rust, ONNX y OpenVINO según los tags.
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda Q4_K_M (~4,85 bpw) como opción equilibrada para uso diario y Q8_0 como cuantización de máxima calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/all-MiniLM-L6-v2-GGUF | ~23 M | 512 tokens | 384 | Apache 2.0 | GGUF en Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | ~23 M | 512 tokens | 384 | Apache 2.0 | PyTorch/TF/ONNX/OpenVINO |
| nreimers/MiniLM-L6-H384-uncased | ~23 M | 512 tokens | 384 | Apache 2.0 (según modelo base) | Hugging Face |
| Otros modelos de embeddings (p. ej. MPNet, E5) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de embeddings no puede completarse con datos verificados de la información proporcionada; los tres modelos de la tabla comparten la misma familia MiniLM y solo difieren en el formato y la cuantización.

## Limitaciones y advertencias

- Sesgos: no se documentan en la información disponible, pero el modelo base se entrenó con datasets web y de foros en inglés, lo que puede introducir sesgos propios de esos datos.
- Alucinación: no aplica de forma directa porque es un encoder que no genera texto; el riesgo se traslada a los sistemas posteriores que usan los embeddings.
- Idioma: solo soporta inglés; los textos en castellano u otros idiomas tendrán una calidad de representación degradada.
- Contexto limitado a 512 tokens: documentos más largos deben trocearse antes de vectorizar.
- Cuantizaciones: aunque la model card indica calidad cercana al original para Q8_0 y Q6_K, no se publican comparativas numéricas de degradación; conviene validar la cuantización elegida sobre el corpus propio.
- Licencia Apache 2.0: permite uso comercial siempre que se respeten las condiciones de atribución y avisos de la licencia.
- Dependencia de un redistribuidor externo (ggufvault): los archivos están cuantizados por tercera parte y no por el autor original; conviene verificar la integridad de los archivos frente al modelo base.
- No es un modelo generativo: no debe usarse para completar texto, responder preguntas ni ejecutar tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Linaje upstream: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
