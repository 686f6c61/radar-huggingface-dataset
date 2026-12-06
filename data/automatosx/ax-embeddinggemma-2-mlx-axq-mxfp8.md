# AutomatosX/AX-EmbeddingGemma-2-MLX-AXQ-MXFP8

## Resumen

AX-EmbeddingGemma-2-MLX-AXQ-MXFP8 es un checkpoint de embeddings multimodal cuantizado en formato MLX, desarrollado por AutomatosX a partir del modelo base google/embeddinggemma-2. Se trata de una conversión de precisión mixta (AXQuant 2.1.0) pensada para ejecución nativa en Apple Silicon, que optimiza la ruta de texto mientras preserva en BF16 la torre de visión y la torre de audio. El resultado es un artefacto de 744,37 millones de parámetros lógicos con un tamaño de pesos de 1,23 GB y un BPW medido de 13,1855.

El modelo resuelve el problema de desplegar un encoder de embeddings multimodal (texto, imagen, vídeo y audio en un único espacio de 768 dimensiones) en hardware de Apple con memoria unificada, manteniendo las torres no textuales a alta precisión para no degradar la calidad multimodal. Su relevancia actual radica en la creciente demanda de recuperación aumentada (RAG) local y de índices vectoriales que no dependan de GPU de datacenter.

