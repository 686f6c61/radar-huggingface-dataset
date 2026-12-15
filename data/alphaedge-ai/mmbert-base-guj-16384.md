# alphaedge-ai/mmBERT-base-guj-16384

## Resumen

mmBERT-base-guj-16384 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, optimizada específicamente para el idioma guyaratí (código `gu`). El recorte se ha realizado mediante reducción del vocabulario: se pasa de 256.000 tokens a 16.384, lo que elimina el 93,60% de las entradas del vocabulario y reduce el tamaño del modelo un 59,96%, de 306.939.648 a 122.914.560 parámetros. El modelo lo publica el usuario alphaedge-ai y se distribuye con licencia MIT.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en guyaratí, con una huella de memoria mucho menor que el modelo base. Es relevante porque permite desplegar un encoder multilingüe moderno en entornos con recursos limitados cuando solo se necesita un idioma concreto, a costa de perder capacidad en el resto de idiomas.

La información disponible no detalla la longitud de contexto efectiva del modelo recortado ni datos de entrenamiento posteriores al recorte; el autor indica que el rendimiento debería ser similar al original en guyaratí, pero no aporta métricas que lo respalden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `base_model:quantized` en los tags) |
| Idiomas soportados | guyaratí (`gu`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). La modificación aplicada es el recorte de vocabulario (trimming): se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en guyaratí y se eliminaron del vocabulario los tokens poco o nada usados en ese idioma. El vocabulario resultante tiene 16.384 tokens frente a los 256.000 originales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste adicionales tras el recorte. El autor tampoco documenta innovaciones técnicas propias más allá del procedimiento de trimming descrito en el blog de Hugging Face "Introduction to Trimming".

## Capacidades

- Extracción de características (feature-extraction) y representaciones de texto en guyaratí.
- Relleno de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Procesamiento de texto en guyaratí como idioma principal; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens de sus vocabularios.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües más allá del guyaratí.

## Casos de uso

- Clasificación de textos en guyaratí: usar las representaciones del encoder como entrada para un clasificador ligero (por ejemplo, sentimiento o categorización de noticias) en pipelines donde el modelo base completo no cabe en memoria.
- Búsqueda semántica y recuperación en guyaratí: generar embeddings de documentos y consultas para un sistema RAG o un motor de búsqueda vectorial, aprovechando la reducción de tamaño del encoder.
- Relleno de huecos en textos (fill-mask): completar palabras enmascaradas en corpus o interfaces de corrección lingüística en guyaratí.
- Etiquetado de secuencias (NER, POS): servir como backbone congelado o afinado para tareas token-level en guyaratí con menor coste de memoria.
- Despliegue en entornos con recursos limitados: modelos de extracción de características en CPU o GPU de gama baja donde el modelo original de 306 millones de parámetros resulta demasiado pesado.
- Filtrado y deduplicación de corpus en guyaratí: calcular similitudes entre documentos mediante embeddings para limpiar datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo afirma que el modelo recortado "debería rendir de forma similar" al original en guyaratí, sin aportar métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,5 GB de pesos, más overhead de activaciones y tokenizador.
- En fp16/bf16: aproximadamente 0,25 GB de pesos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: transformers (librería declarada), y en principio servidores compatibles con modelos de la familia ModernBERT; el autor no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-guj-16384 | 122.914.560 | 16.384 | guyaratí | MIT | Recorte del mmBERT-base para guyaratí |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingüe | no disponible en la informacion | Modelo base original; mayor tamaño y cobertura de idiomas |
| Otros recortes de mmBERT-base para idiomas concretos | no disponible | no disponible | según idioma | no disponible | Mismo procedimiento de trimming, no detallados en la información |

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del guyaratí puede degradarse notablemente.
- El autor no publica benchmarks que confirmen la afirmación de rendimiento similar al original.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento en dominios específicos.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no aparece en la información proporcionada.
- El modelo es un encoder de extracción de características y fill-mask, no un modelo generativo; no debe usarse para generación de texto libre.
- La longitud de contexto efectiva no está documentada; hay que verificarla contra la configuración del tokenizador y del modelo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-guj-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
