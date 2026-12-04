# nchapman/tacet-recommender-v8.2

## Resumen

Tacet Recommender v8.2 es un sistema de recomendación musical empaquetado en formato de bundles autocontenidos, desarrollado por el autor independiente nchapman. No se trata de un modelo de lenguaje generativo, sino de un motor de recuperación de información que combina un espacio de embeddings musicales de 512 dimensiones con índices HNSW binarios y cuantizados para búsqueda por similitud. El proyecto se distribuye como pesos precompilados para el motor Tacet Recommender, escrito en Rust y nativo de MusicBrainz.

El sistema resuelve el problema de la recomendación musical a partir de metadatos estructurados y descripciones libres de mood o vibe, sin necesidad de audio ni datos de usuario. Integra tres componentes principales: un espacio de embeddings multi-vista (pistas, álbumes, artistas y géneros), un codificador de texto multilingüe cuantizado a INT8 que proyecta descripciones en lenguaje natural al espacio musical, y un proyector de arranque en frío para pistas no vistas.

La relevancia actual del bundle radica en su empaquetado autocontenido y su eficiencia: la variante mini ocupa 474 MB y funciona con unos 780 MB de RSS, lo que permite desplegar recomendación musical basada en embeddings en una Raspberry Pi o en una VPS de 1 GB de RAM. La versión completa cubre 1,68 millones de pistas y 182.029 artistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de recuperación con embeddings de 512 dimensiones, índices HNSW con transformada de Hadamard aleatorizada (B1 + RHT) y cabezas ONNX de proyección |
| Parametros totales | No disponible (el bundle full ocupa 3,25 GB, el lite 1,03 GB y el mini 474 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto de tokens; el codificador de texto deriva de multilingual-e5-small) |
| Tipos de cuantizacion | int8 con escalas (full), NF4 + RHT (lite y mini), INT8 en los modelos ONNX |
| Idiomas soportados | Multilingüe en la búsqueda por vibe (codificador derivado de intfloat/multilingual-e5-small); metadatos MusicBrainz en sus idiomas originales |
| Licencia | MIT (pesos y artefactos); metadatos MusicBrainz CC0 1.0; codificador de texto MIT |
| Formato de pesos | ONNX, NumPy (.npy), USearch HNSW, SQLite, JSON |

## Arquitectura y entrenamiento

El sistema se articula en torno a un espacio de embeddings musicales de 512 dimensiones, normalizado en L2, en el que se proyectan pistas (MBID de recording), álbumes (MBID de release-group), artistas (MBID de artist) y géneros. El espacio se entrena a partir de co-ocurrencia de listas de reproducción a gran escala, rastreadas en servicios musicales públicos, junto con metadatos del catálogo MusicBrainz y sus relaciones. La recuperación de candidatos emplea grafos HNSW sobre representaciones binarias de 1 bit con transformada de Hadamard aleatorizada (B1 + RHT), y el reordenamiento se realiza con embeddings int8 mapeados en memoria (variante full) o NF4 + RHT (variantes lite y mini).

La búsqueda por lenguaje natural se implementa con `vibe_encoder_int8.onnx`, una cuantización INT8 del codificador multilingüe intfloat/multilingual-e5-small, seguida de una cabeza de proyección INT8 (`vibe_head.onnx`) que mapea la representación textual al espacio musical compartido. Para pistas no vistas, `acarec_audio.onnx` actúa como proyector de arranque en frío a partir de características de audio estructuradas o del contexto de artista conocido. No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, algo por otra parte ajeno a un sistema de recuperación.

## Capacidades

- Búsqueda de similitud musical sobre 1,68 millones de pistas, 500.384 álbumes (321.270 LP de estudio) y 182.029 artistas en la variante full.
- Búsqueda por descripción libre de mood o vibe en lenguaje natural, gracias al codificador multilingüe cuantizado.
- Recuperación multi-entidad: pistas, álbumes, artistas y géneros comparten el mismo espacio de 512 dimensiones.
- Arranque en frío de pistas no vistas mediante proyección desde características de audio o contexto de artista.
- Resolución de identificadores mediante ISRC, alias y MBID en la base de datos SQLite incluida.
- Grafo de relaciones de artistas (autoalias, proyectos paralelos, actos relacionados) en `artist_graph.json`.
- Funcionamiento sin estado y sin datos de usuario, audio ni letras.
- No es un modelo generativo: no produce texto, código ni razonamiento; su salida son vecinos en el espacio de embeddings.

