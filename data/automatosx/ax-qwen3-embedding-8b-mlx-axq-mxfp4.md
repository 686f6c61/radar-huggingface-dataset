# AutomatosX/AX-Qwen3-Embedding-8B-MLX-AXQ-MXFP4

## Resumen

AX-Qwen3-Embedding-8B-MLX-AXQ-MXFP4 es una cuantizacion de precision mixta del modelo de embeddings Qwen3-Embedding-8B de Alibaba Qwen, publicada por AutomatosX mediante su toolkit AXQuant (AXQ) y empaquetada en formato MLX Safetensors para Apple Silicon. El checkpoint se deriva directamente del modelo BF16 original (revision `1d8ad4ca9b3dd8059ad90a75d4983776a23d44af`) y conserva la ruta de texto intacta, aplicando cuantizacion selectiva con suelos de proteccion en embeddings, normalizaciones y otras tensores sensibles.

El modelo base es un transformer denso de 7.570 millones de parametros logicos orientado a generacion de embeddings y similitud semantica (pipeline `feature-extraction`), con una ventana de contexto configurada de 40.960 tokens. La cuantizacion reduce el peso a 4.35 GB de safetensors (4.37 GB de descarga completa), con un BPW medido de 4.5995, lo que lo hace viable en equipos con memoria unificada moderada.

