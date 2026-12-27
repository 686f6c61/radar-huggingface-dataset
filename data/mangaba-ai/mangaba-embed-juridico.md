# mangaba-ai/Mangaba-Embed-Juridico

## Resumen

Mangaba Embed Jurídico es un modelo de embeddings de frases desarrollado por Mangaba AI, un proveedor brasileño de IA que comercializa modelos desplegados on-premises en centros de datos de Brasil. El modelo está afinado sobre BAAI/bge-m3 para una tarea concreta: recuperar el artículo de la legislación brasileña que responde a una consulta redactada en lenguaje natural, tal como la escribiría un ciudadano, un contador o un abogado. Se utiliza como pieza de recuperación densa en los "especialistas Mangaba" (tributario, telecomunicaciones, salud suplementaria, jurídico, laboral, financiero, licitaciones y agro).

La arquitectura subyacente es XLM-RoBERTa (la familia que emplea bge-m3), con 567.754.752 parámetros en los pesos completos y un repositorio de 2,3 GB en formato safetensors. La longitud de contexto operativa para los pasajes es de 512 tokens, con los textos formateados como `"<artigo> da <norma>: <texto>"`. El modelo base bge-m3 (licencia MIT) es multilingüe, pero este ajuste está orientado únicamente a portugués de Brasil.

Su relevancia radica en que el propio autor publica una evaluación cerrada sobre 60 preguntas de test por área fuera del conjunto de entrenamiento: la media de aciertos del artículo correcto entre los 6 pasajes finales tras reranqueo pasa del 93,5 % al 99,0 %, y entre los 30 candidatos de una búsqueda híbrida (BM25 + densa) del 96,4 % al 99,6 %. Con solo 10.854 pares de entrenamiento y 19 minutos de ajuste en una GPU L40S, es un ejemplo claro de especialización de recuperación de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (XLM-RoBERTa, familia del base BAAI/bge-m3) |
| Parametros totales | 567.754.752 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por pasaje (recomendado por el autor) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt / pt-br); base bge-m3 multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3 y se ajusta como encoder de embeddings de frases con sentence-transformers. bge-m3 es un modelo basado en XLM-RoBERTa que produce embeddings para recuperación densa; el ajuste de Mangaba hereda esa arquitectura y su dimensionalidad de embeddings, sin cambios estructurales documentados. El repositorio ocupa 2,3 GB en safetensors, coherente con un encoder de 567 millones de parámetros en precisión completa.

El conjunto de entrenamiento consta de 10.854 preguntas realistas en portugués cubriendo 8 áreas del derecho brasileño, cada una emparejada con el artículo de ley correcto y con 3 pasajes similares (negativos difíciles) extraídos por la propia búsqueda. Se aplicó una única época de entrenamiento sobre una GPU L40S en Brasil, con un tiempo documentado de 19 minutos. Las preguntas del conjunto de test se excluyeron explícitamente del entrenamiento. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, ni la composición detallada del corpus legal (normas concretas incluidas, volumen de tokens totales). El autor indica que el gancho completo de calidad requiere también el reranqueador asociado: solo el embedding afinado eleva la media de los 6 pasajes finales al 95,2 %, y solo el reranqueador al 96,0 %.

## Capacidades

- Generación de embeddings de frases (sentence similarity) para recuperación densa.
- Búsqueda semántica de artículos de leyes brasileñas a partir de preguntas en lenguaje natural.
- Recuperación en portugués de Brasil en 8 dominios: tributario, telecomunicaciones, salud suplementaria, jurídico general (CF, CC, CPC, CDC), laboral, financiero, licitaciones y agro.
- Integración con búsqueda híbrida BM25 + densa, con reranqueo posterior.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- Normalización de embeddings (`normalize_embeddings=True`) para similitud coseno.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agentes, visión ni audio: es un modelo estrictamente de embedding.

## Casos de uso

- Asistente jurídico de atención ciudadana: dada una pregunta como "tengo derecho a vacaciones en tres periodos", el modelo recupera el artículo de la CLT aplicable para que un sistema posterior redacte la respuesta con cita normativa.
- Búsqueda legal sobre normativa tributaria: empleado en el especialista tributario de Mangaba para localizar el artículo que responde a consultas de contadores y contribuyentes, con el 100 % de aciertos entre los 6 pasajes finales según la evaluación del autor.
- RAG documental en despachos y departamentos jurídicos: indexación de corpus normativos fragmentados en pasajes `"<artigo> da <norma>: <texto>"` y recuperación semántica de los 30 candidatos para su reranqueo posterior.
- Atención al cliente en telecomunicaciones y salud suplementaria: resolución de consultas de usuarios finales sobre reglamentación del sector (anatel/ANS) con recuperación del artículo relevante (97 % y 100 % respectivamente en los 6 pasajes finales).
- Verificación de cumplimiento en licitaciones públicas: consulta semántica sobre normativa de contratación administrativa (100 % entre los 6 pasajes finales) en pipelines internos de análisis.
- Apoyo a gestión laboral y contable: identificación del artículo aplicable en consultas sobre derechos laborales y obligaciones financieras, con 100 % y 98 % en la evaluación del autor.
- Búsqueda en derecho agrario y trazabilidad normativa: recuperación de reglamentación del sector agropecuario (98 % entre los 6 pasajes finales) para sistemas de soporte a productores.
- Evaluación interna de calidad de pipelines RAG: el propio conjunto de evaluación del autor (60 preguntas por área) puede replicarse como protocolo de regresión.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor sobre 60 preguntas de test por área, fuera del entrenamiento. Métricas: porcentaje de acierto del artículo correcto entre los 6 pasajes finales tras reranqueo, y entre los 30 candidatos de la búsqueda híbrida (BM25 + denso).

