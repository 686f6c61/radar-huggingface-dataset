# ai-journey-india/samvidhan-saathi-index

## Resumen

Samvidhan Saathi Index es un repositorio de datos e índice de búsqueda semántica para la Constitución de la India, publicado por ai-journey-india (Raj Patil y Bhavesh Patil) como parte del proyecto educativo ai-journey. No es un modelo de lenguaje en sí, sino la capa de recuperación (RAG) de un sistema de preguntas y respuestas legales: contiene 628 fragmentos de la Constitución india (cada artículo y el preámbulo, troceados por cláusulas) junto con sus embeddings de 384 dimensiones.

El sistema completo combina búsqueda híbrida —embeddings de `intfloat/multilingual-e5-small` fusionados con BM25 mediante reciprocal rank fusion y reordenados con un cross-encoder MMARCO— y genera respuestas con `Qwen/Qwen3.5-4B` sin ajuste fino, con decodificación voraz, un máximo de 200 tokens nuevos y el modo de razonamiento desactivado. El prompt obliga a responder solo a partir de los cuatro fragmentos recuperados, citar cada frase como [Art. N], responder en el idioma de la pregunta y rechazar con una frase fija cuando los fragmentos no bastan.

Su relevancia radica en que documenta de forma transparente un pipeline RAG legal completo, con evaluación pública (60 preguntas, 40 en inglés, 15 en hindi y 5 fuera de tema) y una comparación artículo por artículo entre la fuente oficial y el dataset de origen. El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB según la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: es un índice de recuperación (chunks.jsonl + embeddings.safetensors). El pipeline usa `intfloat/multilingual-e5-small` (embeddings de 384 dimensiones), BM25 y el reranker `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`; la generación la realiza `Qwen/Qwen3.5-4B` |
| Parametros totales | No disponible (el repositorio no contiene pesos de un modelo; el generador externo es Qwen3.5-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el prompt se limita a cuatro fragmentos recuperados; el generador tiene un límite de 200 tokens nuevos) |
| Tipos de cuantizacion | No disponible (el índice no se cuantiza; el generador se usó en 4 bits en la prueba con RTX 3050 Ti) |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `embeddings.safetensors` (628 filas de 384 números normalizados), `chunks.jsonl` y `manifest.json` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Contiene tres artefactos: `chunks.jsonl` con 628 fragmentos (cada artículo y el preámbulo, con los artículos largos cortados por cláusulas, e incluyendo número de artículo, título, parte, cláusulas, texto y notas de enmienda); `embeddings.safetensors` con una fila de 384 números por fragmento, generada por `multilingual-e5-small` (MIT, revisión `614241f6`) a partir de la concatenación `"passage: " + heading + text + notes`, normalizada; y `manifest.json`, que registra el modelo de embeddings, su revisión, los prefijos y la edición del texto.

