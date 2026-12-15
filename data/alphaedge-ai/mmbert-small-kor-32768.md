# alphaedge-ai/mmBERT-small-kor-32768

## Resumen

mmBERT-small-kor-32768 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-small, publicada por alphaedge-ai y optimizada especificamente para coreano. El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que disminuye el numero de parametros de 140.493.696 a 54.772.608 (un 61,01% menos) y rebaja el tamano del repositorio a unos 0,2 GB en formato safetensors. La reduccion se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del coreano.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye con pipeline de fill-mask y feature-extraction, orientado a tareas de representacion y comprension del lenguaje (embeddings, clasificacion, recuperacion de informacion) en coreano. Su interes practico reside en que permite desplegar un encoder moderno de contexto largo con una huella de memoria mucho menor, a costa de perder capacidad multilingue: los tokens de otros idiomas fueron eliminados del vocabulario. La licencia es MIT y el modelo es compatible con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo sugiere 32.768 tokens, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (el tag base_model:quantized indica que deriva de una version cuantizada del original, sin detalle de formatos) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer moderno presentado en el paper arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). No se ha entrenado desde cero: es un derivado por trimming del modelo base, en el que se recorta el vocabulario de 256.000 a 32.768 tokens y se ajustan las matrices de embedding y de salida en consecuencia. El proceso de minado utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar los tokens mas frecuentes en coreano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si hubo etapas de RLHF o DPO; al tratarse de un encoder de representacion, estos ultimos no son habituales. La innovacion tecnica destacable es precisamente el trimming: reduce el vocabulario un 87,20% y los parametros un 61,01%, con la expectativa de un rendimiento similar al original en coreano y una huella de memoria mucho menor.

## Capacidades

- Generacion de representaciones (embeddings) de texto en coreano para tareas de feature-extraction.
- Relleno de mascaras (fill-mask), pipeline declarado en los metadatos del Hub.
- Comprension del lenguaje: clasificacion de texto, analisis de sentimiento, NER y similitud semantica mediante embeddings.
- Recuperacion de informacion y busqueda semantica en coreano.
- Contexto largo (segun el nombre del modelo, 32.768 tokens; no confirmado en la model card).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo de instrucciones.
- Capacidad multilingue muy limitada: solo coreano; los tokens de otros idiomas fueron eliminados.

## Casos de uso

- Clasificacion de documentos en coreano: el modelo genera embeddings que alimentan un clasificador ligero para categorizar noticias, tickets o correos; su tamano reducido (0,2 GB) permite desplegarlo en CPU o GPU de gama baja.
- Busqueda semantica y RAG en coreano: usar los embeddings del modelo como retriever en un pipeline de recuperacion sobre corpus coreanos, aprovechando el contexto largo si se confirma la ventana de 32.768 tokens.
- Moderacion de contenido: clasificacion de comentarios y textos de usuario en coreano con un encoder rapido y de baja latencia.
- Extraccion de entidades (NER) en coreano: fine-tuning ligero de la cabeza de clasificacion sobre las representaciones del encoder para detectar nombres, organizaciones y lugares.
- Analisis de resenas y opinion: sentimiento y deteccion de temas en resenas de productos coreanos, con inferencia por lotes en CPU.
- Deduplicacion y agrupacion de textos: calcular similitud coseno entre embeddings para agrupar documentos duplicados o relacionados en corpus coreanos.
- Relleno de mascaras en tareas de edicion asistida: completar palabras enmascaradas en textos coreanos para correccion o generacion controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion (vocabulario de 256.000 a 32.768 tokens, 87,20%; parametros de 140.493.696 a 54.772.608, 61,01%) y afirma que el modelo deberia rendir de forma similar al original en coreano, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,22 GB solo de pesos (54,77 M de parametros); en fp16/bf16, unos 0,11 GB. Con overhead de activaciones y tokenizer, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1650 o RTX 3050 en adelante es mas que suficiente; tambien A100, H100 o RTX 4090 sin problema.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas con varios GB de RAM compartida.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con safetensors y arquitectura ModernBERT, previsiblemente tambien vLLM, TGI, Optimum y ONNX Runtime; llama.cpp/Ollama no estan confirmados para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (54,77 M de parametros) se espera inferencia de milisegundos por lote en CPU y sub-milisegundo en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-kor-32768 | 54,77 M | 32.768 | no disponible (nombre sugiere 32.768) | coreano | MIT |
| jhu-clsp/mmBERT-small (original) | 140,49 M | 256.000 | no disponible | multilingue | no disponible en la informacion |
| Otros encoders coreanos (p. ej. KoBERT, KR-ELECTRA) | no disponible | no disponible | no disponible | coreano | no disponible |

La comparativa principal es con el modelo base jhu-clsp/mmBERT-small: el recorte reduce parametros un 61,01% y vocabulario un 87,20%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar rendimiento con alternativas coreanas como KoBERT o KR-ELECTRA.

## Limitaciones y advertencias

- Solo coreano: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del coreano sera pobre.
- Riesgo de alucinacion: al ser un encoder de representacion y fill-mask, no genera texto libre; el riesgo se limita a predicciones de tokens enmascarados, que pueden ser incorrectas.
- Sesgos: no se documentan sesgos conocidos, pero el modelo hereda los del dataset de minado (fineweb-2) y del preentrenamiento original.
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- Caveat de produccion: el tag base_model:quantized sugiere que deriva de una version cuantizada del original; conviene verificar la precision efectiva de los pesos antes de usarlo en tareas sensibles.
- El contexto de 32.768 tokens solo esta sugerido por el nombre del modelo; no esta confirmado en la model card.
- El modelo tiene pocas descargas (37) y ningun like, por lo que su validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-kor-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