| Area | 6 finales, antes | 6 finales, Mangaba | 30 candidatos, antes | 30 candidatos, Mangaba |
|---|---|---|---|---|
| Tributario | 97% | 100% | 98% | 100% |
| Telecom | 93% | 97% | 98% | 98% |
| Salud suplementaria | 93% | 100% | 98% | 100% |
| Juridico (CF, CC, CPC, CDC) | 87% | 98% | 88% | 100% |
| Laboral | 97% | 100% | 98% | 100% |
| Financiero | 93% | 98% | 97% | 100% |
| Licitaciones | 97% | 100% | 98% | 100% |
| Agro | 92% | 98% | 95% | 98% |
| Media | 93,5% | 99,0% | 96,4% | 99,6% |

Desglose del autor: solo el embedding afinado lleva la media de los 6 pasajes finales al 95,2 %; solo el reranqueador, al 96,0 %. No se publican resultados en benchmarks estándar de recuperación (MTEB, BEIR, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 567.754.752 parámetros, en FP32 los pesos ocupan unos 2,3 GB; en FP16/BF16, unos 1,1 GB; con cuantización de 8 bits, aproximadamente 0,6 GB (estimación calculada, no documentada por el autor).
- GPU recomendadas: el autor entrenó en una L40S; para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente en FP16, y 8 GB o más ofrece margen para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o superiores; también puede ejecutarse en CPU para volúmenes reducidos.
- Opciones de despliegue: sentence-transformers (método documentado por el autor), text-embeddings-inference (tag del Hub), endpoints compatibles del Hub; no se menciona soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles; el único dato temporal documentado es el tiempo de entrenamiento (19 minutos en L40S).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Embed Jurídico | 567.754.752 | 512 tokens | Embeddings jurídicos pt-br | MIT | Hugging Face (70 descargas, 1 like a fecha de actualización) |
| BAAI/bge-m3 | No disponible en la información | No disponible en la información | Embeddings multilingües generalistas (base del primero) | MIT | Hugging Face |
| Reranqueador Mangaba (asociado) | No disponible | No disponible | Reranqueo de pasajes jurídicos | No disponible | Referenciado por el autor sin ID |
| Alternativas de embeddings jurídicos en pt-br | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información proporcionada otros modelos comparables de embedding jurídico especializados en legislación brasileña que permitan una comparación cuantitativa independiente.

## Limitaciones y advertencias

- Dominio y idioma restringidos: el ajuste está orientado a portugués de Brasil y a legislación brasileña; su rendimiento fuera de ese ámbito no está evaluado.
- Ventana de 512 tokens por pasaje: los artículos o disposiciones más largos deben fragmentarse, con la consiguiente pérdida de contexto entre fragmentos.
- Evaluación autocontenida: todos los resultados provienen del autor, sobre un conjunto propio de 60 preguntas por área sin publicar; no hay verificación independiente ni comparación en estándares de la industria.
- Requiere formateo específico del corpus (`"<artigo> da <norma>: <texto>"`); usarlo sobre pasajes sin ese formato puede degradar la recuperación.
- No genera respuestas: cualquier aplicación debe combinarse con un LLM y, según el autor, con el reranqueador asociado para alcanzar los valores publicados.
- Posibles sesgos derivados del corpus normativo y de las preguntas de entrenamiento, sesgadas hacia las 8 áreas trabajadas.
- Aunque la licencia MIT permite uso comercial, el autor reclama la propiedad intelectual del ajuste, los pesos resultantes y el card; conviene revisar los términos con Mangaba AI antes de un uso comercial a gran escala.
- Riesgo de que la búsqueda devuelva el artículo más cercano semánticamente sin que sea el jurídicamente aplicable (revocaciones, derogaciones o reformas legales posteriores al entrenamiento no se mencionan como gestionadas).
- Con solo 70 descargas y 1 like, el modelo tiene un historial de uso muy limitado y no se documenta mantenimiento, versionado ni caducidad del corpus normativo.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed-Juridico
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Colección "Modelos de tarea" de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarea-6b0c19c9f9d501e3a87187e4
- Organización en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio del autor: https://mangaba.ia.br y https://www.mangaba.ia.br
