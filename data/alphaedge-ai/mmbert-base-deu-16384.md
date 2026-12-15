# alphaedge-ai/mmBERT-base-deu-16384

## Resumen

mmBERT-base-deu-16384 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, especializada en alemán mediante reducción del vocabulario. El modelo conserva la arquitectura ModernBERT del original pero recorta el vocabulario de 256.000 a 16.384 tokens, lo que reduce el número de parámetros un 59,96% (de 306.939.648 a 122.914.560) y el tamaño del repositorio a 0,5 GB. Lo publica el usuario alphaedge-ai sobre el modelo base de JHU CLSP.

El recorte se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en alemán. El resultado es un encoder de extracción de características y fill-mask pensado para despliegues en alemán con menor huella de memoria, a costa de perder cobertura en otros idiomas.

Es relevante porque demuestra una vía práctica de compresión de encoders multilingües sin cambiar la arquitectura: mantener el rendimiento en un idioma concreto reduciendo drásticamente el vocabulario y, con ello, la matriz de embeddings y la cabeza de salida, que dominan el tamaño en modelos con vocabularios muy grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 corresponde al tamaño de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag base_model:quantized indica que el recorte se etiqueta como cuantización en el Hub) |
| Idiomas soportados | alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-base: un encoder transformer con atención de contexto largo y mejoras de eficiencia propias de ModernBERT. La modificación respecto al original es exclusivamente de vocabulario: se pasa de 256.000 a 16.384 tokens (reducción del 93,60%), lo que elimina los tokens poco frecuentes en alemán y reduce proporcionalmente las matrices de embeddings y la cabeza de predicción.

El proceso de selección de tokens se hizo con 200.000 textos del dataset lbourdois/fineweb-2-trimming, según indica la model card. No se detalla en la información disponible si hubo reentrenamiento posterior, ajuste fino o solo recorte de pesos; la model card indica que el modelo recortado "debería comportarse de forma similar al original" en alemán. No se dispone de datos sobre número de tokens de entrenamiento del modelo base, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto en alemán para tareas downstream.
- Fill-mask: predicción de tokens enmascarados, útil para probing y evaluación.
- Codificación de texto en alemán con vocabulario optimizado para ese idioma.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo generativo).
- Capacidades multilingües limitadas: al eliminar tokens de otros idiomas, el rendimiento fuera del alemán se degrada según advierte la model card.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica y recuperación en alemán: usar los embeddings del modelo para indexar documentos y consultas en alemán en un sistema RAG o de búsqueda vectorial, aprovechando su menor huella de memoria frente al mmBERT-base completo.
- Clasificación de texto en alemán: añadir una cabeza de clasificación sobre las representaciones del encoder para tareas como análisis de sentimiento, detección de spam o categorización de tickets.
- Reranking en pipelines de recuperación: puntuar pares consulta-documento en alemán con un encoder compacto que cabe en CPU o GPU de gama baja.
- Evaluación lingüística con fill-mask: usar la tarea de enmascaramiento para probing de conocimiento léxico y sintáctico en alemán.
- Despliegue en entornos con memoria restringida: al ocupar 0,5 GB el repositorio y ~123M parámetros, es adecuado para servicios en contenedores pequeños o edge donde el mmBERT-base completo no cabe.
- Extracción de embeddings para clustering y deduplicación de corpus en alemán: procesar grandes volúmenes de texto con un encoder más rápido y ligero que el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos más activaciones; en FP16/BF16 alrededor de 0,25 GB.
- Cabe en GPU consumer de gama baja (GTX 1650, RTX 3050, RTX 4060) y en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o RTX 4090 para procesamiento por lotes a gran escala.
- Opciones de despliegue: transformers (librería indicada en el Hub), y en principio cualquier runtime compatible con safetensors/ModernBERT (no se confirma soporte de llama.cpp, Ollama, vLLM o TGI en la información disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-deu-16384 | 122.914.560 | 16.384 | no disponible | MIT | Recorte del mmBERT-base para alemán |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Modelo base multilingüe original |
| Otros encoders alemanes (p. ej. familia BERT alemana) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del alemán; no debe usarse como encoder multilingüe general.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero la calidad de las representaciones puede caer en dominios con vocabulario especializado no cubierto por los 16.384 tokens.
- La model card no documenta si hubo reentrenamiento tras el recorte; el rendimiento real frente al original no está verificado con benchmarks publicados.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base jhu-clsp/mmBERT-base, no disponible en la información proporcionada.
- El sufijo 16384 del nombre se refiere al tamaño de vocabulario, no a la longitud de contexto; no confundir.
- El tag base_model:quantized indica que el Hub etiqueta el recorte como cuantización, lo que puede afectar a cómo se carga o se compara el modelo en herramientas automáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-deu-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
