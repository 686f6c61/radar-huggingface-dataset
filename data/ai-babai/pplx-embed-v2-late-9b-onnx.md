# ai-babai/pplx-embed-v2-late-9b-onnx

## Resumen

pplx-embed-v2-late-9b-onnx es la conversión no oficial a ONNX Runtime del modelo de recuperación de información (retrieval) por late interaction de Perplexity AI, conocido como pplx-embed-v2-late-9b. El modelo original está desarrollado por Perplexity AI y esta conversión la firma Maksim Popkov bajo la organización ai-babai. Su función es codificar consultas de texto y documentos multimodales (fotos y páginas renderizadas) como matrices de embeddings de 128 coordenadas L2-normalizadas por fila, que se puntúan mediante el operador MaxSim característico de ColBERT.

La relevancia de esta ficha radica en que empaqueta un retriever multimodal de 9B parámetros en tres grafos ONNX independientes (embedding de tokens, codificador de visión y modelo de texto), ejecutables con operadores CPU de ONNX Runtime. Esto permite desplegar búsqueda semántica multimodal en infraestructura sin GPU, algo poco habitual en modelos de este tamaño. El modelo base emplea una arquitectura Qwen3.5 con atención lineal basada en recurrencia delta con compuertas (gated delta recurrence), según la model card.

