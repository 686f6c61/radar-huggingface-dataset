# alphaedge-ai/mmBERT-base-zho-16384

## Resumen

mmBERT-base-zho-16384 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, especializada en chino mediante reducción del vocabulario. El modelo lo publica alphaedge-ai y deriva del trabajo original de JHU CLSP sobre mmBERT, un encoder moderno multilingüe presentado en el paper arXiv:2509.06888. Resuelve el problema del coste de memoria y de la matriz de embeddings en modelos con vocabularios muy grandes: al pasar de 256.000 a 16.384 tokens, el modelo reduce su número de parámetros un 59,96% (de 306.939.648 a 122.914.560) y su huella en disco a unos 0,5 GB.

La arquitectura subyacente es ModernBERT (encoder transformer con atención lineal y RoPE), y la tarea declarada en el Hub es feature-extraction / fill-mask. Es relevante ahora porque el recorte de vocabulario es una técnica práctica de despliegue: permite ejecutar un encoder multilingüe de calidad en entornos con recursos limitados cuando el caso de uso es monolingüe (chino), manteniendo un comportamiento cercano al modelo original en ese idioma.

El modelo se distribuye con licencia MIT y pesos en safetensors, compatible con la librería transformers y con endpoints del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, atención lineal, RoPE) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 corresponde al tamaño de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se referencia como quantized en los tags) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales de la model card:

| Metrica | Original (mmBERT-base) | Recortado | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 256.000 tokens | 16.384 tokens | 93,60% |
| Parametros | 306.939.648 | 122.914.560 | 59,96% |
| Tamano del repo | no disponible | 0,5 GB | no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mmBERT-base de JHU CLSP: un encoder transformer de tipo ModernBERT, con mecanismos de atención lineal y codificación posicional rotatoria (RoPE), diseñado para tareas de representación y comprensión de texto. No es un modelo generativo ni un modelo de mezcla de expertos; su salida natural son embeddings y predicciones de token enmascarado (fill-mask).

El proceso de obtención no es un reentrenamiento completo, sino un recorte de vocabulario (trimming): se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en chino, se conservaron los 16.384 más frecuentes y se eliminaron el resto. Las filas correspondientes de la matriz de embeddings y de la capa de salida se recortan, lo que explica la reducción del 59,96% en parámetros. La model card indica que el modelo debería comportarse de forma similar al original en chino, pero advierte de que puede rendir peor en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado. No se detallan datos sobre RLHF, DPO ni número de tokens de entrenamiento original.

## Capacidades

- Generación de representaciones (embeddings) de texto en chino para tareas de feature-extraction.
- Rellenado de tokens enmascarados (fill-mask) en chino.
- Clasificación de texto, similitud semántica y recuperación de información mediante embeddings, siempre que se use con cabezales o pipelines adecuados.
- Comprensión de texto en chino con un vocabulario reducido a 16.384 tokens.
- No soporta tool calling ni function calling (es un encoder, no un modelo de chat).
- No soporta razonamiento multi-paso ni agentes.
- No tiene modo de pensamiento (thinking), visión ni audio.
- Capacidad multilingüe limitada: el vocabulario se recortó para chino, por lo que el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Búsqueda semántica en chino: el modelo genera embeddings de documentos y consultas para un motor de recuperación vectorial; su tamaño reducido (0,5 GB) permite desplegarlo en servidores modestos o incluso en el borde.
- Clasificación de reseñas o tickets en chino: se añade un cabezal de clasificación sobre las representaciones del encoder para categorizar textos de atención al cliente con baja latencia.
- Rellenado de huecos en plantillas y formularios en chino: el pipeline fill-mask permite predecir tokens faltantes en textos estructurados o plantillas de correo.
- Deduplicación y agrupación de documentos: los embeddings sirven para detectar duplicados o agrupar noticias y documentos por similitud semántica en corpus en chino.
- Filtrado de contenido y moderación: un encoder ligero permite puntuar y clasificar grandes volúmenes de texto en chino con coste de inferencia bajo.
- Extracción de características para modelos downstream: se usa como backbone congelado o fine-tuneado para tareas de NER, análisis de sentimiento o respuesta a preguntas extractiva en chino.
- Despliegue en entornos con memoria limitada: al reducir el vocabulario y los parámetros, cabe en GPUs consumer y en CPU para inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 122,9 M de parámetros en safetensors (unos 0,5 GB en fp32), la inferencia en fp32 requiere aproximadamente 0,5 GB de pesos más overhead de activaciones; en fp16/bf16 baja a unos 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funciona en RTX 3060, RTX 4090, A100, H100, etc.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para cargas por lotes.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), endpoints del Hub (endpoints_compatible), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-zho-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base (original) | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Otros encoders multilingües (p. ej. XLM-R base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo original mmBERT-base: el recortado reduce parámetros un 59,96% y vocabulario un 93,60%, a cambio de perder cobertura en idiomas distintos del chino. No se dispone de datos de benchmarks para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en chino; el rendimiento en otros idiomas puede degradarse notablemente.
- Es un encoder, no un modelo generativo: no sirve para chat, generación libre de texto ni razonamiento complejo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber errores en predicciones fill-mask o en embeddings de baja calidad para dominios muy especializados.
- La model card no reporta benchmarks; el rendimiento real frente al original no está cuantificado en la información disponible.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar los términos del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- El sufijo 16384 del nombre alude al tamaño de vocabulario, no a la longitud de contexto; no confundir ambos parámetros.
- No se documentan cuantizaciones oficiales ni formatos GGUF/ONNX; el despliegue en producción requeriría conversión manual si se necesita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-zho-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