La recuperación es híbrida: los resultados de e5 se fusionan con BM25 mediante reciprocal rank fusion, se toman los 20 mejores y se reordenan con `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (Apache-2.0, revisión `1427fd65`). La generación corre sobre `Qwen/Qwen3.5-4B` (Apache-2.0, revisión `851bf6e8`) sin ajuste fino, con decodificación voraz, como máximo 200 tokens nuevos y etiquetas think desactivadas. El texto fuente es el PDF oficial del Legislative Department, "The Constitution of India [As on 10th September, 2026]", hasta la Constitution (One Hundred and Sixth Amendment) Act, 2023. La estructura de artículos, títulos y partes proviene de `GSMS-B/constitution-of-india-json` (CC BY 4.0, revisión `89ddd020`), cotejada artículo por artículo con la fuente oficial: 372 de 506 artículos coincidían y el resto presentaba notas al pie mezcladas, cláusulas ausentes o solo "Omitted".

## Capacidades

- Búsqueda semántica y léxica (híbrida e5 + BM25 con fusión por reciprocal rank fusion) sobre 628 fragmentos de la Constitución de la India.
- Reordenación de los 20 mejores candidatos mediante un cross-encoder multilingüe.
- Preguntas y respuestas en inglés y en hindi sobre el texto constitucional, con respuestas citadas como [Art. N].
- Rechazo controlado: el prompt indica al generador que responda con una frase fija cuando los fragmentos no responden a la pregunta.
- Salida con texto citado: la aplicación muestra siempre los fragmentos recuperados para que el lector verifique la respuesta.
- Cobertura limitada a artículos y preámbulo; los anexos (listas de materias, idiomas, reglas anti-deserción) no están indexados.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Consulta educativa sobre artículos concretos: un estudiante pregunta en inglés o hindi por un derecho fundamental y el sistema devuelve el artículo pertinente con el texto citado, lo que permite comprobar la fuente sin abrir el PDF oficial.
- Localización rápida del artículo aplicable: dado un tema (por ejemplo, enmiendas o competencias legislativas), el índice recupera los fragmentos relevantes y el generador indica qué artículo leer, útil para periodistas o docentes que necesitan la referencia normativa.
- Evaluación de pipelines RAG legales: el repositorio publica 60 preguntas de evaluación y las respuestas en `data/eval_answers.csv`, de modo que un investigador puede reproducir la comparativa entre BM25, e5, fusión y reranking.
- Prototipado de asistentes legales con rechazo: el comportamiento de rechazo ante preguntas fuera de tema (5/5 en la evaluación) sirve como plantilla para diseñar asistentes que no inventen respuestas cuando la base documental no cubre la consulta.
- Despliegue en hardware modesto: el sistema completo se ejecutó en un portátil con RTX 3050 Ti en 4 bits (8,2 s en inglés y 9,7 s en hindi por respuesta), lo que permite demostraciones locales sin GPU de centro de datos.
- Base para ampliaciones documentales: al estar separados `chunks.jsonl`, `embeddings.safetensors` y `manifest.json`, se puede añadir los anexos o nuevas ediciones manteniendo el mismo formato y reindexando con e5.

## Benchmarks y rendimiento

Resultados de recuperación sobre 60 preguntas (40 en inglés, 15 en hindi, 5 fuera de tema):

| Búsqueda | Inglés Recall@1 | Inglés Recall@5 | Inglés MRR | Hindi Recall@1 | Hindi Recall@5 | Hindi MRR |
|---|---|---|---|---|---|---|
| BM25 | 0,62 (25/40) | 0,90 (36/40) | 0,73 | 0,00 (0/15) | 0,00 (0/15) | 0,00 |
| e5 | 0,62 (25/40) | 0,85 (34/40) | 0,72 | 0,53 (8/15) | 0,67 (10/15) | 0,61 |
| e5 y BM25 fusionados | 0,70 (28/40) | 0,85 (34/40) | 0,78 | 0,53 (8/15) | 0,67 (10/15) | 0,61 |
| Fusionados y reordenados (usado) | 0,78 (31/40) | 0,93 (37/40) | 0,83 | 0,67 (10/15) | 0,73 (11/15) | 0,70 |

Resultados de las respuestas:

| Respuestas | Solo citar (BM25) | Este sistema |
|---|---|---|
| Cita un artículo correcto, inglés | 0,62 (25/40) | 0,85 (34/40) |
| Cita un artículo correcto, hindi | 0,00 (0/15) | 0,67 (10/15) |
| Rechaza una pregunta fuera de tema | 0,40 (2/5) | 1,00 (5/5) |
| Rechaza una pregunta real | 0,31 (17/55) | 0,11 (6/55) |
| Toda afirmación respaldada por el texto citado, comprobado a mano | siempre | abierto: 30 respuestas pendientes de comprobación manual |

Tiempos: mediana de 4,4 s de GPU por respuesta en inglés y 4,7 s en hindi en ZeroGPU (10 preguntas); 8,2 s y 9,7 s en un portátil con RTX 3050 Ti en 4 bits (las 60 preguntas).

## Requisitos de hardware

- VRAM estimada: no disponible para el índice (los embeddings ocupan 628 × 384 números, un tamaño despreciable). El generador Qwen3.5-4B se ejecutó en 4 bits en una RTX 3050 Ti, lo que indica que cabe en GPUs de consumo con al menos 4-6 GB de VRAM en esa cuantización.
- GPU recomendadas: no disponible; el autor solo documenta ZeroGPU (Hugging Face Spaces) y una RTX 3050 Ti.
- Cabe en GPU de consumo: sí, según la prueba en RTX 3050 Ti en 4 bits.
- Opciones de despliegue: Hugging Face Spaces con ZeroGPU; el repositorio no documenta vLLM, llama.cpp, Ollama ni TGI, aunque el generador Qwen3.5-4B podría servirse con esas herramientas (no verificado en la información disponible).
- Latencia y throughput: mediana de 4,4 s (inglés) y 4,7 s (hindi) por respuesta en ZeroGPU; 8,2 s y 9,7 s en RTX 3050 Ti en 4 bits.

## Comparativa con modelos similares

No disponible. El repositorio es un índice de recuperación específico de la Constitución de la India, no un modelo de lenguaje, y no se han publicado comparativas con otros índices o sistemas RAG legales en la información disponible. La única comparación interna es la de las cuatro configuraciones de búsqueda (BM25, e5, fusión y reranking) recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Puede inventar: el generador puede añadir afirmaciones que el artículo citado no respalda o citar un artículo incorrecto. La aplicación muestra siempre el texto citado para permitir la verificación.
- Faltan enmiendas posteriores a la edición del 10 de septiembre de 2026 y también la jurisprudencia, que en la práctica modifica el significado de muchos artículos (por ejemplo, la doctrina de la estructura básica o la sentencia que anuló el NJAC, cuyos artículos 124A a 124C siguen impresos).
- Solo cubre artículos y preámbulo: los anexos (listas de materias, idiomas, reglas anti-deserción) no están en el índice, por lo que las preguntas sobre ellos reciben un rechazo o un artículo erróneo.
- Las preguntas en hindi se buscan contra el texto en inglés, lo que limita la recuperación en ese idioma (Recall@1 de 0,67 frente a 0,78 en inglés).
- No es asesoramiento legal: el propio autor lo declara educativo y lo desaconseja para decidir casos o cualquier situación donde un error tenga consecuencias.
- Licencia CC BY 4.0: permite uso comercial con atribución; la estructura procede de la copia del Hub y el autor invoca la sección 52(1)(q)(ii) de la Copyright Act, 1957 para la reproducción de textos legislativos, sin que ello constituya asesoramiento legal.
- Evaluación incompleta: 30 respuestas quedan pendientes de comprobación manual de que cada afirmación esté respaldada por el texto citado.
- El repositorio tiene 0 descargas y 0 likes, sin señales de adopción ni mantenimiento más allá de la actualización del 22 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ai-journey-india/samvidhan-saathi-index
- Demo (Space): https://huggingface.co/spaces/rajpatil1390/samvidhan-saathi
- Código del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/06-samvidhan-saathi
- Dataset de origen: https://huggingface.co/datasets/GSMS-B/constitution-of-india-json
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
- Reranker: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Generador: https://huggingface.co/Qwen/Qwen3.5-4B
- Texto oficial: https://www.legislative.gov.in/constitution-of-india/
- Comprobación artículo por artículo: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/06-samvidhan-saathi/data/check.csv
- Respuestas de evaluación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/06-samvidhan-saathi/data/eval_answers.csv
- Copyright Act, 1957, capítulo XI: https://copyright.gov.in/Copyright_Act_1957/chapter_xi.html
