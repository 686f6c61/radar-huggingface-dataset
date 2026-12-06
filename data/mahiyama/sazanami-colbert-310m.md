# mahiyama/Sazanami-ColBERT-310m

## Resumen

Sazanami-ColBERT-310m es un modelo de recuperación de información en japonés basado en interacción tardía (late interaction), desarrollado por el usuario mahiyama y construido sobre el modelo preentrenado sbintuitions/modernbert-ja-310m. Codifica consultas y documentos en secuencias de vectores a nivel de token y calcula la similitud mediante MaxSim, lo que permite preservar coincidencias parciales en documentos largos sin comprimirlos en un único vector.

El modelo resuelve el problema de la recuperación sobre documentos extensos donde solo un fragmento resulta relevante para la consulta. Al no colapsar el documento en una representación única, mantiene la granularidad de token, algo que los bi-encoders tradicionales pierden. Forma parte de una familia de cuatro variantes entrenadas sobre la misma base y los mismos datos, diferenciadas por el número de vectores por documento.

Con aproximadamente 315 millones de parámetros, una dimensión de vector de 128 y una ventana de contexto de hasta 8.192 tokens heredada de ModernBERT-Ja, se posiciona como una opción especializada para pipelines de búsqueda en japonés con licencia MIT, lo que facilita su integración en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ModernBERT-Ja) con proyección lineal a nivel de token (768 a 128, sin sesgo) y normalización L2 por token |
| Parametros totales | 314.611.968 (unos 315M; 98.304 corresponden a la capa de proyección) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Máximo 8.192 tokens; recomendado 256 para consultas y 1.024 para documentos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del vector | 128 |
| Vectores por documento | Igual al número de tokens no de padding (media de 100,5 en JaGovFaqs-22k y 741,4 en Jaqket) |
| Funcion de scoring | MaxSim (suma sobre tokens de consulta del máximo de similitud) |
| Tokenizador | SentencePiece (vocabulario de ModernBERT-Ja) |
| Framework principal | sentence-transformers 6.0.0 o superior (MultiVectorEncoder) |
| Prefijos | "検索クエリ: " para consultas y "検索文書: " para documentos (almacenados en el modelo) |
| Precisión en entrenamiento | bf16 |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-310m, un ModernBERT preentrenado en japonés con límite de embeddings posicionales de 8.192 tokens. Sobre esa base se aplica una proyección lineal sin sesgo de 768 a 128 dimensiones a nivel de token, se excluyen las posiciones de padding y se normaliza cada vector de token con L2. La puntuación se obtiene con MaxSim: para cada token de consulta se toma la similitud máxima con cualquier token del documento y se suman esos máximos, de modo que una coincidencia parcial en un documento largo se refleja en la puntuación final.

El entrenamiento sigue la estela de ColBERTv2 en el uso de puntuaciones de un modelo profesor, aunque con dos diferencias respecto a la implementación original de ColBERT: no emplea aumento de consultas mediante padding con el token de máscara y no excluye la puntuación del cálculo de similitud. Los datos de entrenamiento provienen de diez conjuntos japoneses: auto-wiki-qa, mqa-ja, mmarco-ja, miracl-retrieval, mrtydi, amagasaki-qna, quiz-works, quiz-no-mori, anlp-meeting-retrieval y kosodate-faq-pairs-ja. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Recuperación de información en japonés mediante interacción tardía con scoring MaxSim.
- Codificación separada de consultas y documentos, lo que permite precalcular los vectores de documento.
- Representación multi-vector a nivel de token, preservando coincidencias parciales en documentos largos.
- Extracción de características (feature-extraction) para pipelines de búsqueda y ranking.
- Manejo de documentos de hasta 8.192 tokens sin truncamiento.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Soporte de prefijos específicos para consulta y documento, integrados en el modelo.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Búsqueda en bases de conocimiento corporativas: el modelo permite indexar documentación interna japonesa de varios miles de tokens y recuperar fragmentos relevantes aunque la coincidencia se limite a una sección concreta, gracias a la representación multi-vector.
- Atención al ciudadano en portales de administración pública: adecuado para responder consultas sobre trámites (certificado de residencia, seguro nacional de salud) recuperando el pasaje exacto de la normativa, como ilustra la propia model card.
- Preguntas y respuestas sobre Wikipedia en japonés: con el conjunto auto-wiki-qa en su entrenamiento, encaja en sistemas de QA extractivo donde se recupera primero el artículo y luego se extrae la respuesta.
- Recuperación en dominios especializados como FAQ de cuidado infantil (kosodate-faq-pairs-ja) o actas de reuniones (anlp-meeting-retrieval): útil para asistentes internos que localizan pasajes en transcripciones largas.
- Motor de búsqueda para aplicaciones de estudio y cuestionarios: los conjuntos quiz-works y quiz-no-mori lo orientan a la recuperación de preguntas y respuestas en plataformas educativas japonesas.
- Reranking en pipelines de dos etapas: al poder precalcular los vectores de documento, se puede usar como segunda fase sobre los candidatos devueltos por un retriever léxico o denso de primera fase, mejorando la precisión sin coste de codificación en línea.
- Búsqueda multilingüe puente en japonés: combinado con traductores o retrievers multilingües en la primera fase, sirve para localizar contenido japonés desde consultas en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 315M de parámetros; en bf16 ocupa aproximadamente 0,6 GB de pesos, y en fp32 alrededor de 1,3 GB. El consumo real depende del tamaño de lote y de la longitud de los documentos, ya que la representación multi-vector genera un vector de 128 dimensiones por token no de padding.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM puede ejecutar el modelo; una RTX 4090, A100 o H100 ofrece margen sobrado para lotes grandes y documentos de 1.024 tokens.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se ajuste el tamaño de lote a la longitud de documento.
- Opciones de despliegue: sentence-transformers 6.0.0 o superior con MultiVectorEncoder, text-embeddings-inference y endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp u Ollama, que no son el formato natural para un modelo de recuperación multi-vector.
- Latencia y throughput: no disponible. El coste de almacenamiento es relevante porque cada documento genera tantos vectores como tokens no de padding (media de 100,5 en JaGovFaqs-22k y 741,4 en Jaqket), lo que multiplica el espacio de índice frente a un modelo de vector único.

