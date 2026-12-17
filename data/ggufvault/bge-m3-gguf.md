# ggufvault/bge-m3-GGUF

## Resumen

bge-m3-GGUF es la version cuantizada en formato GGUF del modelo de embeddings BAAI/bge-m3, publicada por el usuario ggufvault. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) basado en la arquitectura XLMRobertaModel, con 566.703.104 parametros, disenado para generar representaciones vectoriales densas de texto utiles en tareas de similitud semantica y recuperacion de informacion.

Su relevancia radica en que permite ejecutar localmente un modelo de embeddings multilingue de referencia para pipelines RAG (Retrieval-Augmented Generation) sobre llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF, sin necesidad de GPU de gran capacidad. El repositorio ofrece cinco niveles de cuantizacion (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con tamanos que van de 0,50 GB a 0,92 GB, lo que facilita el despliegue en equipos de consumo.

La ventana de contexto maxima indicada en la model card es de 8.194 tokens y la licencia es MIT, heredada del modelo base BAAI/bge-m3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaModel (xlm-roberta) |
| Parametros totales | 566.703.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.194 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible (el modelo base BAAI/bge-m3 es multilingue, pero la model card de esta cuantizacion no detalla la lista) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien se mencionan pytorch y onnx en los tags del modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion directa del checkpoint BAAI/bge-m3, que emplea una arquitectura XLMRobertaModel (transformer encoder de tipo XLM-RoBERTa). No se trata de un modelo generativo, sino de un encoder de embeddings: recibe texto y produce vectores de representacion. La model card de esta cuantizacion no aporta informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo fine-tuning con datos de similitud o instrucciones, etc.), por lo que esos datos deben consultarse en la ficha original de BAAI/bge-m3.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion: los pesos se han convertido a GGUF mediante llama.cpp con metodos K-quant (Q4_K_M, Q5_K_M, Q6_K, Q8_0) y F16 como referencia de precision completa. La model card indica que las cuantizaciones estan "tuned for RAG cosine similarity", es decir, orientadas a preservar la calidad de similitud coseno en recuperacion. No se documentan innovaciones de arquitectura propias de esta version.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (pipeline feature-extraction) y similitud entre frases (sentence-similarity).
- Uso en pipelines RAG para indexacion y busqueda vectorial.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con text-embeddings-inference (segun los tags del repositorio).
- Soporte de pooling configurable en llama.cpp (la model card muestra `--pooling mean`).
- Capacidades multilingues: el modelo base BAAI/bge-m3 es multilingue, aunque la model card de esta cuantizacion no detalla los idiomas concretos.
- No es un modelo conversacional: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar fragmentos de documentacion y recuperar los mas relevantes para una consulta mediante similitud coseno, usando la cuantizacion Q4_K_M para minimizar el consumo de memoria en servidores modestos.
- Pipeline RAG para asistentes sobre base de conocimiento: generar embeddings de chunks de documentos y almacenarlos en una base vectorial; el modelo cabe en ~1,1 GB de VRAM/RAM con Q4_K_M, lo que permite desplegarlo junto al LLM generativo en la misma maquina.
- Deduplicacion de contenido: comparar embeddings de articulos, tickets o registros para detectar duplicados o near-duplicates en grandes volumenes de texto.
- Clasificacion y clustering de textos: agrupar reseñas, correos o incidencias por similitud semantica sin necesidad de un modelo generativo.
- Motor de recomendacion de contenido: calcular similitud entre descripciones de productos o articulos para sugerir elementos relacionados.
- Evaluacion de calidad de respuestas: comparar la similitud entre una respuesta generada y una respuesta de referencia en pipelines de evaluacion automatica.
- Recuperacion multilingue: aprovechar las capacidades multilingues del modelo base para buscar documentos en un idioma con consultas en otro, siempre que se valide el comportamiento concreto en los idiomas de interes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `eval-results` y afirma que las cuantizaciones estan ajustadas para similitud coseno en RAG, pero no incluye tablas con metricas numericas (MTEB, MMLU u otras) en el contenido proporcionado.

## Requisitos de hardware

- VRAM/RAM minima segun cuantizacion (datos de la model card):
  - F16: 0,92 GB de pesos, ~1,5 GB minimo.
  - Q8_0: 0,63 GB de pesos, ~1,2 GB minimo.
  - Q6_K: 0,56 GB de pesos, ~1,2 GB minimo.
  - Q5_K_M: 0,53 GB de pesos, ~1,1 GB minimo.
  - Q4_K_M: 0,50 GB de pesos, ~1,1 GB minimo.
- Cabe en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU con AVX2/AVX512; la model card recomienda elegir la cuantizacion mas alta cuyo tamano mas ~1-2 GB de headroom de KV-cache quepa en la VRAM.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean`), Ollama (`ollama run hf.co/ggufvault/bge-m3-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI y text-embeddings-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de la model card: los K-quants (Q4_K_M, Q5_K_M, Q6_K, Q8_0) rinden bien tanto en CPU como en GPU (Metal, CUDA, Vulkan); los I-quants (no incluidos en este repo) ofrecen mejor calidad por bit a <= 4,5 bpw pero son algo mas lentos en CPU pura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/bge-m3-GGUF (este) | 566.703.104 | 8.194 tokens | GGUF (F16 a Q4_K_M) | MIT | Cuantizacion de BAAI/bge-m3 para llama.cpp/Ollama |
| BAAI/bge-m3 (original) | 566.703.104 | no disponible en esta ficha | PyTorch / ONNX | MIT | Modelo base sin cuantizar; referencia de calidad |
| Otros modelos de embeddings | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta chat, tool calling ni razonamiento multi-paso.
- La model card no detalla los idiomas soportados en esta cuantizacion; aunque el modelo base es multilingue, conviene validar la calidad en los idiomas concretos de uso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion puede devolver fragmentos poco relevantes si los embeddings se degradan por una cuantizacion demasiado agresiva; la model card recomienda Q4_K_M como equilibrio y Q8_0 como maxima calidad GGUF.
- La cuantizacion Q4_K_M reduce la precision respecto a F16; para aplicaciones sensibles a la similitud coseno conviene evaluar Q6_K o Q8_0.
- La licencia MIT del modelo base se mantiene, pero el usuario debe verificar los terminos del modelo base BAAI/bge-m3 en su ficha original antes de uso comercial.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026 segun los metadatos; la madurez y el mantenimiento del repositorio no estan garantizados.
- No hay resultados de benchmarks publicados en la informacion disponible para esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/bge-m3-GGUF
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de caracteristicas de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizacion GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/bge-m3-GGUF/resolve/main/bge-m3-Q4_K_M.gguf
