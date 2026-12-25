# mradermacher/islam-museum-embed-en-0.6b-GGUF

## Resumen

`mradermacher/islam-museum-embed-en-0.6b-GGUF` es la version cuantizada en formato GGUF del modelo de embeddings `amado2020/islam-museum-embed-en-0.6b`, un encoder de 596 millones de parametros especializado en recuperacion de informacion y busqueda semantica sobre contenido islamico en ingles (Coran, hadith, tafsir, sirah, fiqh e historia islamica). Lo publica el usuario mradermacher, conocido por generar y distribuir cuantizaciones GGUF estaticas de modelos de terceros para su uso en llama.cpp y herramientas compatibles.

El modelo resuelve la necesidad de un representational model de dominio especifico para pipelines de RAG: en lugar de usar un embedding generalista que puede perder matices terminologicos del corpus islamico, ofrece vectores entrenados especificamente sobre ese ambito y etiquetados con la tarea `sentence-transformers`. Su tamano (0.6B) permite desplegarlo en CPU o GPU de consumo, y las cuantizaciones GGUF lo reducen a tan solo 0.4-0.7 GB segun el nivel de compresion.

Aunque el modelo base y sus cuantizaciones no tienen descargas ni likes registrados en el momento de la consulta, es relevante por ser un ejemplo de especializacion vertical de un encoder de dominio para RAG en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (sentence-transformers) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (tambien disponible el base en safetensors en el repo original) |

## Arquitectura y entrenamiento

El modelo deriva de `amado2020/islam-museum-embed-en-0.6b`, un encoder de tipo sentence-transformer de aproximadamente 596 millones de parametros. La model card disponible no detalla el numero de capas, dimensiones ocultas ni el numero de tokens de entrenamiento, ni si se aplico un proceso de contrastive learning, simcse o similar.

Las cuantizaciones publicadas por mradermacher son cuantizaciones estaticas (no imatrix ni weighted), generadas con `quantize_version: 2` y convertidas desde el checkpoint Hugging Face (`convert_type: hf`). Segun la model card no habia cuantizaciones imatrix/weighted disponibles en el momento de la publicacion y no estaba previsto generarlas salvo peticion expresa en la seccion de discusion.

## Capacidades

- Generacion de embeddings densos para tareas de extraccion de caracteristicas (`feature-extraction`) y similitud semantica.
- Recuperacion de informacion y busqueda semantica sobre textos islamicos en ingles.
- Integracion en pipelines de RAG (retrieval-augmented generation) como retriever o reranker.
- Soporte como `sentence-transformers` para calcular embeddings a partir de texto de entrada.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- Capacidad especifica: dominios cubiertos segun los tags son islam, islamic, quran, hadith, tafsir, seerah, fiqh e islamic-history.
- No es un modelo generativo: no produce texto, no es un LLM y no soporta tool calling ni agentes de forma nativa.
- Capacidades multilingues: solo ingles (`en`).

## Casos de uso

