# alphaedge-ai/mmBERT-small-lvs-16384

## Resumen

mmBERT-small-lvs-16384 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma letón (código ISO `lvs`). El modelo aplica la técnica de trimming de vocabulario, que consiste en eliminar del tokenizador todos aquellos tokens poco frecuentes en el idioma objetivo y ajustar las dimensiones de la capa de embeddings en consecuencia. El resultado es un modelo un 65,49 % más pequeño en parámetros (48.481.152 frente a 140.493.696) y con un vocabulario reducido un 93,60 % (de 256.000 a 16.384 tokens).

Arquitectónicamente es un transformer encoder de tipo ModernBERT, pensado para tareas de extracción de características y fill-mask, no para generación de texto. Su relevancia radica en que permite desplegar un codificador multilingüe de calidad en entornos con recursos limitados cuando solo se necesita procesar letón, reduciendo el consumo de memoria y el tamaño del repositorio (0,2 GB) sin reentrenar el modelo desde cero. La poda se realizó a partir de 200.000 textos del conjunto lbourdois/fineweb-2-trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 48.481.152 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base aparece como `base_model:quantized` en los metadatos del Hub) |
| Idiomas soportados | Leton (`lvs`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 256.000) |
| Pipeline | fill-mask / feature-extraction |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mmBERT-small, un codificador multilingüe de la familia ModernBERT presentado en el paper arXiv:2509.06888 (Marone et al., 2025), que introduce un esquema de aprendizaje de idiomas con annealing. Sobre ese modelo base no se ha realizado un reentrenamiento completo: la adaptación al letón consiste en una poda de vocabulario (trimming) guiada por frecuencia de uso en 200.000 textos del dataset lbourdois/fineweb-2-trimming, seguida del ajuste de la matriz de embeddings para reflejar el nuevo tamaño de vocabulario de 16.384 tokens.

La innovación técnica principal es precisamente esa reducción de vocabulario: al eliminar los tokens no utilizados en letón, se recortan tanto la capa de embeddings como la matriz de salida del cabezal de masked language modeling, lo que explica la reducción del 65,49 % en parámetros. No se dispone de información sobre el número de tokens de entrenamiento original de mmBERT-small, la composición exacta del dataset de preentrenamiento ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos encoder).

## Capacidades

- Extracción de características (embeddings) para texto en letón, adecuada para clasificación, clustering y búsqueda semántica.
- Relleno de máscaras (fill-mask) mediante el cabezal de masked language modeling.
- Codificación de contexto bidireccional, propia de un encoder, útil para comprensión de texto y no para generación autoregresiva.
- Capacidad multilingüe muy limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del letón puede degradarse notablemente.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión ni audio.

## Casos de uso

- Búsqueda semántica en letón: generar embeddings de documentos y consultas con `AutoModel` para construir un índice vectorial y recuperar pasajes relevantes en una base de conocimiento en letón.
- Clasificación de textos en letón: usar los embeddings del encoder como entrada de un clasificador ligero (regresión logística, MLP) para moderación de contenido, análisis de sentimiento o categorización de tickets.
- Relleno de huecos en textos en letón: aprovechar el pipeline fill-mask para autocompletar palabras en herramientas de edición o corrección ortográfica.
- Extracción de entidades y etiquetado de secuencias: afinar el modelo con una cabeza token-classification para NER en letón, con un coste de memoria reducido gracias a los 48 millones de parámetros.
- Deduplicación y agrupamiento de documentos: calcular similitud coseno entre embeddings para detectar duplicados o agrupar noticias y reseñas en letón.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB en disco y ~48 M de parámetros, es viable ejecutarlo en CPU o en GPU consumer para tareas de inferencia por lotes en pipelines de procesamiento documental en letón.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB para los pesos (48,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: alrededor de 0,1 GB para los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona sin problemas en RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en cualquier GPU consumer e integrada; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (librería nativa), exportación a ONNX o TensorRT para producción, y servidores de embeddings como TEI (Text Embeddings Inference) si se usa para feature-extraction. No aplica llama.cpp/Ollama por ser un encoder, no un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder pequeño, se espera una latencia baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-lvs-16384 | 48,5 M | 16.384 | Letón | MIT | Versión recortada para letón |
| jhu-clsp/mmBERT-small (base) | 140,5 M | 256.000 | Multilingüe | No disponible en la información | Modelo original, 3 veces más grande |
| Otros encoders multilingües (p. ej. XLM-R base) | No disponible | No disponible | Multilingüe | No disponible | No comparado en la información proporcionada |

La comparativa directa más relevante es con su modelo base: el recorte reduce parámetros un 65,49 % y vocabulario un 93,60 %, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparado con otras alternativas.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en lenguas distintas del letón puede degradarse de forma significativa.
- Al ser un encoder, no genera texto de forma autoregresiva; no debe usarse para tareas de generación, chat o razonamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones de fill-mask poco fiables en dominios especializados.
- No se han publicado benchmarks que validen que el rendimiento en letón se mantiene respecto al modelo original; la model card afirma que "debería comportarse de forma similar", pero es una expectativa, no un dato medido.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, que no se detalla en la información disponible.
- El modelo tiene muy poca tracción en el Hub (6 descargas, 0 likes) y fue creado en febrero de 2026; no hay evidencia de uso en producción ni de validación comunitaria.
- La longitud de contexto no está documentada, lo que dificulta planificar tareas con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-lvs-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
