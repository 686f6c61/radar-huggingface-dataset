# naiss-se/nordic-embed-saga-v2

## Resumen

`naiss-se/nordic-embed-saga-v2` es un modelo de embeddings de texto de tipo bi-encoder orientado a similitud semantica y recuperacion de informacion, desarrollado por el equipo NAISS (National Academic Infrastructure for Supercomputing in Sweden). Se construye por fusion en el espacio de pesos a partir de `naiss-se/sv-embed-saga-v2` (50%), `nordic-embed-saga-v1` (35%) y `nordic-embed-saga-v2` (15%), tomando como inicializacion el modelo base `SagaEmbed/saga-embed_v1`, un bi-encoder Matryoshka de 404M parametros creado por Niclas Hertzberg.

El objetivo del modelo es ofrecer representaciones densas de alta calidad para las tres lenguas escandinavas continentales (sueco, danes y noruego) ademas del ingles, en un unico checkpoint compacto de ~395M parametros. Segun la model card, supera tanto a su base `SagaEmbed/saga-embed_v1` como a `sv-embed-saga-v2` en las tres lenguas nativas, con un macro promedio Pan-Nordico de 70,51 frente a 69,98 del base.

Su relevancia actual radica en que cubre un hueco practico: la mayoria de los modelos de embeddings de referencia estan optimizados para ingles o multilingue general, con rendimiento inferior en lenguas nordicas. Este modelo ofrece una alternativa Apache 2.0, con datos de entrenamiento de licencia abierta y cuantizable para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (ModernBERT) con embeddings Matryoshka |
| Parametros totales | 394.781.696 (~395M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | sueco (sv), danes (da), noruego (no), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en la arquitectura ModernBERT, heredada de `SagaEmbed/saga-embed_v1`. Incorpora embeddings de tipo Matryoshka, lo que permite truncar la dimensionalidad de salida a costa de cierta perdida de calidad, util para reducir coste de almacenamiento e indexacion vectorial. El checkpoint final se obtiene por fusion en el espacio de pesos (weight-space merging) con proporciones 50/35/15 de tres modelos de la familia, un enfoque que evita un reentrenamiento completo y aprovecha especializaciones ya existentes.

Los datos de entrenamiento son de licencia abierta o dominio publico nordico (CC0), complementados con datos sinteticos generados por modelos de pesos abiertos. Se incluyen `danish-foundation-models/swedish-dynaword` (pasajes semilla en sueco, CC0), `liu-nlp/swedish-idioms` (pares idiomaticos, Apache 2.0) y `DDSC/nordic-embedding-training-data` (tripletas contrastivas sueco/danes/noruego). Se excluyeron explicitamente libros y archivos de noticias con copyright, sentencias judiciales suecas (`COURTS`), decisiones del JO (`jo_tillsyn`), datos personales y todos los conjuntos de evaluacion MTEB/EuroEval, con decontaminacion por hash exacto y n-gramas de 13 tokens antes del entrenamiento. No se documenta en la informacion disponible el uso de RLHF o DPO; el entrenamiento es contrastivo tipico de sentence-transformers.

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica y recuperacion densa.
- Soporte multilingue nativo para sueco, danes, noruego e ingles en un unico espacio vectorial.
- Embeddings Matryoshka: permite truncar dimensiones para indexacion economica.
- Alineacion de pares idiomaticos en sueco gracias al dataset de idioms.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles (segun tags del Hub).
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de representacion.
- No dispone de vision ni audio.

## Casos de uso

- Busqueda semantica en corpus nordicos: indexar documentacion, articulos o bases de conocimiento en sueco, danes o noruego y recuperar por similitud con `normalize_embeddings=True`, aprovechando el rendimiento equilibrado en las tres lenguas.
- RAG multilingue para administraciones publicas nordicas: usar el modelo como retriever sobre normativa y textos oficiales en varias lenguas sin mantener un indice por idioma.
- Deduplicacion y clustering de documentos: agrupar noticias, tickets o registros por similitud coseno en un espacio comun para las cuatro lenguas soportadas.
- Clasificacion de texto por vecino mas cercano: entrenar clasificadores ligeros (kNN o regresion logistica) sobre embeddings congelados para moderacion o etiquetado tematico.
- Sistemas de recomendacion de contenido: calcular similitud entre consultas de usuario y catalogo editorial en sueco o danes con baja latencia por el tamano compacto del modelo.
- Filtrado previo en pipelines de atencion al cliente: reducir candidatos antes de un LLM generativo, ahorrando coste de inferencia en contextos con muchos documentos nordicos.
- Evaluacion de similitud de pares en tareas linguisticas: deteccion de parafrasis o alineacion de traducciones entre lenguas escandinavas.

## Benchmarks y rendimiento

Resultados internos en `bf16` sobre NVIDIA H200 con `mteb 2.28.6`, suite sueca propia (NAISS-SweEmbed v1, 10 tareas) mas las 8 tareas danesas y 13 noruegas de `MTEB(Scandinavian, v1)`:

| Modelo (404M) | Macro Pan-Nordico | Sueco (10 tareas) | Danes (8 tareas) | Noruego (13 tareas) |
|---|---|---|---|---|
| `naiss-se/nordic-embed-saga-v2` | 70,51 | 81,83 | 67,65 | 62,05 |
| `naiss-se/sv-embed-saga-v2` | 70,34 | 81,62 | 67,54 | 61,85 |
| `SagaEmbed/saga-embed_v1` (base) | 69,98 | 81,27 | 66,93 | 61,74 |

Las mejoras respecto al base son de +0,53 puntos macro, +0,56 en sueco, +0,72 en danes y +0,31 en noruego. Se trata de una evaluacion interna, no verificada de forma independiente por el lider de MTEB.

## Requisitos de hardware

- VRAM estimada: ~0,8 GB en bf16/fp16 para los ~395M parametros; ~1,6 GB en fp32; menos de 0,5 GB en cuantizacion de 8 bits si se aplica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 y H200 para alto throughput por lotes; RTX 4090, RTX 3090, RTX 4060 Ti para uso en produccion moderada.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso CPU para lotes pequenos.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag `endpoints_compatible`), `vLLM` en modo embedding, `Ollama` mediante importacion GGUF si se convierte, `llama.cpp` tras conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia sub-10 ms por frase en GPU moderna con lotes de 32, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro Pan-Nordico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/nordic-embed-saga-v2` | 395M | no disponible | 70,51 | Apache 2.0 | Hugging Face |
| `naiss-se/sv-embed-saga-v2` | 395M | no disponible | 70,34 | Apache 2.0 | Hugging Face |
| `SagaEmbed/saga-embed_v1` | 404M | no disponible | 69,98 | Apache 2.0 | Hugging Face |
| `naiss-se/nordic-saga-large` | 4,0B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La familia NAISS incluye ademas `naiss-se/global-saga` (27B, base `microsoft/harrier-oss-v1-27b`, licencia MIT) para cobertura global. No se dispone de datos comparativos frente a modelos de embeddings multilingues de referencia como `intfloat/multilingual-e5` o `BAAI/bge-m3` en las tareas nordicas evaluadas.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni razona; no debe usarse como LLM.
- Cobertura linguistica limitada a sueco, danes, noruego e ingles; el rendimiento fuera de estas lenguas no esta documentado.
- Los benchmarks son internos del autor, con una suite sueca propia pendiente de merge upstream (`mteb#6144`); no han sido validados por el lider de MTEB.
- La longitud de contexto no se especifica en la model card; conviene verificar el maximo de tokens del tokenizer ModernBERT antes de indexar documentos largos.
- Riesgo de sesgo derivado de los corpus nordicos de dominio publico y de los datos sinteticos generados por modelos abiertos.
- Aunque la licencia es Apache 2.0, los datos de entrenamiento incluyen conjuntos con licencias especificas (CC0, Apache 2.0) que conviene revisar para usos muy regulados.
- Al ser un modelo de 2026 con 0 descargas y 0 likes en el momento de la consulta, carece de validacion comunitaria independiente; conviene probarlo en el dominio propio antes de produccion.
- La fusion en espacio de pesos puede heredar sesgos de los tres modelos origen; no hay evaluacion de robustez ante dominios especializados (legal, medico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/nordic-embed-saga-v2
- Modelo base: https://huggingface.co/SagaEmbed/saga-embed_v1
- Variante sueca: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Variante grande (4B): https://huggingface.co/naiss-se/nordic-saga-large
- Variante global (27B): https://huggingface.co/naiss-se/global-saga
- Dataset sueco Dynaword: https://huggingface.co/datasets/danish-foundation-models/swedish-dynaword
- Dataset de idioms suecos: https://huggingface.co/datasets/liu-nlp/swedish-idioms
- Dataset nordico de entrenamiento: https://huggingface.co/datasets/DDSC/nordic-embedding-training-data
- Perfil del autor del modelo base: https://huggingface.co/nicher92
- Repositorio MTEB (referencia de evaluacion): https://github.com/embeddings-benchmark/mteb
