# aelgendy/QModel

## Resumen

QModel es un sistema de generación aumentada por recuperación (RAG) especializado en responder preguntas sobre el Corán, el Hadiz y fatuas en árabe e inglés. Lo desarrolla el autor independiente aelgendy y se distribuye bajo licencia MIT. El componente lingüístico es un modelo de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones) publicado en formato GGUF, pero el valor del proyecto reside en el pipeline completo: búsqueda densa con `multilingual-e5-large`, búsqueda por palabras clave BM25 con coincidencia de raíces árabes, reranking con `bge-reranker-v2-m3` y una capa de verificación que contrasta cada cita con las fuentes recuperadas.

El modelo resuelve un problema concreto y bien delimitado: un modelo de lenguaje de 14B no memoriza el Corán palabra por palabra. Según la propia model card, evaluado sobre 30 versículos aleatorios, identificó correctamente la sura y la aya en 4 ocasiones y no completó ninguno de forma exacta. Por eso el sistema separa la generación de la recuperación: el modelo solo redacta a partir de los textos recuperados y el pipeline restaura o elimina las citas que no coinciden literalmente con la fuente.

Es relevante ahora porque ejemplifica un patrón de diseño cada vez más común en dominios de alta sensibilidad factual: combinar un LLM de tamano medio con un corpus verificado, un filtro de relevancia que evita llamar al modelo cuando no hay material pertinente y una etapa de comprobación posterior. La versión documentada es la 8.6.1, con 278 descargas y 2 likes en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles); el sistema completo es un pipeline RAG con recuperación densa + BM25, reranking y verificación |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles); imatrix mencionado en los tags |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 16,3 GB); pesos safetensors referenciados en los metadatos |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, atención, dimensionalidad oculta) ni los datos de entrenamiento: no se indica el número de tokens, la composición del corpus, ni si hubo ajuste por instrucciones, RLHF o DPO. Lo que sí está documentado es el sistema que lo envuelve. La recuperación combina embeddings densos multilingües (`multilingual-e5-large`) con búsqueda léxica BM25 que aplica coincidencia de raíces árabes, y fusiona ambos conjuntos de resultados. A continuación, un cross-encoder (`bge-reranker-v2-m3`) puntúa los mejores candidatos, garantizando que cada tipo de fuente (Corán, hadiz, fatua) reciba sus propias coincidencias para que los versículos no queden desplazados por la colección de hadices, mucho mayor.

El pipeline incorpora una compuerta de relevancia: si la puntuación de reranking no supera `RERANK_MIN_SCORE` (0,05 por defecto), el sistema responde que no ha encontrado material pertinente en lugar de invocar al modelo. La generación se ejecuta con temperatura baja (0,2 por defecto) y `TOP_K_RETURN` de 5 fuentes. La etapa final de verificación compara cada cita con los textos recuperados: las copias aproximadas se restauran a la redacción exacta, el resto se elimina, se añaden los enlaces que falten y se regeneran las respuestas que derivan a chino. El corpus asciende a 56.250 textos verificados. El modelo sigue la doctrina de Ahl al-Sunnah según las fatuas de Ibn Baz e Islamweb, según declara el autor.

## Capacidades

- Generación de respuestas en árabe e inglés sobre Corán, hadiz y fatuas, construidas exclusivamente a partir de textos recuperados.
- Cita verificada palabra por palabra de versículos, hadices y fatuas, con referencia exacta (sura y aya, colección y número de hadiz, enlace a la fatua).
- Rechazo explícito de preguntas fuera de dominio mediante la compuerta de relevancia.
- API compatible con OpenAI (`POST /v1/chat/completions`) con soporte de streaming.
- Endpoints especializados de consulta: versículo por referencia (`/quran/verse/2:255`), búsqueda por texto o tema, listado de suras, frecuencia de palabras, análisis de raíces, verificación de hadices con su grado, búsqueda y lectura de fatuas.
- Filtrado por tipo de fuente (`source_type=quran|hadith|fatwa`) y por grado de hadiz (`grade_filter=sahih`).
- Integración con Open-WebUI mediante conexión compatible con OpenAI.
- Tres backends de inferencia configurables: GGUF local, Ollama o Hugging Face.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido.

## Casos de uso

