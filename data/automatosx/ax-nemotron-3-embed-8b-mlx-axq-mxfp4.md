# AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-MXFP4

## Resumen

AX-Nemotron-3-Embed-8B-MLX-AXQ-MXFP4 es una cuantizacion de precision mixta del modelo de embeddings nvidia/Nemotron-3-Embed-8B-BF16, publicada por AutomatosX para su ejecucion en Apple Silicon mediante MLX. El checkpoint conserva la ruta de texto del modelo original (arquitectura Ministral3Model, densa, 7.950 millones de parametros logicos) y la comprime a 4,5374 bits por peso (BPW) medidos, con un peso de safetensors de 4,51 GB. Resuelve el problema de desplegar un modelo de embeddings de 8.000 millones de parametros en equipos con memoria unificada limitada, manteniendo en mayor precision las capas protegidas (embeddings y normalizaciones).

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion (AXQuant, version 1.9.0) que combina asignaciones afines, mxfp4 y bf16 con tamanos de grupo de 32 y 64; por otro, advierte explicitamente de que se trata de evidencia de desarrollo y no de un lanzamiento certificado. El autor no publica mediciones de calidad, de contexto largo ni de velocidad de kernel, y el paquete no incluye un manifiesto nativo validado para AX Engine. La licencia del modelo base es Apache 2.0.

