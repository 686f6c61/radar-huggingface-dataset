# alphaedge-ai/mmBERT-base-zul-16384

## Resumen

mmBERT-base-zul-16384 es una variante podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, publicada por alphaedge-ai y optimizada específicamente para el idioma zulú (zu). La poda se realiza mediante reducción del vocabulario: se eliminan los tokens poco relevantes para el zulú y se conservan únicamente 16.384 tokens frente a los 256.000 originales, lo que reduce el tamaño del modelo un 59,96 % (de 306.939.648 a 122.914.560 parámetros). El resultado es un encoder de la familia ModernBERT con una huella de memoria mucho menor y un rendimiento esperado similar al original en zulú.

El modelo se distribuye en formato safetensors y se carga con la librería transformers, con pipeline de feature-extraction y fill-mask. Está pensado para tareas de representación de texto y enmascaramiento léxico en zulú, no para generación libre. Su relevancia actual radica en que permite desplegar un encoder multilingüe de calidad en entornos con recursos limitados, a costa de perder cobertura en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers/bitsandbytes, no especificada por el autor) |
| Idiomas soportados | zulú (zu) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT descrito en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La innovación principal de esta variante no está en el entrenamiento, sino en la poda del vocabulario: se minaron 116.693 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más frecuentes en zulú y se recortó el vocabulario de 256.000 a 16.384 entradas (reducción del 93,60 %). Esto elimina la matriz de embeddings de los tokens descartados y reduce el número total de parámetros un 59,96 %.

No se especifican en la información disponible los datos de preentrenamiento originales de mmBERT, ni si hubo ajuste fino posterior, RLHF o DPO. Tampoco se detalla la longitud máxima de secuencia del modelo base, por lo que debe consultarse la documentación de jhu-clsp/mmBERT-base.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto en zulú.
- Relleno de máscaras (fill-mask): predice tokens enmascarados en una secuencia.
- Codificación de texto para tareas downstream: clasificación, búsqueda semántica, clustering o NER tras ajuste fino.
- Soporte multilingüe limitado: el vocabulario recortado está orientado al zulú, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generación de texto libre, tool calling, capacidades de agente ni modo de razonamiento, al ser un encoder.
- No soporta visión ni audio.

## Casos de uso

- Clasificación de documentos en zulú: el modelo puede usarse como backbone para ajustar un clasificador de noticias, reseñas o formularios en zulú, aprovechando sus representaciones contextuales y su menor huella de memoria.
- Búsqueda semántica en corpus zulú: generar embeddings de pasajes y consultas para un motor de recuperación vectorial, con un coste de almacenamiento reducido gracias al menor tamaño del modelo.
- Relleno de huecos en textos zulú: uso directo del pipeline fill-mask para autocompletar palabras enmascaradas en herramientas de edición o corrección.
- Detección de spam o moderación de contenido: ajuste fino sobre un conjunto etiquetado en zulú para clasificar mensajes, con despliegue en CPU o GPU de gama baja.
- Extracción de entidades nombradas: ajuste fino para identificar personas, lugares y organizaciones en textos zulú, útil en pipelines de análisis documental.
- Agrupamiento de documentos: generar embeddings y aplicar clustering para organizar grandes colecciones de texto en zulú sin etiquetas.
- Sistemas de recomendación basados en texto: representar descripciones o comentarios en zulú para calcular similitud entre ítems.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (122,9 M de parámetros), más overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos.
- VRAM estimada en int8: aproximadamente 0,12 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en tarjetas consumer como RTX 3060, RTX 4060 o superiores, y también en CPU.
- Cabe en GPU consumer de gama baja y en entornos sin GPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y potencialmente ONNX o cuantización con bitsandbytes; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-zul-16384 | 122.914.560 | no disponible | zulú | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible en la información | Hugging Face |
| Modelos encoder multilingües tipo XLM-R base | no disponible | no disponible | multilingüe | no disponible | Hugging Face |

La comparativa se limita al modelo base original, del que esta variante es una poda del 59,96 % en parámetros y del 93,60 % en vocabulario. No se dispone de datos de benchmarks para comparar el rendimiento efectivo frente a alternativas.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en zulú, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un encoder, no genera texto ni mantiene conversaciones; no es adecuado para tareas generativas.
- Riesgo de alucinación limitado en tareas de clasificación y embeddings, pero el pipeline fill-mask puede producir predicciones incorrectas en contextos ambiguos.
- No se han publicado benchmarks que validen el rendimiento tras la poda; el autor indica que "debería" comportarse de forma similar al original, sin garantía cuantificada.
- La licencia MIT permite uso comercial, pero debe verificarse la licencia del modelo base jhu-clsp/mmBERT-base, no incluida en la información disponible.
- La longitud de contexto no está especificada; debe consultarse la documentación del modelo base antes de usarlo con secuencias largas.
- El modelo tiene muy pocas descargas (23) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-zul-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
