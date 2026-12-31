# ggufvault/all-MiniLM-L6-v2-GGUF

## Resumen
`ggufvault/all-MiniLM-L6-v2-GGUF` es una redistribución en formato GGUF del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, publicado por el usuario ggufvault el 13 de diciembre de 2026. El modelo original, derivado de `nreimers/MiniLM-L6-H384-uncased`, es un transformer tipo BERT de 22.565.376 parámetros (unos 23 millones) con una ventana de contexto máxima de 512 tokens, pensado para generar representaciones vectoriales de frases y párrafos.

Su función es producir embeddings densos para tareas de similitud semántica, búsqueda vectorial y recuperación aumentada por generación (RAG). Al estar empaquetado en GGUF, puede ejecutarse localmente con llama.cpp, Ollama, LM Studio, Jan u Open WebUI sin necesidad de un stack de PyTorch, lo que reduce la huella de memoria y simplifica el despliegue en entornos con CPU o GPU modesta.

La relevancia de esta versión radica en que ofrece cuantizaciones estáticas K (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) de un modelo ampliamente usado como base de pipelines RAG, con tamaños de archivo de entre 0,02 y 0,04 GB. La licencia Apache 2.0 se mantiene desde el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertModel (transformer encoder, MiniLM con hidden size 384) |
| Parametros totales | 22.565.376 (aproximadamente 23 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estático K) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también existe el modelo base en PyTorch, TensorFlow, Rust, ONNX y OpenVINO según los tags) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer BERT de tipo MiniLM, con 22.565.376 parámetros y una dimensión oculta de 384 según la nomenclatura del modelo ascendente (`MiniLM-L6-H384-uncased`). Se utiliza para extracción de características y similitud de frases mediante pooling (la model card indica `--pooling mean` al servir con llama-server). La ventana de contexto es de 512 tokens, suficiente para frases y párrafos cortos, pero no para documentos largos.

No se detallan en la información disponible datos sobre el número de tokens de entrenamiento ni sobre fases de RLHF o DPO del modelo base. La model card lista los conjuntos de datos asociados al modelo original: `s2orc`, `flax-sentence-embeddings/stackexchange_xml`, `ms_marco`, `gooaq`, `yahoo_answers_topics` y `code_search_net`, lo que indica un entrenamiento orientado a similitud de frases, preguntas y respuestas, y código. Esta versión GGUF no reentrena el modelo: aplica cuantización estática con llama.cpp sobre los pesos del modelo base, por lo que no introduce innovaciones arquitectónicas propias.

## Capacidades
- Generación de embeddings de frases y párrafos para similitud semántica y búsqueda vectorial.
- Extracción de características (`feature-extraction`) con pooling configurable (se documenta pooling por media).
- Soporte de similitud de frases y comparación semántica entre textos.
- Uso en pipelines RAG como modelo de recuperación o indexación.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante GGUF.
- Modalidades de despliegue adicionales del modelo base: PyTorch, TensorFlow, Rust, ONNX y OpenVINO (según los tags del repositorio).
- No es un modelo generativo: no soporta chat, tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- **Búsqueda semántica en documentación interna**: indexar fragmentos de hasta 512 tokens con el modelo en Q8_0 o F16 y consultar por similitud coseno; al ser un encoder de 23 M, la indexación y la consulta son rápidas incluso en CPU.
- **Pipeline RAG de bajo coste**: usar Q4_K_M o Q5_K_M como retriever en un sistema RAG local con llama.cpp u Ollama, reduciendo la huella de memoria a unos 0,02 GB de pesos y permitiendo convivir con el modelo generador en la misma máquina.
- **Deduplicación y clustering de textos**: calcular embeddings de tickets, correos o reseñas en inglés y agrupar por similitud para detectar duplicados o temas recurrentes sin depender de servicios externos.
- **Motor de recomendación basado en contenido**: representar ítems y perfiles de usuario como vectores y recuperar los más próximos mediante búsqueda vectorial; el contexto de 512 tokens encaja con descripciones cortas.
- **Detección de similitud entre preguntas y respuestas**: aprovechar los datasets de entrenamiento (ms_marco, stackexchange_xml, yahoo_answers_topics) para enrutar preguntas de soporte hacia respuestas ya existentes.
- **Búsqueda semántica sobre código**: el modelo base se entrenó con `code_search_net`, por lo que puede usarse para recuperar fragmentos de código o documentación técnica en inglés a partir de descripciones en lenguaje natural.
- **Filtrado previo en pipelines de anotación**: puntuar la relevancia de pares (consulta, documento) antes de pasarlos a un modelo mayor, ahorrando coste de inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta versión GGUF no incluye métricas de MTEB, STS ni comparativas numéricas con otras cuantizaciones.

## Requisitos de hardware
- **VRAM/RAM estimada**: la model card indica aproximadamente 0,6 GB de mínimo para todas las cuantizaciones (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), incluyendo margen para KV-cache y overhead.
- **Tamaño de pesos**: F16 0,04 GB; Q8_0 0,03 GB; Q6_K, Q5_K_M y Q4_K_M 0,02 GB.
- **GPU recomendadas**: no se especifican GPU concretas; por el tamaño del modelo cabe en cualquier GPU consumer, integrada o incluso solo CPU. No requiere A100, H100 ni RTX 4090.
- **Opciones de despliegue**: llama.cpp (`llama-server --embeddings --pooling mean`), Ollama, LM Studio, Jan y Open WebUI. También existen formatos alternativos del modelo base (ONNX, OpenVINO, TensorFlow, Rust).
- **Latencia y throughput**: no disponibles en la información proporcionada. Con 23 M de parámetros y 512 tokens de contexto, el coste por embedding es bajo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ggufvault/all-MiniLM-L6-v2-GGUF | 22,6 M | 512 | en | apache-2.0 | GGUF | Cuantizaciones F16 a Q4_K_M para llama.cpp/Ollama |
| sentence-transformers/all-MiniLM-L6-v2 | 22,6 M | 512 | en | apache-2.0 | PyTorch/safetensors (modelo base) | Modelo original del que deriva esta versión |
| nreimers/MiniLM-L6-H384-uncased | no disponible en la información | no disponible | en | no disponible en la información | no disponible | Modelo ascendente citado en la model card |
| Otros modelos de embeddings multilingües | no disponible | no disponible | varios | no disponible | no disponible | No se aportan datos comparativos en la información disponible |

La comparativa se limita a la propia línea del modelo; no hay datos de benchmarks ni de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- **Solo inglés**: el campo `language` del repositorio es `en`; el rendimiento en castellano u otros idiomas no está garantizado.
- **Contexto corto**: 512 tokens; textos más largos deben trocearse antes de generar embeddings.
- **No generativo**: no produce texto, no soporta chat, tool calling ni razonamiento multi-paso; no debe evaluarse como LLM.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones semánticamente próximas pero irrelevantes en dominios muy específicos.
- **Sesgos**: no se documentan sesgos concretos en la información disponible; al provenir de datasets web (Stack Exchange, Yahoo Answers, MS MARCO), es esperable que herede sesgos de esas fuentes.
- **Cuantización**: las versiones Q4_K_M y Q5_K_M reducen precisión frente a F16; para tareas sensibles a la similitud coseno conviene validar con Q8_0 o F16.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento del modelo base si el uso es crítico.
- **Repositorio de terceros**: esta versión está cuantizada por ggufvault, no por el equipo de sentence-transformers; la trazabilidad y el mantenimiento dependen de ese repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo ascendente: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q4_K_M.gguf
- Archivo F16: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-F16.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q8_0.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q6_K.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q5_K_M.gguf
