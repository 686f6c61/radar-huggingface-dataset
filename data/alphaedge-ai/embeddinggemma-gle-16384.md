# alphaedge-ai/embeddinggemma-gle-16384

## Resumen

`alphaedge-ai/embeddinggemma-gle-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m` mediante la técnica de *trimming* de vocabulario, optimizado específicamente para el idioma irlandés (código ISO `ga`). El autor, `alphaedge-ai`, ha reducido el vocabulario original de 262.144 tokens a 16.384 tokens, lo que se traduce en una reducción del 93,75 % en el tamaño del vocabulario y del 61,36 % en el número total de parámetros (de 307.581.696 a 118.838.016).

El modelo resuelve un problema concreto: desplegar un encoder de texto ligero y multilingüe en entornos con recursos limitados cuando solo se necesita recuperación semántica en irlandés. Al recortar el vocabulario a los tokens realmente relevantes para ese idioma, se obtiene un modelo mucho más pequeño (0,5 GB en el repositorio) manteniendo la arquitectura y el conocimiento del modelo base.

Es relevante porque demuestra una estrategia práctica de especialización lingüística sin reentrenamiento completo: se parte de un modelo Gemma 3 de texto con 300 millones de parámetros y se poda el vocabulario mediante minería sobre corpus irlandeses. La licencia es Gemma, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Gemma 3 text, `gemma3_text`) |
| Parámetros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el modelo base aparece como `quantized` en los tags) |
| Idiomas soportados | Irlandés (`ga`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Dimensión de embedding | No disponible |
| Librería | sentence-transformers |
| Pipeline | sentence-similarity |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto basado en la arquitectura `gemma3_text` diseñado para generar representaciones vectoriales de frases y documentos. Sobre esa base, el autor aplica la técnica de *trimming*: se minan 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario original (262.144) que resultan relevantes para el irlandés, y se conservan únicamente 16.384. Esto reduce el tamaño de la matriz de embeddings de entrada y la cabeza de salida, eliminando el resto de filas y columnas asociadas a tokens no utilizados.

No se especifica en la información disponible si hubo un proceso de ajuste fino posterior al recorte, ni el número de tokens de entrenamiento original del modelo base, ni detalles sobre RLHF o DPO. La innovación destacable es precisamente el método de trimming documentado en el blog de Hugging Face, que permite especializar un modelo multilingüe a un idioma concreto reduciendo drásticamente el coste de almacenamiento y de cómputo en inferencia.

## Capacidades

- Generación de embeddings de frases y documentos para tareas de similitud semántica y recuperación.
- Soporte de `encode_query` y `encode_document` mediante la API de sentence-transformers, pensado para búsqueda asimétrica consulta-documento.
- Cálculo de similitudes y ranking entre consultas y fragmentos de texto.
- Especialización en irlandés: el vocabulario recortado está optimizado para ese idioma, por lo que el rendimiento en otros idiomas puede degradarse.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles según los tags del Hub.
- No dispone de tool calling, generación de texto libre, razonamiento multi-paso ni capacidades multimodales: es un modelo puramente de embeddings.

## Casos de uso

- Búsqueda semántica en irlandés: indexar un corpus de documentos en irlandés y recuperar los fragmentos más relevantes para una consulta del usuario mediante similitud coseno entre los embeddings generados.
- Sistemas de preguntas y respuestas extractivas (RAG) para contenidos en irlandés: usar el modelo como componente de recuperación en un pipeline RAG donde el generador sea otro modelo; su tamaño reducido (0,5 GB) permite desplegarlo junto al generador en la misma máquina.
- Deduplicación y agrupación de textos en irlandés: calcular embeddings de un conjunto de documentos y agruparlos por similitud para eliminar duplicados o construir clústeres temáticos.
- Moderación y clasificación de contenido en irlandés: comparar la similitud de mensajes de usuario con plantillas etiquetadas para clasificar intenciones o detectar contenido no deseado.
- Búsqueda interna en aplicaciones móviles o de borde: al ser un modelo de ~119 millones de parámetros y 0,5 GB, puede ejecutarse en dispositivos con recursos limitados para búsqueda offline en irlandés.
- Sistemas de recomendación basados en contenido: representar ítems textuales en irlandés y recomendar elementos similares a partir de la similitud de sus embeddings.
- Evaluación de calidad de traducciones o paráfrasis en irlandés: comparar la similitud semántica entre una frase original y su traducción o reformulación para detectar desviaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,5 GB para los pesos (118,8 M de parámetros × 4 bytes ≈ 475 MB), más overhead de activaciones y tokenizador; en la práctica, alrededor de 1 GB.
- En fp16/bf16: aproximadamente 0,25 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TEI), y servidores compatibles con endpoints de embeddings; no se indica soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-gle-16384` | 118,8 M | No disponible | Irlandés (`ga`) | Gemma | Hugging Face |
| `google/embeddinggemma-300m` | 307,6 M | No disponible | Multilingüe | Gemma | Hugging Face |
| Otros modelos de embeddings especializados por idioma | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base `google/embeddinggemma-300m` es la alternativa directa: ofrece cobertura multilingüe y presumiblemente mejor rendimiento en irlandés al no haber sufrido recorte, pero ocupa aproximadamente 2,6 veces más parámetros y más espacio en disco. La versión recortada sacrifica cobertura multilingüe a cambio de un despliegue mucho más ligero. No se dispone de datos de benchmarks que permitan comparar la degradación de calidad introducida por el trimming.

## Limitaciones y advertencias

- El recorte de vocabulario a 16.384 tokens está optimizado para irlandés; el rendimiento en otros idiomas, incluido el castellano, puede ser muy deficiente o directamente inutilizable.
- No se han publicado benchmarks que cuantifiquen la pérdida de calidad respecto al modelo base; conviene evaluar en el caso de uso concreto antes de llevarlo a producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de recuperaciones semánticamente pobres si el corpus contiene vocabulario fuera del vocabulario recortado.
- La licencia Gemma Terms of Use impone restricciones y obligaciones para uso comercial; es necesario revisar los términos antes de desplegar el modelo en productos.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar el tamaño de los fragmentos a indexar.
- El número de descargas (23) y de likes (0) es muy bajo, lo que sugiere poca validación comunitaria del modelo.
- La fecha de actualización del repositorio (2026-12-14) es posterior a la de creación (2025-12-04); conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-gle-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
