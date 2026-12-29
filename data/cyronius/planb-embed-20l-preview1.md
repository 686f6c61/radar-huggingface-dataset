# Cyronius/planb-embed-20l-preview1

## Resumen

`planb-embed-20l-preview1` es un modelo de embeddings multilingue de 485 millones de parametros desarrollado por Cyronius, derivado de `Qwen/Qwen3-Embedding-0.6B` mediante reentrenamiento y colapso de capas (layer collapse). Su particularidad es que proyecta directamente en el espacio vectorial de 4.096 dimensiones de `Qwen/Qwen3-Embedding-8B`, con truncamiento Matryoshka a 256, 512, 1.024 y 4.096 dimensiones, lo que permite compartir un unico indice vectorial entre distintos embedders del stack PlanB.

El modelo forma parte de la coleccion PlanB, una pipeline de RAG "CPU-first" disenada para ejecutarse sin GPU. La reduccion de 28 a 20 capas (colapsando en pares las capas 8 a 23 y "sanando" las capas fusionadas) elimina 126 millones de parametros de capa y ofrece, segun la model card, entre un 33 % y un 48 % menos de tiempo de inferencia en CPU que el modelo parent de 28 capas, manteniendo una fidelidad coseno de 0,954 respecto al parent.

Es relevante porque demuestra una via practica para desplegar busqueda semantica multilingue en hardware consumer o en servidores sin acelerador, manteniendo compatibilidad de espacio vectorial con un modelo de embeddings de 8B. La version es una preview (`preview1`) publicada el 29 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 20 capas (Qwen3, base `Qwen/Qwen3-Embedding-0.6B` reentrenado) con cabeza de proyeccion residual 1024 -> 4096 |
| Parametros totales | 484.619.264 (484,6 M); 329,3 M no-embedding |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificado en la model card; pesos en bf16; soporte TEI y `text-embeddings-inference` via tags del Hub |
| Idiomas soportados | en, es, pt, fr, de, it, nl, pl, ru, ja, ko, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 969 MB en bf16; repositorio de 1,0 GB) |

Desglose adicional de parametros (segun la model card): `embed_tokens` 155,3 M (vocabulario BPE de 151.669 tokens), 20 capas Transformer 314,6 M, cabeza de proyeccion residual 14,7 M (`1024 -> 4096` lineal + MLP GELU `1024 -> 2048 -> 4096`).

## Arquitectura y entrenamiento

Se parte de `Qwen/Qwen3-Embedding-0.6B` (QAwen3, 28 capas) y se reentrena para que escriba en el espacio de 4.096 dimensiones de `Qwen/Qwen3-Embedding-8B`. Despues se aplica un colapso de capas en pares sobre las capas 8 a 23 (esquema `[[0]..[7], [8,9]..[22,23], [24]..[27]]`), pasando de 28 a 20 capas, y se "sanan" las capas fusionadas. El checkpoint parent de 28 capas (`S06_b`) supera al `Qwen3-Embedding-0.6B` original en +5,1 puntos en descripciones globales y entre +7,5 y +7,9 puntos en busqueda y tarjetas en idiomas distintos del ingles.

El pooling es de ultimo token (`<|endoftext|>`) y las consultas usan el formato `Instruct: {instruction}\nQuery:{query}`, identico al de `Qwen3-Embedding-8B`. El entrenamiento Matryoshka cubre cortes de 256, 512, 1.024 y 4.096 dimensiones; la SDK recomienda 1.024 como corte por defecto y normaliza L2 automaticamente tras truncar. No se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de embeddings de texto multilingues para documentos y consultas, en 12 idiomas.
- Extraccion de features (`feature-extraction`) compatible con `text-embeddings-inference` y pipelines de transformers.
- Compatibilidad directa de espacio vectorial con `Qwen/Qwen3-Embedding-8B` (coseno comparable sin reindexar) y con el embedder "fast lookup" de PlanB.
- Truncamiento Matryoshka entrenado en 256, 512, 1.024 y 4.096 dimensiones, con normalizacion L2 integrada.
- Inferencia en CPU con hilos configurables (`threads=8` en el quickstart).
- No es un modelo generativo: no realiza tool calling, function calling, agentes ni razonamiento multi-paso.
- SDK propio en `planb_embed_20l.py` descargable desde el repositorio.

## Casos de uso

- Busqueda semantica multilingue en CPU: indexar documentacion en 12 idiomas y ejecutar consultas en castellano contra corpus en ingles o aleman gracias al espacio compartido con `Qwen3-Embedding-8B`.
- RAG de bajo coste en servidores sin GPU: usar el modelo como embedder en la fase de ingesta y consulta de una pipeline RAG, aprovechando la inferencia en CPU con 8 hilos.
- Indice vectorial unico multi-embedder: mezclar vectores generados por este modelo y por `Qwen3-Embedding-8B` en la misma base vectorial, evitando reindexaciones cuando se migra entre modelos.
- Deduplicacion y agrupamiento de documentos: generar embeddings a 256 o 512 dimensiones para clustering rapido de grandes volumenes con menor huella de almacenamiento.
- Soporte multi-idioma en atencion al cliente: recuperar articulos de ayuda similares entre consultas de usuarios en distintos idiomas y respuestas almacenadas en castellano.
- Filtrado semantico previo a un reranker: recuperar 16-20 candidatos con similitud coseno y BM25 (segun el diagrama de la pipeline PlanB) antes de pasar a `planb-slotrag-preview1`.
- Clasificacion de tickets o correos por similitud: comparar embeddings de mensajes entrantes con prototipos etiquetados para enrutamiento automatico.

