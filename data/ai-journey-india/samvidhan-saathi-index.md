# ai-journey-india/samvidhan-saathi-index

## Resumen

Samvidhan Saathi Index es el indice de busqueda que alimenta Samvidhan Saathi, una aplicacion de preguntas y respuestas sobre la Constitucion de la India. Lo desarrollan Raj Patil y Bhavesh Patil dentro del proyecto ai-journey y se publica bajo la organizacion ai-journey-india. No es un modelo de lenguaje en sentido estricto, sino un artefacto de recuperacion: el texto constitucional dividido en 628 fragmentos con un vector de 384 dimensiones por fragmento, generado con intfloat/multilingual-e5-small.

El indice cubre cada articulo y el preambulo, con articulos largos troceados por clausulas, e incorpora metadatos de numero de articulo, titulo, parte, clausulas, texto y notas de enmienda. El sistema completo combina la busqueda vectorial con BM25 mediante fusion por rango reciproco, reordena los 20 mejores candidatos con un cross-encoder y deja que Qwen/Qwen3.5-4B redacte la respuesta citando los articulos. El repositorio tiene un tamano de 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es doble: por un lado, demuestra un patron de RAG legal reproducible con licencias permisivas; por otro, documenta de forma transparente la brecha de rendimiento entre ingles e hindi en recuperacion sobre un corpus legal indio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Indice de recuperacion densa (embeddings de 384 dimensiones por fragmento) combinado con BM25 y reordenamiento con cross-encoder; el componente generativo es un LLM externo de 4B |
| Parametros totales | No aplica al indice; el modelo de embeddings (multilingual-e5-small) y el generador (Qwen3.5-4B) se referencian como componentes separados |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible. El corpus se divide en 628 fragmentos; el generador recibe los cuatro mejores fragmentos y se limita a 200 tokens nuevos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (embeddings.safetensors) y JSONL (chunks.jsonl) |

## Arquitectura y entrenamiento

El indice no entrena un modelo propio. Cada fragmento se codifica con intfloat/multilingual-e5-small (licencia MIT, revision 614241f6) a partir de la concatenacion `"passage: " + encabezado + texto + notas`, y el vector resultante se normaliza. En consulta, la recuperacion densa se fusiona con BM25 mediante reciprocal rank fusion, y los 20 mejores resultados se reordenan con cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (Apache-2.0, revision 1427fd65).

El corpus proviene del PDF oficial del Legislative Department, con fecha 10 de septiembre de 2026, actualizado hasta la Constitution (One Hundred and Sixth Amendment) Act de 2023, con SHA-256 `c2e0f5f7...2608`. La lista de articulos, titulos y partes se toma de GSMS-B/constitution-of-india-json (CC BY 4.0, revision 89ddd020), pero el autor comparo articulo a articulo ambas fuentes y conservo la redaccion oficial: 372 de 506 articulos coincidian y el resto presentaba notas al pie mezcladas, clausulas ausentes o simplemente "Omitted". La generacion la hace Qwen/Qwen3.5-4B (Apache-2.0, revision 851bf6e8) sin ajuste fino, con decodificacion greedy, thinking desactivado, maximo de 200 tokens nuevos y un prompt que exige citar cada frase como [Art. N], responder en el idioma de la pregunta y rechazar con una frase fija cuando los fragmentos no responden.

## Capacidades

- Busqueda de articulos constitucionales relevantes en ingles y hindi mediante consulta en lenguaje natural.
- Recuperacion hibrida: embeddings densos de 384 dimensiones mas BM25 con fusion por rango reciproco.
- Reordenamiento de los 20 mejores candidatos con un cross-encoder multilingue.
- Salida estructurada por fragmento: numero de articulo, titulo, parte, clausulas, texto y notas de enmienda.
- Integracion en un pipeline RAG: el indice devuelve los cuatro fragmentos que el LLM usa para responder con citas.
- Refusal explicita: el prompt del sistema indica al generador que rechace en una frase fija cuando los fragmentos no contienen la respuesta.
- Soporte multilingue limitado a ingles e hindi en los datos y en las consultas evaluadas.
- Sin tool calling, sin modo de razonamiento y sin capacidades de vision o audio declaradas.

## Casos de uso

- Buscador ciudadano de articulos: el indice permite localizar el articulo concreto que regula un derecho o procedimiento a partir de una pregunta en ingles o hindi, devolviendo el fragmento con su numero y titulo para lectura directa.
- Asistente RAG con citas: combinado con Qwen3.5-4B, el indice alimenta respuestas que citan cada frase como [Art. N], adecuado para entornos educativos donde la trazabilidad de la fuente es obligatoria.
- Herramientas de estudio para opositores y estudiantes de Derecho: el particionado en 628 fragmentos con clausulas permite navegar articulos largos sin cargar la Constitucion completa en el contexto.
- Evaluacion de RAG legal en idiomas de bajos recursos: el repositorio publica 40 preguntas en ingles, 15 en hindi y 5 fuera de tema, con respuestas en data/eval_answers.csv, lo que sirve como conjunto de referencia para comparar estrategias de recuperacion.
- Integracion en aplicaciones de consulta institucional: el formato JSONL y safetensors encaja en pipelines que ya usen modelos de la familia e5, sin necesidad de infraestructura de GPU para la fase de recuperacion.
- Analisis de calidad de fuentes legales: la comparacion articulo a articulo entre la fuente oficial y el dataset del Hub (check.csv) sirve como estudio de caso sobre limpieza de corpus legales.
- Filtrado de preguntas fuera de dominio: la tasa de rechazo del 1,00 sobre 5 preguntas fuera de tema muestra su uso como primera barrera antes de invocar al generador.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre 60 preguntas propias: 40 en ingles, 15 en hindi y 5 fuera de tema. El indice se evalua con BM25, fusionado y reordenado.