- Consulta religiosa verificada en producción: el sistema responde preguntas sobre versículos concretos recuperando el texto exacto del corpus y restaurando la cita a su redacción literal, lo que evita el riesgo de atribuir al Corán texto inventado, el fallo más grave en este dominio.
- Verificación de hadices: el endpoint `/hadith/verify` permite comprobar si un hadiz concreto figura en las colecciones y con qué grado, útil para herramientas de estudio o para validar material antes de publicarlo.
- Estudio del Corán con análisis léxico: los endpoints de frecuencia de palabras y análisis de raíces (`/quran/root/رحم`) permiten construir aplicaciones de aprendizaje que agrupan versículos por familia léxica árabe.
- Asistente integrado en Open-WebUI: cualquier instalación existente puede añadir QModel como conexión compatible con OpenAI sin clave de API, lo que facilita desplegarlo como asistente interno para comunidades o centros de estudio.
- Filtrado de preguntas fuera de tema en atención al usuario: la compuerta de relevancia con umbral configurable permite rechazar consultas ajenas al dominio antes de gastar cómputo de generación, un patrón reutilizable en cualquier asistente vertical.
- Base para investigación en RAG de dominio sensible: el repositorio incluye un conjunto de evaluación etiquetado (`eval/golden.jsonl`, 147 preguntas, 122 respondibles y 25 fuera de tema) que sirve como referencia para medir pipelines de recuperación con verificación de citas.
- Despliegue local sin conexión: con Ollama y unos 16 GB de RAM, el sistema completo (modelo más índice de búsqueda de aproximadamente 3,5 GB) funciona en una máquina personal, incluidos equipos Mac con GPU, lo que resulta adecuado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card menciona una evaluación sobre 147 preguntas etiquetadas de `eval/golden.jsonl` (122 respondibles, 25 fuera de tema) realizada en noviembre de 2026, pero el texto proporcionado se interrumpe en la primera fila de la tabla de resultados. No se dispone de las cifras.

El único dato cuantitativo completo es la prueba del modelo desnudo sobre 30 versículos aleatorios: identificó correctamente la sura y la aya en 4 de 30 casos y no completó ningún versículo de forma exacta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repo GGUF ocupa 16,3 GB, lo que sugiere cuantizaciones de 8 bits o superiores; una cuantización Q4 de un modelo de 14,8B rondaría los 9-10 GB, pero el autor no publica la tabla de variantes.
- RAM del sistema: el autor indica unos 16 GB para el despliegue completo con Docker, incluyendo el índice de búsqueda y los modelos auxiliares (descarga inicial de aproximadamente 3,5 GB).
- GPU recomendadas: no especificadas. El modelo se ejecuta en el Ollama del usuario, por lo que se beneficia de cualquier GPU compatible con Ollama, incluidos equipos Mac con GPU unificada.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 12-16 GB o más según la cuantización, pero el autor no lo confirma.
- Opciones de despliegue: Ollama (recomendado por el autor), GGUF directo mediante `GGUF_MODEL_PATH`, backend Hugging Face, y el stack Docker Compose con API en el puerto 8000 y chat en el 3000. También existe instalación sin Docker con Python 3.10 o superior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (asistentes RAG de dominio religioso islámico) ni resultados de benchmarks que permitan una comparación rigurosa con alternativas como Ansari o modelos árabes generalistas.

## Limitaciones y advertencias

- El modelo desnudo no conoce el Corán palabra por palabra: en la prueba del autor acertó la referencia en 4 de 30 versículos y no completó ninguno. Sin el pipeline de búsqueda, las citas no son fiables.
- LM Studio y otras aplicaciones que cargan el GGUF directamente no leen el system prompt; es necesario pegarlo manualmente para obtener el comportamiento previsto.
- La adherencia doctrinal está fijada a Ahl al-Sunnah según las fatuas de Ibn Baz e Islamweb, lo que constituye una decisión editorial que condiciona las respuestas y puede no ser adecuada para todos los públicos.
- El corpus se limita a 56.250 textos verificados; las preguntas que caigan fuera de esa cobertura serán rechazadas por la compuerta o respondidas con material parcial.
- El sistema solo admite árabe e inglés; no se documenta soporte de otras lenguas.
- Riesgo de alucinación mitigado pero no eliminado: la verificación restaura o elimina citas, pero la paráfrasis explicativa del modelo no se contrasta con la fuente.
- Licencia MIT, que permite uso comercial, pero el contenido religioso citado puede estar sujeto a condiciones propias de las fuentes originales; conviene revisarlas antes de un despliegue comercial.
- Proyecto con tracción limitada (278 descargas, 2 likes) y mantenido por un autor individual; no hay garantías de soporte a largo plazo.
- La versión documentada es la 8.6.1 y la model card indica noviembre de 2026 como fecha de evaluación; verificar la coherencia de versiones antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aelgendy/QModel
- Repositorio del proyecto: https://github.com/elgendy/QModel
- Descarga de Ollama: https://ollama.com/download
- Docker Desktop: https://www.docker.com/products/docker-desktop/
- DOI del modelo: 10.57967/hf/9790
- Documentación de la API: http://localhost:8000/docs (instancia local)
