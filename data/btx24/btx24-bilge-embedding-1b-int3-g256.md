# BTX24/BTX24-Bilge-Embedding-1B-INT3-G256

## Resumen

BTX24-Bilge-Embedding-1B-INT3-G256 es una cuantización de pesos a 3 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por BTX24. El modelo transforma texto en turco en vectores densos de 2048 dimensiones, normalizados en L2, y está pensado para tareas de recuperación de información y búsqueda semántica. Su principal atractivo es la reducción de tamaño: los pesos ocupan 463,06 MiB frente a los 2418,64 MiB del modelo BF16 original, un 80,85 % menos, manteniendo el rendimiento de recuperación en las pruebas publicadas.

La arquitectura subyacente es de tipo transformer con cabecera de embeddings (pipeline `feature-extraction`), derivada de un modelo Llama según las etiquetas del repositorio. La cuantización INT3 usa 8 niveles de peso discretos y agrupación de escala G256, es decir, una escala FP16 compartida por cada 256 valores consecutivos de una fila de matriz. El modelo está orientado exclusivamente al turco y se distribuye bajo la licencia comunitaria bilge-community-1.0.

Es relevante ahora porque demuestra que es posible comprimir un modelo de embeddings de 1B parámetros hasta menos de medio gigabyte con pérdida mínima en la tarea de búsqueda, lo que facilita el despliegue en entornos con memoria limitada o en recuperación a gran escala sobre corpus turcos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama) con cabecera de embeddings |
| Parametros totales | 1B (modelo base Bilge-embedding-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT3 con agrupacion G256 (escala FP16 por cada 256 valores); resto de tensores en precision de origen |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors con codigo personalizado (`bilge_lowbit`, `custom_code`) |
| Dimension del embedding | 2048 (normalizado L2) |
| Tamano de pesos en disco | 463,06 MiB |
| Repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un transformer de 1B parámetros orientado a generar representaciones densas de texto en turco. Esta versión no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo weight-only a las capas lineales y a la tabla de embeddings de tokens. Cada peso se codifica en 3 bits seleccionando uno de ocho niveles (−7, −5, −3, −1, +1, +3, +5, +7), y la escala de grupo se ajusta mediante cuatro iteraciones de mínimos cuadrados. Con agrupación G256, una fila de 2048 columnas comparte 8 escalas FP16 (2 bytes cada una) y 96 bytes de códigos por grupo completo.

En tiempo de inferencia, el runtime de PyTorch descomprime cada matriz lineal a coma flotante cuando es necesario y, en la tabla de embeddings, solo materializa las filas utilizadas. El resto de tensores (no lineales) se conserva en la precisión original. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO) ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto en turco: convierte consultas y documentos en vectores de 2048 dimensiones normalizados en L2.
- Recuperación semántica y búsqueda: codificación diferenciada por tarea (`query` frente a `document`) para ranking por similitud coseno.
- Similitud y clustering de textos: los vectores permiten calcular distancias y agrupar documentos.
- Soporte de codificación por lotes mediante la API `TextEncoder.encode`.
- Capacidad multilingüe: limitada al turco según la model card.
- No se documentan tool calling, function calling, razonamiento multi-paso, modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en atención al cliente: indexar una base de preguntas frecuentes en turco y recuperar la respuesta más relevante para consultas como "¿dónde está mi pedido?"; las pruebas del autor muestran que el documento correcto queda primero en 4 de 4 consultas.
- Motor de recuperación para RAG: usar el modelo como recuperador en pipelines de generación aumentada, codificando fragmentos de documentos con `task="document"` y consultas con `task="query"` antes de pasarlos a un LLM generador.
- Deduplicación y clustering de corpus turcos: agrupar noticias o tickets de soporte por similitud coseno de sus embeddings para eliminar duplicados o clasificar incidencias.
- Búsqueda en bases de conocimiento internas: desplegar el modelo en un servidor modesto gracias a sus 463 MiB de pesos y servir consultas sobre documentación corporativa en turco.
- Moderación y filtrado de contenido: comparar la similitud de mensajes entrantes con vectores de referencia de contenido prohibido o plantillas de respuesta.
- Sistemas de recomendación basados en contenido: representar artículos o productos en turco y recomendar elementos cercanos en el espacio de embeddings.
- Evaluación de calidad de traducción o paráfrasis: medir la similitud entre textos originales y sus variantes mediante la distancia coseno de sus vectores.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a una prueba de recuperación con 4 consultas sobre 5 documentos en turco, no a benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Version | Pesos (MiB) | Documento correcto primero | Mismo primer documento que BF16 | Coseno consulta | Coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT3-G32 | 529,20 | 4/4 | 4/4 | 0,888106 | 0,906346 | 1,000000 |
| INT3-G64 | 491,41 | 4/4 | 4/4 | 0,854774 | 0,873022 | no disponible |
| INT3-G128 | 472,51 | 4/4 | 4/4 | 0,823244 | 0,836916 | 1,000000 |
| INT3-G256 | 463,06 | 4/4 | 4/4 | 0,773747 | 0,787376 | 1,000000 |

Las columnas de coseno miden la similitud media entre los vectores de esta versión y los del BF16 para el mismo texto. El autor indica que no se incluye una medición completa sobre TQuAD ni SciFact-TR.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 463,06 MiB en disco; al descomprimir matrices lineales a coma flotante en tiempo de ejecución, el pico de memoria es mayor, pero no se documenta una cifra exacta. Como referencia, el modelo BF16 requiere unos 2,4 GiB solo en pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente en la práctica; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores; no se confirma oficialmente.
- Opciones de despliegue: el autor proporciona un runtime propio en PyTorch (`bilge_lowbit.TextEncoder`) que requiere `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato de cuantización personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Pesos | Licencia | Idiomas |
|---|---|---:|---:|---|---|---|
| BTX24-Bilge-Embedding-1B-INT3-G256 | 1B | no disponible | 2048 | 463,06 MiB | bilge-community-1.0 | tr |
| Bilge-embedding-1B (BF16) | 1B | no disponible | 2048 | 2418,64 MiB | bilge-community-1.0 | tr |
| BTX24-Bilge-Embedding-1B-INT3-G32 | 1B | no disponible | 2048 | 529,20 MiB | bilge-community-1.0 | tr |

No se dispone de datos sobre otros modelos de embeddings turcos comparables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación publicada se limita a 4 consultas y 5 documentos; no es una validación representativa de calidad en producción.
- La similitud coseno frente al modelo BF16 cae a 0,773747 (consultas) y 0,787376 (documentos) con G256, la más baja de las variantes INT3 probadas; puede afectar a tareas sensibles a la calibración de distancias.
- El modelo solo soporta turco; no está pensado para otros idiomas.
- No se documenta la longitud máxima de contexto del modelo base.
- Licencia bilge-community-1.0: es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de uso comercial; el autor indica que el modelo se desarrolló con Bilge y enlaza a las condiciones de bilge.gov.tr.
- El formato de cuantización es personalizado y requiere el código del repositorio; no es compatible directamente con runtimes estándar de embeddings.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de embeddings, el riesgo se traslada a recuperaciones incorrectas o rankings sesgados.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base usada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G256/blob/main/retrieval_results.json
- Licencia del repositorio: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G256/blob/main/LICENSE
- Aviso legal: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G256/blob/main/NOTICE
- Marcas: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G256/blob/main/TRADEMARK.md
