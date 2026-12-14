# alphaedge-ai/multilingual-e5-large-instruct-asm-32768

## Resumen

multilingual-e5-large-instruct-asm-32768 es un modelo de embeddings de frases derivado de intfloat/multilingual-e5-large-instruct mediante la técnica de trimming de vocabulario, especializado en el idioma asamés (código ISO `as`). Lo publica el usuario alphaedge-ai en Hugging Face bajo licencia MIT. El modelo reduce el vocabulario original de 250.037 tokens a 32.768, lo que recorta el número de parámetros de 559.890.432 a 337.442.816 (un 39,73 % menos) y reduce el tamaño del repositorio a 0,7 GB.

El propósito es ofrecer un encoder de similitud semántica con menor huella de memoria y latencia para aplicaciones de recuperación de información (RAG), búsqueda semántica y clustering de documentos en asamés, manteniendo un comportamiento cercano al modelo original dentro de ese idioma. La arquitectura subyacente es XLM-RoBERTa, base del modelo E5 multilingüe de Microsoft, y el pipeline declarado es sentence-similarity con la librería sentence-transformers.

Es relevante porque ejemplifica la estrategia de trimming para adaptar modelos multilingües grandes a mercados lingüísticos concretos con recursos limitados: el modelo resultante cabe en entornos de despliegue modestos y puede servirse con Text Embeddings Inference (TEI) o sentence-transformers. Su adopción es todavía muy baja (26 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base de E5) |
| Parametros totales | 337.442.816 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de sentence-transformers) |
| Idiomas soportados | asamés (`as`); el autor advierte que puede rendir peor en otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa heredado de intfloat/multilingual-e5-large-instruct, que a su vez se entrena con objetivos de contraste para generar embeddings de frases y párrafos. La modificación aplicada por alphaedge-ai es puramente de vocabulario: se eliminaron los tokens poco frecuentes en asamés, conservando 32.768 entradas frente a las 250.037 originales. El mining del vocabulario se realizó sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming.

No se especifica en la información disponible si hubo reentrenamiento adicional tras el trimming, ni el número de tokens de entrenamiento, la composición exacta del corpus o el uso de RLHF/DPO. El modelo base E5 incorpora instrucciones en el prompt de consulta, de ahí el sufijo `instruct`; la model card solo documenta el uso mediante `encode_query` y `encode_document` de sentence-transformers.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y ranking.
- Recuperación de información y búsqueda semántica en asamés.
- Clustering y deduplicación de documentos en asamés.
- Clasificación de textos por similitud con prototipos.
- Soporte de instrucciones en la consulta (herencia del modelo E5 instruct).
- Integración con Text Embeddings Inference y endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es exclusivamente un encoder de embeddings.
- Capacidad multilingüe reducida: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del asamés puede degradarse.

## Casos de uso

- RAG en asamés: indexar fragmentos de documentos en asamés y recuperar los más relevantes para una consulta mediante similitud coseno, con menor uso de memoria que el modelo original.
- Búsqueda semántica en portales de noticias o wikis en asamés: desplegar el modelo con TEI o sentence-transformers y servir búsquedas por significado en lugar de por palabra clave.
- Deduplicación de corpus: calcular embeddings de un corpus asamés y agrupar documentos casi idénticos para limpiar datasets de entrenamiento.
- Moderación y clasificación de contenido: comparar mensajes con prototipos etiquetados para detectar categorías sin necesidad de un clasificador supervisado.
- Sistemas de preguntas frecuentes: emparejar la pregunta del usuario con la entrada de una base de conocimiento en asamés.
- Despliegue en infraestructura limitada: al tener 337 M de parámetros y 0,7 GB de pesos, puede servirse en una sola GPU consumer o incluso en CPU para cargas moderadas.
- Enriquecimiento de motores de recomendación: generar representaciones vectoriales de artículos en asamés para similitud entre ítems.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB en FP16 para los pesos (0,7 GB) más overhead de activaciones y tokenizador; en FP32, en torno a 1,4 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints compatibles, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 337 M de parámetros, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-large-instruct-asm-32768 | 337 M | no disponible | asamés | MIT | Hugging Face |
| intfloat/multilingual-e5-large-instruct (original) | 560 M | no disponible | multilingüe | MIT | Hugging Face |
| intfloat/multilingual-e5-large | 560 M | no disponible | multilingüe | MIT | Hugging Face |
| BAAI/bge-m3 | no disponible | no disponible | multilingüe | MIT | Hugging Face |

La ventaja del modelo recortado es su menor tamaño (39,73 % menos parámetros) y su vocabulario específico para asamés; la contrapartida es la pérdida de cobertura en otros idiomas frente al original. No hay datos de benchmarks que permitan comparar la calidad de recuperación entre estas alternativas en asamés.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas; el rendimiento en lenguas distintas del asamés puede ser notablemente inferior al del modelo base.
- No se han publicado evaluaciones de calidad (recall, nDCG) para este modelo recortado, por lo que la afirmación del autor de que "debería rendir de forma similar" no está verificada.
- Riesgo de sesgos heredados del corpus fineweb-2 y del modelo E5 original, no auditados en esta versión.
- Al ser un encoder de similitud, no genera texto; no debe usarse para tareas generativas.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de mining.
- Adopción muy baja (26 descargas) y sin likes: no hay evidencia de uso en producción ni comunidad que reporte incidencias.
- La longitud de contexto no está documentada en la model card; el modelo base E5 acepta secuencias de hasta 512 tokens, pero este dato no se confirma para la versión recortada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-large-instruct-asm-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Dataset de mining: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
