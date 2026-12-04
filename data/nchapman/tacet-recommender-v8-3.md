# nchapman/tacet-recommender-v8.3

## Resumen

Tacet Recommender v8.3 es un sistema de recomendación musical nativo de MusicBrainz, escrito en Rust y distribuido como un conjunto de bundles autocontenidos. Lo desarrolla el usuario nchapman y se publica bajo licencia MIT. No es un modelo de lenguaje generativo al uso, sino un motor de recuperación de información que combina un espacio de embeddings multivista de 512 dimensiones con índices HNSW binarios y modelos ONNX auxiliares para búsqueda por "vibe" en lenguaje natural y proyección de pistas nuevas (cold start).

El sistema resuelve el problema de recomendar música sobre un catálogo estructurado de MusicBrainz sin depender de servicios de terceros ni de datos de audio. La versión 8.3 elimina por completo las características de audio de terceros (ya no hay payloads `audio_features` ni `audio_filters`), de modo que el contenido de ACARec pasa a ser exclusivamente metadata (géneros, indicadores de título, duración y año). Los embeddings, los índices ANN y los pesos ONNX son idénticos a los de la versión 8.2.

Se ofrecen tres variantes según el presupuesto de memoria: `full` (3,25 GB, 1,68 millones de pistas), `lite` (1,03 GB, 400 000 pistas) y `mini` (526 MB, 100 000 pistas). La variante `mini` se rediseñó con una mezcla de 100k pistas, 80k LPs y 80k artistas, optimizada mediante un barrido sobre 41 presupuestos candidatos para maximizar el Recall@20 de estantería de álbumes y la cobertura de biblioteca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Espacio de embeddings multivista de 512 dimensiones + HNSW binario (USearch) + codificadores ONNX (texto INT8 y proyector cold-start) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (variante full), NF4 + RHT (variantes lite y mini), INT8 para los modelos ONNX |
| Idiomas soportados | multilingue en el codificador de vibe (basado en intfloat/multilingual-e5-small); el resto del sistema es independiente del idioma |
| Licencia | MIT (pesos y artefactos); metadata MusicBrainz CC0 1.0; codificador de texto MIT |
| Formato de pesos | SQLite, USearch HNSW, arrays NumPy (.npy) y ONNX |

## Arquitectura y entrenamiento

El núcleo es un espacio de embeddings compartido y normalizado en L2 de 512 dimensiones en el que se proyectan pistas (MBID de recording), álbumes (MBID de release-group), artistas (MBID de artist) y géneros. El espacio se entrena a partir de co-ocurrencia de playlists a gran escala rastreada en servicios musicales públicos, junto con metadata de catálogo y relaciones de MusicBrainz. La recuperación de candidatos usa grafos HNSW con transformada de Hadamard aleatorizada de 1 bit (`B1 + RHT`), y el reordenamiento se hace con embeddings cuantizados mapeados en memoria: int8 en la variante full y NF4 + RHT en lite y mini.

Sobre ese espacio se apoyan dos componentes ONNX. El primero es el codificador de vibe en lenguaje natural (`vibe_encoder_int8.onnx` más `vibe_head.onnx`), que mapea descripciones libres de estado de ánimo o estilo al espacio musical de 512 dimensiones usando una cuantización INT8 de `intfloat/multilingual-e5-small` seguida de una cabeza de proyección también INT8. El segundo es el proyector de cold start (`acarec_audio.onnx`), que proyecta pistas no vistas atendiendo sobre el catálogo conocido del artista mediante características de contenido exclusivamente metadata; las dimensiones de entrada de audio se mantienen a cero. No se documentan en la información disponible detalles sobre volumen de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Recomendación musical sobre catálogo MusicBrainz con resolución de entidades por MBID, ISRC y alias.
- Búsqueda por "vibe" en lenguaje natural: descripciones libres de mood o estilo se proyectan directamente al espacio de 512 dimensiones mediante el codificador ONNX multilingüe.
- Recuperación aproximada de vecinos sobre pistas, álbumes (LPs de estudio) y artistas mediante índices HNSW binarios con reordenamiento cuantizado.
- Proyección de pistas nuevas no vistas (cold start) a partir del catálogo conocido del artista y características de metadata.
- Navegación por grafo de relaciones de artistas (autoalias, proyectos paralelos, actos relacionados) mediante `artist_graph.json`.
- Filtrado y resolución por género (878 géneros en las tres variantes).
- Fallback de álbum a artista para resolver demanda no cubierta (98 % de los álbumes de demanda resuelven en la variante mini).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un motor de recuperación, no un LLM.

