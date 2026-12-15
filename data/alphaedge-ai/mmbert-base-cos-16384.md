# alphaedge-ai/mmBERT-base-cos-16384

## Resumen

mmBERT-base-cos-16384 es una versión recortada (trimming) del codificador multilingüe mmBERT-base de JHU CLSP, optimizada específicamente para el idioma corso (código ISO 639-1: co). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 16.384, lo que elimina los tokens poco frecuentes en corso y reduce el tamaño del modelo un 59,96%, pasando de 306.939.648 a 122.914.560 parámetros. El resultado es un modelo de extracción de características y fill-mask con una huella de memoria mucho menor, adecuado para despliegues con recursos limitados en tareas de procesamiento del lenguaje natural en corso.

El modelo conserva la arquitectura ModernBERT del original y se distribuye bajo licencia MIT en formato safetensors, con un tamaño de repositorio de 0,5 GB. Está pensado para sustituir al modelo base en aplicaciones donde el corso es el idioma principal, sacrificando cobertura multilingüe a cambio de eficiencia. Su relevancia radica en demostrar que el recorte de vocabulario es una técnica viable para adaptar codificadores multilingües grandes a lenguas de bajos recursos sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized en metadatos) |
| Idiomas soportados | corso (co) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un codificador transformer multilingüe presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), capas de atención con ventana deslizante y alternancia entre atención local y global, aunque la model card no detalla la configuración concreta de capas ni la longitud de contexto efectiva.

El entrenamiento del modelo recortado no parte de cero: se aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida. Para seleccionar qué tokens conservar se utilizaron 108.548 textos del conjunto lbourdois/fineweb-2-trimming. No se especifica en la información disponible si hubo un paso adicional de ajuste fino tras el recorte, ni datos sobre RLHF o DPO.

## Capacidades

- Extracción de características (feature-extraction) para representaciones contextuales de texto en corso.
- Relleno de máscaras (fill-mask) mediante la cabeza de lenguaje enmascarado.
- Codificación de texto para tareas downstream como clasificación, NER o similitud semántica.
- Procesamiento de textos en corso con un vocabulario especializado de 16.384 tokens.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada: el recorte elimina tokens de otros idiomas, por lo que el rendimiento fuera del corso puede degradarse.

## Casos de uso

- Clasificación de documentos en corso: el modelo puede generar embeddings de frases o documentos para alimentar un clasificador ligero en tareas como detección de spam, categorización temática o moderación de contenido, aprovechando su reducido tamaño para inferencia en CPU.
- Reconocimiento de entidades nombradas (NER): las representaciones contextuales del encoder sirven como base para un cabezal de etiquetado de secuencias en corpus en corso, con un coste de memoria muy inferior al del modelo original.
- Búsqueda semántica en corpus corsos: generando embeddings de pasajes y consultas, el modelo permite construir índices vectoriales para motores de recuperación de información en esta lengua de bajos recursos.
- Relleno de huecos en textos (fill-mask) para herramientas de asistencia a la escritura o corrección en corso, donde el vocabulario reducido concentra la probabilidad en tokens relevantes del idioma.
- Similitud semántica y deduplicación de textos: comparar embeddings para detectar documentos duplicados o casi duplicados en conjuntos de datos en corso, con un modelo de 0,5 GB desplegable en entornos modestos.
- Investigación en lenguas de bajos recursos: servir como punto de partida para experimentos de adaptación de codificadores multilingües mediante trimming, con una huella de memoria 59,96% menor que el modelo base.
- Inferencia en entornos con recursos limitados: al caber en memoria de GPU consumer y ejecutarse en CPU con latencias razonables, es adecuado para prototipos y servicios de bajo tráfico centrados en corso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (122,9 M de parámetros) y alrededor de 0,25 GB en fp16/bf16; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; cabe en RTX 3060, RTX 4090, A100, H100 y similares, aunque el modelo está claramente sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería indicada en la model card), y por su formato safetensors es compatible con servidores de inferencia basados en transformers como TGI; no se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-cos-16384 | 122,9 M | 16.384 | no disponible | corso | MIT |
| jhu-clsp/mmBERT-base (original) | 306,9 M | 256.000 | no disponible | multilingüe | no disponible en la información |
| Otros codificadores para corso | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo recortado conserva la arquitectura del original con un 59,96% menos de parámetros y un vocabulario un 93,60% menor, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en lenguas distintas del corso puede degradarse notablemente.
- No se han publicado benchmarks que confirmen el rendimiento en tareas downstream en corso; la model card solo afirma que "debería comportarse de forma similar" al original.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un encoder de fill-mask, los sesgos del corpus de entrenamiento original (FineWeb-2 y datos de mmBERT) pueden reflejarse en las predicciones.
- La longitud de contexto efectiva no está documentada en la model card, lo que dificulta planificar aplicaciones con textos largos.
- Licencia MIT: permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información disponible.
- El modelo tiene muy poca tracción (23 descargas, 0 likes) y fue creado en marzo de 2026; no hay evidencia comunitaria de su robustez en producción.
- Es un modelo de codificación, no generativo: no debe emplearse para generación de texto libre ni conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-cos-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Artículo mmBERT (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
