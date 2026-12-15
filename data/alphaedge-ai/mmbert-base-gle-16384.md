# alphaedge-ai/mmBERT-base-gle-16384

## Resumen

mmBERT-base-gle-16384 es una versión podada (*trimmed*) de jhu-clsp/mmBERT-base, un codificador multilingüe moderno desarrollado por JHU-CLSP, adaptado específicamente al irlandés (código ISO `ga`) mediante reducción del vocabulario. El modelo resultante conserva la arquitectura original de mmBERT pero reduce el vocabulario de 256.000 a 16.384 tokens, lo que supone una disminución del 93,60 % en el tamaño del vocabulario y del 59,96 % en el número total de parámetros (de 306.939.648 a 122.914.560). El modelo lo publica la cuenta alphaedge-ai bajo licencia MIT.

La relevancia de este modelo radica en su huella reducida: al eliminar los tokens poco frecuentes en irlandés, el peso del repositorio baja a unos 0,5 GB, lo que facilita el despliegue en entornos con recursos limitados para tareas de extracción de características y *fill-mask* en irlandés. La poda se realizó con el método de *trimming* documentado por Hugging Face, usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens a conservar.

Es importante señalar que el modelo está optimizado exclusivamente para irlandés: los tokens eliminados del vocabulario corresponden a otros idiomas, por lo que su rendimiento fuera del irlandés será previsiblemente pobre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base_model: jhu-clsp/mmBERT-base) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | irlandés (`ga`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 256.000) |
| Pipeline | fill-mask / feature-extraction |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de mmBERT-base, un encoder transformer multilingüe presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). No se ha realizado un entrenamiento desde cero: se trata de una poda del vocabulario y de las matrices de embeddings asociadas, por lo que el modelo conserva los pesos del modelo base para los tokens que se mantienen.

El proceso de *trimming* consistió en analizar 200.000 textos del conjunto lbourdois/fineweb-2-trimming para determinar qué tokens del vocabulario original son relevantes en irlandés y eliminar el resto. Como consecuencia, la matriz de embeddings y la capa de salida se reducen drásticamente, lo que explica la bajada del 59,96 % en parámetros totales. No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas específicas más allá del propio método de trimming.

## Capacidades

- Extracción de características (*feature-extraction*) para textos en irlandés: representaciones contextuales de tokens y frases.
- Relleno de máscaras (*fill-mask*): predicción del token enmascarado en una secuencia.
- Codificación de texto para tareas posteriores de clasificación, NER, similitud semántica o *retrieval*.
- Procesamiento de secuencias largas (la arquitectura ModernBERT está diseñada para contextos extensos, aunque la longitud exacta no está documentada en la información disponible).
- Soporte multilingüe limitado: solo irlandés de forma fiable; otros idiomas pueden degradarse por la eliminación de tokens.
- No dispone de generación de texto libre, tool calling, razonamiento multi-paso ni capacidades de visión o audio, al ser un encoder de tipo *fill-mask*.

## Casos de uso

- Búsqueda semántica en corpus irlandeses: generar embeddings de documentos y consultas para un motor de recuperación en irlandés, aprovechando el tamaño reducido del modelo para indexar grandes volúmenes.
- Clasificación de textos en irlandés: usar las representaciones del encoder como entrada para un clasificador de temas, sentimiento o categorías administrativas en un pipeline de NLP.
- Reconocimiento de entidades nombradas (NER) en irlandés: afinar el modelo con una capa de clasificación token a token para extraer personas, lugares y organizaciones de textos en gaélico.
- Relleno de huecos en herramientas educativas: completar palabras enmascaradas en ejercicios de lengua irlandesa o en correctores ortográficos.
- Detección de similitud y deduplicación: comparar embeddings de documentos en irlandés para eliminar duplicados en bases de datos o archivos.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y 122,9 M de parámetros, puede ejecutarse en CPU o en GPU de gama baja para servicios de NLP en irlandés donde un modelo multilingüe completo sería inviable.
- Análisis de opiniones en irlandés: afinar el modelo para clasificar reseñas o comentarios en gaélico en un sistema de monitorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5-0,6 GB (122,9 M de parámetros × 4 bytes más activaciones).
- VRAM estimada en fp16/bf16: aproximadamente 0,25-0,3 GB.
- VRAM estimada en int8: aproximadamente 0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y en principio compatible con servidores de inferencia que soporten safetensors/transformers como TGI o vLLM (aunque no está confirmado en la información disponible); para CPU, ONNX o cuantización adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-gle-16384 | 122,9 M | 16.384 | irlandés | MIT | no disponible |
| jhu-clsp/mmBERT-base (original) | 306,9 M | 256.000 | multilingüe | no disponible | no disponible |
| Modelos BERT-base multilingües (p. ej. bert-base-multilingual-cased) | ~178 M | ~119.000 | multilingüe | Apache 2.0 | 512 tokens |

El modelo podado ofrece una huella un 59,96 % menor que su base y un vocabulario un 93,60 % más pequeño, a cambio de perder cobertura multilingüe. Frente a encoders multilingües genéricos, es más ligero pero está especializado en irlandés.

## Limitaciones y advertencias

- Especialización exclusiva en irlandés: los tokens de otros idiomas fueron eliminados, por lo que el rendimiento fuera de `ga` puede ser deficiente.
- Riesgo de alucinación en tareas de *fill-mask*: como cualquier modelo de lenguaje enmascarado, puede predecir tokens plausibles pero incorrectos.
- No es un modelo generativo: no debe usarse para generación de texto libre, chat ni razonamiento.
- No se documentan sesgos específicos, pero hereda los del modelo base y del corpus de minería (fineweb-2).
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base y del conjunto de datos utilizado.
- La longitud de contexto no está documentada en la información disponible; no asumir contextos largos sin verificar.
- El modelo tiene muy pocas descargas (25) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-gle-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