El repositorio ocupa 33,6 GB y contiene pesos en FP32. La licencia es MIT tanto para los pesos originales como para la conversión. La validación publicada es limitada: 32 consultas, 16 imágenes y un documento de texto, con una similitud coseno mínima por token de 0,99999976 frente al modelo oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atención lineal (gated delta recurrence); late interaction tipo ColBERT con multimodal |
| Parámetros totales | 9B (según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (único formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (tres grafos con sidecars de datos externos) |

## Arquitectura y entrenamiento

El modelo base es un retriever multimodal de late interaction: en lugar de producir un único vector por documento, genera una matriz de embeddings donde cada fila corresponde a un token (o patch visual) con 128 dimensiones L2-normalizadas. La puntuación consulta-documento se calcula sumando, para cada token de la consulta, el producto escalar máximo contra los tokens del documento (MaxSim). La arquitectura subyacente es Qwen3.5 con atención lineal implementada como recurrencia delta con compuertas, según indica la model card de esta conversión.

La conversión ONNX se divide en tres grafos: `embed_tokens.onnx` (lookup de embeddings, salida de 4096 dimensiones), `vision_encoder.onnx` (codificador de imágenes que produce una característica de 4096 dimensiones por patch fusionado) y `text_model.onnx` (modelo de lenguaje que proyecta a 128 dimensiones por token). El grafo de texto usa sustitución hacia delante y un Scan dinámico para la recurrencia delta con compuertas, y emplea únicamente operadores CPU de ONNX Runtime. Las consultas se marcan con el prefijo `[Q] ` y los documentos de imagen con `[D] `, usando tokens de imagen de Qwen y una máscara de puntuación de documentos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El informe técnico de Perplexity está referenciado en la model card (arXiv:2610.29523) como fuente para el diseño y entrenamiento del modelo.

## Capacidades

- Generación de embeddings multimodales para recuperación de información (feature-extraction), no generación de texto.
- Codificación de consultas de texto con el marcador `[Q] `.
- Codificación de documentos de imagen (fotos y páginas renderizadas) con el marcador `[D] ` y tokens de imagen de Qwen.
- Puntuación por late interaction mediante MaxSim sobre matrices de 128 dimensiones.
- Compatibilidad con FastEmbed mediante un adaptador específico (rama `add-perplexity-embed-v2-late`), incluyendo la clase `LateInteractionMultimodalEmbedding`.
- Interoperabilidad entre tamaños: el índice construido con el modelo 9B y las consultas con el 0.6B comparten espacio vectorial, permitiendo separar indexación y consulta en procesos distintos.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking, al tratarse de un modelo de embeddings.

## Casos de uso

- Búsqueda semántica multimodal en documentación técnica: indexar páginas renderizadas y fotos de manuales con el modelo 9B y consultar con texto, aprovechando que ambos se proyectan al mismo espacio de 128 dimensiones por token.
- Recuperación en bases de conocimiento con imágenes: catálogos de productos, fichas de inspección o informes escaneados donde la consulta es textual pero el documento es visual, usando el marcador `[D] ` para las imágenes.
- Despliegue en infraestructura sin GPU: al ejecutarse con operadores CPU de ONNX Runtime, encaja en servidores estándar o entornos edge donde no hay aceleradores disponibles.
- Arquitectura de indexación y consulta desacoplada: construir el índice con el 9B en un proceso por lotes y atender consultas en tiempo real con el 0.6B, reduciendo el coste de la ruta crítica de búsqueda.
- RAG sobre corpus mixtos texto-imagen: recuperar pasajes y páginas relevantes antes de pasarlos a un modelo generador, con puntuación MaxSim que preserva granularidad por token.
- Verificación de cumplimiento y auditoría documental: localizar visualmente dónde aparece un dato en un conjunto de páginas escaneadas, como ilustra el ejemplo de la model card sobre "Where is the inspection recorded?".
- Integración en pipelines de FastEmbed: sustituir retrievers densos de un solo vector por late interaction multimodal manteniendo la API de la librería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una validación de conversión: comparación del ONNX FP32 con el `MultiVectorEncoder` oficial de Sentence Transformers en Linux x86-64 con ONNX Runtime 1.30.0, sobre 32 consultas, 16 imágenes (fotos y páginas) y un documento de texto con puntuación. Los resultados fueron: recuentos de tokens coincidentes, vectores finitos, coseno mínimo por token de 0,99999976, cambio máximo de puntuación MaxSim de 0,00000287 en 512 pares y coincidencia del primer resultado en las 32 consultas. El propio autor califica esta prueba como pequeña.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio contiene 33.585.354.794 bytes (unos 33,6 GB) de grafos y tensores externos en FP32. La ejecución está pensada para CPU con ONNX Runtime, por lo que no se requiere VRAM; en GPU habría que considerar al menos ~34 GB para cargar los pesos completos en FP32.
- GPU recomendadas: no disponibles en la información proporcionada. Al usar operadores CPU de ONNX Runtime, el despliegue objetivo es CPU.
- Cabe en GPU de consumo: no de forma completa en FP32 (33,6 GB supera los 24 GB de una RTX 4090); no se documentan cuantizaciones alternativas en este repositorio.
- Opciones de despliegue: ONNX Runtime (versión validada 1.30.0) y FastEmbed con el adaptador de Perplexity. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card no reporta métricas de rendimiento en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pplx-embed-v2-late-9b-onnx (este) | 9B | no disponible | ONNX FP32 | MIT | Retriever multimodal late interaction; ejecución CPU; validación limitada |
| pplx-embed-v2-late-0.6b (base, vía conversión de Nicolas Embleton) | 0,6B | no disponible | ONNX | MIT | Mismo espacio vectorial; pensado para consultas en la arquitectura desacoplada |
| pplx-embed-v2-late-9b (original de Perplexity) | 9B | no disponible | safetensors (formato oficial) | MIT | Pesos fuente; referencia de calidad frente a la conversión |

No se dispone de datos de benchmarks que permitan comparar rendimiento de recuperación frente a otros retrievers multimodales de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: los pesos y la arquitectura son de Perplexity AI, pero el empaquetado ONNX y la validación los firma un tercero (Maksim Popkov / ai-babai); no hay garantía de soporte por parte del autor original.
- Validación reducida: la prueba de equivalencia cubre solo 32 consultas, 16 imágenes y un documento de texto; no constituye una evaluación exhaustiva de calidad de recuperación.
- Solo FP32: no se publican cuantizaciones (INT8, FP16) en este repositorio, lo que limita el despliegue en hardware con poca memoria.
- Gestión de ficheros: cada grafo debe mantenerse junto a su sidecar de datos externos; mezclar ficheros de distintas exportaciones rompe el contrato de tensores recogido en `SHA256SUMS` y `graph-signatures.json`.
- Dependencia de marcadores y máscaras: el uso correcto exige los prefijos `[Q] ` y `[D] `, los tokens de imagen de Qwen y la máscara de puntuación de documentos; un uso incorrecto degrada la recuperación.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingüe sin evaluación adicional.
- Riesgo de sesgo y alucinación: no se documentan sesgos conocidos ni análisis de robustez; al ser un modelo de recuperación, los errores se manifiestan como falsos positivos o negativos en la búsqueda, no como texto generado.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (ONNX Runtime, FastEmbed) en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-babai/pplx-embed-v2-late-9b-onnx
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
- Revisión del modelo base citada: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b/tree/e6f9fd05b69356dec68b9b15443d3e963f3d2c09
- Conversión 0.6B de referencia: https://huggingface.co/nicolasembleton/pplx-embed-v2-late-0.6b-ONNX/tree/dfa071db3f31c6650ae6786c2acd833ea12ac425
- Informe técnico de Perplexity: https://arxiv.org/abs/2610.29523
- Adaptador FastEmbed: https://github.com/ai-babai/fastembed/tree/add-perplexity-embed-v2-late
