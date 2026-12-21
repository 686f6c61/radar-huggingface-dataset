# engrai-initiative/embeddinggemma-2-mlx

## Resumen

EmbeddingGemma 2 — Text Only — BF16 — MLX es una exportación modular de despliegue del modelo de embeddings multimodal EmbeddingGemma 2 de Google DeepMind, publicada por ENGRAI Initiative. Conserva únicamente el backbone de texto: se han eliminado el codificador de audio y su proyección, así como el codificador de visión y su proyección, sin aplicar entrenamiento, destilación ni cuantización adicional. Los pesos retenidos mantienen la precisión BF16 original.

El modelo produce embeddings de 768 dimensiones con soporte de Matryoshka Representation Learning (MRL) a 512, 256 y 128 dimensiones, y acepta entradas de texto y código con un presupuesto de contexto de 8.192 tokens. Con 271.002.624 parámetros efectivos y un tamaño de pesos de 542,06 MB en formato MLX safetensors, está pensado para ejecutarse en Apple Silicon mediante MLX y la implementación de MLX-VLM.

Su relevancia radica en ofrecer una variante ligera y solo de texto de un modelo de embeddings de Google, útil para búsqueda semántica, similitud de frases y recuperación de código en entornos locales con hardware Apple. Es una exportación derivada independiente, no un lanzamiento oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto de EmbeddingGemma 2 (transformer) con MRL; sin codificadores de visión ni audio |
| Parametros totales | 271.002.624 efectivos (271.002.648 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (todos los tensores en BF16); no se aplicó cuantización en esta exportación |
| Idiomas soportados | Multilingüe (verificado con inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para MLX (BF16); archivo de pesos de 542,06 MB (decimal) |

## Arquitectura y entrenamiento

Se trata de una exportación de despliegue modular del modelo EmbeddingGemma 2 de Google DeepMind. Solo se conserva el backbone de texto; se han retirado el codificador de audio y su proyección, y el codificador de visión y su proyección. No se aplicó entrenamiento, destilación ni cuantización: los pesos retenidos preservan la precisión BF16 del checkpoint original fijado en la revisión `914f7f89142e33e77833254d9c9b90c3cef7303b`.

La salida son embeddings de 768 dimensiones con MRL a 512, 256 y 128 dimensiones. Se conservan los prompts originales, el comportamiento de pooling, el tokenizador y los assets del procesador. La implementación de referencia es MLX-VLM (commit `3d87e884`). No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de embeddings de texto y código (pipeline `feature-extraction`).
- Similitud de frases y búsqueda semántica.
- Embeddings de 768 dimensiones con reducción MRL a 512, 256 y 128 dimensiones (vectores normalizados verificados).
- Soporte multilingüe (verificado en inglés y coreano).
- Recuperación y búsqueda sobre código.
- Ejecución nativa en MLX sobre GPU de Apple Silicon.
- No dispone de capacidades de visión, audio ni vídeo: los codificadores correspondientes están ausentes.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica local en Apple Silicon: indexar documentos y consultar por similitud coseno usando embeddings de 768 dimensiones generados con MLX, aprovechando el contexto de 8.192 tokens para fragmentos largos.
- Recuperación de código en repositorios: generar embeddings de funciones y consultas en lenguaje natural para localizar implementaciones relevantes, gracias al soporte verificado de entradas de código.
- Sistemas RAG con memoria reducida: usar las variantes MRL de 128, 256 o 512 dimensiones para almacenar vectores más compactos y reducir el uso de memoria en la base vectorial.
- Deduplicación y agrupación de documentos: calcular similitud entre textos multilingües (inglés/coreano) para detectar contenido duplicado o casi duplicado.
- Clasificación y filtrado por similitud: comparar embeddings de consultas contra prototipos de categorías para enrutar tickets o correos sin un modelo generativo.
- Búsqueda multilingüe: emparejar consultas en un idioma con documentos en otro, apoyándose en el soporte multilingüe del modelo.
- Prototipado en portátiles Apple: desplegar un pipeline de embeddings sin GPU dedicada, con un archivo de pesos de 542 MB y carga nativa en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MTEB, retrieval, etc.) en la información disponible. La model card incluye únicamente comprobaciones numéricas de carga y precisión frente al checkpoint FP32 de Google:

| Fixture | Coseno mínimo vs FP32 original | Diferencia absoluta máxima |
|---|---:|---:|
| search_english_korean | 0,999968330 | 0,000979403965 |
| documents | 0,999956582 | 0,00113807619 |
| code | 0,999964800 | 0,000997241586 |

El autor indica explícitamente que estas medidas no son resultados de MTEB, ni una evaluación de calidad de recuperación, ni un benchmark de velocidad.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 542,06 MB en BF16; el autor advierte que el tamaño de pesos no es la memoria total en tiempo de ejecución.
- GPU recomendadas: Apple Silicon con soporte MLX (GPU de Apple). No se documentan requisitos para GPU NVIDIA.
- Cabe en equipos consumer Apple con memoria unificada suficiente para cargar el modelo y el contexto de 8.192 tokens.
- Opciones de despliegue: MLX y MLX-VLM (implementación de referencia, commit `3d87e884`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor aclara que no se realizó un benchmark de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensiones de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engrai-initiative/embeddinggemma-2-mlx (este) | 271.002.624 | 8.192 tokens | 768 (MRL 512/256/128) | Apache 2.0 | MLX, solo texto |
| google/embeddinggemma-2 | No disponible en la información | No disponible | No disponible | Apache 2.0 (según este repo) | Modelo base completo (texto, visión, audio) |
| jayyun98/embeddinggemma-2-text-270m-mlx-bf16 | No disponible | No disponible | No disponible | Apache 2.0 (según atribución) | MLX, solo texto (cuantización original referenciada) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación derivada independiente, no un lanzamiento oficial de Google; las licencias originales de los modelos Gemma de Google DeepMind aplican según el autor, aunque el repositorio declara Apache 2.0.
- Sin codificadores de visión, audio ni vídeo: no puede procesar imágenes, audio ni vídeo. Los metadatos del procesador no restauran los pesos eliminados.
- Las diferencias de aritmética entre runtimes y el redondeo BF16 pueden producir pequeñas desviaciones frente a PyTorch FP32.
- No se han publicado evaluaciones de calidad de recuperación (MTEB) ni benchmarks de velocidad; el rendimiento real en tareas de recuperación no está validado en la información disponible.
- El soporte multilingüe está verificado solo en inglés y coreano; el alcance real de otros idiomas no está documentado.
- Riesgo de sesgos y alucinación no evaluado en la información disponible; para uso y limitaciones previstos, el autor remite a la model card original de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/engrai-initiative/embeddinggemma-2-mlx
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Revisión del modelo base: https://huggingface.co/google/embeddinggemma-2/tree/914f7f89142e33e77833254d9c9b90c3cef7303b
- Repositorio de cuantización original referenciado: https://huggingface.co/jayyun98/embeddinggemma-2-text-270m-mlx-bf16
- Implementación MLX-VLM: https://github.com/Blaizzy/mlx-vlm/tree/3d87e88402f307efbf68e568971aa887ee7d9ed0
- Archivos de verificación en el repo: conversion.json y verification.json
