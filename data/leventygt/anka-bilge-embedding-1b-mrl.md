# LeventYgt/Anka-Bilge-Embedding-1B-MRL

## Resumen

Anka-Bilge-Embedding-1B-MRL es un adaptador de proyección residual de 32 MB en formato safetensors que se monta sobre el modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario independiente LeventYgt como contribución de la comunidad, sin respaldo oficial del organismo turco. El adaptador resuelve dos carencias prácticas del modelo base para RAG en producción: la ausencia de soporte nativo de Matryoshka (dimensiones truncables), cuantización INT8 y embeddings binarios de 1 bit, y el sesgo hacia solapamiento literal de palabras en expresiones idiomáticas y refranes turcos no composicionales.

Técnicamente es un adaptador de proyección entrenado sobre una base ortogonal SVD/PCA de embeddings turcos, con entrenamiento conjunto en dimensiones `[256, 512, 1024, 2048]`, destilación de geometría, tripletas asimétricas de recuperación y alineación binaria mediante Straight-Through Estimator. Incluye además un módulo Python (`idiom_fusion.py`) con un detector morfológico de expresiones idiomáticas sobre un léxico de 1.197 entradas TDK/Wiktionary que fusiona la definición figurada con el vector contextual.

Su relevancia es doble: demuestra que un adaptador de 32 MB puede reducir el consumo de memoria de 7,81 GB a 488 MB (INT8, 512d) o 61 MB (binario, 512d) por millón de fragmentos, manteniendo la calidad de recuperación, y aborda el problema específico del turco con expresiones idiomáticas que los embeddings neuronales puros no capturan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyección residual sobre transformer de embeddings (base: Bilge-embedding-1B) |
| Parametros totales | 32 MB en safetensors (adaptador); modelo base: 1B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Matryoshka `[256, 512, 1024, 2048]`, INT8 (16x-32x), binario 1-bit (64x-128x), float32 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (adaptador); GGUF requerido para el modelo base en despliegue local |

## Arquitectura y entrenamiento

El adaptador se inicializa desde una base ortogonal SVD/PCA calculada sobre embeddings turcos y se entrena de forma conjunta en las cuatro dimensiones Matryoshka `[256, 512, 1024, 2048]`. El entrenamiento combina destilación de geometría (para preservar las relaciones del espacio original), tripletas asimétricas de recuperación (query-documento con asimetría), calibración continua sobre STS-B en turco y alineación binaria de 1 bit mediante Straight-Through Estimator. Los splits de entrenamiento (`emrecan/nli_tr_for_simcse`, `figenfikri/stsb_tr` train y 500 expresiones idiomáticas turcas disjuntas) tienen un 0 % de solapamiento verificado con todos los conjuntos de evaluación.

El segundo componente es `idiom_fusion.py`, un detector sensible a la flexión morfológica que opera sobre un léxico de 1.197 expresiones y refranes turcos extraídos de TDK y Wiktionary (`data/tdk_idioms_lexicon.json`). Cuando detecta una expresión idiomática conjugada o exacta en el texto, fusiona el embedding de su definición figurada con el vector contextual. El motor completo (adaptador + fusión de expresiones) se evalúa por separado del adaptador neuronal puro (sin consulta al léxico) para mantener la transparencia de los resultados.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación (pipeline `feature-extraction`).
- Embeddings Matryoshka truncables a 256, 512, 1024 y 2048 dimensiones sin reentrenamiento.
- Cuantización INT8 (16x-32x de compresión) y binaria de 1 bit (64x-128x) con alineación entrenada.
- Detección morfológica de expresiones idiomáticas y refranes turcos con conjugaciones.
- Fusión de definiciones figuradas con el vector contextual para desambiguar expresiones no composicionales.
- Manejo robusto de morfología turca (100 % en el conjunto de 14 pruebas morfológicas).
- Soporte bilingüe turco-inglés.
- Recuperación asimétrica query-documento.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.

## Casos de uso

- RAG sobre corpus turcos a gran escala: con `512d INT8` un millón de fragmentos ocupa 488 MB en lugar de 7,81 GB, lo que permite desplegar índices vectoriales densos en servidores modestos o incluso en memoria de GPU consumer.
- Búsqueda semántica en atención al cliente turca: el adaptador mantiene el 100 % de precisión en el conjunto RAG de 40 documentos y el 91,7 % en STS-B-TR, adecuado para recuperar respuestas de una base de conocimiento con jerga y expresiones coloquiales.
- Indexación de documentación legal o técnica en turco: el motor completo logra 0 falsos positivos en 100 textos técnicos, jurídicos y de noticias, por lo que es apto para corpus donde la precisión importa.
- Sistemas de búsqueda con restricciones de memoria extrema: el modo `512d binary` (61 MB por millón) permite desplegar recuperación semántica en dispositivos embebidos o en capas de caché de bajo coste.
- Procesamiento de contenido periodístico y literario turco: la fusión de expresiones idiomáticas eleva la precisión en expresiones conjugadas del 50 % al 100 % en el conjunto de 10 pruebas, útil para deduplicación y clustering temático de noticias.
- Deduplicación y agrupación de reseñas o tickets: el modelo base ya destaca en morfología turca (14/14 frente a 4/14 de Qwen3-Embedding-0.6B), y el adaptador conserva ese 100 % en todas las configuraciones.
- Filtrado de proximidad en pipelines de moderación: la combinación de embeddings binarios rápidos y el adaptador permite una primera pasada de bajo coste antes de un reranking más caro.

## Benchmarks y rendimiento

Resultados publicados en la model card (`eval/v2_benchmark_results.json`), con 0 % de solapamiento entre entrenamiento y evaluación:

