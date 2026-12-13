# het1143/finsearch-e5

## Resumen

finsearch-e5 es un modelo de embeddings de frases (sentence transformer) afinado por el usuario het1143 a partir de intfloat/e5-base-v2. Su funcion es mapear textos a un espacio vectorial denso de 768 dimensiones para tareas de similitud semantica, busqueda semantica, mineria de parafrasis, clasificacion y clustering. El prefijo "finsearch" y los ejemplos de la model card (consultas sobre inversiones, finanzas personales, Yahoo Finance) sugieren un ajuste orientado al dominio financiero, aunque el autor no lo documenta explicitamente.

Tecnicamente es un transformer BERT-base con pooling por media y normalizacion L2 posterior, entrenado sobre un dataset JSON de 14.131 ejemplos con funciones de perdida CachedMultipleNegativesRankingLoss y MultipleNegativesRankingLoss, tipicas del entrenamiento contrastivo de sentence transformers. La longitud maxima de secuencia es de solo 256 tokens, lo que limita su uso a fragmentos cortos.

El modelo es relevante como ejemplo de afinado ligero de un encoder pequeno para recuperacion en un dominio concreto, pero presenta senales de baja madurez: cero descargas, cero likes, licencia e idiomas no declarados y una model card autogenerada por la libreria sin evaluacion publicada. Debe tratarse como un experimento, no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (BertModel) + pooling por media + normalizacion L2 |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (compatible con safetensors y text-embeddings-inference) |
| Idiomas soportados | no disponible (los ejemplos de la model card estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de salida | 768 |
| Funcion de similitud | similitud coseno |
| Modelo base | intfloat/e5-base-v2 |
| Tamano del repositorio | 0,4 GB |
| Dataset de entrenamiento | JSON, 14.131 ejemplos |
| Funciones de perdida | CachedMultipleNegativesRankingLoss, MultipleNegativesRankingLoss |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Sentence Transformers: un encoder BERT-base que produce el estado oculto por token, un modulo de pooling que aplica la media sobre los tokens (incluyendo el prompt) para obtener un vector de 768 dimensiones, y una capa de normalizacion que deja el embedding con norma unitaria. La similitud entre textos se calcula con producto escalar o coseno sobre esos vectores normalizados, lo que hace innecesario un cabezal de clasificacion adicional.

El entrenamiento parte de intfloat/e5-base-v2 y se realiza sobre un dataset JSON de 14.131 ejemplos, presumiblemente pares consulta-pasaje del dominio financiero segun los ejemplos de la model card. Se emplean dos funciones de perdida contrastivas: MultipleNegativesRankingLoss, que usa los negativos del propio batch, y CachedMultipleNegativesRankingLoss, que reduce el coste de memoria de los negativos grandes mediante cacheo de gradientes. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de filtrado o validacion. Tampoco se indica si se aplico alguna tecnica adicional como hard negative mining o destilacion.

## Capacidades

- Generacion de embeddings de frases y pasajes de hasta 256 tokens en un espacio denso de 768 dimensiones.
- Similitud semantica entre textos y recuperacion densa (dense retrieval) para busqueda semantica.
- Mineria de parafrasis y deteccion de duplicados semanticos.
- Clustering y clasificacion de textos mediante embeddings.
- Extraccion de caracteristicas (feature-extraction) para pipelines posteriores.
- Soporte de prefijos de tarea estilo E5 ("query:" y "passage:"), heredado del modelo base.
- Compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un encoder de texto.

## Casos de uso

- Busqueda semantica sobre foros financieros: indexar respuestas y pasajes de discusiones (como los ejemplos de la model card) y recuperar los fragmentos mas relevantes para una consulta del usuario mediante similitud coseno sobre los embeddings.
- Deduplicacion de preguntas en una comunidad de inversion: agrupar consultas equivalentes ("como ver ganancias en Yahoo Finance" frente a variantes) para evitar hilos repetidos y redirigir al hilo canonico.
- Clasificacion de tickets de soporte financiero: usar los embeddings como entrada de un clasificador ligero (regresion logistica o kNN) para enrutar consultas sobre impuestos, carteras o plataformas.
- Motor de recomendacion de contenido: calcular la similitud entre el historial de lectura de un usuario y articulos o hilos nuevos para sugerir contenido afín.
- Enriquecimiento de FAQs: emparejar preguntas de usuarios con respuestas ya redactadas en una base de conocimiento, con umbral de similitud para derivar a atencion humana cuando la confianza sea baja.
- Agrupacion tematica de resenas o comentarios: clustering de opiniones sobre productos financieros para detectar temas recurrentes sin etiquetado previo.
- Filtrado previo en un pipeline RAG: usar el modelo como retriever de primera etapa sobre fragmentos cortos antes de un reranker mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (Recall@k, MRR, NDCG), ni evaluaciones MTEB, ni comparaciones con el modelo base e5-base-v2.

## Requisitos de hardware

- Inferencia en CPU viable: con 109 millones de parametros, el modelo ocupa aproximadamente 0,44 GB en fp32 y puede ejecutarse en CPU con latencias de decenas de milisegundos por lote pequeno.
- En GPU: cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4060 o superiores; el uso de VRAM en fp32 ronda los 0,5 GB mas el espacio de activaciones para el batch.
- Cuantizacion a int8 o fp16 reduce aun mas el footprint y acelera la inferencia en GPU, aunque el autor no documenta variantes cuantizadas.
- Despliegue: sentence-transformers (referencia), text-embeddings-inference, y endpoints compatibles del Hub; tambien es posible exportarlo a ONNX para servir con mayor throughput.
- Throughput y latencia: no disponibles; dependeran del hardware y del tamano de lote, pero al ser un BERT-base con contexto de 256 tokens se espera un rendimiento alto por GPU en comparacion con modelos de mayor tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| het1143/finsearch-e5 | 109 M | 256 tokens | 768 | no disponible | Hub, 0 descargas |
| intfloat/e5-base-v2 | 109 M | 512 tokens | 768 | MIT | Hub, ampliamente usado |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | 768 | MIT | Hub, muy usado |
| sentence-transformers/all-MiniLM-L6-v2 | 22 M | 256 tokens | 384 | Apache 2.0 | Hub, muy usado |

El modelo base e5-base-v2 ofrece el doble de contexto (512 frente a 256 tokens), licencia MIT explicita y evaluaciones publicadas en MTEB, por lo que es la alternativa natural si no se necesita el ajuste de dominio. bge-base-en-v1.5 compite en la misma categoria con contexto de 512 tokens y licencia permisiva. all-MiniLM-L6-v2 es una opcion mucho mas ligera (22 M) para entornos con recursos muy limitados, a costa de menor calidad en recuperacion.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no apto para produccion.
- Idiomas no documentados: los ejemplos estan en ingles; el rendimiento en castellano es desconocido y probablemente inferior al de modelos multilingues.
- Contexto maximo de 256 tokens: los pasajes largos se truncan, lo que puede degradar la recuperacion en documentos extensos.
- Sin evaluacion publicada: no hay metricas que respalden la calidad del ajuste frente al modelo base; el riesgo de regresion en dominios distintos al financiero es real.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por la comunidad.
- Riesgo de sesgo heredado del corpus de entrenamiento (foros financieros en ingles), que puede sobrerrepresentar determinadas opiniones o terminologia.
- El modelo no genera texto: no debe usarse para tareas generativas ni como sustituto de un LLM.
- Los embeddings pueden producir falsos positivos en similitud si los textos comparten vocabulario financiero sin compartir significado; conviene calibrar umbrales con datos propios.
- La fecha de creacion indicada en el Hub (2026-12-13) es futura respecto a la mayoria de referencias, lo que sugiere metadatos inconsistentes o un repositorio de prueba; verificar antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/het1143/finsearch-e5
- Modelo base intfloat/e5-base-v2: https://huggingface.co/intfloat/e5-base-v2
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de MultipleNegativesRankingLoss / entrenamiento contrastivo (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper de SimCSE (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