## Comparativa con modelos similares

| Modelo | Vectores por documento | Dimension | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sazanami-ColBERT-310m (este) | Igual al número de tokens no de padding | 128 | 8.192 | MIT | Hugging Face |
| Sazanami-AGC-310m | Hasta 32 | no disponible | 8.192 (heredado de la base) | MIT | Hugging Face |
| Sazanami-MetaEmbed-310m | Hasta 64 (reducible) | no disponible | 8.192 (heredado de la base) | MIT | Hugging Face |
| Sazanami-Embed-310m | 1 (768 dimensiones) | 768 | 8.192 (heredado de la base) | MIT | Hugging Face |

Los cuatro modelos comparten base (modernbert-ja-310m) y datos de entrenamiento; la diferencia es el número de vectores por documento. El modelo de este análisis prioriza la precisión en documentos largos a costa de mayor almacenamiento, mientras que Sazanami-Embed-310m minimiza espacio y coste computacional con un único vector de 768 dimensiones. No se dispone de resultados de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en japonés; su rendimiento en otros idiomas no está garantizado.
- El almacenamiento del índice es elevado: cada documento genera un vector de 128 dimensiones por token no de padding, con medias de 100,5 a 741,4 vectores según el corpus, lo que puede multiplicar el espacio frente a un bi-encoder.
- La ventana máxima es de 8.192 tokens; los documentos más largos requieren truncamiento o fragmentación, lo que puede romper coincidencias entre fragmentos.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible validar su rendimiento frente a alternativas con datos objetivos.
- Riesgo de alucinación no aplicable directamente al ser un modelo de recuperación, pero los pasajes recuperados pueden ser irrelevantes si la consulta es ambigua o el corpus no contiene la respuesta.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre conjuntos japoneses de diversos dominios, puede heredar sesgos presentes en esas fuentes.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar las licencias de los conjuntos de datos de entrenamiento si se redistribuye el modelo.
- Requiere sentence-transformers 6.0.0 o superior; versiones anteriores no soportan MultiVectorEncoder.
- Los prefijos de consulta y documento están integrados en el modelo y no deben añadirse manualmente al texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiyama/Sazanami-ColBERT-310m
- README en japonés: https://huggingface.co/mahiyama/Sazanami-ColBERT-310m/blob/main/README_ja.md
- Modelo base ModernBERT-Ja: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Sazanami-AGC-310m: https://huggingface.co/mahiyama/Sazanami-AGC-310m
- Sazanami-MetaEmbed-310m: https://huggingface.co/mahiyama/Sazanami-MetaEmbed-310m
- Sazanami-Embed-310m: https://huggingface.co/mahiyama/Sazanami-Embed-310m
- Paper ColBERT (Khattab y Zaharia, 2020): https://arxiv.org/abs/2004.12832
- Paper ColBERTv2 (Santhanam et al., 2022): https://arxiv.org/abs/2112.01488
- Documentación de MultiVectorEncoder en sentence-transformers: https://sbert.net/docs/package_reference/multi_vector_encoder/model.html
