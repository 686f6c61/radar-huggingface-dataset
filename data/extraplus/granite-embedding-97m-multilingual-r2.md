# extraplus/granite-embedding-97m-multilingual-r2

## Resumen

granite-embedding-97m-multilingual-r2 es un modelo de embeddings densos de 97,4 millones de parámetros desarrollado por el Granite Embedding Team de IBM, publicado el 29 de abril de 2026. Forma parte de la colección Granite Embeddings y su propósito es generar representaciones vectoriales de alta calidad para búsqueda semántica y recuperación de información multilingüe con un coste computacional mínimo.

El modelo emplea una arquitectura ModernBERT (bi-encoder) con 12 capas, vocabulario compacto de 180.000 tokens derivado del tokenizador de GPT-OSS y una dimensión de salida de 384. Soporta una longitud de contexto de hasta 32.768 tokens, frente a los 512 tokens de la generación anterior, lo que habilita recuperación sobre documentos largos y múltiples pasajes.

Su relevancia radica en que alcanza 59,6 puntos en Multilingual MTEB Retrieval (18 tareas), la puntuación más alta de cualquier modelo de embeddings multilingüe abierto por debajo de 100 millones de parámetros, superando en 8,7 puntos a multilingual-e5-small (50,9) y siendo aproximadamente tres veces más pequeño que granite-embedding-311m-multilingual-r2. Se distribuye bajo licencia Apache 2.0 y con formatos ONNX y OpenVINO, además de compatibilidad con vLLM y llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (bi-encoder denso, transformer con atención alterna, activaciones SiLU y RoPE) |
| Parámetros totales | 97.441.152 (97,4 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Dimensión de embedding | 384 |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y OpenVINO; cuantizaciones concretas no especificadas) |
| Idiomas soportados | 200+ lenguas; soporte reforzado en 52 idiomas y código de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, OpenVINO, GGUF (vía llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT, que sustituye a XLM-RoBERTa respecto a la generación R1. Incorpora atención alterna, activaciones SiLU y rotary position embeddings (RoPE), lo que permite extender la ventana de contexto hasta 32.768 tokens. El tokenizador tiene 180.000 tokens y deriva del tokenizador de GPT-OSS, podado desde aproximadamente 200.000 eliminando los tokens menos frecuentes para reducir tamaño manteniendo cobertura multilingüe.

El entrenamiento combina destilación de conocimiento desde múltiples profesores, ajuste fino contrastivo, poda de capas (de 22 a 12) partiendo del modelo multilingüe de tamaño completo y selección de vocabulario. El conjunto de datos de recuperación de código incluye Python, Go, Java, JavaScript, PHP, Ruby, SQL, C y C++. Todos los datos de entrenamiento usan licencias permisivas y compatibles con uso empresarial, además de conjuntos recolectados y generados por IBM. La destilación y el ajuste contrastivo aportan una mejora media de 14,5 puntos frente a granite-embedding-107m-multilingual de la generación anterior. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de embeddings densos de 384 dimensiones para consultas, pasajes, código y documentos.
- Similitud semántica mediante producto escalar o similitud coseno entre embeddings.
- Recuperación de información multilingüe en más de 200 idiomas, con calidad reforzada en 52 idiomas.
- Recuperación de código en Python, Go, Java, JavaScript, PHP, Ruby, SQL, C y C++.
- Recuperación sobre documentos largos y múltiples pasajes gracias a la ventana de 32.768 tokens.
- Recuperación conversacional multi-turno.
- Recuperación con razonamiento (reasoning retrieval).
- Búsqueda entre lenguas (cross-lingual), con alineación entrenada entre consulta y pasaje en distintos idiomas.
- No es un modelo generativo: no soporta tool calling, agentes ni generación de texto.

## Casos de uso

- Búsqueda semántica empresarial multilingüe: indexar documentación interna en 52 idiomas con embeddings de 384 dimensiones y recuperar por similitud coseno; el tamaño reducido permite alojar el índice en memoria con coste bajo.
- RAG sobre documentos largos: con 32.768 tokens de contexto, se pueden embeber contratos, informes o expedientes completos sin troceado agresivo, reduciendo la pérdida de contexto en la recuperación.
- Recuperación de código en herramientas de desarrollo: el entrenamiento explícito en Python, Go, Java, JavaScript, PHP, Ruby, SQL, C y C++ permite indexar repositorios y localizar fragmentos relevantes a partir de descripciones en lenguaje natural.
- Atención al cliente con base de conocimiento: recuperar respuestas de una base multilingüe para consultas de usuarios en distintos idiomas, aprovechando la alineación cross-lingual entrenada.
- Deduplicación y agrupamiento de contenidos: calcular similitud entre documentos o noticias para detectar duplicados y agrupar temáticamente, con un modelo que cabe en CPU y GPU de gama baja.
- Filtrado y moderación semántica: comparar mensajes contra catálogos de referencia para clasificar por similitud, desplegable en ONNX u OpenVINO en entornos sin GPU dedicada.
- Recuperación conversacional multi-turno: embeber el historial de conversación para localizar turnos previos relevantes en sistemas de soporte con sesiones largas.

## Benchmarks y rendimiento

| Benchmark | granite-embedding-97m-multilingual-r2 | multilingual-e5-small | granite-embedding-311m-multilingual-r2 |
|---|---|---|---|
| Multilingual MTEB Retrieval (18 tareas) | 59,6 | 50,9 | no disponible en la información proporcionada |

El modelo supera en 8,7 puntos a multilingual-e5-small en la misma clase de tamaño y, según la model card, muestra buen rendimiento en recuperación de información multilingüe, recuperación de código, búsqueda en documentos largos, conversacional multi-turno y recuperación con razonamiento. No se han publicado en la información disponible resultados individuales de benchmarks como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,4 GB de pesos (97,4 M de parámetros); en FP16/BF16, alrededor de 0,2 GB. El espacio adicional depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; modelos como A100, H100 o L40S son sobredimensionados para este tamaño y se usarían solo por throughput agregado en despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPU integradas con suficiente memoria compartida.
- Opciones de despliegue: sentence-transformers, Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, OpenVINO, vLLM y llama.cpp (GGUF). Los tags del repositorio incluyen endpoints_compatible y text-embeddings-inference.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Multilingual MTEB Retrieval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| granite-embedding-97m-multilingual-r2 | 97,4 M | 32.768 | 384 | 59,6 | Apache 2.0 | Hugging Face (safetensors, ONNX, OpenVINO, GGUF) |
| multilingual-e5-small | no disponible en la información proporcionada (tamaño de clase <100M) | no disponible | no disponible | 50,9 | no disponible en la información proporcionada | Hugging Face |
| granite-embedding-311m-multilingual-r2 | 311 M | 32.768 (según arquitectura ModernBERT de la familia) | 768 | no disponible | Apache 2.0 | Hugging Face |
| granite-embedding-107m-multilingual (R1) | 107 M | 512 | no disponible | no disponible (mejora media de +14,5 puntos a favor de R2) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como modelo entrenado con corpus web y datos de IBM, puede heredar sesgos de esos datos.
- Riesgo de alucinación: no aplica generación de texto; el riesgo se traslada a falsos positivos o negativos en la similitud semántica.
- Limitaciones de contexto o idioma: aunque se declaran más de 200 idiomas, el soporte de calidad reforzada se limita a 52 idiomas y código; en el resto la calidad de recuperación puede ser menor.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene revisar los términos de los datasets de entrenamiento si se requiere trazabilidad.
- Caveats para producción: el modelo es de extracción de características y no genera texto; requiere un pipeline externo (indexación, almacenamiento vectorial, re-ranking) para funcionar en RAG o búsqueda. No se especifican cuantizaciones oficiales, por lo que las reducciones de precisión deben validarse en cada caso. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el autor del espacio es extraplus, no IBM directamente, por lo que conviene verificar la procedencia de los pesos frente al repositorio oficial ibm-granite.

## Enlaces

- Hugging Face: https://huggingface.co/extraplus/granite-embedding-97m-multilingual-r2
- Repositorio de modelos Granite Embedding: https://github.com/ibm-granite/granite-embedding-models
- Página del proyecto IBM Granite: https://www.ibm.com/granite
- Paper (Granite Multilingual Embedding R2 report): https://arxiv.org/abs/2605.13521
- Leaderboard MTEB: https://huggingface.co/spaces/mteb/leaderboard
- Modelo hermano de 311M: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
