# moomoo3050/simbol-embed-v0.1

## Resumen

`simbol-embed-v0.1` es un modelo de embeddings de texto para busqueda semantica multilingue en 21 idiomas, desarrollado por el usuario moomoo3050 y publicado en Hugging Face. Se trata de un fine-tuning de `intfloat/multilingual-e5-small` (arquitectura BERT, 69,6 millones de parametros) especializado en datos de preguntas frecuentes (FAQ) y comprimido hasta 31 MB para poder ejecutarse dentro de una pagina web mediante Transformers.js y WebGPU.

El modelo mapea texto a vectores de 384 dimensiones y sigue la convencion de prefijos de E5: las consultas llevan `query: ` y los documentos llevan `passage: `. Su principal aportacion es que mejora ligeramente al modelo base en recuperacion multilingue (nDCG@10 de 0,447 frente a 0,419 en NanoBEIR y 0,678 frente a 0,652 en MTEB retrieval) manteniendo una velocidad practicamente identica, todo ello con un peso en disco mucho menor gracias a la reduccion del vocabulario y a la cuantizacion.

Es relevante ahora porque demuestra que es posible desplegar un buscador semantico multilingue enteramente en el navegador del cliente, sin servidor de inferencia, con un modelo de apenas 26-31 MB en formato cuantizado. Se trata de una version alfa (0.1) y el autor advierte de que los vectores pueden cambiar en versiones 0.x posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, fine-tuning de multilingual-e5-small) |
| Parametros totales | 69.640.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrada) |
| Tipos de cuantizacion | GPTQ 4 bits (pesos del encoder), codigos ternarios en la tabla de embeddings, formato q4 para Transformers.js |
| Idiomas soportados | 21: ar, bn, de, en, es, fa, fi, fr, hi, id, it, ja, ko, pt, ru, sw, te, th, tr, vi, zh |
| Licencia | MIT (datos de fine-tuning bajo CC BY 4.0) |
| Formato de pesos | safetensors, ONNX (Transformers.js) |
| Dimension del embedding | 384 |
| Tamano del vocabulario | 125.003 tokens (reducido a la mitad respecto al base) |
| Tamano del modelo | 139 MB sin comprimir; 31 MB comprimido; 26 MB en q4 para Transformers.js |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder BERT de 12 capas y 384 dimensiones de embedding. Sobre esa base se realizo un proceso de destilacion en dos rondas usando como profesores `BAAI/bge-m3` y `BAAI/bge-reranker-v2-m3`, con 327.337 preguntas del dataset `IrvinTopi/WebFAQHardNegatives` (WebFAQ 2.0 Hard Negatives). Tras la primera ronda se redujo el vocabulario a 125.003 tokens (la mitad del original) y se comprimio la tabla de embeddings a codigos ternarios; despues de una segunda ronda mas corta de destilacion, los pesos del encoder se cuantizaron a 4 bits con GPTQ sin entrenamiento adicional.

El coste de entrenamiento es notablemente bajo: 48 minutos de fine-tuning en una unica RTX 5050 (8 GB), dos horas adicionales para puntuar los datos con los modelos profesores en la misma GPU y 55 minutos en un MacBook Air (M4) para comprimir la tabla de embeddings. La seleccion del checkpoint final se hizo con NanoBEIR multilingue (ocho datasets no vistos por E5, en versiones traducidas para ar, de, es, fr, ja y ko).

## Capacidades

- Generacion de embeddings de texto de 384 dimensiones para busqueda semantica y similitud entre frases.
- Recuperacion multilingue en 21 idiomas, con convencion de prefijos `query: ` y `passage: `.
- Busqueda entre idiomas (por ejemplo, consulta en coreano contra documentos en ingles y japones, como muestra el ejemplo de la model card).
- Ejecucion en el navegador mediante Transformers.js con WebGPU o WASM (CPU), y en Python con Sentence Transformers.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un encoder de embeddings.
- No dispone de capacidades generativas: no produce texto, solo vectores.

## Casos de uso

- Busqueda semantica en el navegador: el modelo se descarga en 26 MB en formato q4 y se ejecuta con WebGPU o WASM, permitiendo busqueda semantica en una pagina web sin backend ni servidor de inferencia, util para documentacion, ayuda o catalogos de producto de bajo trafico.
- Atencion al cliente basada en FAQ: entrenado sobre WebFAQ, es adecuado para emparejar preguntas de usuarios con respuestas de una base de conocimiento, con prefijos `query:` y `passage:` y ranking por similitud coseno.
- Recuperacion multilingue en aplicaciones SaaS: con 21 idiomas y 512 tokens de contexto, permite que una consulta en un idioma recupere pasajes en otro, como demuestra el ejemplo coreano-ingles-japones de la model card.
- Busqueda en documentacion tecnica: el benchmark StackOverflowQA (0,834 frente a 0,819 del base) sugiere buen comportamiento en preguntas tecnicas en ingles; util para buscadores de foros, wikis y documentacion de API.
- Sistemas RAG ligeros en el cliente: al ser un encoder pequeno y cuantizable, puede generar embeddings de fragmentos de documentos en el dispositivo para un asistente local que luego consulte un LLM remoto o local.
- Clasificacion y deduplicacion de textos por similitud: los embeddings de 384 dimensiones permiten agrupar tickets, correos o comentarios por cercania semantica en pipelines de bajo coste.
- Filtrado previo a un re-ranker: por su velocidad (10 ms para 128 tokens en WebGPU en un Apple M4), puede actuar como primera etapa de recuperacion antes de un modelo de re-ranking mas costoso.

