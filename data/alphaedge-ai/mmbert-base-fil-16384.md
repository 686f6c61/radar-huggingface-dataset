# alphaedge-ai/mmBERT-base-fil-16384

## Resumen

mmBERT-base-fil-16384 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, optimizada específicamente para el idioma filipino mediante reducción del vocabulario. Lo publica el usuario alphaedge-ai en Hugging Face y deriva del trabajo original de JHU CLSP sobre mmBERT, un encoder moderno de tipo ModernBERT entrenado con aprendizaje lingüístico escalonado (annealed language learning).

El modelo reduce el vocabulario original de 256.000 tokens a 16.384 (un 93,60 % menos) y el total de parámetros de 306.939.648 a 122.914.560 (un 59,96 % menos), lo que se traduce en una huella de memoria mucho menor (repo de 0,5 GB) manteniendo un comportamiento esperado similar al original en filipino. Está pensado para tareas de extracción de características y fill-mask, no como modelo generativo.

Su relevancia radica en que permite desplegar un encoder multilingüe de calidad en entornos con recursos limitados cuando solo se necesita procesar filipino, evitando el coste de cargar el vocabulario completo de 256.000 tokens del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica relación "quantized" respecto al base por reducción de vocabulario) |
| Idiomas soportados | filipino (fil) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). No se ha reentrenado desde cero: se ha aplicado la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida.

El proceso de minería de vocabulario utilizó 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en filipino y conservar únicamente 16.384. No se dispone de información sobre datos de entrenamiento adicionales, número de tokens vistos, ni sobre si hubo ajuste fino posterior, RLHF o DPO; al tratarse de un encoder para feature-extraction y fill-mask, estos procesos no son habituales.

## Capacidades

- Extracción de características (embeddings) para texto en filipino, orientada a tareas downstream como clasificación, clustering o recuperación.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de contexto para modelos de lenguaje de tipo encoder (no generativo).
- Soporte de tokenización específica para filipino con vocabulario reducido a 16.384 tokens.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso, al no ser un modelo generativo.
- Capacidades multilingües limitadas: el autor advierte que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en filipino.

## Casos de uso

- Clasificación de textos en filipino: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística, MLP) para moderación de contenido, análisis de sentimiento o detección de spam en plataformas con audiencia filipina, aprovechando la reducción de memoria frente al mmBERT completo.
- Búsqueda semántica y recuperación: generar embeddings de documentos y consultas en filipino para un motor de búsqueda vectorial; el menor tamaño del vocabulario reduce el coste de tokenización y almacenamiento en producción.
- Relleno de máscaras para corrección o autocompletado: utilizar la cabeza fill-mask en herramientas de asistencia de escritura o en pipelines de aumento de datos para filipino.
- Extracción de características para NER o etiquetado de secuencias: congelar el encoder y añadir una cabeza de clasificación token a token para tareas de extracción de entidades en filipino.
- Sistemas de recomendación basados en contenido: calcular similitud entre descripciones de productos o artículos en filipino mediante embeddings, con un modelo de 0,5 GB desplegable en CPU.
- Filtrado y deduplicación de corpus: usar los embeddings para detectar documentos casi duplicados en conjuntos de datos en filipino antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de tamaño (vocabulario y parámetros) y afirma que el modelo recortado "debería comportarse de forma similar al original" en filipino, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- En fp16/bf16: alrededor de 0,25 GB de pesos, apto para cualquier GPU consumer.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, incluso iGPU) y en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer, según la model card), y en principio formatos compatibles con la librería transformers como ONNX o TorchScript si se exportan; no se indica soporte explícito de vLLM, llama.cpp u Ollama (no son adecuados para un encoder de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fil-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Modelos específicos para filipino (p. ej. encoders tipo BERT filipinos) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con su modelo base jhu-clsp/mmBERT-base: el recortado conserva la arquitectura pero reduce parámetros un 59,96 % y vocabulario un 93,60 %, a cambio de perder cobertura multilingüe fuera del filipino.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en filipino, por lo que el rendimiento en otros idiomas puede degradarse notablemente respecto al mmBERT-base original.
- Al ser un encoder de fill-mask, no genera texto libre ni mantiene conversaciones; no debe usarse como modelo generativo.
- Riesgo de alucinación no aplica en el sentido generativo, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos.
- No se han publicado benchmarks que verifiquen la afirmación del autor de que el rendimiento es similar al original en filipino.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base jhu-clsp/mmBERT-base, no detallada en la información disponible.
- El modelo tiene muy poca tracción en el Hub (5 descargas, 0 likes en el momento de la consulta), por lo que no hay validación comunitaria extensa.
- No se especifica la longitud máxima de contexto soportada, dato relevante para planificar pipelines de documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fil-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
