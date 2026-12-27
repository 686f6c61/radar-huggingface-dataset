# hf-index-slots/diagnose-training-run-embed-r8afe0230

## Resumen

`catalogue-encoder` es un fine-tuning de `sentence-transformers/paraphrase-MiniLM-L3-v2` orientado a la recuperacion de entradas de un catalogo comercial a partir de peticiones en lenguaje natural. El modelo se publica bajo el identificador `hf-index-slots/diagnose-training-run-embed-r8afe0230` y su model card describe, mas que un lanzamiento convencional, un caso de diagnostico de un entrenamiento fallido y su correccion.

El checkpoint base es un transformer encoder MiniLM de tres capas con embeddings de frases de 384 dimensiones (dato derivado del modelo base `paraphrase-MiniLM-L3-v2`, no explicitado en la model card). El problema que aborda es la busqueda de entradas de catalogo: ambas partes se codifican con prefijos distintos (`query: ` para la peticion y `passage: ` para la entrada), se promedian los vectores de token, se normalizan a longitud unitaria y se compara con similitud coseno.

Su relevancia es metodologica: la model card documenta diez errores de implementacion que dejaron el entrenamiento sin efecto util (loss clavado en ln 32 = 3,4655, recall@1 de 0/60) y los correcciones aplicadas, que llevan la loss a 0,03 en 100 pasos y el recall@1 a 60/60. El entrenamiento completo tarda unos 50 segundos en dos nucleos de CPU, sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de `sentence-transformers/paraphrase-MiniLM-L3-v2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (`max_seq_len`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`config.json` + `model.safetensors` + tokenizer) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo transformer de tres capas obtenido por fine-tuning completo (*full fine-tuning*) de `sentence-transformers/paraphrase-MiniLM-L3-v2`. La representacion se construye promediando los vectores de token, normalizando a norma unitaria y midiendo la similitud coseno entre peticion y entrada. El servicio aplica los prefijos `query: ` a la peticion y `passage: ` a la entrada del catalogo; el entrenamiento se alineo con ese mismo esquema.

El entrenamiento usa negativos in-batch: cada peticion se compara con las entradas de su lote y se aplica entropia cruzada sobre la fila de puntuaciones con la diagonal como etiqueta. La formulacion corregida divide por la temperatura (`q @ p.T / temperature`), no multiplica. El schedule es un decaimiento lineal repartido sobre `max_steps` con warm-up segun `warmup_ratio`, y el recorte de gradiente se fija en 1,0. Con el learning rate de `1.0e-4` el modelo alcanza recall@1 de 60/60 en 100 pasos; con `3.0e-5` se queda por debajo en esos mismos pasos. Los errores corregidos incluyen el filtro de grupos de parametros invertido, `max_grad_norm: 0.0`, el emparejamiento erroneo de peticiones y entradas por dos `shuffle` independientes, el reinicio del generador aleatorio en cada paso, la temperatura mal aplicada, un schedule que terminaba en el paso 15, el desajuste de prefijos entre entrenamiento e inferencia, `max_seq_len` de 24 frente a 128 en servicio y el guardado de pesos con prefijos `encoder.` que impedian su carga con `AutoModel`.

## Capacidades

- Generacion de embeddings de texto para recuperacion y ranking (*retrieval* y *semantic search*) sobre entradas de catalogo.
- Codificacion asimetrica con prefijos `query: ` y `passage: ` para peticiones y documentos.
- Busqueda semantica por similitud coseno sobre vectores normalizados.
- Recuperacion de entradas de catalogo a partir de descripciones vagas o indirectas.
- Alineacion con el esquema de preprocesado del servicio (`infer.py`), lo que evita el desajuste de distribucion en produccion.
- No se documentan capacidades de generacion, razonamiento multi-paso, tool calling, agentes, vision o audio.

## Casos de uso

- Buscador de caja de catalogo comercial: el modelo codifica la consulta del cliente con el prefijo `query: ` y la compara contra los embeddings precalculados de las entradas con prefijo `passage: `, devolviendo las 60 entradas del conjunto de evaluacion en la primera posicion segun la model card.
- Enriquecimiento de catalogos: generacion offline de embeddings para todas las referencias y almacenamiento en un indice vectorial; con 128 tokens de contexto cabe una entrada tipica con su marca de estanteria.
- Normalizacion de peticiones de clientes: mapeo de consultas coloquiales o imprecisas a referencias concretas del catalogo, aprovechando el fine-tuning sobre las peticiones reales de la tienda.
- Autocompletado en el buscador: inferencia en CPU con latencia baja gracias a la arquitectura MiniLM de tres capas; el entrenamiento completo se ejecuta en unos 50 segundos en dos nucleos, lo que permite recompilar el modelo ante cada nueva exportacion del catalogo.
- Migracion entre formatos de catalogo: la model card reporta recall@1 de 60/60 en dos exportaciones adicionales de distinta forma, incluida una donde las entradas solo llevan su marca de estanteria; el modelo se puede reentrenar para adaptarse a cada esquema.
- Filtrado previo en un pipeline de recuperacion: primera etapa economica en CPU que reduce el numero de candidatos antes de un reranker o de una verificacion posterior.
- Deteccion de regresiones en el propio entrenador: la lista de diez fallos y sus sintomas (loss en ln 32, recall 0/60) sirve como referencia para diagnosticar runs de fine-tuning de encoders similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son internos de la model card:

| Metrica | Antes de las correcciones | Despues de las correcciones |
|---|---|---|
| Loss de entrenamiento (100 pasos) | 3,4655 (ln 32) | 0,03 |
| Recall@1 en `eval_file` | 0/60 | 60/60 |
| Recall@1 en dos exportaciones adicionales | no disponible | 60/60 |
| Timepo de entrenamiento | no disponible | ~50 s en dos nucleos de CPU, sin GPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamano del modelo base (MiniLM-L3, tres capas), la inferencia es viable en CPU; la model card no reporta mediciones de VRAM ni de memoria.
- GPU recomendadas: no se especifican. El entrenamiento documentado se ejecuta en CPU (dos nucleos, unos 50 segundos).
- Cabe en GPU consumer: no disponible de forma explicita; el encoder es de tres capas, por lo que no deberia presentar problemas en GPUs consumer.
- Opciones de despliegue: carga directa con `AutoModel` (`config.json` + `model.safetensors` + tokenizer) y el script `infer.py` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el unico dato de coste es el tiempo de entrenamiento (~50 s en CPU).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Evaluacion publicada |
|---|---|---|---|---|---|
| `catalogue-encoder` (este checkpoint) | Fine-tuning de `paraphrase-MiniLM-L3-v2` para catalogo | 128 tokens | no disponible | Hugging Face (`hf-index-slots/diagnose-training-run-embed-r8afe0230`) | Recall@1 60/60 en el conjunto interno de evaluacion |
| `sentence-transformers/paraphrase-MiniLM-L3-v2` | Modelo base de embeddings de frases | no disponible | no disponible en la informacion proporcionada | Hugging Face | no disponible en la informacion proporcionada |
| Otros encoders de recuperacion de la familia MiniLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas con modelos alternativos; la unica referencia es el modelo base del que parte el fine-tuning.

## Limitaciones y advertencias

- El identificador del repositorio (`diagnose-training-run-embed-r8afe0230`) sugiere un checkpoint de diagnostico de una ejecucion de entrenamiento, no un modelo listo para produccion; no se documenta una version estable.
- La evaluacion se limita a 60 pares de peticiones y entradas, mas dos exportaciones adicionales de la misma forma; no hay evaluacion a gran escala ni en dominios distintos del catalogo comercial.
- No se declara licencia, lo que impide determinar si el uso comercial del checkpoint es permitido. La licencia del modelo base tampoco se indica en la informacion disponible.
- No se especifican los idiomas soportados; la model card esta escrita en ingles y los ejemplos de prefijos (`query: `, `passage: `) estan en ingles.
- La longitud de contexto efectiva es de 128 tokens: las entradas y peticiones mas largas se truncan.
- El modelo se entrena con negativos in-batch, lo que puede degradar el rendimiento cuando el catalogo contiene entradas muy cercanas en significado.
- El modelo depende de los prefijos `query: ` y `passage: `; usarlo sin ellos supone un desajuste de distribucion frente al entrenamiento (error documentado en la model card).
- La carga con `AutoModel` exige que los pesos se guarden sin los prefijos `encoder.`, como se corrigio; checkpoints anteriores de esta serie podian cargarse recien inicializados de peso.
- No se documentan sesgos ni riesgos de alucinacion; al ser un modelo de embedding, no genera texto, pero hereda los sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/diagnose-training-run-embed-r8afe0230
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2
- No se han recogido en la busqueda web otros enlaces (papers, blogs, repositorios o demos) para este modelo.
