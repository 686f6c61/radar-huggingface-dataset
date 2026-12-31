# ggufvault/embeddinggemma-2-GGUF

## Resumen

embeddinggemma-2-GGUF es la version cuantizada en formato GGUF del modelo de embeddings google/embeddinggemma-2, publicada por ggufvault. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) disenado para generar representaciones vectoriales densas de texto, imagenes, audio y video, orientado a pipelines de recuperacion aumentada por generacion (RAG) y busqueda semantica. El modelo base pertenece a la familia Gemma de Google y se distribuye bajo licencia Apache 2.0.

El repositorio ofrece cinco niveles de cuantizacion (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI. Con un tamano de tan solo 0,25 GB en Q4_K_M, es adecuado para entornos con recursos muy limitados, incluidos portatiles sin GPU dedicada.

Su relevancia actual radica en que cubre embeddings multimodales (texto, vision, audio y video) en un paquete ligero y con licencia permisiva, lo que facilita su integracion en sistemas RAG locales y en aplicaciones de busqueda semantica multilingue sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2Model (embedding_gemma2) |
| Parametros totales | 744M (271.002.648 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura corresponde a EmbeddingGemma2Model, un transformer encoder de la familia Gemma adaptado para tareas de embedding. El modelo base es google/embeddinggemma-2 y esta version es una cuantizacion directa en GGUF realizada con llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Las cuantizaciones F16, Q8_0 y Q6_K se presentan como cuantizaciones de precision directa optimizadas para similitud coseno en RAG, segun indica la model card. El repositorio incluye una plantilla de chat de tipo Gemma (compatible con `--jinja`) con tokens especiales `<|image|>`, `<|video|>` y `<|audio|>` para la entrada multimodal, y el token de parada `<end_of_turn>`.

## Capacidades

- Generacion de embeddings densos para texto, imagenes, audio y video (multimodal-embedding).
- Extraccion de caracteristicas (feature-extraction) compatible con sentence-transformers.
- Soporte multilingue.
- Compatible con pipelines de RAG y busqueda semantica mediante similitud coseno.
- Integracion con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Plantilla de chat Gemma con soporte de system prompt y marcadores multimodales.
- No se dispone de informacion sobre tool calling, function calling ni razonamiento multi-paso, ya que el modelo esta orientado a embeddings y no a generacion de texto.

## Casos de uso

- RAG local en equipos sin GPU: con la cuantizacion Q4_K_M (0,25 GB) el modelo puede indexar y recuperar documentos en un portatil convencional, generando embeddings de consulta y de fragmentos para alimentar un LLM generador.
- Busqueda semantica multilingue: al soportar multiples idiomas, permite construir indices vectoriales que recuperan documentos relevantes independientemente del idioma de la consulta.
- Recuperacion multimodal: los marcadores `<|image|>`, `<|video|>` y `<|audio|>` permiten indexar y recuperar contenido visual y sonoro junto con texto en un mismo espacio vectorial, util para archivos multimedia.
- Clasificacion y clustering de documentos: los embeddings generados sirven para agrupar textos por similitud semantica o entrenar clasificadores ligeros sobre las representaciones.
- Sistemas de recomendacion basados en contenido: comparando embeddings de items y de preferencias del usuario se pueden generar recomendaciones sin necesidad de modelos generativos.
- Deduplicacion y deteccion de near-duplicates: la similitud coseno entre embeddings permite identificar documentos o fragmentos casi identicos en grandes corpus.
- Motor de busqueda para atencion al cliente: integrado en un backend con llama.cpp u Ollama, permite recuperar respuestas de una base de conocimiento interna con baja latencia y sin salida a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: F16 ~1,0 GB; Q8_0 ~0,9 GB; Q6_K ~0,9 GB; Q5_K_M ~0,9 GB; Q4_K_M ~0,8 GB (valores minimos indicados en la model card).
- GPU recomendadas: no se especifican modelos concretos; por el tamano del modelo cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling mean`), Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| embeddinggemma-2-GGUF (este) | 744M | no disponible | si (texto, imagen, audio, video) | Apache 2.0 | GGUF |
| google/embeddinggemma-2 (base) | 744M | no disponible | si | Apache 2.0 | safetensors |
| Otros modelos de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero los vectores generados pueden reflejar sesgos del corpus de entrenamiento.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar el rendimiento en documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/embeddinggemma-2.
- Es una cuantizacion de terceros (ggufvault), no oficial de Google; la calidad puede variar respecto al modelo base en funcion de la cuantizacion elegida.
- El numero de parametros presenta una discrepancia entre la model card (744M) y los metadatos del Hub (271.002.648); conviene verificarlo antes de dimensionar recursos.
- La plantilla de chat incluye marcadores multimodales, pero no se documenta el soporte efectivo de cada modalidad en todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/resolve/main/embeddinggemma-2-Q4_K_M.gguf