No obstante, el propio autor lo etiqueta explícitamente como "evidencia de desarrollo, no un release certificado": no publica resultados de calidad medidos, ni de contexto largo, ni de velocidad de kernels. La ficha debe leerse con esa advertencia presente en todo momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2Model (dense); ruta de texto optimizada, torres de visión y audio preservadas |
| Parametros totales | 744.371.512 (744,37 M lógicos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico sujeto a memoria unificada |
| Tipos de cuantizacion | Precisión mixta AXQuant: 8 bits afín (grupo 32) en 36,34 % de pesos + BF16 en 63,66 %; BPW medido 13,1855 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (no incluye PyTorch ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es `EmbeddingGemma2Model`, un transformer denso orientado a la extracción de features y a la similitud semántica. La conversión de AutomatosX aplica AXQuant 2.1.0 con una política de precisión mixta: 270,53 M de parámetros (36,34 %) quedan en 8 bits con cuantización afín y tamaño de grupo 32, mientras que 473,84 M (63,66 %) se mantienen en BF16. Las torres de visión y de audio permanecen íntegramente en BF16 dentro de los shards principales, y el alcance de optimización se limita a la ruta de texto.

La asignación de precisiones se basa en priors de arquitectura, sin calibración: el autor indica explícitamente "Calibration: none; the allocation is based on architecture priors". La ejecución del cuantizador registró 218 de 218 conversiones de módulos correctas, sin fallbacks. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se incluye sidecar MTP ni sidecar de visión, y el modelo no incorpora decodificación especulativa.

## Capacidades

- Generación de embeddings unificados de 768 dimensiones para texto, imagen, vídeo y audio en un mismo espacio vectorial.
- Soporte de anchos Matryoshka de 768, 512, 256 y 128 dimensiones, con renormalización obligatoria tras el truncado.
- Búsqueda semántica y similitud de frases (sentence-similarity) mediante prefijos de tarea definidos en `config_sentence_transformers.json`.
- Extracción de features para pipelines de recuperación y clasificación.
- Capacidad multimodal de visión y audio integrada en el checkpoint (pesos BF16 protegidos).
- No soporta generación de texto: `mlx_lm.generate` y las métricas de text-generation no aplican.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica local en Mac: el modelo permite construir índices vectoriales de 768 dimensiones ejecutándose íntegramente en Apple Silicon con memoria unificada, sin GPU dedicada, usando el runtime de embeddings de MLX.
- RAG sobre documentación técnica: al compartir espacio de embeddings entre texto e imagen, se pueden indexar manuales con capturas y diagramas y recuperar ambos tipos de contenido con una sola consulta.
- Recuperación multimodal de vídeo y audio: la torre de audio en BF16 permite indexar transcripciones o clips sonoros junto a texto para búsquedas cruzadas.
- Deduplicación y clustering de corpus: los anchos Matryoshka de 128 y 256 dimensiones reducen el coste de almacenamiento y de distancia coseno en agrupaciones a gran escala, renormalizando tras el truncado.
- Sistemas de recomendación por similitud: embeddings de 512 dimensiones como compromiso entre calidad y latencia para calcular vecinos cercanos en catálogos de productos descritos en texto e imagen.
- Clasificación zero-shot con prototipos: comparar embeddings de consulta contra embeddings de etiquetas precalculadas para enrutado de tickets o moderación de contenido.
- Filtro previo en pipelines de visión: usar la ruta de texto cuantizada para descartar candidatos antes de invocar modelos generativos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que el paquete "no publica evidencia medida de calidad, contexto largo, velocidad de kernels ni velocidad MTP" y que "no es un resultado MTEB". No se deben inferir cifras de rendimiento a partir de la etiqueta del producto AXQ.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 1,27 GB de descarga completa; el modelo completo en BF16 ocuparía aproximadamente 1,5 GB, por lo que 2-3 GB de memoria unificada libre son un mínimo razonable para inferencia con activaciones en BF16 o FP32.
- GPU recomendadas: cualquier chip Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el artefacto está diseñado específicamente para este hardware.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicables, ya que el checkpoint es MLX Safetensors y no incluye pesos PyTorch ni GGUF.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no es desplegable en GPU consumer NVIDIA sin reconversión previa.
- Opciones de despliegue: runtime de embeddings de MLX con `mlx-vlm` que proporcione `embedding_gemma2` (`mlx_vlm.embedding_loader.load_embedding_model`); el artefacto registra MLX 0.32.3. No usar `mlx_lm.generate`. No se debe convertir a float16.
- Latencia y throughput: no disponibles. La ejecución nativa en AX Engine no está establecida (no hay `model-manifest.json` validado), aunque el artefacto registra la versión 7.6.3 de AX Engine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-EmbeddingGemma-2-MLX-AXQ-MXFP8 | 744,37 M | 262.144 | Safetensors MLX | Apache 2.0 | Cuantización mixta 13,19 BPW; visión y audio en BF16 |
| AX-EmbeddingGemma-2-MLX-AXQ-MXFP4 (hermano del mismo autor) | 744,37 M | 262.144 | Safetensors MLX | Apache 2.0 | Misma política de roles AXQ en formato de bloque MXFP4; visión y audio en BF16 |
| google/embeddinggemma-2 (modelo base) | 744,37 M | 262.144 | BF16 | Apache 2.0 | Referencia de calidad completa; mayor tamaño en disco |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Paquete de desarrollo, no certificado: el autor lo describe como "evidencia de desarrollo, no un certificado de calidad" y anuncia una reconstrucción futura con el toolkit AXQuant mejorado; los archivos actuales podrían quedar solo en el historial del repositorio.
- Sin evidencia de calidad: no hay resultados MTEB, de contexto largo ni de velocidad de kernels; la etiqueta AXQ no debe interpretarse como claim de benchmark.
- Sin calibración: la asignación de precisiones se basa en priors de arquitectura, no en datos de calibración, lo que puede desviar la calidad real respecto a lo esperado.
- Vectores no intercambiables: los embeddings generados con este checkpoint no son compatibles con los de otra precisión; es obligatorio reconstruir los índices de recuperación.
- Prohibido convertir a float16: la model card lo indica explícitamente; usar BF16 o FP32 para activaciones.
- Sesgos y alucinación: no disponibles en la información proporcionada; al ser un modelo de embeddings, el riesgo se manifiesta como recuperación sesgada o falsos positivos semánticos, no como generación de texto.
- Limitaciones de idioma: no se documentan los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de desarrollo del paquete desaconseja usarlo en producción sin validación propia.
- AX Engine no verificado: no hay manifiesto nativo validado; los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad previsto, no evidencia de ejecución observada.
- Dependencia de ecosistema: requiere una build de `mlx-vlm` con soporte `embedding_gemma2`; no hay ruta de despliegue en vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-EmbeddingGemma-2-MLX-AXQ-MXFP8
- Modelo base: https://huggingface.co/google/embeddinggemma-2/tree/914f7f89142e33e77833254d9c9b90c3cef7303b
- Hermano MXFP4: https://huggingface.co/AutomatosX/AX-EmbeddingGemma-2-MLX-AXQ-MXFP4
- Colecciones del autor: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
