# ggufvault/embeddinggemma-2-GGUF

## Resumen
`ggufvault/embeddinggemma-2-GGUF` es la distribucion en formato GGUF del modelo de embeddings `google/embeddinggemma-2`, cuantizado por el usuario ggufvault para su uso con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo original es un encoder multimodal de Google, especializado en generar representaciones densas (embeddings) de texto, imagen, audio y video para tareas de recuperacion aumentada por generacion (RAG), busqueda semantica y similitud entre modalidades. La relevancia de esta ficha radica en que permite ejecutar un modelo de embeddings de calidad en hardware modesto, con cuantizaciones que van de 0.25 GB a 0.43 GB.

La arquitectura subyacente es `EmbeddingGemma2Model` (tipo `embedding_gemma2`), con un total declarado de 744M parametros en la model card del autor de la cuantizacion, aunque el dato real de safetensors del modelo base indica 271.002.648 parametros. Esta discrepancia se documenta sin resolver, ya que no hay informacion adicional que la aclare. El contexto, los idiomas exactos y los detalles de entrenamiento no estan disponibles en la informacion proporcionada.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026. Se trata de un artefacto de cuantizacion, no de un modelo original, por lo que su valor depende enteramente de las capacidades del modelo base `google/embeddinggemma-2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2Model (`embedding_gemma2`) |
| Parametros totales | 744M segun model card; 271.002.648 segun safetensors del modelo base (dato contradictorio, no disponible el valor definitivo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | multilingue (sin lista detallada) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento
La arquitectura declarada es `EmbeddingGemma2Model`, un encoder de la familia Gemma adaptado a la generacion de embeddings. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre si incorpora innovaciones como atencion lineal o decodificacion especulativa. El modelo base es `google/embeddinggemma-2`, pero no se han proporcionado detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de las modalidades (texto, imagen, audio, video) ni si se aplicaron tecnicas de RLHF, DPO o entrenamiento contrastivo.

La cuantizacion se realizo con llama.cpp en formato GGUF estatico K-quant. La model card menciona que las cuantizaciones estan ajustadas para similitud coseno en RAG, pero no se aportan metricas de degradacion por cuantizacion. El prompt format indicado es el de Gemma: `<bos><start_of_turn>user ... <end_of_turn><start_of_turn>model`.

## Capacidades
- Generacion de embeddings densos para texto, orientados a similitud semantica y recuperacion.
- Soporte multimodal declarado en los tags: vision, audio y video (multimodal-embedding).
- Uso como modelo de feature-extraction en pipelines de sentence-transformers.
- Compatible con endpoints y con el ecosistema llama.cpp (servidor de embeddings con pooling mean).
- Capacidad multilingue declarada, sin lista de idiomas concreta.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; es un modelo de embeddings, no un modelo generativo conversacional.

## Casos de uso
- RAG sobre documentacion interna: indexar fragmentos de texto con el modelo y recuperar los mas similares a una consulta mediante similitud coseno, aprovechando el soporte de llama-server con `--embeddings --pooling mean`.
- Busqueda semantica en aplicaciones web: generar embeddings de consultas y documentos en el mismo espacio vectorial para ordenar resultados por relevancia, con la ventaja de que el modelo Q4_K_M ocupa 0.25 GB y cabe en cualquier GPU consumer.
- Deduplicacion y agrupamiento de documentos: calcular embeddings de un corpus y aplicar clustering para detectar contenido duplicado o temas recurrentes, sin necesidad de infraestructura de GPU dedicada.
- Clasificacion zero-shot por similitud: comparar embeddings de textos contra embeddings de etiquetas descriptivas para asignar categorias sin entrenamiento adicional.
- Recuperacion multimodal en bases de imagenes o video: usar los tags de vision y video para indexar contenido visual y recuperarlo por consultas textuales, siempre que el runtime GGUF soporte las entradas multimodales correspondientes.
- Filtrado de contenido en pipelines de moderacion: comparar embeddings de mensajes entrantes contra un conjunto de referencia de casos problematicos para priorizar revision humana.
- Prototipado local en portatil: ejecutar el modelo con Ollama o LM Studio en un equipo sin GPU dedicada, usando la cuantizacion Q4_K_M y el headroom de RAM indicado (~0.8 GB).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

| Cuantizacion | Tamano de archivo | RAM/VRAM minima indicada |
|---|---|---|
| F16 | 0.43 GB | ~1.0 GB |
| Q8_0 | 0.31 GB | ~0.9 GB |
| Q6_K | 0.28 GB | ~0.9 GB |
| Q5_K_M | 0.26 GB | ~0.9 GB |
| Q4_K_M | 0.25 GB | ~0.8 GB |

- VRAM estimada: entre 0.8 GB y 1.0 GB segun cuantizacion, incluyendo headroom para cache KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo compite en la categoria de embeddings multilingues multimodales de menos de 1B de parametros, pero no se han aportado resultados de MMLU, MTEB ni metricas de recuperacion para ninguno de los candidatos.

## Limitaciones y advertencias
- Discrepancia en el numero de parametros: la model card declara 744M y los safetensors del modelo base indican 271M; conviene verificar antes de dimensionar infraestructura.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de robustez del modelo base.
- Riesgo de alucinacion no aplica de forma directa a un modelo de embeddings, pero si la calidad de las representaciones es baja, la recuperacion en RAG puede devolver fragmentos irrelevantes.
- La lista de idiomas soportados no esta detallada; el tag "multilingual" no garantiza cobertura uniforme.
- No se documenta el soporte real de entradas de audio y video en el runtime GGUF; los tags pueden reflejar capacidades del modelo base no implementadas en llama.cpp.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/embeddinggemma-2` por si impone restricciones adicionales.
- Repositorio con 0 descargas: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Las cuantizaciones K-quant pueden degradar la calidad de los embeddings; no se aportan metricas de similitud coseno por cuantizacion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de caracteristicas de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizacion GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