## Casos de uso

- Aplicación de escritorio o embebida centrada en álbumes: la variante `mini` (526 MB, ~880 MB en caliente) cabe en un VPS de 1 GB de RAM, una Raspberry Pi o una app de escritorio, y ofrece búsqueda por vibe y recomendación de estantería de álbumes sin conexión a servicios externos.
- Servidor de recomendación en producción: la variante `full` (3,25 GB, 1,68 millones de pistas) con embeddings int8 y más de 4 GB de RAM permite atender un catálogo completo con recuperación HNSW de baja latencia.
- Búsqueda por estado de ánimo en interfaces conversacionales: el usuario escribe una descripción libre en cualquiera de los idiomas cubiertos por `multilingual-e5-small` y el sistema devuelve pistas del espacio musical, útil para asistentes de voz o chats de descubrimiento musical.
- Enriquecimiento de catálogos propios: proyectar pistas nuevas con `acarec_audio.onnx` a partir de metadata del artista permite incorporar lanzamientos recientes sin reentrenar el espacio de embeddings.
- Sistemas de descubrimiento de artistas relacionados: el grafo de relaciones de MusicBrainz más los índices de artistas permiten construir recomendaciones de "artistas similares" con resolución de alias y proyectos paralelos.
- Despliegue en pipelines de datos musicales: al ser stateless y puro Rust, el servidor (`tacet-rec-server`) puede integrarse en un backend existente exponiendo una API HTTP en el puerto configurado, sin estado de usuario ni almacenamiento de audio.
- Prototipado e investigación en recuperación de información: los índices binarios RHT y las variantes cuantizadas sirven como banco de pruebas para técnicas de recuperación aproximada con presupuestos de memoria ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona métricas internas de selección de la mezcla de la variante mini (Recall@20 de estantería de álbumes y cobertura de biblioteca del 98 % sobre álbumes de demanda), sin cifras absolutas ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM/RAM estimada: `full` requiere al menos 4 GB de RAM en servidor; `lite` ronda 1,4 GB de RSS en caliente; `mini` unos 880 MB de huella en caliente y cabe en un VPS de 1 GB.
- GPU: no se documenta uso de GPU; los modelos ONNX son INT8 y están pensados para inferencia en CPU. No se especifican GPU recomendadas (A100, H100, RTX 4090).
- Consumer: la variante `mini` está explícitamente pensada para Raspberry Pi, apps de escritorio embebidas y VPS pequeños; `lite` es la opción por defecto para portátiles y servidores generales.
- Despliegue: servidor propio en Rust (`tacet-rec-server`) que sirve el bundle; descarga de bundles mediante `./scripts/download-bundle.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de sistema).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye sistemas comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; cualquier expectativa de LLM es incorrecta.
- La cobertura del catálogo depende de MusicBrainz; pistas o artistas ausentes no se pueden recomendar salvo mediante el proyector de cold start, que solo usa metadata y el catálogo conocido del artista.
- La versión 8.3 elimina las características de audio: la calidad de la proyección cold start y de la recomendación de contenido descansa únicamente en metadata (géneros, título, duración, año).
- El codificador de vibe está cuantizado a INT8, lo que puede degradar ligeramente la fidelidad semántica frente al modelo original `multilingual-e5-small`.
- Los idiomas cubiertos por la búsqueda en lenguaje natural dependen de `multilingual-e5-small`; no se detalla la lista exacta en la información disponible.
- Licencia MIT para pesos y artefactos, pero la metadata subyacente es CC0 de MusicBrainz y el codificador de texto es MIT; conviene verificar el cumplimiento en redistribuciones.
- El repositorio registra 0 descargas y 0 likes, y no hay pipeline declarado: es un artefacto reciente y poco validado por la comunidad, sin benchmarks públicos.
- No se han publicado resultados de benchmarks ni métricas de latencia, por lo que la evaluación en producción requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/tacet-recommender-v8.3
- Repositorio del proyecto: https://github.com/nchapman/tacet-recommender
- Codificador de texto base: https://huggingface.co/intfloat/multilingual-e5-small