## Benchmarks y rendimiento

Los resultados publicados en la model card (nDCG@10 para recuperacion; las medias de MTEB usan solo tareas en idiomas soportados):

| Benchmark | multilingual-e5-small | simbol-embed-v0.1 |
|---|---|---|
| NanoBEIR (8 datasets, 7 idiomas) | 0,419 | **0,447** |
| MTEB retrieval (9 tareas) | 0,652 | **0,678** |
| MTEB semantic similarity (15 tareas) | 72,0 | **72,7** |
| MTEB pair classification (8 tareas) | **74,0** | 73,7 |

| Tarea MTEB retrieval | multilingual-e5-small | simbol-embed-v0.1 |
|---|---|---|
| AlloprofRetrieval (fr) | 0,271 | **0,451** |
| SpanishPassageRetrievalS2P (es) | 0,389 | **0,440** |
| NLPJournalAbsArticleRetrieval.V2 (ja) | 0,840 | **0,867** |
| PublicHealthQA (multilingue) | 0,784 | **0,804** |
| StackOverflowQA (en) | 0,819 | **0,834** |
| Ko-StrategyQA (ko) | 0,751 | **0,757** |
| CovidRetrieval (zh) | **0,728** | 0,727 |
| AutoRAGRetrieval (ko) | **0,801** | 0,771 |
| LegalQuAD (de) | **0,482** | 0,451 |

El autor senala que AlloprofRetrieval concentra la mayor parte de la ganancia en la media de MTEB retrieval: sin esa tarea, las medias son 0,699 frente a 0,706. El modelo empeora respecto al base en AutoRAGRetrieval (ko) y LegalQuAD (de).

Velocidad: en un navegador sobre Apple M4, 128 tokens tardan 10 ms con WebGPU y 121 ms con un hilo de CPU (E5: 9 ms y 115 ms), es decir, practicamente identico al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano, el modelo completo (139 MB en fp32/16) cabe en cualquier GPU con 1 GB de VRAM, y la version q4 (26 MB) en memoria de sistema o GPU integrada.
- GPU recomendadas: cualquier GPU consumer reciente sirve; el autor entreno en una RTX 5050 de 8 GB y midio inferencia en un Apple M4. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU (WASM, 121 ms por 128 tokens en un hilo en M4).
- Opciones de despliegue: Sentence Transformers (Python), Transformers.js (navegador, WebGPU o WASM), Text Embeddings Inference (TEI), endpoints compatibles.
- Latencia y throughput: 10 ms por 128 tokens en WebGPU (Apple M4) y 121 ms en CPU de un hilo; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| simbol-embed-v0.1 | 69,6 M | 512 tokens | 21 | NanoBEIR 0,447; MTEB retrieval 0,678 | MIT |
| intfloat/multilingual-e5-small | 118 M aprox. | 512 tokens | ~100 | NanoBEIR 0,419; MTEB retrieval 0,652 | MIT |
| BAAI/bge-m3 | 568 M | 8192 tokens | ~100 | Multilingue y multi-vector; no comparable directamente en estas tablas | MIT |

El modelo base `multilingual-e5-small` es la referencia directa: simbol-embed-v0.1 mejora en recuperacion y similitud semantica con un modelo mas pequeno y comprimible, pero pierde cobertura de idiomas (21 frente a ~100) y empeora en pair classification y en algunas tareas concretas. Frente a `BAAI/bge-m3` (que fue uno de los profesores de destilacion), simbol-embed-v0.1 es aproximadamente ocho veces mas pequeno y mucho mas rapido, a costa de un contexto de 512 tokens frente a 8192 y de un rendimiento inferior en recuperacion general. No se dispone de datos publicados que comparen simbol-embed-v0.1 con otros modelos de embeddings ligeros para navegador.

## Limitaciones y advertencias

- Version alfa (0.1): el autor advierte de que los vectores pueden cambiar en versiones 0.x posteriores, lo que invalidaria indices precalculados.
- Entrada truncada a 512 tokens; los pasajes de entrenamiento tenian como maximo 192 tokens, por lo que conviene dividir documentos largos.
- Vocabulario reducido a 21 idiomas: los idiomas no soportados pueden puntuar muy por debajo del modelo original.
- Los datos de fine-tuning solo cubren arabe, chino, ingles, frances, aleman, hindi, japones, coreano y espanol; el resto de idiomas soportados dependen de la transferencia del modelo base.
- Como en E5, textos no relacionados obtienen puntuaciones altas (0,789 en el ejemplo de la model card), por lo que las puntuaciones deben usarse para ordenar, no como umbral absoluto.
- No se ha probado en telefonos moviles, Safari ni Firefox.
- Riesgo de sesgo heredado del corpus WebFAQ y del modelo base; no se documentan analisis de sesgo.
- Licencia MIT para el modelo; los datos de fine-tuning estan bajo CC BY 4.0, lo que exige atribucion si se redistribuyen.
- No es un modelo generativo: no debe usarse para responder preguntas ni para tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moomoo3050/simbol-embed-v0.1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/IrvinTopi/WebFAQHardNegatives
- Dataset de evaluacion NanoBEIR multilingue: https://huggingface.co/datasets/LiquidAI/nanobeir-multilingual-extended
- Profesor BGE-M3: https://huggingface.co/BAAI/bge-m3
- Profesor re-ranker: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
- Libreria Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
