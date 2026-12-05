# litert-community/granite-embedding-311m-multilingual-r2

## Resumen

`litert-community/granite-embedding-311m-multilingual-r2` es la conversión a LiteRT (formato `.tflite`) del modelo de embeddings `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM, un bi-encoder basado en ModernBERT de 311 millones de parámetros que genera vectores de 768 dimensiones L2-normalizados para tareas de recuperación, búsqueda semántica y RAG. Esta variante, publicada por la comunidad `litert-community`, está pensada para inferencia totalmente offline en CPU de dispositivos móviles y de escritorio, sin dependencia de servidores ni de aceleradores especializados.

La conversión integra el pooling CLS y la normalización L2 dentro del grafo, de modo que una llamada al intérprete devuelve directamente un embedding listo para usar en similitud coseno. Ofrece firmas estáticas de 64, 128, 256 y 512 tokens con resultados bit a bit idénticos entre ellas, lo que simplifica el enrutado por longitud de entrada. Se distribuye en dos recetas: int8 de rango dinámico (336 MB) y fp16 (629 MB), además de ficheros `.litertlm` para el `EmbeddingEngine` de litert-lm ≥ 0.17.0.

Su relevancia actual radica en que permite desplegar un modelo multilingüe de recuperación de calidad en el propio dispositivo, con licencia Apache 2.0 y sin coste de inferencia en la nube, lo que habilita casos de RAG local, búsqueda semántica privada y deduplicación de documentos en entornos con conectividad limitada o requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bi-encoder (encoder transformer), con pooling CLS y normalización L2 dentro del grafo |
| Parametros totales | 311 millones (según nombre del modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens en las firmas estáticas LiteRT; el modelo base admite 32768 tokens |
| Tipos de cuantizacion | int8 de rango dinámico (linears + tabla de embeddings) y fp16 |
| Idiomas soportados | multilingüe (el modelo base es multilingüe; lista exacta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT) y `.litertlm` (LiteRT-LM EmbeddingEngine) |
| Dimension del embedding | 768, L2-normalizado |
| Firmas disponibles | 64, 128, 256 y 512 tokens (batch 1, right-padded, estáticas) |
| Tamano del repo | 2.5 GB |

## Arquitectura y entrenamiento

El modelo base es un bi-encoder ModernBERT multilingüe de 311 millones de parámetros, diseñado para producir representaciones de frase y documento mediante pooling del token CLS seguido de normalización L2. La conversión a LiteRT preserva esa arquitectura y encapsula ambas operaciones en el grafo, de forma que la salida `output_0` es un tensor float32 de forma `[1, 768]` ya normalizado. Las entradas son `input_ids` y `attention_mask` en int32 con formas estáticas `[1, S]` para S en {64, 128, 256, 512}; el relleno se realiza a la firma más pequeña que quepa y la máscara marca los tokens reales, garantizando que los identificadores de la región de padding no influyan en la salida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos detalles pertenecen a la model card de IBM y no se incluyen en la información proporcionada. La innovación técnica destacable de esta variante es la verificación de equivalencia bit a bit entre las cuatro firmas y frente a la inferencia de escritorio en un iPhone 17 Pro (coseno 1.000000, diferencia máxima 0.0 en cinco scripts y ambas longitudes de firma), así como la publicación de ficheros `.litertlm` que evitan cualquier código de tokenización o pooling en el host.

## Capacidades

- Generación de embeddings de texto multilingües de 768 dimensiones, L2-normalizados, aptos para similitud coseno directa.
- Recuperación de información y búsqueda semántica en modo bi-encoder (query y documento se codifican por separado).
- Soporte de RAG (retrieval-augmented generation) con indexación vectorial local.
- Coincidencia cross-lingual: el ejemplo de la model card empareja una pregunta en inglés con un pasaje en japonés.
- Truncamiento Matryoshka documentado en el modelo base: es posible recortar las primeras 256 dimensiones y renormalizar (no verificado en esta conversión).
- Inferencia totalmente offline en CPU, sin tokenización ni pooling en el host cuando se usa el formato `.litertlm`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento: es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: el fichero int8 de 336 MB cabe en el almacenamiento de un teléfono y permite indexar y consultar documentos sin conexión, usando la firma de 128 o 256 tokens para pasajes cortos.
- RAG en el dispositivo con requisitos de privacidad: los documentos del usuario nunca salen del terminal, ya que tanto la indexación como la consulta se ejecutan en CPU mediante LiteRT.
- Deduplicación y clustering de documentos multilingües: la similitud coseno sobre vectores normalizados permite agrupar textos equivalentes en varios idiomas sin infraestructura de servidores.
- Filtrado previo en pipelines de recuperación en servidor: al ser un modelo pequeño y rápido en CPU, puede actuar como primera etapa de reordenación antes de un cross-encoder más costoso.
- Asistentes de documentación offline: integración en aplicaciones de escritorio que necesitan responder preguntas sobre manuales o bases de conocimiento sin conectividad.
- Moderación y clasificación de contenido por similitud: comparación de textos entrantes contra un conjunto de referencia de ejemplos etiquetados mediante producto escalar de embeddings.
- Enrutado de consultas en sistemas multilingües: clasificar la intención o el dominio de una consulta comparándola con prototipos vectoriales por idioma.

## Benchmarks y rendimiento

La model card proporciona métricas de recuperación y similitud medidas con texto plano (sin prefijo), así como resultados de latencia y memoria en dispositivos concretos.

| Metrica | Valor |
|---|---|
| nDCG@10 (recuperación, texto plano) | 0.836 |
| Recall@5 (recuperación, texto plano) | 0.900 |
| STS17 en-en (similitud simétrica) | 0.783 |
| STS17 en-en con prefijo no oficial `query: ` | 0.826 |
| nDCG@10 con prefijo `query: ` | 0.832 |
| Recall@5 con prefijo `query: ` | 0.860 |
| Memoria pico int8 (CPU/XNNPACK, cuatro firmas) | 518 MiB |
| Memoria pico fp16 (CPU/XNNPACK, cuatro firmas) | 3700 MiB |
| Latencia fp16 en NPU Hexagon (Galaxy S26, compilación ahead-of-time) | 49.37 ms |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible, ya que el modelo no está orientado a generación sino a extracción de características.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero int8 ocupa 336 MB en disco y alcanza un pico de 518 MiB en CPU/XNNPACK con las cuatro firmas cargadas; el fp16 ocupa 629 MB y alcanza 3700 MiB en el mismo escenario.
- GPU recomendadas: no se requieren GPU; el modelo está diseñado para CPU. En escritorio puede ejecutarse con el intérprete LiteRT estándar.
- Compatibilidad con GPU de consumo: no aplica, al ser un modelo de inferencia en CPU para edge; no se documenta soporte de CUDA.
- Despliegue: intérprete `ai_edge_litert` (Python), `litert-lm` ≥ 0.17.0 con `EmbeddingEngine` (Python, C y Kotlin), y las APIs móviles de LiteRT para Android e iOS.
- Latencia y throughput: 49.37 ms por embedding en la NPU Hexagon de un Galaxy S26 con el fichero fp16 compilado ahead-of-time; en CPU/XNNPACK el fp16 es hasta 6 veces más lento que el int8 debido a la expansión de pesos a fp32 durante el empaquetado de cada subgrafo.
- Nota de compatibilidad: en el Galaxy S26 el fichero int8 no compila en ninguno de los dos aceleradores, por lo que debe usarse fp16; en iPhone 17 Pro ambos ficheros producen resultados bit a bit idénticos a escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato edge |
|---|---|---|---|---|---|
| granite-embedding-311m-multilingual-r2 (LiteRT) | 311 M | 512 (firmas); 32768 en base | 768 | Apache 2.0 | `.tflite`, `.litertlm` |
| ibm-granite/granite-embedding-311m-multilingual-r2 | 311 M | 32768 | 768 | Apache 2.0 | safetensors (transformers) |
| nvidia/Nemotron-3-Embed | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con `nvidia/Nemotron-3-Embed` se limita a la diferencia de contrato de prefijos: en Nemotron los prefijos `query: ` y `passage: ` son obligatorios, mientras que en este modelo el texto debe ir sin prefijo. No se dispone de datos de benchmarks ni de especificaciones completas de alternativas adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo multilingüe entrenado sobre corpus web, es previsible que herede sesgos de representación por idioma y dominio.
- Riesgo de alucinación: no aplica directamente, ya que el modelo no genera texto; sin embargo, una recuperación deficiente puede inducir respuestas incorrectas en el sistema RAG que lo consuma.
- Longitud de contexto: las firmas estáticas limitan la entrada a 512 tokens; los textos más largos deben trocearse, lo que puede degradar la recuperación de documentos extensos.
- Contrato de entrada: el modelo no acepta prefijos. Añadir `query: ` mejora la similitud simétrica pero reduce la recuperación (nDCG@10 de 0.836 a 0.832 y recall@5 de 0.900 a 0.860).
- Token especial: en los ficheros `.litertlm` debe mantenerse `insert_special_tokens` en su valor por defecto (`True`); desactivarlo devuelve vectores incorrectos de forma silenciosa porque el tokenizador del runtime no ejecuta el post-procesador.
- Compatibilidad de aceleradores: el fichero int8 no compila en los aceleradores del Galaxy S26, lo que obliga a usar fp16 en ese dispositivo.
- Truncamiento Matryoshka: documentado en el modelo base pero no verificado en esta conversión; requiere validación propia antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene conservar los avisos de atribución correspondientes.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/granite-embedding-311m-multilingual-r2
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- LiteRT: no disponible en la información proporcionada
- LiteRT-LM: no disponible en la información proporcionada
- Paper o blog de IBM sobre granite-embedding: no disponible en la información proporcionada
