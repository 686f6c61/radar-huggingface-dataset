# masahiroid/plamo-embedding-1b-coreml

## Resumen

plamo-embedding-1b-coreml es una conversión no oficial a Core ML del modelo de embeddings de texto japonés pfnet/plamo-embedding-1b, desarrollado originalmente por Preferred Networks. El objetivo de esta conversión es permitir la ejecución directa del modelo en dispositivos iOS y macOS mediante el framework Core ML de Apple, sin necesidad de infraestructura de servidor ni de dependencias de Python en tiempo de inferencia.

El modelo base es un transformer de 1.000 millones de parámetros con dimensión oculta de 2048, especializado en similitud semántica de frases y extracción de características. Genera vectores de embedding de 2048 dimensiones ya sometidos a mean pooling y normalización L2, de modo que la similitud puede calcularse con un simple producto escalar en lugar de coseno.

La conversión segmenta el modelo en tres variantes según la longitud de secuencia fija (128, 256 y 512 tokens), cada una en precisión fp16 y con un tamaño aproximado de 2 GB por archivo. Es relevante para desarrolladores que necesitan búsqueda semántica o recuperación de documentos en japonés dentro de aplicaciones nativas de Apple, sin depender de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) para embeddings de frases |
| Parametros totales | 1B (modelo base pfnet/plamo-embedding-1b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128, 256 o 512 tokens según la variante del archivo |
| Tipos de cuantizacion | fp16 (unica precision publicada) |
| Idiomas soportados | Japones (principal), ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | mlpackage (Core ML) |
| Dimension del embedding | 2048, con mean pooling y normalizacion L2 |
| Tamano del repositorio | 6,3 GB |
| Tokenizador | SentencePiece (tokenizer.model del modelo original) |
| Entradas del modelo | input_ids, attention_mask, embed_mask |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder de 1.000 millones de parámetros con dimensión oculta de 2048, entrenado por Preferred Networks para producir representaciones densas de frases en japonés. La conversión a Core ML preserva la arquitectura y los pesos, pero fija la longitud de secuencia en tiempo de compilación, lo que obliga a generar artefactos separados para 128, 256 y 512 tokens.

Una particularidad técnica de esta implementación es la doble máscara de entrada. Además de la attention_mask habitual para el padding, el modelo recibe una embed_mask que se aplica exclusivamente durante el mean pooling. Al codificar un documento, ambas máscaras coinciden; al codificar una consulta con el prefijo de instrucción en japonés, la embed_mask debe excluir los tokens de la instrucción para que el vector final represente solo la frase consultada. La salida ya viene normalizada L2, lo que simplifica el cálculo de similitud a un producto escalar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Generación de embeddings de frases de 2048 dimensiones, listos para búsqueda semántica y similitud.
- Similitud de frases y recuperación de documentos mediante producto escalar sobre vectores normalizados.
- Extracción de características para clasificación, clustering y deduplicación de textos.
- Soporte de instrucciones de consulta mediante prefijo en japonés para tareas de recuperación asimétrica.
- Procesamiento de textos en japonés como idioma principal y en inglés de forma secundaria.
- Ejecución nativa en iOS y macOS a través de Core ML, con compute units configurable.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en aplicaciones iOS nativas: integrar el modelo con la variante de 256 o 512 tokens permite indexar y consultar documentos en japonés localmente, sin enviar texto a un servidor y cumpliendo con requisitos de privacidad.
- Recuperación aumentada en asistentes móviles: usar los embeddings para seleccionar fragmentos relevantes de una base de conocimiento local antes de pasarlos a un modelo generativo, reduciendo el contexto enviado.
- Deduplicación y clustering de contenidos: calcular similitudes por producto escalar entre miles de artículos o mensajes para agrupar temas o eliminar duplicados en pipelines de datos.
- Moderación y clasificación de textos: emplear los vectores como características de entrada para clasificadores ligeros de spam, toxicidad o categorías temáticas en japonés.
- Sistemas de recomendación de contenido: representar ítems y preferencias del usuario como vectores y ordenar candidatos por similitud en aplicaciones de noticias, foros o catálogos.
- Procesamiento por lotes en macOS: ejecutar la conversión con coremltools en equipos Apple Silicon para generar índices de embeddings de corpus documentales sin GPU dedicada.
- Filtrado previo en pipelines multilingües: usar la capacidad declarada en inglés para tamizar documentos antes de aplicar modelos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 2 GB por variante fp16, más overhead de ejecución de Core ML.
- GPU recomendadas: cualquier chip Apple con Neural Engine (serie M1 en adelante en macOS; A14 o posterior en iOS). No se contemplan GPU NVIDIA porque el formato es Core ML.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon; no es ejecutable en GPU NVIDIA o AMD mediante este artefacto.
- Opciones de despliegue: Core ML en apps iOS/macOS, coremltools para verificación en Python, Xcode para compilación a mlmodelc.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 6,3 GB al incluir las tres variantes de longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| plamo-embedding-1b-coreml | 1B | 128/256/512 fijo | ja, en | Apache 2.0 | Core ML |
| pfnet/plamo-embedding-1b | 1B | No disponible | ja, en | Apache 2.0 | safetensors (PyTorch) |
| Otros modelos de embeddings japoneses | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato de despliegue: Core ML frente a PyTorch, con la limitación de longitud de secuencia fija en la conversión.

## Limitaciones y advertencias

- Es una conversión no oficial de la comunidad; Preferred Networks no la respalda ni la mantiene.
- La longitud de secuencia está fijada en tiempo de compilación, por lo que textos más largos que la variante elegida se truncan.
- Solo se publica precisión fp16; no hay variantes int8 ni paletizadas para reducir el consumo de memoria.
- El idioma principal es el japonés; el rendimiento en inglés no está cuantificado en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir similitudes engañosas en dominios muy especializados o con vocabulario fuera de distribución.
- El uso de la embed_mask es crítico: si se configura incorrectamente en consultas con prefijo, los embeddings resultantes serán incorrectos.
- Es necesario usar el tokenizer.model original de SentencePiece; un tokenizador distinto rompe la correspondencia de IDs.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y citar adecuadamente a Preferred Networks.
- El repositorio incluye un informe de seguridad (SECURITY.md) generado con model-audit-lite; se recomienda revisarlo antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/plamo-embedding-1b-coreml
- Modelo base: https://huggingface.co/pfnet/plamo-embedding-1b
- README en japonés: https://huggingface.co/masahiroid/plamo-embedding-1b-coreml/blob/main/README.ja.md
- Informe de seguridad: https://huggingface.co/masahiroid/plamo-embedding-1b-coreml/blob/main/SECURITY.md
- Herramienta de auditoría: https://github.com/masahiroid/model-audit-lite