## Casos de uso

- Motor de recomendación para un servicio de streaming autoalojado: el bundle lite se despliega detrás de una API Rust y sirve recomendaciones de pistas y álbumes por similitud con un consumo de memoria de aproximadamente 1,4 GB, adecuado para servidores generales.
- Búsqueda por vibe en una aplicación de descubrimiento musical: el usuario escribe una descripción de estado de ánimo en cualquier idioma soportado por multilingual-e5-small y el sistema devuelve pistas del espacio compartido sin necesidad de etiquetado manual.
- Recomendación en dispositivos de recursos limitados: la variante mini (474 MB, unos 780 MB de RSS) cabe en una VPS de 1 GB, una Raspberry Pi o una aplicación de escritorio embebida.
- Enriquecimiento de catálogos propios: el proyector de arranque en frío permite incorporar pistas nuevas al espacio sin reentrenar, usando características de audio o el artista conocido.
- Construcción de listas de reproducción automáticas: la recuperación multi-entidad permite encadenar pistas por artista, álbum o género dentro de un mismo espacio vectorial.
- Sistemas de descubrimiento con requisitos de privacidad: al no contener audio, letras ni datos de usuario, el bundle puede desplegarse en entornos con restricciones estrictas de datos.
- Investigación en recuperación de información musical: la combinación de índices binarios HNSW con reordenamiento cuantizado sirve como banco de pruebas reproducible para experimentos de búsqueda aproximada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: full con unos 4 GB de RAM recomendados; lite con aproximadamente 1,4 GB de RSS en caliente; mini con unos 780 MB de RSS en caliente.
- GPU recomendadas: no disponible; el sistema está diseñado para ejecución en CPU con modelos ONNX cuantizados a INT8.
- Cabe en GPU de consumo: no se documenta aceleración por GPU; el despliegue previsto es en CPU (servidores, portátiles, Raspberry Pi, VPS de 1 GB).
- Opciones de despliegue: servidor `tacet-rec-server` del repositorio Rust, con descarga de bundles mediante `scripts/download-bundle.sh`; los modelos ONNX pueden ejecutarse con los runtimes ONNX habituales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Sistema | Enfoque | Cobertura | Licencia | Despliegue |
|---|---|---|---|---|
| Tacet Recommender v8.2 | Embeddings 512-d + HNSW binario + ONNX | 1,68 M pistas (full) | MIT | Rust, CPU, bundles autocontenidos |
| Recomendadores basados en audio (p. ej. modelos de similitud acústica) | Embeddings de audio | Depende del catálogo | Variable | Requiere audio y mayor cómputo |
| Recuperación vectorial genérica (FAISS, USearch) | Índices ANN sobre embeddings propios | Depende de los datos del usuario | MIT/Apache | Requiere construir el espacio de embeddings |
| Sistemas de metadatos tipo MusicBrainz + reglas | Filtrado y similitud por metadatos | Catálogo MusicBrainz | CC0 | Bases de datos relacionales |

No se dispone de datos de rendimiento comparativo con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales; cualquier expectativa en ese sentido es incorrecta.
- La calidad de las recomendaciones depende del espacio de embeddings entrenado con co-ocurrencia de listas de reproducción de servicios públicos, cuya composición y sesgos no se detallan.
- La cobertura de la variante mini se limita a las 100.000 pistas y 50.000 LP principales, lo que puede dejar fuera catálogos de nicho.
- La búsqueda por vibe hereda las limitaciones del codificador multilingual-e5-small cuantizado a INT8, incluida una posible pérdida de matiz semántico frente al modelo original en FP32.
- El arranque en frío depende de características de audio estructuradas o del contexto de artista; sin ellos, las pistas nuevas no pueden proyectarse.
- Los metadatos provienen de MusicBrainz y pueden contener errores, alias incompletos o información desactualizada.
- Licencia MIT para los pesos, pero conviene verificar las obligaciones de atribución de MusicBrainz (CC0 no las exige) y del codificador base (MIT) en despliegues comerciales.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, por lo que no existe validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/tacet-recommender-v8.2
- Repositorio del motor: https://github.com/nchapman/tacet-recommender
- Codificador de texto base: https://huggingface.co/intfloat/multilingual-e5-small
- MusicBrainz: https://musicbrainz.org
