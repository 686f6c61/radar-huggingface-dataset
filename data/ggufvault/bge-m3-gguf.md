# ggufvault/bge-m3-GGUF

## Resumen

bge-m3-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings BAAI/bge-m3, publicada por el usuario ggufvault. Se trata de un modelo de extracción de características (feature-extraction) basado en la arquitectura XLMRobertaModel, con 566.703.104 parámetros en pesos completos, pensado para generar representaciones vectoriales de texto destinadas a tareas de similitud semántica y recuperación de información.

El modelo original BAAI/bge-m3 es conocido en el ecosistema RAG por su capacidad multilingüe y multi-funcionalidad (dense, sparse y multi-vector retrieval), aunque esta ficha se centra en la versión GGUF, que conserva la arquitectura y el contexto máximo de 8.194 tokens del modelo base. La cuantización permite ejecutar el modelo en hardware consumer mediante llama.cpp, Ollama, LM Studio o Jan, con tamaños de archivo que van de 0,50 GB (Q4_K_M) a 0,92 GB (F16).

Su relevancia actual radica en que facilita el despliegue local de un modelo de embeddings de calidad probada para pipelines RAG, búsqueda semántica y clustering de documentos, sin necesidad de GPU de datacenter. La licencia MIT del modelo base se mantiene en esta redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaModel (xlm-roberta) |
| Parametros totales | 566.703.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.194 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible (el modelo base BAAI/bge-m3 es multilingue, pero la model card de esta cuantizacion no detalla la lista) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien se mencionan pytorch y onnx en los tags del repo) |

## Arquitectura y entrenamiento

La arquitectura es XLMRobertaModel, un transformer encoder derivado de XLM-RoBERTa, utilizado aquí como modelo de extracción de características y similitud de frases. El modelo base BAAI/bge-m3 fue entrenado por el Beijing Academy of Artificial Intelligence (BAAI) para producir embeddings densos, dispersos y multi-vector, lo que lo hace adecuado para recuperación híbrida. Esta versión GGUF no ha sido reentrenada: es una cuantización directa de los pesos del modelo base mediante llama.cpp.

La model card indica que la cuantización se realizó con precisión directa (F16, Q8_0, Q6_K) y con cuantizaciones K-quant (Q5_K_M, Q4_K_M) ajustadas para similitud coseno en RAG. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base dentro de la información disponible. Tampoco se documentan innovaciones técnicas específicas de esta cuantización más allá del uso de llama.cpp como motor de cuantización y de la recomendación de pooling mean para generar embeddings.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda vectorial.
- Extracción de características (feature-extraction) y similitud de frases (sentence-similarity).
- Soporte de recuperación densa, dispersa y multi-vector heredado del modelo base BAAI/bge-m3 (según los tags del repositorio).
- Compatibilidad con pipelines RAG y bases de datos vectoriales.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con text-embeddings-inference y sentence-transformers (según tags).
- Capacidades multilingües del modelo base, aunque la lista exacta de idiomas no está disponible en esta ficha.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Búsqueda semántica en documentación interna: el modelo genera embeddings de 8.194 tokens de contexto máximo, lo que permite indexar fragmentos largos de documentación técnica y recuperar pasajes relevantes mediante similitud coseno en una base vectorial.
- Pipelines RAG para atención al cliente: se usa para vectorizar base de conocimiento y consultas de usuarios, recuperando los fragmentos más relevantes antes de pasarlos a un LLM generador; su tamaño reducido (0,50 GB en Q4_K_M) permite ejecutarlo en la misma máquina que el generador.
- Clustering y deduplicación de documentos: al producir embeddings de calidad, se pueden agrupar noticias, tickets o correos similares para detectar duplicados o categorizar automáticamente sin entrenamiento adicional.
- Motor de recomendación de contenido: se vectorizan artículos o productos y se calcula la similitud entre el historial del usuario y el catálogo para sugerir elementos afines.
- Evaluación de similitud entre textos legales o contractuales: comparación de cláusulas y detección de documentos casi idénticos en flujos de revisión documental.
- Indexación multilingüe: gracias a la base XLM-RoBERTa, se pueden generar embeddings de textos en varios idiomas y comparar entre ellos, útil para bases de conocimiento globales.
- Clasificación zero-shot mediante prototipos: se calculan embeddings de etiquetas y de textos para asignar categorías por proximidad, sin necesidad de un clasificador entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `eval-results` y hace referencia a una tabla comparativa de cuantizaciones (tamaño de archivo y VRAM mínima), pero no incluye métricas de calidad como MMLU, MTEB o precisión de recuperación.

## Requisitos de hardware

- VRAM/RAM mínima estimada según cuantización: F16 ~1,5 GB; Q8_0 ~1,2 GB; Q6_K ~1,2 GB; Q5_K_M ~1,1 GB; Q4_K_M ~1,1 GB (según la tabla de la model card).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M; para F16 se recomienda al menos 2 GB libres. No se especifican modelos de datacenter (A100, H100) porque el modelo es pequeño y no los requiere.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 2 GB o más de VRAM; también funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean`), Ollama (`ollama run hf.co/ggufvault/bge-m3-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI, text-embeddings-inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/bge-m3-GGUF (este) | 566,7 M | 8.194 | MIT | GGUF | Cuantización de BAAI/bge-m3 para llama.cpp |
| BAAI/bge-m3 (base) | 566,7 M | 8.194 | MIT | safetensors / pytorch | Modelo original, requiere sentence-transformers o TEI |
| BAAI/bge-large-en-v1.5 | ~335 M | 512 | MIT | safetensors | Solo inglés, contexto corto |
| intfloat/multilingual-e5-large | ~560 M | 512 | MIT | safetensors | Multilingüe, contexto más limitado |

No se dispone de datos de rendimiento comparativo (MTEB, precisión de recuperación) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo embeddings; no debe usarse para chat, razonamiento ni generación de código.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los resultados de recuperación dependen de la calidad del índice y pueden devolver fragmentos poco relevantes si el corpus está mal segmentado.
- Limitación de contexto: 8.194 tokens; textos más largos deben dividirse en fragmentos, lo que puede perder contexto entre fragmentos.
- Idiomas: la model card de esta cuantización no detalla la lista de idiomas soportados; aunque el modelo base es multilingüe, conviene verificar el rendimiento en el idioma concreto antes de producción.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no obstante, el modelo base BAAI/bge-m3 también es MIT, por lo que no hay restricciones adicionales conocidas.
- Caveat de producción: las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto a F16; para aplicaciones sensibles a la calidad de recuperación se recomienda Q8_0 o F16.
- La model card no documenta sesgos específicos ni evaluación de sesgos; se recomienda auditar en dominios sensibles.
- El repositorio tiene 0 likes y 3.757 descargas en el momento de la consulta; es una cuantización de terceros, no oficial de BAAI, por lo que la reproducibilidad depende del autor ggufvault.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/bge-m3-GGUF
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantización GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/bge-m3-GGUF/resolve/main/bge-m3-Q4_K_M.gguf
