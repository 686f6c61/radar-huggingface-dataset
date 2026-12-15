# alphaedge-ai/mmBERT-base-nya-32768

## Resumen

mmBERT-base-nya-32768 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, publicada por alphaedge-ai y optimizada específicamente para chichewa (código de idioma `ny`). El recorte consiste en reducir el vocabulario original de 256.000 tokens a 32.768 tokens, lo que elimina los tokens poco frecuentes en chichewa y reduce el tamaño del modelo un 55,86%, pasando de 306.939.648 a 135.497.472 parámetros.

El modelo mantiene la arquitectura ModernBERT del original y la tarea de fill-mask (feature-extraction), por lo que está pensado para representaciones contextuales y clasificación de tokens, no para generación de texto. Su interés radica en que permite desplegar un codificador multilingüe de buen rendimiento en entornos con memoria limitada y para un idioma de bajos recursos como el chichewa, a costa de perder cobertura en el resto de idiomas.

La relevancia actual está en la técnica de trimming aplicada a modelos multilingües: permite adaptar vocabularios enormes a un idioma concreto con una reducción drástica de parámetros y huella de memoria, manteniendo un rendimiento esperado similar al original en el idioma objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 135.497.472 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ny (chichewa) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un codificador multilingüe basado en ModernBERT descrito en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). La arquitectura es un encoder transformer con atención bidireccional, adecuado para tareas de representación y fill-mask.

El proceso de trimming reduce el vocabulario de 256.000 a 32.768 tokens (un 87,20% menos) seleccionando los tokens más relevantes para chichewa. La minería de tokens se realizó sobre 97.692 textos del dataset lbourdois/fineweb-2-trimming. Como consecuencia, los parámetros totales caen de 306.939.648 a 135.497.472 (reducción del 55,86%). No se indica en la información disponible si hubo reentrenamiento adicional tras el recorte ni detalles de RLHF/DPO, que no aplican a un encoder de este tipo.

## Capacidades

- Representaciones contextuales de texto (feature-extraction) mediante `AutoModel`.
- Relleno de máscaras (fill-mask) con `AutoModelForMaskedMask` o pipeline `fill-mask`.
- Procesamiento de texto en chichewa (`ny`) con vocabulario optimizado para ese idioma.
- Tokenización específica para chichewa gracias al vocabulario recortado de 32.768 tokens.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo generativo).
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de texto en chichewa: usar los embeddings del encoder como entrada a un clasificador ligero (por ejemplo, regresión logística o una cabeza fine-tuned) para moderación de contenido o categorización de noticias en chichewa, aprovechando el vocabulario reducido y la menor huella de memoria.
- Búsqueda semántica y recuperación en chichewa: generar embeddings de documentos y consultas con `AutoModel` para construir un índice vectorial y responder búsquedas por similitud coseno en corpus en chichewa.
- Etiquetado de entidades y análisis morfológico: aplicar fine-tuning sobre la salida token a token del encoder para NER o POS tagging en chichewa, tarea para la que un modelo fill-mask/encoder es adecuado.
- Relleno de huecos en textos educativos: usar el pipeline `fill-mask` para completar palabras en ejercicios de lengua chichewa o para corrección asistida de texto.
- Extracción de características para pipelines downstream: integrar el encoder como extractor de features congeladas en sistemas de recomendación de contenido o clustering de documentos en chichewa.
- Despliegue en entornos con recursos limitados: al tener 135 millones de parámetros y un repo de 0,5 GB, puede servirse en CPU o GPU de gama baja para tareas de inferencia por lotes en chichewa, donde el mmBERT-base original de 306 millones de parámetros resultaría más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 135,5 millones de parámetros en fp32 serían aproximadamente 0,54 GB de pesos, y en fp16 alrededor de 0,27 GB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente, incluidas GTX 1650, RTX 3050 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder no generativo no son las opciones habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nya-32768 | 135.497.472 | 32.768 | no disponible | MIT | ny |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la información | multilingüe |
| Otros encoders multilingües (p. ej. XLM-R base) | no disponible en la información | no disponible | no disponible | no disponible | multilingüe |

La comparativa principal es frente al modelo base jhu-clsp/mmBERT-base: el recorte reduce parámetros un 55,86% y vocabulario un 87,20%, a cambio de perder cobertura en idiomas distintos del chichewa. No se dispone de datos de benchmarks para comparar rendimiento numérico.

## Limitaciones y advertencias

- El recorte de vocabulario está optimizado para chichewa; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- Al ser un encoder de fill-mask, no genera texto libre ni mantiene conversaciones; no debe usarse como modelo de chat o de razonamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones de máscara incorrectas en contextos ambiguos.
- La longitud de contexto no está especificada en la información disponible; conviene verificarla en la configuración del modelo antes de usarlo con textos largos.
- La licencia MIT permite uso comercial, pero se recomienda revisar también las condiciones del modelo base jhu-clsp/mmBERT-base y del dataset de minería.
- El modelo tiene muy poca tracción en el Hub (30 descargas, 0 likes) y fue creado en 2026; no hay evidencia pública de validación en producción.
- No se han publicado benchmarks que confirmen que el rendimiento en chichewa se mantiene respecto al original, pese a que la model card lo afirma como expectativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nya-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
