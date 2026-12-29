# hardik-3117/monolith

## Resumen

monolith (monolith_embedd) es un modelo de embeddings de frases multilingue de 512 dimensiones desarrollado por el usuario hardik-3117 y publicado en Hugging Face. Cubre seis idiomas: ingles, hindi, marati, tamil, telugu y canada, con enfasis en el ecosistema de lenguas indias. Se distribuye como un checkpoint de tipo sentence-embeddings en formato safetensors, con 117.850.880 parametros y un repositorio de aproximadamente 0,5 GB.

El modelo se obtiene por destilacion de BAAI/bge-m3 (1024 dimensiones y unos 568M de parametros) sobre el backbone de intfloat/multilingual-e5-small (384 dimensiones), al que se anade una cabeza de proyeccion lineal hasta 512 dimensiones. El resultado es un encoder compacto que recupera aproximadamente el 98,3 % del rendimiento macro en STS del profesor con unas 4,8 veces menos parametros y la mitad de la dimension de embedding, lo que reduce el coste de almacenamiento e indexado en busquedas vectoriales.

Su relevancia actual radica en la recuperacion multilingue de bajo coste: ofrece un rendimiento cercano al de bge-m3 en tareas de similitud semantica y recuperacion entre ingles y las cinco lenguas indias evaluadas, con un tamaño que permite desplegarlo en CPU o en GPUs de consumo. El checkpoint fue creado el 24 de diciembre de 2026 y actualizado el 28 de diciembre de 2026; acumula 26 descargas y 0 likes, y los metadatos del Hub no indican licencia ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone intfloat/multilingual-e5-small) con cabeza de proyeccion lineal a 512 dimensiones y pooling por media enmascarada |
| Parametros totales | 117.850.880 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado explicito en el metodo encode) |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye safetensors en precision estandar; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr), tamil (ta), telugu (te) y canada (kn) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilacion de embeddings densos. El profesor, BAAI/bge-m3, produce embeddings densos de 1024 dimensiones en FP16 normalizados con L2. El estudiante parte del encoder de intfloat/multilingual-e5-small, mantiene congelados los embeddings de tokens, aplica pooling por media enmascarada, proyecta la salida con una cabeza lineal hasta 512 dimensiones y normaliza de nuevo con L2.

El conjunto de entrenamiento suma 2,5 millones de frases deduplicadas: 1,5 millones de frases monolingues de IndicCorpV2 en las seis lenguas y 500.000 pares paralelos de Samanantar, equivalentes a 1 millon de filas repartidas en las direcciones en-{hi, mr, ta, te, kn}. FLORES-200 se filtro para evitar fuga en la evaluacion. El objetivo de entrenamiento es un error cuadratico medio sobre la similitud coseno por pares fuera de la diagonal (pairwise_cosine_mse), con microbatches mixtos al 50/50 de pares paralelos y frases monolingues. El entrenamiento se organizo en tres fases de descongelado gradual, y el checkpoint final se selecciono por perdida de validacion en el paso 14.000 de la segunda fase.

## Capacidades

- Generacion de embeddings de frases y parrafos de 512 dimensiones, normalizados con L2, aptos para similitud coseno y busqueda vectorial.
- Recuperacion semantica multilingue entre ingles y las cinco lenguas indias cubiertas (hindi, marati, tamil, telugu y canada).
- Similitud semantica y deteccion de parafrasis, incluidas comparaciones cruzadas entre idiomas por el uso de pares paralelos Samanantar en el entrenamiento.
- Prefijo automatico "query: " en el metodo encode, siguiendo la convencion de la familia e5.
- Tareas de CRM y deteccion de duplicados de texto por proximidad coseno.
- Encodes por lotes mediante el parametro batch_size.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica multilingue en catalogo de productos o documentacion: indexar con vectores de 512 dimensiones permite que una consulta en hindi recupere pasajes en ingles o tamil usando similitud coseno en un indice vectorial como FAISS o pgvector.
- Atencion al cliente en lenguas indias: la deteccion de preguntas frecuentes y la recuperacion de articulos de ayuda se apoya en la correlacion semantica entre idiomas demostrada en FLORES-200 (MRR de 0,9995 en las diez direcciones evaluadas).
- Deduplicacion de corpus de entrenamiento: con 117,8M de parametros y salida de 512 dimensiones, es viable ejecutar clustering y deteccion de casi duplicados sobre millones de frases con coste de memoria reducido frente a embeddings de 1024 dimensiones.
- Recuperacion aumentada (RAG) para asistentes sobre bases de conocimiento bilingues ingles-hindi o sobre corpus regionales indios, con un encoder que cabe en CPU para fases de indexacion.
- Clasificacion zero-shot y enrutado de tickets por similitud con prototipos etiquetados, aprovechando las mejoras del modelo sobre el backbone base en telugu (+5,36 puntos), marati (+2,73) e hindi (+1,47) en semrel.
- Agrupacion tematica de opiniones o noticias en las seis lenguas: los embeddings permiten clustering y mapas tematicos sin traduccion previa y con un formato de 512 dimensiones mas compacto de gestionar.

