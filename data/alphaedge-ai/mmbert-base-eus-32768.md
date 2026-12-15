# alphaedge-ai/mmBERT-base-eus-32768

## Resumen

mmBERT-base-eus-32768 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para el euskera (código de idioma `eu`). El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens, lo que se traduce en una reducción del 87,20% en el tamaño del vocabulario y del 55,86% en el número total de parámetros (de 306.939.648 a 135.497.472), con un tamaño de repositorio de 0,5 GB.

La operación de trimming elimina los tokens poco frecuentes en euskera, manteniendo el rendimiento esperado para ese idioma con una huella de memoria mucho menor. Está pensado para tareas de extracción de características y fill-mask en euskera, con arquitectura ModernBERT y licencia MIT.

Su relevancia radica en que demuestra cómo adaptar modelos multilingües grandes a un idioma concreto mediante reducción de vocabulario, abaratando el despliegue en producción sin necesidad de reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Euskera (eu) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base jhu-clsp/mmBERT-base es un encoder multilingüe de arquitectura ModernBERT, presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). La variante aquí descrita no se entrena desde cero: se obtiene mediante la técnica de trimming, que reduce el vocabulario del tokenizador y elimina las filas correspondientes de la matriz de embeddings y de la capa de salida.

El proceso de minería de tokens utilizó 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming para identificar qué tokens son relevantes en euskera. Los tokens poco comunes en ese idioma se descartan, pasando de 256.000 a 32.768 entradas de vocabulario. No se dispone de información sobre datos de entrenamiento adicionales, fases de RLHF/DPO ni innovaciones técnicas específicas de esta variante recortada.

## Capacidades

- Extracción de características (feature-extraction) para representaciones vectoriales de texto en euskera.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto en euskera con un vocabulario optimizado para ese idioma.
- Adecuado como backbone para tareas downstream de clasificación, NER o similitud semántica en euskera.
- No dispone de capacidades generativas, de razonamiento, de tool calling ni de agentes, al ser un encoder.
- No soporta visión ni audio.
- Capacidad multilingüe limitada: el recorte de vocabulario degrada el rendimiento en idiomas distintos del euskera.

## Casos de uso

- Clasificación de documentos en euskera: usar las representaciones del encoder como entrada a un clasificador lineal para categorizar textos administrativos o periodísticos en euskera, aprovechando el vocabulario reducido que acelera la tokenización.
- Búsqueda semántica en corpus vascos: generar embeddings de frases y párrafos para un motor de recuperación vectorial, con menor consumo de memoria que el modelo original.
- Reconocimiento de entidades nombradas (NER): afinar el modelo con un conjunto etiquetado en euskera para detectar personas, lugares y organizaciones en textos legales o noticias.
- Relleno de huecos en textos educativos: emplear la tarea fill-mask para ejercicios de lengua vasca o corrección asistida de textos.
- Filtrado y deduplicación de datasets en euskera: calcular similitudes entre documentos mediante embeddings para limpiar corpus de entrenamiento.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y 135 millones de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para servicios de análisis de texto en euskera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB para los pesos (135,5 M de parámetros).
- VRAM estimada en fp16/bf16: aproximadamente 0,27 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para cargas moderadas.
- Cabe en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (librería nativa), con posibilidad de exportar a ONNX; no se indica soporte específico para vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-eus-32768 | 135.497.472 | 32.768 | No disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | No disponible | No disponible en la información | Hugging Face |
| Modelos encoder específicos para euskera (p. ej. BETO/euskera) | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo recortado reduce parámetros y vocabulario respecto a su base, a costa de perder cobertura multilingüe. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en euskera, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un encoder, no genera texto ni mantiene conversaciones; no es apto para tareas generativas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones erróneas en fill-mask o representaciones pobres en dominios muy especializados.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de usarlo con textos largos.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de minería pueden tener condiciones propias que conviene revisar.
- El número de descargas (29) y likes (0) indica un modelo poco validado por la comunidad; se recomienda evaluar su rendimiento en el caso de uso concreto antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-eus-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
