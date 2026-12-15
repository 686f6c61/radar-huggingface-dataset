# alphaedge-ai/mmBERT-base-nno-16384

## Resumen

mmBERT-base-nno-16384 es una versión reducida mediante trimming del modelo jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT desarrollado por el grupo JHU CLSP. El modelo ha sido optimizado específicamente para noruego nynorsk (código de idioma `nn`) mediante la reducción del vocabulario de 256.000 a 16.384 tokens, lo que elimina el 93,60 % de las entradas del vocabulario y reduce el tamaño total del modelo un 59,96 %, pasando de 306.939.648 a 122.914.560 parámetros. El resultado es un modelo de extracción de características y fill-mask con una huella de memoria mucho menor.

La relevancia de esta variante radica en que permite desplegar un encoder multilingüe moderno en entornos con recursos limitados cuando solo se necesita procesar noruego nynorsk. Al eliminar los tokens no utilizados en ese idioma, se reduce el tamaño del embedding y de la cabeza de salida, manteniendo la arquitectura del transformer original. El modelo se publica bajo licencia MIT y está disponible en formato safetensors para la librería transformers.

El modelo base mmBERT fue presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning") y el proceso de trimming se documenta en el blog de Hugging Face "Introduction to Trimming". El dataset utilizado para el minado de tokens fue lbourdois/fineweb-2-trimming, con 200.000 textos empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en precisión completa) |
| Idiomas soportados | noruego nynorsk (nn) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (reducido desde 256.000) |
| Pipeline | fill-mask / feature-extraction |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe entrenado con aprendizaje de idiomas con annealing (annealed language learning), según el artículo arXiv:2509.06888. ModernBERT incorpora mejoras sobre BERT clásico como attention con rotatory position embeddings (RoPE), atención alterna local/global y capas de normalización modernas. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base en la información proporcionada.

La innovación principal de esta variante es el proceso de trimming: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens realmente utilizados en noruego nynorsk, y se recortó el vocabulario de 256.000 a 16.384 tokens. Esto reduce el tamaño de la matriz de embeddings y de la capa de salida, disminuyendo los parámetros totales un 59,96 %. No se especifica si hubo un reentrenamiento posterior al recorte ni detalles sobre el procedimiento exacto de selección de tokens más allá del minado sobre el dataset citado.

## Capacidades

- Extracción de características (feature-extraction) para representaciones contextuales de texto en noruego nynorsk.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Procesamiento de texto en noruego nynorsk como idioma principal.
- Encoder bidireccional apto para tareas downstream de clasificación, NER, similitud semántica y retrieval cuando se ajusta finamente.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think).
- No se mencionan capacidades de visión, audio ni generación de texto autoregresiva (es un encoder, no un modelo generativo causal).

## Casos de uso

- Clasificación de documentos en noruego nynorsk: el modelo puede ajustarse finamente para tareas de clasificación de texto (por ejemplo, detección de spam, categorización de noticias o análisis de sentimiento) con un coste de memoria reducido gracias a sus 122,9 millones de parámetros.
- Búsqueda semántica y retrieval en corpus nynorsk: las representaciones de feature-extraction permiten construir índices vectoriales para motores de búsqueda semántica especializados en este idioma, con menor huella de almacenamiento que el modelo base.
- Reconocimiento de entidades nombradas (NER): ajuste fino sobre textos en nynorsk para extraer personas, organizaciones y lugares en pipelines de procesamiento documental.
- Rellenado de máscaras para corrección o asistencia de escritura: la tarea fill-mask permite sugerir tokens faltantes en textos en nynorsk, útil en herramientas de edición.
- Procesamiento de corpus lingüísticos: análisis de textos en nynorsk para investigación lingüística o creación de recursos anotados, aprovechando el vocabulario reducido específico del idioma.
- Despliegue en entornos con recursos limitados: al ser un 59,96 % más pequeño que el modelo base, es adecuado para servir en CPUs o GPUs de gama baja en aplicaciones donde solo se necesita nynorsk.
- Clasificación de documentos legales o administrativos en nynorsk: ajuste fino para categorización de expedientes o detección de cláusulas, con inferencia rápida en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el modelo recortado "debería comportarse de forma similar al modelo original" con 16.384 tokens, pero no aporta métricas concretas (MMLU, GLUE, etc.) que permitan verificar esa afirmación.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 122,9 millones de parámetros en precisión completa (fp32), el peso ocupa aproximadamente 0,5 GB; en fp16/bf16 se reduce a unos 0,25 GB. La VRAM total dependerá del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en fp16; modelos como RTX 3060, RTX 4090, A100 o H100 son sobradamente capaces. También es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (incluso integradas con suficiente memoria) y en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y potencialmente ONNX Runtime o TorchScript para optimización; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son orientadas a modelos generativos, no a encoders).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nno-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la información | Hugging Face |
| jhu-clsp/mmBERT-small | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa principal es con su modelo base jhu-clsp/mmBERT-base: esta variante reduce un 59,96 % los parámetros y un 93,60 % el vocabulario, a cambio de perder cobertura multilingüe y quedar especializada en noruego nynorsk. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización idiomática: el modelo solo está optimizado para noruego nynorsk; la model card advierte explícitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no comunes en el idioma seleccionado.
- Riesgo de degradación frente al modelo base: la afirmación de rendimiento similar no está respaldada por benchmarks publicados; conviene validar en la tarea concreta antes de producción.
- Alucinación: al ser un encoder bidireccional de fill-mask y feature-extraction, no genera texto libre, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; el modelo hereda los posibles sesgos del corpus de entrenamiento del modelo base.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-base (licencia no especificada en la información proporcionada) por si impusiera restricciones adicionales.
- Contexto: no se especifica la longitud máxima de contexto; ModernBERT suele soportar secuencias largas, pero este dato no está confirmado en la información disponible.
- Uso en producción: al tratarse de un modelo recortado con pocas descargas (33) y sin validación externa publicada, se recomienda evaluar exhaustivamente antes de desplegarlo en sistemas críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nno-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT (arXiv): https://arxiv.org/abs/2509.06888
- Imagen de estadísticas de trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mmBERT-base-16384.png
