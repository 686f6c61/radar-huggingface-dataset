# AdieAdieAdie/pplx-embed-v2-context-9b

## Resumen

pplx-embed-v2-context-9b es un modelo de embeddings vision-lenguaje desarrollado por Perplexity AI, publicado en Hugging Face por el usuario AdieAdieAdie como un finetune del modelo base `perplexity-ai/pplx-embed-v2-late-9b`. Su funcion principal es la generacion de embeddings para recuperacion de informacion (retrieval) sobre texto, imagenes y documentos visuales, con soporte para embeddings contextuales y no contextuales. Con 8.401.083.632 parametros, se posiciona como la variante grande de la familia pplx-embed-v2-context, que incluye tambien una version de 0.6B.

El modelo resuelve el problema del retrieval multimodal en escenarios donde el contexto de un fragmento importa: en modo contextual, cada chunk se embebe teniendo en cuenta el documento completo que lo rodea, lo que mejora la calidad de recuperacion frente a embeddings aislados. Ademas, soporta chunking contextual de imagenes, permitiendo recuperar bandas horizontales de documentos visuales mediante indices ANN densos estandar.

Su relevancia actual radica en la combinacion de embeddings multimodales, dimensiones Matryoshka (1024 y 2048), cuantizacion int8 nativa y un espacio de embeddings compartido con la variante de 0.6B, lo que permite mezclar modelos para indexar y consultar. La licencia MIT facilita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (custom code, `pplx_contextual_qwen3_5`), vision-lenguaje con MRoPE de tres ejes |
| Parametros totales | 8.401.083.632 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la API no trunca; el usuario debe dividir entradas) |
| Tipos de cuantizacion | int8 nativo (embeddings sin normalizar); bfloat16 en inferencia; Matryoshka a 1024 y 2048 dimensiones |
| Idiomas soportados | multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 33.6 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con atencion lineal (se recomienda instalar `flash-linear-attention` y `causal-conv1d` para la ruta rapida) y un componente de vision que procesa imagenes en un unico forward pass contextual. Los tokens visuales fusionados se dividen en bandas horizontales de fila completa, preservando el MRoPE nativo de tres ejes y los wrappers de imagen. Los tokens separadores entre bandas usan el punto medio de las filas adyacentes y el centro horizontal de la imagen como coordenada espacial.

El entrenamiento utiliza perdidas Matryoshka a 1024 y 2048 dimensiones, y el modelo se entrena con prefijos separados para queries y documentos, lo que exige usar `encode_queries` para consultas y `encode` para chunks de documento. El modo contextual embebe chunks no solapados con el contexto del documento a la vista. Los detalles completos de entrenamiento, composicion del dataset y uso de RLHF/DPO se remiten al informe tecnico (arXiv:2610.38854), no incluido en la informacion disponible.

## Capacidades

- Generacion de embeddings de texto para retrieval y sentence-similarity.
- Embeddings contextuales: cada chunk se embebe con el contexto del documento completo.
- Embeddings no contextuales: entradas de texto embebidas de forma aislada.
- Embeddings de imagenes y documentos visuales con chunking contextual por bandas horizontales.
- Recuperacion multimodal: consultas de texto contra documentos de texto, imagenes y documentos visuales.
- Dimensiones Matryoshka: 2048 nativas y prefijo de 1024 dimensiones.
- Espacio de embeddings compartido con `pplx-embed-v2-context-0.6b` en 1024 dimensiones, permitiendo indexar con un modelo y consultar con otro.
- Salida int8 cuantizada sin normalizar por defecto; opcion `normalize_embeddings=True` para producto escalar.
- Soporte multilingue.
- No se documentan capacidades de tool calling, agentes ni generacion de texto: es un modelo de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: indexar chunks de manuales con `encode` en modo contextual y consultar con `encode_queries`, aprovechando que cada fragmento conserva el contexto del documento para mejorar la precision del ranking.
- Recuperacion sobre documentos escaneados: usar `encode_images` con `chunks=8` para embeber paginas como bandas horizontales y recuperar secciones concretas mediante indices ANN densos, sin necesidad de OCR previo.
- RAG multimodal en atencion al cliente: combinar embeddings de texto e imagenes de productos o facturas en un unico indice, consultando con texto del usuario y recuperando tanto pasajes como capturas relevantes.
- Indexacion a gran escala con int8: la salida int8 nativa reduce el almacenamiento del indice aproximadamente a la cuarta parte frente a float32, permitiendo desplegar busquedas sobre corpus grandes con cosine similarity.
- Arquitectura mixta indexado/consulta: indexar documentos con la variante de 0.6B (mas rapida) y consultar con el modelo de 9B (mayor calidad) gracias al espacio compartido de 1024 dimensiones, optimizando coste y latencia.
- Deduplicacion y clustering de documentos: generar un embedding por documento (pasando cada documento como lista de un solo chunk) y agrupar por similitud coseno para detectar duplicados o temas.
- Busqueda en bases de conocimiento multilingues: al ser multilingue, permite consultas en un idioma contra documentos en otro dentro del mismo espacio vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico (arXiv:2610.38854) para resultados y detalles de entrenamiento, pero dichos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: con 8.4B parametros, en bfloat16 se requieren aproximadamente 17 GB solo para pesos, mas overhead de activaciones y vision; en la practica se recomienda 24 GB o mas. La salida int8 reduce el almacenamiento de embeddings, no necesariamente la VRAM de inferencia.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) como minimo practico para bfloat16.
- Cabe en GPU consumer: si, en RTX 4090 y GPUs con 24 GB o mas; en GPUs de 16 GB requeriria cuantizacion adicional no documentada.
- Opciones de despliegue: `transformers>=5.4.0` con `trust_remote_code=True`; se recomienda `flash-linear-attention` y `causal-conv1d` para la ruta de atencion lineal rapida; `attn_implementation="sdpa"` como alternativa. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Dimensiones | Licencia |
|---|---|---|---|---|---|
| pplx-embed-v2-context-9b | 8.4B | no disponible | texto + imagen | 2048 / 1024 (MRL) | MIT |
| pplx-embed-v2-context-0.6b | no disponible | no disponible | texto + imagen | 1024 (compartido) | MIT (segun model card) |
| pplx-embed-context-v1 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la familia pplx-embed-v2-context, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos externos en la informacion proporcionada. La ventaja diferencial del 9B frente al 0.6B es la mayor capacidad de representacion, a costa de mas VRAM y latencia; ambos comparten espacio de embeddings a 1024 dimensiones.

## Limitaciones y advertencias

- Los chunks en modo contextual deben ser no solapados; el solapamiento puede degradar la calidad.
- Las queries deben codificarse con `encode_queries`; usar `encode` para consultas degrada silenciosamente la calidad del retrieval.
- La salida es int8 sin normalizar por defecto: comparar con similitud coseno o normalizar antes de usar producto escalar.
- La API de texto no trunca entradas; es responsabilidad del usuario dividir o truncar documentos que excedan la longitud configurada.
- Solo se entrenaron truncamientos Matryoshka a 1024 y 2048 dimensiones; otros tamanos no son validos.
- Riesgo de sesgos y alucinacion: no se documentan evaluaciones de sesgo en la informacion disponible; al ser un modelo de embeddings, el riesgo de alucinacion se traslada a falsos positivos en recuperacion.
- Licencia MIT permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; auditar antes de desplegar en produccion.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se documentan limitaciones especificas por idioma dentro del soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/AdieAdieAdie/pplx-embed-v2-context-9b
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
- Variante 0.6B: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b
- Informe tecnico: https://arxiv.org/abs/2610.38854