## Benchmarks y rendimiento

Datos de la model card (400 chunks de test y 400 busquedas, 1.024 dimensiones, CPU bf16, 4 hilos). La tabla original esta truncada en la informacion disponible: solo se muestra la primera fila del parent.

| Modelo | Capas | Coseno vs 8B (chunks) | Coseno vs 8B (busquedas) | Coseno vs parent 28L | Chunks/s CPU (4 hilos) | Busquedas/s CPU (4 hilos) |
|---|---:|---:|---:|---:|---:|---:|
| Parent `S06_b` (28L reentrenado) | 28 | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible |
| `planb-embed-20l-preview1` | 20 | 0,879 | 0,847 | 0,954 | 33-48 % mas rapido que el parent de 28 capas (valor absoluto no disponible) | no disponible |

Otras cifras citadas en el texto de la model card: el parent supera a `Qwen3-Embedding-0.6B` stock en +5,1 puntos en descripciones globales y +7,5 a +7,9 puntos en busqueda y tarjetas en idiomas distintos del ingles. No se reportan MMLU, HumanEval ni GSM8K, al tratarse de un modelo de embeddings y no de generacion. Tiempo extremo a extremo de la pipeline completa en CPU: aproximadamente 0,4-1,5 s.

## Requisitos de hardware

- VRAM/RAM: alrededor de 969 MB para los pesos en bf16; ~1 GB de RAM en CPU. En fp16 serian ~970 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3050 6 GB, RTX 4060, RTX 4090, A100, H100); no requiere GPU para el caso de uso principal.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna de los ultimos 8 anos.
- Opciones de despliegue: transformers (SDK `planb_embed_20l.py` con `PlanBEmbed20L.from_pretrained(..., device="cpu")`), `text-embeddings-inference` (tag del Hub), compatible con endpoints. No se menciona soporte GGUF ni llama.cpp.
- Latencia y throughput: 33-48 % mas rapido que el parent de 28 capas en CPU con 4 hilos; cifras absolutas de chunks/s y busquedas/s no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Multilingue | Licencia | Notas |
|---|---:|---:|---|---|---|---|
| `Cyronius/planb-embed-20l-preview1` | 485 M | 256/512/1024/4096 (MRL) | no disponible | 12 idiomas | Apache 2.0 | Espacio vectorial de `Qwen3-Embedding-8B`; CPU-first |
| `Qwen/Qwen3-Embedding-0.6B` | ~0,6 B | 1024 | no disponible | multilingue | Apache 2.0 | Base del modelo; espacio de 1.024 dim incompatible |
| `Qwen/Qwen3-Embedding-8B` | 8 B | 4096 | no disponible | multilingue | Apache 2.0 | Referencia de calidad; costo 16x mayor de despliegue |
| `Cyronius/planb-slotrag-preview1` | 596 M | no aplica | no disponible | no disponible | Apache 2.0 | Complementario en la pipeline PlanB (pre-encoder + reranker) |

La comparativa de rendimiento entre el modelo y las alternativas de Qwen es indirecta: la model card solo reporta que el parent `S06_b` supera al `Qwen3-Embedding-0.6B` stock en +5,1 a +7,9 puntos en metricas de recuperacion. No se dispone de tablas de benchmark publicas del propio `planb-embed-20l-preview1` frente a los modelos oficiales de Qwen.

## Limitaciones y advertencias

- Version preview: el autor la etiqueta como `preview1`, sin garantias de estabilidad de API ni de pesos futuros; 0 descargas y 0 likes en el momento de la consulta sugiere validacion limitada por parte de la comunidad.
- Incompatibilidad con `Qwen3-Embedding-0.6B`: los vectores de ambos modelos no son comparables; reutilizar un indice creado con el modelo stock requiere reindexar.
- Dependencia de un SDK externo: el uso completo depende de `planb_embed_20l.py` descargado del repositorio; no hay integracion oficial en librerias de terceros documentada.
- Perdida de fidelidad: coseno de 0,954 respecto al parent y 0,847-0,879 respecto a `Qwen3-Embedding-8B`; usarlo como sustituto de 8B implica perdida medible en recuperacion.
- Longitud de contexto no documentada: hay que verificar experimentalmente el limite efectivo de tokens por entrada.
- Uso generativo no soportado: es un `feature-extraction`, no un generador; aplicarlo como modelo de chat produciria resultados sin sentido.
- Sesgos linguisticos: aunque se listan 12 idiomas, no se documenta el equilibrio del corpus de entrenamiento ni el rendimiento por idioma.
- Alucinacion: no aplica a la generacion de texto, pero si a la recuperacion, donde los fallos se manifiestan como candidatos irrelevantes que pueden propagar errores al sintetizador.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la compatibilidad de la licencia del modelo base y de los datasets del ecosistema Qwen antes de produccion.

## Enlaces

- Modelo: https://huggingface.co/Cyronius/planb-embed-20l-preview1
- Coleccion PlanB: https://huggingface.co/collections/Cyronius/planb-6b3310d9c3ba1867c9614817
- Modelo complementario: https://huggingface.co/Cyronius/planb-slotrag-preview1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Espacio vectorial objetivo: https://huggingface.co/Qwen/Qwen3-Embedding-8B
