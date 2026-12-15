# alphaedge-ai/mmBERT-small-min-32768

## Resumen

mmBERT-small-min-32768 es una versión reducida del encoder multilingüe jhu-clsp/mmBERT-small, especializada en el idioma minangkabau (código ISO `min`). Desarrollado por alphaedge-ai mediante la técnica de *trimming* de vocabulario, recorta el vocabulario original de 256.000 tokens hasta 32.768, lo que reduce el número de parámetros del modelo en un 61,01% y su huella en memoria de forma proporcional. El modelo resultante está pensado para tareas de representación de texto (feature-extraction) y fill-mask en minangkabau, con una ventana de contexto de hasta 32.768 tokens heredada del modelo base.

La relevancia de esta ficha radica en que ejemplifica una estrategia práctica para desplegar encoders multilingües grandes en entornos con recursos limitados cuando solo se necesita un idioma concreto: en lugar de usar el modelo completo de 140 millones de parámetros, se obtiene uno de ~54,8 millones con un vocabulario adaptado, manteniendo la arquitectura ModernBERT subyacente. El repo ocupa 0,2 GB y se distribuye en formato safetensors bajo licencia MIT, lo que facilita su integración en pipelines de NLP en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 51.940.224 (metadatos Hub); 54.772.608 segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el nombre del modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder multilingüe basado en la arquitectura ModernBERT presentada en el paper arXiv:2509.06888 (Marone et al., 2025). ModernBERT introduce mejoras sobre BERT clásico como atención con rotatory positional embeddings (RoPE), alternancia de capas de atención local y global, y mayor eficiencia en secuencias largas. El modelo base original tiene 256.000 tokens de vocabulario y 140.493.696 parámetros.

El proceso de trimming aplicado por alphaedge-ai consistió en minar 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en minangkabau, y recortar el vocabulario a 32.768 tokens (una reducción del 87,20%). Esto elimina los tokens poco frecuentes en ese idioma, reduciendo el tamaño del modelo a 54.772.608 parámetros (61,01% menos). No se especifica en la información disponible si hubo reentrenamiento adicional tras el recorte ni detalles sobre el dataset de ajuste.

## Capacidades

- Generación de representaciones de texto (feature-extraction) para tareas downstream como clasificación, NER o similitud semántica.
- Relleno de máscaras (fill-mask) en minangkabau.
- Procesamiento de secuencias largas de hasta 32.768 tokens gracias a la arquitectura ModernBERT.
- Soporte multilingüe limitado: el recorte de vocabulario está optimizado para minangkabau, por lo que el rendimiento en otros idiomas puede degradarse.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Clasificación de textos en minangkabau: usar el modelo como encoder para extraer embeddings y entrenar un clasificador ligero (por ejemplo, análisis de sentimiento o detección de temas) sobre corpus en ese idioma, aprovechando su reducido tamaño para despliegue en CPU.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en minangkabau para un motor de búsqueda vectorial, con la ventaja de que el modelo cabe en memoria de forma holgada.
- Relleno de máscaras para asistencia de escritura: utilizar la cabeza fill-mask para sugerir palabras en contextos incompletos en aplicaciones de edición o corrección en minangkabau.
- Extracción de entidades nombradas (NER): afinar el encoder con una cabeza de token classification para identificar personas, lugares y organizaciones en textos en minangkabau.
- Análisis de documentos largos: gracias a la ventana de 32.768 tokens, procesar artículos, informes o transcripciones extensas sin truncamiento agresivo, algo útil para resumen extractivo o clasificación de documentos completos.
- Pipeline de NLP de bajo coste en producción: sustituir el modelo mmBERT-small completo por esta versión recortada en servicios donde solo se procesa minangkabau, reduciendo el consumo de memoria y los tiempos de carga en aproximadamente un 61% en parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~208 MB (54,8 M parámetros × 4 bytes); en fp16/bf16: ~110 MB; en int8: ~55 MB. Cifras aproximadas calculadas a partir del número de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; también funciona en CPU sin problemas dado su tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería indicada en la model card), y por su formato safetensors es compatible con frameworks estándar de inferencia de Hugging Face; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-min-32768 | 51,9 M (Hub) / 54,8 M (card) | 32.768 | min | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140,5 M | 32.768 | multilingüe | no disponible en la informacion | Hugging Face |
| Modelos encoder tipo BERT-small / DistilBERT | ~66 M | 512 | multilingüe o inglés | variable | Hugging Face |

La comparativa con modelos de la misma categoría (encoders pequeños) muestra que esta versión recortada reduce parámetros frente al mmBERT-small original a costa de perder cobertura multilingüe, manteniendo la ventana de contexto larga de ModernBERT.

## Limitaciones y advertencias

- El recorte de vocabulario está optimizado para minangkabau; el rendimiento en otros idiomas puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgo ni evaluaciones de robustez en la información disponible.
- La model card advierte explícitamente de que el modelo "puede no funcionar bien para otros idiomas".
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la información proporcionada.
- No se documentan detalles sobre cuantización, por lo que el despliegue en formatos GGUF o int8 requeriría conversión manual.
- El número de parámetros difiere entre los metadatos del Hub (51.940.224) y la model card (54.772.608); conviene verificar el valor real al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-min-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
