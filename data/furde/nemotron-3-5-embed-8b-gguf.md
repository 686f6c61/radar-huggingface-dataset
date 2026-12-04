# furde/nemotron-3.5-embed-8b-gguf

## Resumen

Nemotron 3.5 Embed 8B GGUF es una conversión a formato GGUF del modelo de embeddings multimodal Nemotron 3.5 Embed 8B desarrollado por NVIDIA, publicada por el usuario independiente furde. El modelo original es un encoder de 7.952.683.008 parámetros (aproximadamente 8B) que genera representaciones vectoriales densas de 4096 dimensiones tanto para texto como para imágenes, lo que lo sitúa en la categoría de modelos de retrieval y búsqueda semántica de gran tamaño.

La relevancia de esta conversión radica en que permite ejecutar un modelo de embeddings de 8B en infraestructura basada en llama.cpp, sin necesidad de GPUs de datacenter ni del stack de NVIDIA, manteniendo la posibilidad de procesar imágenes mediante un proyector multimodal separado (mmproj). El paquete incluye cuantizaciones Q5_K_M, Q6_K y Q8_0 del tower de texto, además de un proyector de visión Q8_0.

Esta ficha describe la conversión GGUF; el modelo base es propiedad de NVIDIA y se distribuye bajo la licencia OpenMDW 1.1. Según la model card, el modelo de texto subyacente se identifica como Mistral AI Ministral-3-8B-Instruct-2512-BF16, si bien la conversión no es un lanzamiento oficial ni de NVIDIA ni de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (base: Ministral-3-8B-Instruct-2512-BF16) con tower de visión y proyector multimodal |
| Parametros totales | 7.952.683.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M, Q6_K, Q8_0 (texto); Q8_0 (proyector de visión mmproj) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (modelo base Apache-2.0 según Mistral AI) |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo original es un encoder de embeddings derivado de Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de Mistral AI reconvertido por NVIDIA para tareas de representación vectorial. La salida son embeddings normalizados de 4096 dimensiones. La variante multimodal añade un tower de visión independiente y un proyector que alinea las representaciones visuales con el espacio de embeddings de texto, de modo que imágenes y texto comparten el mismo espacio vectorial.

La conversión a GGUF se realizó a partir de los pesos BF16 oficiales de NVIDIA (revisión 781e779ee4ca9c2d2a4f38321993556baeab49a1) con llama.cpp v1.1.0 (commit 171527522610996f5f0acf12334e185156ca8f44), sin uso de imatrix. El tower de texto se cuantizó a Q5_K_M, Q6_K y Q8_0, y el proyector de visión a Q8_0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO para el modelo base.

## Capacidades

- Generación de embeddings de texto de 4096 dimensiones, normalizados, para búsqueda semántica y retrieval.
- Generación de embeddings de imagen de 4096 dimensiones mediante el proyector mmproj, alineados con el espacio de texto.
- Búsqueda multimodal texto-a-imagen e imagen-a-texto dentro de un mismo índice vectorial.
- Soporte de prefijos de instrucción: `query: ` para consultas y `passage: ` para documentos, según la model card.
- Compatibilidad con el endpoint `POST /v1/embeddings` de llama.cpp, incluyendo entradas JSON con partes de texto e `image_url` en data URI.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica sobre documentación técnica: indexar manuales y código con el tower de texto en Q5_K_M y recuperar fragmentos relevantes mediante similitud coseno sobre vectores de 4096 dimensiones.
- Búsqueda multimodal en catálogos de producto: indexar imágenes de producto con el mmproj Q8_0 y consultas textuales con el tower de texto, permitiendo recuperación cruzada en un único índice.
- Sistemas RAG (retrieval-augmented generation): usar el modelo como retriever de alta calidad en pipelines que alimentan a un LLM generativo, aprovechando la dimensión 4096 para mayor granularidad semántica.
- Moderación y deduplicación de contenido visual: comparar embeddings de imágenes para detectar duplicados o contenido similar en plataformas de contenido generado por usuarios.
- Búsqueda en archivos multimedia de empresas: indexar capturas, diagramas y documentos escaneados junto con texto para recuperación unificada.
- Clasificación y clustering zero-shot: agrupar documentos o imágenes por similitud vectorial sin entrenamiento adicional, útil en análisis exploratorio de corpus.
- Recomendación de contenido: calcular similitud entre ítems y perfiles de usuario representados como embeddings multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la conversión no reclama paridad con las puntuaciones de retrieval del modelo BF16 de NVIDIA. El único dato de validación es un smoke test de API: el servidor devolvió vectores de imagen normalizados de 4096 dimensiones y ordenó correctamente dos coincidencias sintéticas de forma y color; los cosenos entre vectores de imagen BF16 y Q8_0 fueron 0,99931 y 0,99865 en CPU.