| Configuracion | Ingles Recall@1 | Ingles Recall@5 | Ingles MRR | Hindi Recall@1 | Hindi Recall@5 | Hindi MRR |
|---|---|---|---|---|---|---|
| BM25 | 0,62 (25/40) | 0,90 (36/40) | 0,73 | 0,00 (0/15) | 0,00 (0/15) | 0,00 |
| e5 | 0,62 (25/40) | 0,85 (34/40) | 0,72 | 0,53 (8/15) | 0,67 (10/15) | 0,61 |
| e5 + BM25 fusionados | 0,70 (28/40) | 0,85 (34/40) | 0,78 | 0,53 (8/15) | 0,67 (10/15) | 0,61 |
| Fusionados y reordenados (sistema usado) | 0,78 (31/40) | 0,93 (37/40) | 0,83 | 0,67 (10/15) | 0,73 (11/15) | 0,70 |

| Respuestas | Solo citas (BM25) | Este sistema |
|---|---|---|
| Cita un articulo correcto, ingles | 0,62 (25/40) | 0,85 (34/40) |
| Cita un articulo correcto, hindi | 0,00 (0/15) | 0,67 (10/15) |
| Rechaza una pregunta fuera de tema | 0,40 (2/5) | 1,00 (5/5) |
| Rechaza una pregunta real | 0,31 (17/55) | 0,11 (6/55) |

## Requisitos de hardware

- El indice en si (embeddings.safetensors y chunks.jsonl, con un repositorio de 0,0 GB) cabe en CPU y memoria RAM convencional; la recuperacion densa de 628 fragmentos es trivial en coste.
- El componente que exige GPU es el generador Qwen/Qwen3.5-4B, con un maximo de 200 tokens nuevos por respuesta. Los requisitos exactos de VRAM no estan detallados en la informacion disponible.
- Opciones de despliegue: la busqueda vectorial puede ejecutarse con transformers o con cualquier motor que cargue safetensors; BM25 y el cross-encoder requieren bibliotecas de recuperacion adicionales no especificadas.
- No se declaran latencias ni throughput medidos en la informacion proporcionada.
- El sistema incluye una demo publica en Spaces (rajpatil1390/samvidhan-saathi), lo que sugiere despliegue en hardware de Hugging Face Spaces, sin especificar el tier.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (indices de recuperacion legal sobre la Constitucion de la India) ni sus parametros, contexto, rendimiento o licencia. El unico punto de comparacion interno son las cuatro configuraciones de recuperacion evaluadas en la seccion de benchmarks.

## Limitaciones y advertencias

- No es asesoramiento legal. El autor lo declara explicitamente: sirve para aprender y localizar articulos, no para decidir casos ni para escenarios donde un error tenga consecuencias.
- Sesgo de idioma marcado: el rendimiento en hindi es sustancialmente inferior al ingles (Recall@1 de 0,67 frente a 0,78; Recall@5 de 0,73 frente a 0,93). En BM25 puro el hindi cae a cero.
- Tasa de rechazo erroneo del 11 % (6 de 55 preguntas reales rechazadas), lo que puede frustrar consultas legitimas.
- El conjunto de evaluacion es pequeno (60 preguntas) y lo han escrito los propios autores; los resultados no estan verificados.
- Riesgo de alucinacion residual en la respuesta generada: el prompt obliga a responder solo con los cuatro fragmentos entregados y a citar, pero el generador no esta ajustado al dominio legal.
- Dependencia del texto de la fuente: la edicion corresponde al 10 de septiembre de 2026 y llega hasta la 106 Amendment Act de 2023; cambios posteriores no estan cubiertos.
- La licencia CC BY 4.0 obliga a atribuir y permite uso comercial, pero procede de la estructura tomada del dataset del Hub; el autor cita el articulo 52(1)(q)(ii) del Copyright Act de 1957, y aclara que esa lectura no es asesoramiento legal.
- La fecha de actualizacion de la fuente (10 de septiembre de 2026) es posterior a la fecha de consulta del repositorio; conviene verificar la edicion exacta antes de reutilizar el indice.
- Sin descargas ni likes registrados y con una version v0.1.0: el proyecto es muy reciente y no ha sido validado por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ai-journey-india/samvidhan-saathi-index
- Demo en Spaces: https://huggingface.co/spaces/rajpatil1390/samvidhan-saathi
- Codigo del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/06-samvidhan-saathi
- Respuestas de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/06-samvidhan-saathi/data/eval_answers.csv
- Verificacion de texto oficial frente al dataset: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/06-samvidhan-saathi/data/check.csv
- Dataset de estructura: https://huggingface.co/datasets/GSMS-B/constitution-of-india-json
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
- Cross-encoder: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Modelo generador: https://huggingface.co/Qwen/Qwen3.5-4B
- Texto oficial de la Constitucion: https://www.legislative.gov.in/constitution-of-india/
- Copyright Act de 1957: https://copyright.gov.in/Copyright_Act_1957/chapter_xi.html