## Benchmarks y rendimiento

Datos publicados en la model card: correlacion de Spearman en benchmarks STS y SemRel y MRR macro en FLORES-200 devtest (10 direcciones en <-> hi, mr, ta, te, kn).

| Modelo | Dimension | stsb_en | semrel_eng | semrel_hin | semrel_mar | semrel_tel | STS macro | FLORES-200 MRR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| intfloat/multilingual-e5-small (base) | 384 | 0,8411 | 0,7970 | 0,7251 | 0,7754 | 0,7584 | 0,7794 | 0,9969 |
| monolith_embedd (paso 14k) | 512 | 0,8324 | 0,8028 | 0,7398 | 0,8027 | 0,8120 | 0,7979 | 0,9995 |
| BAAI/bge-m3 (profesor) | 1024 | 0,8485 | 0,7882 | 0,7777 | 0,8147 | 0,8316 | 0,8121 | 0,9996 |

Segun la model card, monolith recupera el 98,3 % del STS macro del profesor con unas 4,8 veces menos parametros y la mitad de la dimension de embedding. Frente al backbone base mejora el macro en 0,0185 puntos y gana 5,36 puntos en semrel_tel, 2,73 en semrel_mar y 1,47 en semrel_hin, aunque retrocede ligeramente en stsb_en (0,8324 frente a 0,8411).

## Requisitos de hardware

- VRAM estimada: con 117,8M de parametros, los pesos en fp32 ocupan aproximadamente 0,47 GB; en fp16 o bf16, unos 0,24 GB. A ello se suman activaciones y cache del tokenizador para secuencias de hasta 512 tokens; no se publican mediciones de VRAM pico.
- GPU recomendadas: no hay requisitos indicados por el autor; por tamano, cualquier GPU con al menos 1 GB libre deberia ser suficiente, incluidas RTX 3060, RTX 4060 o superiores, y GPUs de clase A100 o H100 no aportan ventaja de capacidad para este modelo.
- GPU de consumo: el modelo cabe holgadamente en cualquier GPU de consumo y tambien en CPU; el codigo de inferencia selecciona CUDA si esta disponible y permite forzar device="cpu".
- Opciones de despliegue: el repositorio proporciona inference.py que se carga con importlib y depende de torch, transformers, safetensors y huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder, vLLM y llama.cpp no son el camino habitual.
- Latencia y throughput: no disponibles; no se publican mediciones de latencia ni de frases por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | STS macro | FLORES-200 MRR | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| monolith_embedd | 117,85M | 512 | 512 tokens | 0,7979 | 0,9995 | No disponible | Hugging Face (safetensors, inference.py) |
| intfloat/multilingual-e5-small | No disponible en la informacion | 384 | No disponible | 0,7794 | 0,9969 | No disponible en la informacion | Hugging Face (usado como backbone) |
| BAAI/bge-m3 | 568M | 1024 | No disponible | 0,8121 | 0,9996 | No disponible en la informacion | Hugging Face (usado como profesor) |

## Limitaciones y advertencias

- Cobertura linguistica limitada a seis idiomas; el rendimiento fuera de ingles y las cinco lenguas indias no esta evaluado.
- La ventana de 512 tokens trunca entradas mas largas, lo que degrada la representacion de documentos extensos si no se trocean en pasajes.
- En stsb_en, el modelo por debajo del backbone base (0,8324 frente a 0,8411), por lo que no supone una mejora universal en todos los benchmarks publicados.
- La licencia no se indica en los metadatos ni en la model card, por lo que no se puede confirmar el uso comercial sin contactar con el autor.
- Los benchmarks se limitan a STS/SemRel y a FRORES-200 devtest; no hay evaluaciones publicadas de recuperacion de documentos largos, QA ni tareas de codigo o razonamiento.
- Al ser un modelo denso sin gate de relevancia, las puntuaciones coseno siempre son relativas y pueden devolver afinidad alta entre textos no relacionados en dominios fuera de los datos de entrenamiento.
- El repositorio usa codigo de inferencia propio (inference.py cargado dinamicamente); conviene auditar ese script antes de ejecutarlo en produccion.
- Riesgo de sesgos no cuantificado: el autor no documenta analisis de sesgos en IndicCorpV2 ni en Samanantar.
- El uso previsto no incluye generacion de texto: no debe emplearse para tareas en las que se espere producir texto.

## Enlaces

- [Modelo en Hugging Face: hardik-3117/monolith](https://huggingface.co/hardik-3117/monolith)
- [Profesor: BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3)
- [Backbone: intfloat/multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small)
