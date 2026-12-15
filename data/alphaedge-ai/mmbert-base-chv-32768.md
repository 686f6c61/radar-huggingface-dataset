# alphaedge-ai/mmBERT-base-chv-32768

## Resumen
mmBERT-base-chv-32768 es una version reducida mediante trimming del modelo encoder multilingue jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada especificamente para el idioma chuvasio (codigo ISO "cv"). El proceso de trimming recorta el vocabulario original de 256.000 tokens a 32.768, lo que reduce el numero de parametros de 306,9 millones a 135,5 millones (un 55,86% menos) y disminuye el tamano del repositorio a 0,5 GB. El modelo conserva la arquitectura ModernBERT del original y se distribuye como modelo de extraccion de caracteristicas y fill-mask bajo licencia MIT.

La relevancia de este modelo radica en que permite desplegar un encoder multilingue de calidad en entornos con recursos limitados para tareas de procesamiento del lenguaje natural en chuvasio, un idioma de bajos recursos hablado en la Republica de Chuvasia (Rusia). Al eliminar los tokens poco frecuentes en chuvasio, se obtiene una huella de memoria mucho menor a costa de perder cobertura para otros idiomas. Es un ejemplo practico de la tecnica de trimming aplicada a un modelo base de 2025, publicada en el blog de Hugging Face y respaldada por el paper de mmBERT (arXiv:2509.06888).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag "quantized" indica la relacion con el modelo base, no un formato de cuantizacion publicado) |
| Idiomas soportados | cv (chuvasio) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 256.000 del original) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | jhu-clsp/mmBERT-base |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (Marone et al., 2025). ModernBERT incorpora mejoras sobre el transformer clasico como atencion con rotacion posicional (RoPE), atencion lineal para contextos largos y capas normalizadas modernas, aunque la model card no detalla la configuracion exacta de capas ni la longitud de contexto efectiva tras el trimming.

El entrenamiento del modelo base incluye aprendizaje linguistico con annealing (annealed language learning) sobre datos multilingues. El proceso de trimming aplicado por alphaedge-ai no reentrena el modelo: recorta el vocabulario y las matrices de embeddings asociadas utilizando 77.005 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en chuvasio. Segun la model card, el modelo recortado deberia rendir de forma similar al original en chuvasio, pero puede degradarse en otros idiomas porque se eliminaron tokens no frecuentes en el idioma seleccionado.

## Capacidades
- Extraccion de caracteristicas (feature-extraction): genera representaciones vectoriales de texto utiles para clasificacion, similitud semantica y recuperacion.
- Relleno de mascaras (fill-mask): predice tokens enmascarados, util para tareas de language modeling enmascarado.
- Procesamiento de texto en chuvasio: el vocabulario esta optimizado para este idioma.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de tool calling, function calling, soporte de agentes ni modo de razonamiento.
- Capacidades multilingues limitadas: el recorte de vocabulario reduce el rendimiento fuera del chuvasio.
- No soporta vision, audio ni otras modalidades.

## Casos de uso
- Clasificacion de textos en chuvasio: usar los embeddings del modelo como entrada para un clasificador ligero (regresion logistica o una cabeza MLP) en tareas como deteccion de spam, moderacion o categorizacion de noticias, aprovechando su baja huella de memoria.
- Busqueda semantica y recuperacion de documentos: generar embeddings de parrafos en chuvasio para indexar y recuperar documentos por similitud coseno en un motor vectorial, con un coste de almacenamiento reducido gracias a los 135 millones de parametros.
- Relleno de huecos en textos educativos: emplear la tarea fill-mask para ejercicios de completar palabras en materiales de aprendizaje del chuvasio.
- Analisis de sentimiento en redes sociales: afinar el encoder con un conjunto etiquetado de comentarios en chuvasio para monitorizar opinion publica, aprovechando que el modelo ya esta adaptado al vocabulario del idioma.
- Sistemas de etiquetado y extraccion de entidades: usar las representaciones contextuales como base para un modelo de NER en chuvasio, con despliegue en CPU o GPU de gama baja.
- Agrupamiento de documentos (clustering): calcular embeddings de un corpus en chuvasio y agruparlos para exploracion tematica o deduplicacion, con un modelo que cabe en 0,5 GB de disco.
- Prototipado en entornos con recursos limitados: servir el modelo en una instancia pequena o incluso en CPU para pruebas de concepto de NLP en chuvasio antes de escalar a un modelo mayor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que el modelo recortado "deberia rendir de forma similar al original" en chuvasio y que puede empeorar en otros idiomas, sin cifras concretas.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 M de parametros x 4 bytes), mas overhead de activaciones y tokenizador; en fp16/bf16 alrededor de 0,27 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPUs de datacenter (A100, H100) aunque estan sobredimensionadas para este tamano.
- Cabe holgadamente en GPU consumer de gama baja e incluso en CPU; el repositorio ocupa 0,5 GB.
- Opciones de despliegue: transformers (libreria indicada en la model card), y por compatibilidad con safetensors y ModernBERT, potencialmente ONNX Runtime, vLLM o TGI para servir embeddings, aunque no se documentan en la ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-chv-32768 | 135,5 M | 32.768 | cv | MIT | Version recortada para chuvasio |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | multilingue | no disponible en la informacion | Modelo base original, mayor huella |
| Otros encoders multilingues (p. ej. XLM-R base) | no disponible en la informacion | no disponible | multilingue | no disponible | No se aportan datos comparativos |

La comparativa directa mas relevante es con el modelo base jhu-clsp/mmBERT-base: el recortado reduce parametros un 55,86% y vocabulario un 87,20%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento para comparar con alternativas como XLM-R o mBERT.

## Limitaciones y advertencias
- El recorte de vocabulario degrada el rendimiento en idiomas distintos del chuvasio; no debe usarse como encoder multilingue general.
- No es un modelo generativo: no sirve para chat, generacion de texto ni tareas de razonamiento conversacional.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos o poco representados.
- La longitud de contexto efectiva no esta documentada en la informacion disponible.
- Sesgos: al estar entrenado sobre datos web (fineweb-2) y ajustado a un idioma de bajos recursos, puede reflejar sesgos de la web y tener cobertura limitada de dominios especializados.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la informacion proporcionada.
- El modelo tiene muy pocas descargas (27) y ningun "like", lo que sugiere que no ha sido ampliamente validado por la comunidad.
- Para produccion, se recomienda evaluar en un conjunto de validacion propio en chuvasio antes de desplegar, dado que no hay benchmarks publicados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-chv-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