El modelo esta pensado para tareas de feature extraction y similitud semantica (pipeline feature-extraction), no para generacion de texto en produccion, aunque el ejemplo de la model card use `mlx_lm.generate`. Su ventana de contexto configurada es de 262.144 tokens, sujeta a los limites practicos de la memoria unificada del equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral3Model (dense), familia mistral3; ruta de texto optimizada |
| Parametros totales | 7.952.683.008 (7,95B logicos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; limite practico segun memoria unificada |
| Tipos de cuantizacion | AXQuant 1.9.0: 4bit (93,25% de parametros), 8bit (6,75%), bf16 (0,00%); metodos affine, bf16 y mxfp4; grupos de 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (no incluye PyTorch ni GGUF) |
| BPW medido (modelo principal) | 4,5374 |
| BPW medido (total) | 4,5374 |
| BPW planificado ajustado a almacenamiento | 5,2367 |
| Tamano de pesos safetensors | 4,51 GB |
| Descarga completa aproximada | 4,53 GB |
| Runtime principal | MLX-LM (MLX 0.32.1, MLX-LM 0.31.3 registrados en la conversion) |
| MTP presente | False |
| Vision presente | False |
| Audio presente | False |
| Modelo base | nvidia/Nemotron-3-Embed-8B-BF16 (revision d1f2f25730bbd775b99b29185134bc86653bf2d1) |
| Clase de presupuesto en el Hub | MXFP4 |
| Clase de precision base AXQuant | 8bit |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Mistral 3 (Ministral3Model) con 7,95B parametros, orientado a embeddings y similitud de frases. Esta publicacion no reentrena el modelo: convierte directamente los pesos BF16 del original a un checkpoint MLX con cuantizacion de precision mixta. La distribucion de precision es 4bit para el 93,25% de los parametros (7,42B), 8bit para 536,87M y bf16 para 282.624 parametros; el resto de tensores protegidos (embeddings, normalizaciones y otros) se mantiene en mayor precision segun los suelos de proteccion de AXQuant. Los tamanos de grupo empleados son 32 y 64.

La innovacion tecnica del paquete es el propio esquema AXQuant: el nombre de la etiqueta (MXFP4) describe una clase de presupuesto de almacenamiento, no una precision uniforme, y el BPW medido es el dato autoritativo. El autor documenta que un plan etiquetado como 6bit puede retener 4bit como base y subir selectivamente otros tensores a 6, 8 o bf16 para acercarse al presupuesto de 6 BPW. No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, porque corresponden al modelo base y no se detallan en la informacion disponible. La auditoria de formato de runtime del 6 de octubre de 2026 no requirio correcciones del contenedor de cuantizacion y confirma que esta familia no tiene tensores n-gram.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) y generacion de embeddings de frases para similitud semantica.
- Busqueda semantica y recuperacion densa sobre corpus de documentacion, gracias al pipeline sentence-similarity declarado.
- Procesamiento de contexto largo: hasta 262.144 tokens configurados, condicionado a la memoria unificada disponible en el Mac.
- Inferencia de texto estandar mediante MLX-LM (backbone de texto); el ejemplo de la model card usa generacion de texto con temperatura 0.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: sin vision, sin audio y sin MTP (decodificacion especulativa multi-token) en este paquete.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar manuales y articulos tecnicos con los embeddings del modelo y recuperar fragmentos por similitud vectorial; la ventana de 262.144 tokens permite indexar documentos muy largos sin troceado agresivo.
- Sistemas RAG sobre corpus extensos: usar el checkpoint como encoder de recuperacion en un pipeline de generacion aumentada, ejecutandolo en un Mac con memoria unificada suficiente para evitar depender de GPU dedicada.
- Deduplicacion y agrupamiento de contenido: calcular similitudes entre pares de textos (soporte, tickets, articulos) para detectar duplicados o clusters tematicos en lotes.
- Clasificacion zero-shot por similitud: comparar embeddings de consultas con descripciones de categorias para enrutar tickets o correos sin entrenar un clasificador especifico.
- Prototipado en Apple Silicon: validar pipelines de embeddings en un portatil o Mac Studio antes de escalar a infraestructura con GPU, aprovechando el tamano reducido del checkpoint (4,53 GB de descarga).
- Evaluacion de tecnicas de cuantizacion: servir como evidencia de desarrollo para comparar el comportamiento de AXQuant frente a los hermanos 4bit y 8bit del mismo modelo base en tareas de recuperacion.
- Filtrado de candidatos en motores de recomendacion: generar embeddings de items y usuarios para recuperacion inicial por vecindad, con latencia dependiente del hardware Apple empleado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria estimada: al menos 4,53 GB para los pesos; el contexto de 262.144 tokens requiere memoria unificada adicional considerable y el limite practico depende del equipo.
- Hardware objetivo: Apple Silicon con MLX (series M1, M2, M3, M4 y variantes Pro, Max y Ultra). No se documentan requisitos para GPU NVIDIA o AMD en esta publicacion.
- GPU consumer: el checkpoint esta disenado para memoria unificada de Mac, no para GPU dedicadas; no hay datos de ejecucion en RTX 4090 u otras tarjetas.
- Despliegue: MLX-LM como runtime principal (`mlx_lm.generate`); AX Engine nativo no esta establecido porque no se incluye un `model-manifest.json` validado.
- Latencia y throughput: no disponibles; no se publican mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Nemotron-3-Embed-8B-MLX-AXQ-MXFP4 | 7,95B | 262.144 | safetensors MLX, 4,5374 BPW | Apache 2.0 | Evidencia de desarrollo; sin benchmarks publicados |
| AX-Nemotron-3-Embed-8B-MLX-AXQ-4bit (hermano) | 7,95B | 262.144 | safetensors MLX | Apache 2.0 | Presupuesto de almacenamiento menor; consultar su BPW exacto |
| AX-Nemotron-3-Embed-8B-MLX-AXQ-8bit (hermano) | 7,95B | 262.144 | safetensors MLX | Apache 2.0 | Precision media cercana al presupuesto de 8 BPW |
| nvidia/Nemotron-3-Embed-8B-BF16 (base) | 7,95B | 262.144 | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; mayor huella de almacenamiento |

## Limitaciones y advertencias

- Paquete de evidencia de desarrollo: el autor advierte que no es un lanzamiento certificado de AXQuant y que no publica mediciones de calidad, contexto largo ni velocidad.
- Reconstruccion pendiente: el aviso del 25 de noviembre de 2026 anuncia que el paquete se reconstruira con el kit AXQuant mejorado y se reemplazara como nueva revision; conviene fijar un commit concreto en despliegues reproducibles.
- Sin manifiesto nativo validado: la ejecucion en AX Engine no esta establecida; los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad, no evidencia observada.
- MLX-LM puede ignorar metadatos de runtime de AXQuant y sidecars opcionales; el comando de ejemplo no establece aceleracion MTP ni calidad de vision-lenguaje (aunque este paquete no incluye vision ni MTP).
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo esta orientado a embeddings, no a generacion fiable de texto.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de calidad y el estado de desarrollo del paquete desaconseja tratarlo como artefacto de produccion sin validacion propia.
- Sin pesos PyTorch ni GGUF: no es portable a llama.cpp, vLLM ni Ollama tal como se publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-MXFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16/tree/d1f2f25730bbd775b99b29185134bc86653bf2d1
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