## Requisitos de hardware

- VRAM estimada: Q5_K_M en torno a 5,5-6 GB; Q6_K en torno a 6,5-7 GB; Q8_0 en torno a 8,5-9 GB (estimación a partir del tamaño de los pesos, sin overhead de contexto).
- El proyector de visión Q8_0 añade aproximadamente 1 GB adicional cuando se carga junto al tower de texto.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q8_0 con margen; RTX 4060 Ti 16 GB o RTX 4070 para Q5_K_M/Q6_K; A100/H100 para lotes grandes y baja latencia.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más para Q5_K_M, y 12 GB o más para Q8_0.
- Opciones de despliegue: llama.cpp (versión v1.1.0 o superior), servidor compatible con `/v1/embeddings`, Ollama mediante importación de GGUF.
- Latencia y throughput: no disponibles. Al ser un encoder de 8B, el throughput por lote depende fuertemente de la GPU y del tamaño de lote; se recomienda medir en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión de embedding | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|---|
| Nemotron 3.5 Embed 8B (esta conversión) | 7,95B | 4096 | no disponible | Sí (texto + imagen) | OpenMDW 1.1 | GGUF |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 7,95B | 4096 | no disponible | Sí | OpenMDW 1.1 | safetensors BF16 |
| W4D/Nemotron-3.5-Embed-8B-GGUF | 7,95B | 4096 | no disponible | Sí | OpenMDW 1.1 | GGUF |
| Mistral AI Ministral-3-8B-Instruct-2512-BF16 | ~8B | no aplica (generativo) | no disponible | No | Apache-2.0 | safetensors |

Las alternativas de otros tamaños o familias (por ejemplo, modelos de embeddings de 1B-3B) no están cubiertas en la información disponible; no se aportan datos comparativos de rendimiento.

## Limitaciones y advertencias

- La conversión no garantiza paridad con las puntuaciones de retrieval del modelo BF16 original de NVIDIA; la model card lo declara explícitamente.
- El proyector mmproj no es un modelo de embeddings autónomo: debe cargarse junto al tower de texto para peticiones de imagen.
- El soporte de imágenes no se implica por el mero arranque del servidor ni por la conversión de formato; requiere configuración explícita del proyector.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base; al ser un encoder, el riesgo de alucinación se traslada al sistema que consuma los embeddings.
- La licencia OpenMDW 1.1 es distinta de Apache-2.0; es necesario revisar sus términos antes de uso comercial, ya que el modelo base de Mistral AI se distribuye bajo Apache-2.0 pero la conversión y el modelo NVIDIA bajo OpenMDW 1.1.
- Conversión no oficial: no es un lanzamiento de NVIDIA ni de Mistral AI; el autor es un tercero independiente.
- Solo se distribuyen pesos cuantizados; no se incluyen los pesos BF16 en este repositorio.
- El modelo no es generativo: no debe usarse para chat, razonamiento ni generación de código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furde/nemotron-3.5-embed-8b-gguf
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Revisión concreta de los pesos originales: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16/tree/781e779ee4ca9c2d2a4f38321993556baeab49a1
- Conversión GGUF de referencia (W4D): https://huggingface.co/W4D/Nemotron-3.5-Embed-8B-GGUF
- llama.cpp v1.1.0: https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0
- Modelo Mistral AI identificado como base del texto: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