| Configuración | Formato y dim | Compresión | RAM 1M docs | Score 8 ejes | Morph (14) | RAG 40 docs (P@1) | STS-B-TR (300) | Exp. conjugadas (10) | Exp. held-out (100 P@1) | Exp. trampa (15) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bilge-embedding-1B base | 2048d float32 | 1x | 7.812 MB | 74,00 | 100,0 % | 100,0 % | 92,3 % | 50,0 % | 44,0 % | 0,0 % |
| Bilge-embedding-1B base | 256d float32 | 8x | 977 MB | 71,15 | 92,9 % | 95,0 % | 91,2 % | 40,0 % | 38,0 % | 0,0 % |
| Bilge-embedding-1B base | 512d binary | 128x | 61 MB | 70,62 | 92,9 % | 100,0 % | 91,0 % | 50,0 % | 40,0 % | 0,0 % |
| Adaptador neuronal puro | 512d int8 | 16x | 488 MB | 76,89 | 100,0 % | 100,0 % | 91,6 % | 70,0 % | 53,0 % | 0,0 % |
| Adaptador neuronal puro | 256d float32 | 8x | 977 MB | 76,78 | 100,0 % | 100,0 % | 91,6 % | 70,0 % | 52,0 % | 0,0 % |
| Adaptador neuronal puro | 512d binary | 128x | 61 MB | 76,57 | 100,0 % | 100,0 % | 89,0 % | 90,0 % | 40,0 % | 13,3 % |
| Motor completo (+ fusión) | 2048d float32 | 1x | 7.812 MB | 97,50 | 100,0 % | 100,0 % | 91,6 % | 100,0 % | 99,0 % | 100,0 % |
| Motor completo (+ fusión) | 512d int8 | 16x | 488 MB | 97,52 | 100,0 % | 100,0 % | 91,7 % | 100,0 % | 99,0 % | 100,0 % |
| Motor completo (+ fusión) | 256d int8 | 32x | 244 MB | 97,10 | 100,0 % | 100,0 % | 91,7 % | 100,0 % | 99,0 % | 100,0 % |
| Motor completo (+ fusión) | 1024d binary | 64x | 122 MB | 95,98 | 100,0 % | 100,0 % | 89,6 % | 100,0 % | 99,0 % | 100,0 % |
| Motor completo (+ fusión) | 512d binary | 128x | 61 MB | 93,82 | 100,0 % | 100,0 % | 89,1 % | 100,0 % | 99,0 % | 93,3 % |

Datos adicionales citados en la model card: el modelo base `Bilge-embedding-1B` obtiene 14/14 en morfología frente a 4/14 de Qwen3-Embedding-0.6B, y 1,58 tokens/palabra frente a 3,51 del mismo modelo.

## Requisitos de hardware

- El adaptador en sí ocupa 32 MB en safetensors; el coste real lo determina el modelo base de 1B parámetros.
- Inferencia del modelo base en float32: en torno a 4 GB de VRAM; en Q8_0 GGUF, aproximadamente 1-1,5 GB; en cuantizaciones menores, menos de 1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más para el modelo base cuantizado (GTX 1050 4 GB es el hardware de referencia de las pruebas); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en GTX 1050 4 GB y superiores con cuantización GGUF.
- Despliegue: `llama-server` de llama.cpp con un GGUF del modelo base (por ejemplo `risorc-Bilge-embedding-1B-Q8_0.gguf`), configurado mediante las variables `LLAMA_SERVER_BIN` y `BILGE_GGUF_PATH`. El adaptador se carga desde el SDK Python (`engine.py`).
- Memoria del índice vectorial: 488 MB por millón de fragmentos en `512d INT8` y 61 MB en `512d binary`, según los datos del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Anka-Bilge-Embedding-1B-MRL | 1B + adaptador 32 MB | no disponible | tr, en | bilge-community-1.0 | Matryoshka, INT8 y binario nativos; fusión de expresiones idiomáticas |
| BILGEM-AI/Bilge-embedding-1B | 1B | no disponible | tr, en | bilge-community-1.0 | Modelo base; sin Matryoshka, INT8 ni binario nativos; 50 % en expresiones conjugadas |
| Qwen3-Embedding-0.6B | 0,6B | no disponible | multilingüe | Apache 2.0 | 4/14 en morfología turca y 3,51 tokens/palabra según las pruebas del autor |

## Limitaciones y advertencias

- Proyecto comunitario independiente: no está creado, respaldado ni patrocinado por TÜBİTAK ni por TÜBİTAK BİLGEM, pese a derivar de su modelo.
- La licencia `bilge-community-1.0` es de tipo "other"; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- El adaptador por sí solo no genera texto: es un componente de embeddings y requiere el modelo base y, para el motor completo, `llama-server` de llama.cpp con un GGUF compatible.
- La fusión de expresiones idiomáticas depende de un léxico cerrado de 1.197 entradas; expresiones fuera de ese léxico no se benefician de la mejora (el adaptador neuronal puro baja al 40-53 % en expresiones held-out).
- El modo binario de 512d reduce el score global a 93,82 (frente a 97,52 en INT8) y el STS-B-TR a 89,1 %; es un compromiso de memoria, no una mejora de calidad.
- Los benchmarks son locales, con hardware consumer y conjuntos de evaluación propios del autor; no hay validación externa ni comparación con estándares como MTEB.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en la detección de expresiones idiomáticas fuera de los conjuntos de prueba.
- Soporte limitado a turco e inglés; no se han publicado resultados en otros idiomas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB reportado, lo que sugiere que los pesos pueden no estar completamente subidos o que las métricas aún no se han actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/LeventYgt/Anka-Bilge-Embedding-1B-MRL
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