Su relevancia practica es doble: por un lado, ofrece una ruta de despliegue local de un modelo de embeddings de 8B en hardware Apple; por otro, el autor lo etiqueta explicitamente como evidencia de desarrollo y no como release certificado, con un aviso de reconstruccion prevista. Es un artefacto para evaluacion tecnica, no para produccion sin verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM, ruta de texto) |
| Parametros totales | 7.567.295.488 (7.57B logicos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens configurados; limite practico segun memoria unificada |
| Tipos de cuantizacion | Precision mixta AXQ: 4bit (91,79% de parametros), 8bit (8,21%), bf16 (0,00%); metodos affine, bf16 y mxfp4; group sizes 32 y 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |
| BPW medido (modelo principal) | 4,5995 |
| BPW medido (total) | 4,5995 |
| Tamano de safetensors | 4,35 GB |
| Descarga completa aproximada | 4,37 GB |
| Runtime principal | MLX-LM |
| MTP | No presente |
| Vision | No presente |
| Audio | No presente |
| Cuantizador | AXQuant 1.9.0 |
| Clase de presupuesto Hub | MXFP4 |
| Clase de precision base AXQ | 8bit |
| BPW planificado ajustado a almacenamiento | 5,2878 |
| Version MLX registrada | 0.32.1 |
| Version MLX-LM registrada | 0.31.3 |
| Version AX Engine registrada | 7.5.7 (sin manifest nativo validado) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-8B es un transformer denso de la familia Qwen3, derivado de la arquitectura `Qwen3ForCausalLM` y adaptado a tareas de embedding y similitud semantica. Esta publicacion no entrena el modelo: es una conversion de cuantizacion del checkpoint BF16 original, por lo que la composicion del dataset de entrenamiento, el numero de tokens vistos y si hubo RLHF o DPO no se detallan en la informacion proporcionada.

La innovacion tecnica del paquete reside en el esquema de cuantizacion AXQuant. En lugar de aplicar una precision uniforme, el toolkit asigna 4 bits al 91,79% de los parametros, 8 bits a un 8,21% y mantiene un residuo en bf16 (308.224 parametros), con suelos de proteccion que preservan embeddings, capas de normalizacion y otros tensores criticos en mayor precision. Los metodos de cuantizacion empleados son affine, bf16 y mxfp4, con tamanos de grupo de 32 y 64. El resultado es un BPW medido de 4,5995 frente a un BPW planificado de 5,2878, lo que indica que el empaquetado final quedo por debajo del presupuesto previsto.

No se incluyen sidecars de MTP ni de vision, y el alcance de optimizacion se limita a la ruta de texto. El autor advierte que la compatibilidad con MLX-LM cubre inferencia estandar de texto/backbone y que puede ignorar metadatos de runtime AXQuant y sidecars opcionales, por lo que el comando de ejemplo no establece aceleracion MTP ni calidad vision-lenguaje.

## Capacidades

- Generacion de embeddings de texto y extraccion de caracteristicas para similitud semantica.
- Busqueda semantica y recuperacion densa (dense retrieval) sobre corpus documentales.
- Calculo de similitud entre frases y documentos (pipeline `sentence-similarity`).
- Procesamiento de contexto largo de hasta 40.960 tokens configurados, sujeto a memoria unificada disponible.
- Inferencia en Apple Silicon mediante MLX-LM.
- No soporta tool calling ni function calling de forma nativa (el pipeline declarado es `feature-extraction`).
- No incluye modo thinking, vision, audio ni MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar manuales y articulos tecnicos y recuperar fragmentos por similitud vectorial; el contexto de 40.960 tokens permite indexar secciones extensas sin truncar.
- Sistemas RAG sobre corpus juridico o cientifico: generar embeddings de alta dimensionalidad para alimentar un recuperador denso en pipelines de generacion aumentada, aprovechando la ventana larga para pasajes completos.
- Deduplicacion y clustering de contenido: agrupar noticias, tickets o publicaciones por similitud semantica en lugar de coincidencia exacta de cadenas.
- Moderacion y clasificacion semantica: comparar mensajes de usuario contra un conjunto de embeddings de referencia de politicas para detectar contenido proximo a categorias prohibidas.
- Recomendacion de contenido: construir un espacio vectorial de articulos o productos y recomendar elementos cercanos al historial del usuario.
- Evaluacion local en Mac: prototipar y validar pipelines de embeddings en un portatil o Mac Studio con memoria unificada, sin depender de GPU dedicada ni de servicios en la nube.
- Clasificacion zero-shot por prototipos: comparar embeddings de textos nuevos contra embeddings de etiquetas descriptivas para asignar categorias sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernels ni velocidad MTP, y que la etiqueta de producto AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 4,37 GB solo para pesos; con overhead de runtime MLX, reservar entre 6 y 8 GB de memoria unificada para inferencia comoda.
- Hardware objetivo: Apple Silicon (MLX). El formato MLX Safetensors no es compatible con CUDA ni con GPUs NVIDIA sin conversion previa.
- Equipos viables: Mac con chip M1 o superior y 8 GB o mas de memoria unificada; 16 GB recomendables para contexto largo y lotes mayores.
- No cabe en GPUs consumer NVIDIA en este formato; requeriria conversion a otro runtime (no incluida en el repo).
- Opciones de despliegue: MLX-LM como runtime principal. AX Engine no esta establecido (sin `model-manifest.json` nativo validado). No se incluyen pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3-Embedding-8B-MLX-AXQ-MXFP4 | 7,57B | 40.960 | MLX Safetensors | Apache 2.0 | Cuantizacion mixta, 4,6 BPW, solo Apple Silicon |
| AX-Qwen3-Embedding-8B-MLX-AXQ-4bit | 7,57B (base) | No disponible | MLX Safetensors | Apache 2.0 | Hermano de menor presupuesto; consultar BPW exacto |
| AX-Qwen3-Embedding-8B-MLX-AXQ-8bit | 7,57B (base) | No disponible | MLX Safetensors | Apache 2.0 | Hermano de mayor precision media, cerca de 8 BPW |
| Qwen/Qwen3-Embedding-8B (base) | 7,57B | No disponible en esta ficha | BF16 (formato original) | Apache 2.0 | Modelo de referencia sin cuantizar |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor califica el paquete como evidencia de desarrollo, no como certificado de calidad; no hay evidencia medida de calidad, contexto largo, velocidad de kernels ni MTP.
- Aviso de reconstruccion (2026-11-25): el pack sera reconstruido con un toolkit AXQuant mejorado y reemplazado como nueva revision; los archivos actuales quedan en el historial. Fijar un commit para despliegues reproducibles.
- No incluye `model-manifest.json` nativo validado, por lo que la ejecucion en AX Engine no esta establecida; los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad, no evidencia observada.
- MLX-LM puede ignorar metadatos de runtime AXQuant y sidecars opcionales; el comando de ejemplo no garantiza aceleracion MTP ni calidad vision-lenguaje.
- Solo formato MLX: no hay pesos PyTorch ni GGUF, lo que limita el despliegue a Apple Silicon o a conversiones manuales no soportadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-Embedding-8B, hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: relevante si se usa como generador de texto en lugar de extractor de embeddings; el pipeline declarado es `feature-extraction`.
- Idiomas soportados: no disponibles; verificar cobertura multilingue contra el modelo base antes de usarlo en produccion multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evidencia de calidad y el aviso de reconstruccion desaconsejan produccion sin validacion propia.
- El limite practico de contexto depende de la memoria unificada del equipo, no solo de los 40.960 tokens configurados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-8B-MLX-AXQ-MXFP4
- Modelo base Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B/tree/1d8ad4ca9b3dd8059ad90a75d4983776a23d44af
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-8B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-8B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