- **Motor de busqueda semantica de hadices**: indexar una coleccion de traducciones al ingles de hadith (por ejemplo, Sahih al-Bukhari, Sahih Muslim) y utilizar este encoder para recuperar pasajes relevantes ante consultas en lenguaje natural, aprovechando el entrenamiento especifico en vocabulario islamico.
- **RAG para asistente de estudio del Coran**: combinar el encoder con un LLM generativo para responder preguntas sobre tafsir, recuperando pasajes contextuales antes de que el modelo generador componga la respuesta. La cuantizacion Q4_K_M (0.5 GB) cabe en portatil y permite hacer retrieval local.
- **Atencion al publico en museos o portales culturales islamicos**: construir un chatbot de consulta sobre piezas, historia islamica y biografia del Profeta (seerah), con el encoder alimentando el retriever.
- **Clasificacion y agrupacion de documentos islamicos en ingles**: usar los embeddings para clustering de fatwas, articulos de fiqh o transcripciones y para deduplicar contenidos similares en una base editorial.
- **Cura de datasets de estudios islamicos**: generar embeddings de abstracts y articulos academicos en ingles para recomendar lecturas relacionadas o detectar duplicados entre fuentes.
- **Evaluacion comparativa de modelos de embeddings**: usar este modelo como baseline especializado frente a embeddings generalistas (por ejemplo, Sentence-BERT o e5) en benchmarks propios del dominio islamico en ingles.
- **Sistemas de preguntas y respuestas extractivas**: localizar el fragmento de texto exacto que responde a una pregunta sobre fiqh o historia islamica, dado que el modelo esta orientado a `information-retrieval` y `rag`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun cuantizacion): Q2_K y Q3_K ~0.4 GB; Q4_K_M y Q5_K_M ~0.5 GB; Q6_K ~0.6 GB; Q8_0 ~0.7 GB; F16 ~1.3 GB. Sumar el overhead del runtime (llama.cpp o vLLM) y el almacenamiento de los embeddings generados.
- GPU recomendadas: para ejecucion en servidor, A100, H100, L40S o T4 indistintamente, ya que el modelo es muy pequeno y el cuello de botella sera el throughput de batch y el backend, no la VRAM. Para despliegue local, cualquier RTX 3060 12 GB, RTX 4070, RTX 4090 o incluso GPU integrada es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con mas de 1-2 GB libres en cuantizaciones Q4/Q8; tambien en CPU con llama.cpp sin GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, TGI (para versiones GGUF o safe tensors) y stacks que consumen `sentence-transformers` sobre el repo base. Al no ser un modelo generativo, no aplican frameworks de chat/agentica estandar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| islam-museum-embed-en-0.6b-GGUF | 0.6 B | no disponible | Islamico (ingles) | CC-BY-SA-4.0 | GGUF en el Hub |
| islam-museum-embed-en-0.6b (base) | 0.6 B | no disponible | Islamico (ingles) | CC-BY-SA-4.0 | Safetensors en el Hub |
| Embeddings generalistas de 0.6B (p. ej. E5 / BGE / GTE de tamano similar) | ~0.3-0.6 B | 512-8192 segun version | Generalista | variable | disponibles en el Hub |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia CC-BY-SA-4.0 permite uso comercial y modificacion, pero obliga a atribuir y a mantener la misma licencia en derivados: cualquier producto que integre el modelo y se distribuya puede heredar la obligacion de share-alike. Hay que revisar implicaciones legales antes de incorporarlo a software propietario.
- El modelo solo esta verificado para ingles (`en`); el rendimiento en castellano u otros idiomas (por ejemplo arabe) no esta documentado y es probable que degrade.
- Es un modelo de embeddings, no un LLM: no genera texto, no razona ni ejecuta tool calling. No debe presentarse como asistente conversacional.
- Riesgo de alucinacion en el sentido habitual no aplica directamente (no genera texto), pero si puede haber falsos similares en la recuperacion: dos pasajes con vocabulario islamico parecido pueden quedar cerca en el espacio vectorial aunque difieran en fiabilidad de la fuente.
- Los sesgos derivados del corpus de entrenamiento (posibles sesgos interpretativos en fiqh, tafsir o historia islamica) no estan documentados ni auditados.
- Las cuantizaciones generadas son estaticas (no imatrix); en calidad baja (Q2_K, Q3_K_S) puede haber perdida notable frente al modelo base en tareas de retrieval.
- Descargas y likes nulos en el momento de la consulta: no hay evidencia publica de adopcion ni de validacion por parte de la comunidad.
- Numero de capas, dimensiones y longitud de contexto no documentados en la model card proporcionada, lo que dificulta estimar el coste por embedding o el throughput esperado.
- Los tags incluyen `sentence-transformers` y `feature-extraction`; conviene verificar la API exacta expuesta por el modelo base antes de integrarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/islam-museum-embed-en-0.6b-GGUF
- Modelo base: https://huggingface.co/amado2020/islam-museum-embed-en-0.6b
- Overview de cuantizaciones: https://hf.tst.eu/model#islam-museum-embed-en-0.6b-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
