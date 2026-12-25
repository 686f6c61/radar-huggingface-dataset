# ltg/norbert4-xlarge-doc-score

## Resumen

NorBERT4-xlarge-doc-score es un clasificador de calidad documental para noruego desarrollado por LTG (Language Technology Group, Universidad de Oslo). Se trata de un ajuste fino del modelo base ltg/norbert4-xlarge, de arquitectura GPT-BERT con aproximadamente 987 millones de parámetros, especializado en puntuar la utilidad de documentos en bruto para preentrenamiento, así como en detectar defectos y problemas de seguridad. Acepta documentos en bokmål, nynorsk y riksmål de hasta 10.240 tokens y devuelve una puntuación global continua (0,0-5,0), probabilidades ordinales calibradas, cuatro subpuntuaciones diagnósticas y diez indicadores independientes de defectos.

El modelo fue destilado a partir de 200.000 documentos diversos anotados por DeepSeek-V4-Flash bajo una rúbrica específica de utilidad para preentrenamiento noruego, y se utilizó para depurar el corpus ltg/norwegian-hq-corpus. Su relevancia actual radica en que cubre una carencia habitual en la cadena de datos de modelos noruegos: filtrar y priorizar documentos largos de forma fiable antes del entrenamiento. La licencia Apache 2.0 y el soporte de inferencia en CPU, GPU consumer y aceleradores profesionales lo hacen desplegable en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-BERT (transformer bidireccional con atención completa; capa de clasificación personalizada `GptBertForDocumentScoring`) |
| Parametros totales | 987.459.843 (~987 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 10.240 tokens (con truncado `head_mid_tail` para documentos mayores) |
| Tipos de cuantizacion | No disponible en la documentación oficial; uso típico bfloat16/float32; cuantización a 8 bits o 4 bits posible mediante herramientas estándar de PyTorch (no documentada por el autor) |
| Idiomas soportados | Noruego: bokmål (incluye formas radicales), nynorsk y riksmål; detecta y marca como defecto danés moderno, sueco y otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; repo total de 3,9 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-BERT de NorBERT4, un transformer bidireccional con normalización y escalado que se ajusta mediante un wrapper personalizado (`modeling_gptbert.py`, clase `GptBertForDocumentScoring`). La salida no es una clasificación convencional: combina una regresión ordinal con probabilidades calibradas sobre seis niveles (0-5), cuatro subpuntuaciones diagnósticas (substance, reasoning_structure, language_quality, cleanliness) y diez probabilidades independientes de defectos (spam_injection, snippet_aggregator, wrong_language, mt_severe, encoding_corruption, listing_or_template, paywall_or_truncated, commercial_pitch, seo_filler, nsfw_or_toxic). Todo se produce en un único pase bidireccional.

El entrenamiento partió de 200.000 documentos anotados por DeepSeek-V4-Flash bajo una rúbrica diseñada para medir utilidad en preentrenamiento; no se detalla el número de tokens de entrenamiento ni la composición exacta del conjunto. Para documentos que superan los 10.240 tokens, el modelo aplica una ventana `head_mid_tail` (50 % del inicio, separador, 25 % del centro, separador, 25 % del final), de modo que la puntuación refleja el documento completo y no solo su apertura. El autor indica que el modelo mantiene paridad entre bokmål, nynorsk y riksmål mientras marca el danés y el sueco modernos como `wrong_language`.

## Capacidades

- Puntuación global de utilidad documental en escala continua 0,0-5,0 con probabilidades ordinales para niveles 0 a 5.
- Cuatro subpuntuaciones diagnósticas: substance, reasoning_structure, language_quality y cleanliness.
- Diez indicadores de defectos y seguridad: spam_injection, snippet_aggregator, wrong_language, mt_severe, encoding_corruption, listing_or_template, paywall_or_truncated, commercial_pitch, seo_filler y nsfw_or_toxic.
- Manejo de documentos largos (hasta 10.240 tokens) mediante truncado estructurado `head_mid_tail`.
- Igualdad de trato entre bokmål, nynorsk y riksmål; detección de idiomas cercanos no noruegos.
- API de alto nivel `score_texts` con minibatch ordenado por longitud y salida en diccionarios legibles.
- Optimización de inferencia mediante `prepare_for_inference`, que pre-pliega pesos de LayerNorm y escalado.
- Soporte automático de FlashAttention-2 sin relleno en GPU CUDA SM ≥ 8.0 si está instalado `flash-attn`; fallback a SDPA o atención eager en GPU antiguas, ROCm, MPS y CPU.
- No dispone de capacidades generativas, de razonamiento conversacional, tool calling ni visión: es un clasificador puro.

## Casos de uso

- Depuración de corpus de preentrenamiento: el modelo puntúa cientos de miles de documentos web en lotes y permite filtrar aquellos con `score` por debajo de un umbral, `wrong_language` alto o defectos como `encoding_corruption` o `spam_injection`. Es la aplicación para la que se entrenó y se usó en ltg/norwegian-hq-corpus.
- Priorización de documentos largos en colecciones mixtas: gracias al truncado `head_mid_tail`, puede evaluar artículos extensos, PDFs o capítulos enteros sin perder la mitad o el final del texto, algo útil en pipelines que filtran libros o conjuntos legislativos noruegos.
- Detección de contenido comercial y spam en rastreos web: los flags `commercial_pitch`, `seo_filler` y `spam_injection` permiten descartar páginas generadas para marketing o posicionamiento antes de incorporarlas a un dataset.
- Garantía de pureza lingüística: el indicador `wrong_language` separa danés moderno y sueco del noruego, útil para corpus escandinavos mal etiquetados que mezclan las tres lenguas.
- Filtrado de seguridad previo a entrenamiento: el flag `nsfw_or_toxic` actúa como barrera ortogonal de contenido sensible antes de que los datos entren en el pipeline de modelado.
- Control de calidad en aplicaciones RAG y bases documentales: puntuar documentos antes de indexarlos para evitar que textos truncados por paywall, plantillas o traducciones automáticas gravemente defectuosas contaminen el contexto recuperado.
- Auditoría de calidad editorial en proyectos nynorsk/riksmål: las subpuntuaciones de `language_quality` y `cleanliness` permiten detectar textos con errores ortográficos o de codificación en publicaciones bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no proporciona métricas comparativas (por ejemplo, correlación con anotaciones humanas, precisión/recall de defectos, F1 o AUC) sobre conjuntos estandarizados.

## Requisitos de hardware

- VRAM estimada: con ~987 M de parámetros, en bfloat16/float16 ocupa aproximadamente 2 GB únicamente para pesos; en float32, unos 4 GB. Con activaciones y lotes moderados, entre 3 y 6 GB en GPU.
- GPU recomendadas: cualquier GPU con SM ≥ 8.0 para aprovechar FlashAttention-2 (A100, H100, RTX 3090/4090, L4, L40S). En GPUs antiguas funciona sin FlashAttention-2 mediante SDPA.
- GPU consumer: sí, cabe sin problema en RTX 3090, RTX 4090, RTX 4080 o incluso GPUs de 6-8 GB usando lotes pequeños y `prepare_for_inference`.
- Opciones de despliegue: inferencia directa con Hugging Face Transformers (`trust_remote_code=True`); soporte para CPU, ROCm y MPS; integración con vLLM, llama.cpp u Ollama no está documentada por el autor.
- Latencia y throughput estimados: no disponible en la información proporcionada. El API `score_texts` aplica minibatching ordenado por longitud para mejorar el throughput cuando se procesan lotes con documentos de distinta longitud.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| ltg/norbert4-xlarge-doc-score | GPT-BERT + cabecera de scoring ordinal | 987 M | 10.240 tokens | Apache 2.0 | Hugging Face | Clasificador de calidad documental noruego |
| ltg/norbert4-xlarge | GPT-BERT | ~1 B | No disponible | No especificada en la ficha | Hugging Face | Modelo base; no produce puntuaciones documentales salvo ajuste |
| ltg/norbert3-base | NorBERT (encoder BERT clásico) | Otro orden de magnitud (base) | No disponible | No especificada en la ficha | Hugging Face | Generación anterior; sin las cabeceras de calidad ni la ventana de 10.240 tokens |
| No disponible | — | — | — | — | — | No se han identificado en la información proporcionada otros clasificadores de calidad documental noruegos comparables |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en noruego; fuera de bokmål, nynorsk y riksmål, los resultados de `score` y `subscores` no son fiables, aunque `wrong_language` debe marcar el idioma incorrecto.
- Al ser un modelo de clasificación por regresión ordinal entrenado con anotaciones de otro modelo (DeepSeek-V4-Flash), puede heredar sesgos y errores de esa fuente de etiquetado; no se documenta validación frente a anotadores humanos.
- No se han publicado benchmarks oficiales, por lo que las métricas de calibración y precisión de las probabilidades no están verificadas en la documentación disponible.
- El uso de `trust_remote_code=True` implica ejecutar código personalizado del repo; revisar `modeling_gptbert.py` antes de desplegarlo en entornos sensibles.
- Los documentos por encima de 10.240 tokens se truncan mediante `head_mid_tail`, por lo que se pierde parte del contenido intermedio y las puntuaciones de documentos muy largos pueden diferir respecto a un análisis completo.
- Las puntuaciones de `score` son relativas a la rúbrica de utilidad para preentrenamiento; no deben interpretarse como juicios absolutos de calidad periodística, académica o técnica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base ltg/norbert4-xlarge debe revisarse por si incorpora restricciones adicionales no reflejadas en esta ficha.
- El número de descargas (32) indica que el modelo es reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltg/norbert4-xlarge-doc-score
- Modelo base: https://huggingface.co/ltg/norbert4-xlarge
- Corpus asociado: https://huggingface.co/datasets/ltg/norwegian-hq-corpus
- Repositorio previo NorBERT: https://huggingface.co/ltg/norbert3-base
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs o demos.
