# alphaedge-ai/embeddinggemma-ydd-32768

## Resumen

embeddinggemma-ydd-32768 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai el 4 de diciembre de 2025. Se trata de una version podada (trimmed) del modelo base, optimizada para yiddish mediante la reduccion del vocabulario de 262.144 a 32.768 tokens, lo que reduce el tamano del modelo un 57,27% (de 307.581.696 a 131.420.928 parametros segun la model card; los metadatos del Hub reportan 126.702.336 parametros de pesos completos). El modelo conserva la arquitectura gemma3_text del original y se distribuye en formato safetensors con la libreria sentence-transformers.

El modelo resuelve la necesidad de representaciones vectoriales eficientes para yiddish (codigo de idioma ydd) en tareas de similitud semantica y recuperacion de informacion, un idioma con escasa cobertura en modelos de embeddings multilingues. Al reducir drasticamente el vocabulario, disminuye el consumo de memoria y el tamano del repositorio (0,5 GB), manteniendo la funcionalidad de sentence-similarity. Es relevante porque demuestra la aplicacion practica de la tecnica de trimming a un modelo de embeddings reciente, permitiendo desplegar recuperacion semantica para un idioma de bajos recursos en hardware modesto.

El modelo se publica bajo licencia Gemma y esta etiquetado con los tags trimmed, sentence-similarity, text-embeddings-inference y endpoints_compatible. El dataset de mineria utilizado para el podado es lbourdois/fineweb-2-trimming, con 125.061 textos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, derivado de google/embeddinggemma-300m) |
| Parametros totales | 131.420.928 (model card); 126.702.336 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base es cuantizado segun el tag base_model:quantized) |
| Idiomas soportados | yiddish (ydd) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma3_text de google/embeddinggemma-300m, un modelo de embeddings de frases disenado para generar representaciones vectoriales de texto. La modificacion principal es el podado del vocabulario: se reduce de 262.144 a 32.768 tokens (una reduccion del 87,50%), lo que elimina las filas de la matriz de embeddings correspondientes a tokens fuera del subconjunto seleccionado para yiddish. Segun la model card, el tamano del modelo pasa de 307.581.696 a 131.420.928 parametros, una reduccion del 57,27%.

El proceso de trimming se realizo mediante mineria sobre 125.061 textos del dataset lbourdois/fineweb-2-trimming, siguiendo el metodo descrito en el blog "Introduction to Trimming" de Hugging Face. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de frases para similitud semantica (pipeline sentence-similarity).
- Codificacion de consultas y documentos mediante encode_query y encode_document para recuperacion de informacion.
- Calculo de similitudes y ranking entre consultas y documentos.
- Soporte especifico para yiddish (ydd) como idioma objetivo.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Integracion con la libreria sentence-transformers.

## Casos de uso

- Busqueda semantica en yiddish: el modelo genera embeddings de consultas y documentos en yiddish para construir indices vectoriales y recuperar pasajes relevantes mediante similitud coseno, aprovechando su vocabulario reducido para un despliegue ligero.
- RAG (generacion aumentada por recuperacion) para yiddish: se usa como codificador de recuperacion en pipelines RAG donde los documentos fuente estan en yiddish, alimentando a un LLM generador con los fragmentos mas relevantes.
- Deduplicacion de corpus en yiddish: al codificar grandes colecciones de textos en yiddish, permite detectar documentos o parrafos casi duplicados mediante similitud de embeddings, util en la curación de datasets.
- Clasificacion de textos por similitud: se pueden construir clasificadores few-shot comparando el embedding de un texto con embeddings de prototipos por categoria, sin necesidad de reentrenar el modelo.
- Sistemas de recomendacion de contenido en yiddish: el modelo permite calcular similitud entre articulos o publicaciones para sugerir contenido relacionado en portales de noticias o foros en yiddish.
- Agrupamiento (clustering) de documentos: los embeddings sirven para agrupar tematicamente colecciones de textos en yiddish, por ejemplo en analisis de opinion o exploracion de archivos historicos.
- Moderacion o filtrado semantico: comparar mensajes entrantes con embeddings de referencia para detectar contenido proximo a categorias definidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 131 millones de parametros en safetensors (0,5 GB de repositorio), la inferencia en precision completa requiere del orden de 0,5-1 GB de VRAM; no se dispone de cifras oficiales de cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es apto para GPUs consumer.
- Cabe en GPU consumer: si, por su tamano reducido (aproximadamente 131M de parametros) es compatible con GPUs consumer de gama media y baja, aunque no se especifican modelos concretos.
- Opciones de despliegue: sentence-transformers (libreria principal), text-embeddings-inference (segun tags), endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-ydd-32768 | 131.420.928 (model card) | 32.768 tokens | no disponible | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 tokens | no disponible | gemma | Hugging Face |
| Otros modelos de embeddings para yiddish | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base google/embeddinggemma-300m, del que este modelo deriva: reduce el vocabulario un 87,50% y los parametros un 57,27%, a cambio de especializarse exclusivamente en yiddish. No se dispone de informacion sobre otros modelos de embeddings comparables para yiddish en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado unicamente en yiddish (ydd); su rendimiento en otros idiomas no esta documentado y probablemente sea degradado tras el podado del vocabulario.
- El podado del vocabulario puede introducir perdida de calidad en la representacion de textos con caracteres o tokens fuera del subconjunto seleccionado; no se han publicado evaluaciones que cuantifiquen esta perdida.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente al modelo base.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de cumplimiento; el modelo no esta afiliado ni respaldado por Google.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperacion depende de la similitud vectorial y puede verse afectada por sesgos del corpus de mineria.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- El modelo tiene muy pocas descargas (5) y likes (1) en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- Los metadatos del Hub (126.702.336 parametros) y la model card (131.420.928 parametros) no coinciden; conviene verificar el tamano real antes de planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-ydd-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
