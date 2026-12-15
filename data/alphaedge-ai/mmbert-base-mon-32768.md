# alphaedge-ai/mmBERT-base-mon-32768

## Resumen

`alphaedge-ai/mmBERT-base-mon-32768` es una versión podada (trimmed) del codificador multilingüe `jhu-clsp/mmBERT-base`, especializada en mongol mediante reducción del vocabulario. El modelo pasa de 256.000 tokens en el vocabulario original a 32.768, lo que reduce el número de parámetros de 306.939.648 a 135.497.472 (un 55,86% menos) y el tamaño del repositorio a unos 0,5 GB. La poda se realizó con el método de trimming descrito por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del mongol.

Se trata de un modelo de tipo encoder basado en la arquitectura ModernBERT, orientado a tareas de extracción de características y `fill-mask`, no a generación autoregresiva. Su relevancia radica en que permite desplegar un codificador multilingüe de calidad en entornos con memoria limitada y para un único idioma, a costa de perder cobertura léxica en el resto de lenguas. La licencia MIT facilita su uso comercial y su integración en pipelines de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en los metadatos) |
| Idiomas soportados | mongol (mn) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `jhu-clsp/mmBERT-base`, un encoder multilingüe presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La arquitectura es ModernBERT, un transformer encoder con mejoras de eficiencia respecto a BERT clásico. El proceso de trimming reduce el vocabulario de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en mongol según el análisis de 200.000 textos de `lbourdois/fineweb-2-trimming`. No se ha realizado un reentrenamiento completo del modelo; se trata de una poda del vocabulario y de los embeddings asociados, por lo que el comportamiento esperado es similar al del modelo original en mongol.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que el modelo es un encoder y no un modelo generativo.

## Capacidades

- Extracción de características (embeddings) para texto en mongol.
- Relleno de máscaras (`fill-mask`) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream: clasificación, NER, similitud semántica, recuperación.
- Soporte de `AutoModel` y `AutoTokenizer` de la librería `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso, al ser un encoder.
- Capacidad multilingüe limitada: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del mongol puede degradarse.

## Casos de uso

- Clasificación de textos en mongol: el modelo puede usarse como encoder para fine-tuning en tareas de clasificación (sentimiento, temas, spam) con un coste de memoria reducido gracias a sus 135 millones de parámetros.
- Reconocimiento de entidades nombradas (NER): extracción de entidades en documentos mongoles mediante fine-tuning sobre las representaciones del encoder.
- Búsqueda semántica y recuperación: generación de embeddings para indexar y recuperar documentos en mongol en sistemas RAG o motores de búsqueda.
- Relleno de máscaras para corrección o autocompletado: uso directo de la cabeza `fill-mask` para sugerir tokens en textos mongoles.
- Análisis de similitud textual: comparación de documentos o consultas mediante embeddings del encoder.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,5 GB en safetensors, puede ejecutarse en CPU o en GPUs de gama media para tareas de inferencia por lotes.
- Preprocesamiento en pipelines de NLP: integración como componente de codificación en sistemas de análisis de texto en mongol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión completa (FP32) para los 135 millones de parámetros; menos en FP16/BF16 (en torno a 0,3 GB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en GPUs consumer como RTX 3060, RTX 4090, así como en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: `transformers` (AutoModel/AutoTokenizer), endpoints de Hugging Face; no se indica compatibilidad con vLLM, llama.cpp u Ollama, al ser un encoder.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mon-32768 | 135.497.472 | no disponible | mongol | MIT | Versión podada de mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible | Modelo original, vocabulario de 256.000 tokens |
| Otros encoders multilingües (p. ej. XLM-R) | no disponible | no disponible | multilingüe | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento en lenguas distintas del mongol puede degradarse notablemente.
- Al ser un encoder, no genera texto ni soporta razonamiento multi-paso, tool calling ni agentes.
- No se han publicado benchmarks que validen el rendimiento tras el trimming; el autor indica que "debería" comportarse de forma similar al original, pero no hay datos empíricos en la información disponible.
- Riesgo de sesgos heredados del modelo base y del dataset de minería (`lbourdois/fineweb-2-trimming`), no documentados.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset.
- La longitud de contexto no está especificada; conviene verificarla antes de usarlo en documentos largos.
- El modelo tiene pocas descargas (27) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mon-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
