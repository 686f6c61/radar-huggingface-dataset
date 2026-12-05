# henriquegalvao/lumi-4b-embedding

## Resumen

Lumi-Embed (publicado como `lumi-4b-embedding`, rama `main` = `lumi-emb-long`) es un modelo de embeddings de texto para portugues de Brasil con foco en contexto largo, desarrollado por henriquegalvao y derivado del LLM hibrido Mamba-2 + atencion Lumi-4B de ceia-research. Convierte documentos de hasta 8k tokens en vectores densos para busqueda semantica y RAG, evitando el troceado agresivo de documentos largos.

Su relevancia radica en que es uno de los primeros embedders hibridos Mamba-Transformer evaluados en profundidad en portugues, y en que alcanza 76,00 de nDCG@10 en MLDR-pt leyendo documentos completos (frente a 47,88 antes del entrenamiento de contexto largo) y 62,13 en MTEB-BR sobre 22 tareas nativas en PT-BR, el doble que el backbone sin entrenar (30,65).

El modelo tiene 3.562.515.040 parametros (3,56B) segun los pesos en safetensors, se distribuye via `sentence-transformers` y esta limitado a uso no comercial segun su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion (base Nemotron-H, familia `nemotron_h`) |
| Parametros totales | 3.562.515.040 (3,56B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8k tokens (entrenado y evaluado hasta 8k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (PT-BR nativo), en |
| Licencia | uso-nao-comercial (`license: other`, `license_name: uso-nao-comercial`) |
| Formato de pesos | safetensors |
| Pooling | last-token (EOS) |
| Libreria | sentence-transformers |
| Dimension de embedding | no disponible |
| Modelo base | ceia-research/lumi-4b |
| Tamano del repo | 71,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Lumi-4B, un LLM hibrido que combina capas Mamba-2 (state space model) con capas de atencion, siguiendo el esquema Nemotron-H. Sobre ese backbone se aplica un ajuste con LoRA contrastivo por etapas: una etapa debilmente supervisada, una etapa supervisada con negativos duros *positive-aware*, y una etapa de contexto largo 2k → 4k → 8k con *replay* de textos cortos. El pooling es de ultimo token (EOS). Ademas se aplica interpolacion de pesos con una etapa anti-interferencia, que entrena al modelo a localizar un pasaje insertado entre otros.

Los datos combinan pares naturales y datos sinteticos nativos en PT-BR generados por tres generadores abiertos, a partir de fuentes como `wikimedia/wikipedia`, `unicamp-dl/mmarco`, `HuggingFaceFW/fineweb-2`, `HuggingFaceFW/fineweb-edu`, `sentence-transformers/gooaq`, `all-nli`, `parallel-sentences-talks` y `parallel-sentences-tatoeba`. Los checkpoints y merges se seleccionan sobre un conjunto de desarrollo reservado, nunca sobre test. La evaluacion sigue una politica zero-shot de contaminacion; una auditoria post-hoc detecto solapamientos en como maximo el 0,1 % de los ejemplos de entrenamiento. En las ablaciones, la receta en dos etapas y el filtrado de negativos duros aportan mas de un punto cada uno, mientras que hacer el modelo hibrido bidireccional no ayuda.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion (feature-extraction).
- Lectura de documentos completos de hasta 8k tokens en una sola pasada (unas diez paginas).
- Retrieval multilingue limitado a portugues y ingles.
- Buen rendimiento en textos cortos ademas de largos (diferencia de -0,27 en MTEB-BR respecto a la version corta `lumi-emb`).
- Clasificacion de textos: mayor media de clasificacion entre los modelos comparados (67,73 en las 4 tareas de clasificacion de MTEB-BR).
- No es un modelo generativo: no soporta tool calling, function calling ni razonamiento multi-paso; su funcion es producir representaciones vectoriales.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- RAG sobre documentacion larga en portugues: indexar manuales, contratos o normativa de hasta 8k tokens sin trocear, reduciendo la perdida de contexto que introduce el chunking y mejorando la precision de los pasajes recuperados.
- Busqueda semantica en bases de conocimiento juridicas o fiscales en PT-BR: el modelo acerca consultas coloquiales ("como declarar gastos com medico") a pasajes tecnicos ("despesas medicas podem ser deduzidas"), lo que permite recuperacion por significado y no por coincidencia lexica.
- Atencion al cliente automatizada: usar el embedder como primera etapa de recuperacion sobre FAQs y articulos de ayuda en portugues, enviando solo los fragmentos relevantes al LLM que redacta la respuesta.
- Deduplicacion y agrupacion de documentos: generar embeddings de articulos o tickets completos y aplicar clustering para detectar duplicados o temas recurrentes en corpus en portugues.
- Clasificacion y enrutado de textos: aprovechar su buena media en tareas de clasificacion de MTEB-BR para etiquetar tickets, correos o noticias antes de pasarlos a un pipeline posterior.
- Evaluacion comparativa de sistemas de recuperacion: al estar evaluado con MTEB-BR y MLDR-pt y publicar sus recetas, sirve como referencia reproducible para comparar pipelines de retrieval en portugues.
- Busqueda bilingue portugues-ingles: recuperar pasajes en ingles para consultas en portugues en documentacion tecnica, dentro de los limites de sus dos idiomas soportados.

## Benchmarks y rendimiento

| Benchmark | Metrica | lumi-emb-long | Referencia |
|---|---|---|---|
| MLDR-pt (documento completo hasta 8k) | nDCG@10 | 76,00 | 47,88 sin etapa larga; 64,39 leyendo solo los primeros 512 tokens |
| MTEB-BR (22 tareas nativas PT-BR) | media | 62,13 | 30,65 del Lumi-4B sin entrenar |
| MTEB-BR, clasificacion (4 tareas) | media | 67,73 | mayor entre 5 modelos; siguiente: Qwen3-Embedding-8B con 67,13 |
| MTEB-BR vs Qwen3-Embedding-0.6B | diferencia | +0,46 (p = 0,689) | empate estadistico |
| MTEB-BR vs multilingual-e5-large-instruct | diferencia | -1,52 (p = 0,218) | empate estadistico |
| MTEB-BR vs lumi-emb (version corta) | diferencia | -0,27 (p = 0,305) | sin perdida significativa en textos cortos |

Segun la model card, el modelo supera a Qwen3-Embedding-4B (de tamano similar) en 9 de las 22 tareas de MTEB-BR, pero queda por detras de Qwen3-Embedding-4B en la media global, en clustering y en STS, y por detras tambien mas alla de 8k tokens.

## Requisitos de hardware

- VRAM para inferencia en precision completa (fp16/bf16): aproximadamente 7-8 GB solo para pesos, mas overhead de activaciones y del tokenizador; el repo ocupa 71,3 GB porque incluye multiples checkpoints y merges.
- Cuantizacion: no se documentan tipos de cuantizacion soportados; al ser un embedder hibrido Mamba-2, la compatibilidad con GGUF/llama.cpp no esta confirmada.
- GPU recomendadas: A100 o H100 para lotes grandes y maxima longitud de 8k; RTX 4090 (24 GB) suficiente para inferencia en bf16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB para bf16 con contexto largo; en 8 GB requeriria cuantizacion o reducir la longitud de secuencia.
- Despliegue: `sentence-transformers` (libreria declarada), y por tanto integrable en pipelines de embeddings; vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-BR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumi-emb-long | 3,56B | 8k | 62,13 | no comercial | Hugging Face |
| Qwen3-Embedding-4B | 4B | no disponible en la informacion | superior en media, clustering y STS | no disponible en la informacion | Hugging Face |
| Qwen3-Embedding-0.6B | 0,6B | no disponible en la informacion | empate estadistico (Δ +0,46) | no disponible en la informacion | Hugging Face |
| multilingual-e5-large-instruct | no disponible en la informacion | no disponible en la informacion | empate estadistico (Δ -1,52) | no disponible en la informacion | Hugging Face |
| Qwen3-Embedding-8B | 8B | no disponible en la informacion | 67,13 en clasificacion | no disponible en la informacion | Hugging Face |

En clasificacion, lumi-emb-long lidera con 67,73 frente a los 67,13 de Qwen3-Embedding-8B, un modelo con mas del doble de parametros.

## Limitaciones y advertencias

- Licencia de uso no comercial: cualquier despliegue en produccion con fines comerciales requiere autorizacion expresa segun los terminos enlazados en la model card.
- Cobertura linguistica limitada a portugues (PT-BR nativo) e ingles; el rendimiento en otras lenguas no esta evaluado.
- Contexto maximo de 8k tokens; documentos mas largos deben trocearse y el rendimiento decae mas alla de ese limite.
- No es un modelo generativo: no produce texto ni soporta agentes, tool calling o razonamiento multi-paso.
- Queda por detras de Qwen3-Embedding-4B en la media global de MTEB-BR, en clustering y en STS.
- Riesgo de sesgo y alucinacion: al ser un embedder, el riesgo se traslada a la recuperacion (pasajes irrelevantes que un LLM posterior puede tomar como base); los sesgos de los datos de entrenamiento (Wikipedia, mmarco, fineweb) pueden reflejarse en los vectores.
- El autor declara solapamientos de hasta el 0,1 % entre entrenamiento y evaluacion, aunque las conclusiones se mantienen sin las tareas afectadas.
- La model card esta redactada en portugues; no se documentan dimensiones de embedding ni tipos de cuantizacion, lo que complica la planificacion de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/henriquegalvao/lumi-4b-embedding
- Modelo base Lumi-4B: https://huggingface.co/ceia-research/lumi-4b
- Repositorio de codigo y recetas: https://github.com/henriquegalva0/lumi-to-emb
- Data card y licencia: https://github.com/henriquegalva0/lumi-to-emb/blob/main/docs/embed/DATA_CARD.md
- Papers referenciados en la model card (arXiv): 2607.04581, 2607.04071, 2504.03624, 2408.08066, 2506.05176, 2511.07025, 2407.15831, 2404.05961, 2604.02045
- Datasets citados: wikimedia/wikipedia, unicamp-dl/mmarco, HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, sentence-transformers/gooaq, sentence-transformers/all-nli, sentence-transformers/parallel-sentences-talks, sentence-transformers/parallel-sentences-tatoeba
