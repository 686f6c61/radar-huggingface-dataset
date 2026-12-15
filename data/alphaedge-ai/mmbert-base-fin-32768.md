# alphaedge-ai/mmBERT-base-fin-32768

## Resumen

mmBERT-base-fin-32768 es una versión recortada (trimmed) de mmBERT-base, el encoder multilingüe moderno desarrollado por JHU CLSP. El modelo resultante está optimizado para finés mediante la reducción del vocabulario de 256.000 a 32.768 tokens, lo que elimina los tokens poco frecuentes en ese idioma y reduce el número de parámetros en un 55,86% (de 306.939.648 a 135.497.472). Está publicado por alphaedge-ai bajo licencia MIT y se distribuye en formato safetensors para la librería transformers.

La relevancia de este modelo radica en que permite desplegar un encoder multilingüe moderno en entornos con recursos limitados sin perder apenas calidad en finés, a cambio de renunciar al soporte de otros idiomas. Es una alternativa práctica para tareas de extracción de características (embeddings), fill-mask y clasificación sobre texto finés, con una huella de memoria aproximadamente la mitad que la del modelo original.

Al tratarse de un derivado cuantizado por recorte de vocabulario, su comportamiento fuera del finés puede degradarse notablemente, ya que los tokens eliminados del vocabulario no están disponibles para codificar texto en otras lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (recorte de vocabulario, no cuantizacion numérica) |
| Idiomas soportados | finés (fi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de mmBERT-base: un encoder transformer moderno con atención optimizada (atención lineal y RoPE) diseñado para ser eficiente en contexto largo. Sobre esa base, este derivado aplica la técnica de trimming de vocabulario: se seleccionan los 32.768 tokens más relevantes para finés a partir de un corpus de minería de 200.000 textos del dataset lbourdois/fineweb-2-trimming, y se eliminan el resto (87,20% del vocabulario original).

El recorte reduce el tamaño de la matriz de embeddings y de la capa de salida, lo que explica la reducción del 55,86% en parámetros totales. No se especifica en la información disponible si hubo reentrenamiento adicional tras el recorte, ni detalles sobre datos de entrenamiento originales, RLHF o técnicas de decodificación especulativa.

## Capacidades

- Generación de representaciones (embeddings) para texto en finés mediante feature-extraction.
- Relleno de máscaras (fill-mask) para tareas de predicción de tokens.
- Codificación de texto para tareas downstream de clasificación, NER, similitud semántica y recuperación.
- Soporte de contexto largo heredado de la arquitectura ModernBERT (longitud exacta no disponible).
- Capacidad multilingüe limitada: el vocabulario recortado está orientado a finés y puede degradar el rendimiento en otros idiomas.
- No dispone de tool calling, modo thinking, visión ni audio (es un encoder, no un modelo generativo conversacional).

## Casos de uso

- Búsqueda semántica en finés: el modelo genera embeddings de documentos y consultas para motores de recuperación; su tamaño reducido permite indexar grandes volúmenes en memoria.
- Clasificación de textos en finés: se usa como backbone con una cabeza de clasificación para moderación de contenido, análisis de sentimiento o categorización de tickets.
- Extracción de entidades nombradas (NER) en finés: aprovecha el encoder para etiquetar tokens en pipelines de procesamiento documental.
- Relleno de máscaras para corrección o autocompletado: la tarea fill-mask permite sugerir tokens faltantes en textos finlandeses.
- Sistemas de recomendación de contenido: los embeddings de artículos o productos en finés alimentan modelos de similitud y ranking.
- Despliegue en entornos con recursos limitados: al tener la mitad de parámetros que el original, cabe en CPU o GPU consumer para servicios de inferencia de baja latencia en finés.
- Análisis de reseñas y encuestas: clasificación y agrupación semántica de feedback en finés con un modelo ligero y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 540 MB (135,5 M parámetros × 4 bytes); en fp16/bf16: aproximadamente 270 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es lo suficientemente pequeño para ejecutarse en CPU.
- Cabe en GPU consumer sin problema, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería nativa), ONNX Runtime, y potencialmente vLLM/TGI para serving de embeddings; llama.cpp no aplica al no ser un modelo GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fin-32768 | 135,5 M | no disponible | finés | MIT | Versión recortada para finés |
| jhu-clsp/mmBERT-base | 306,9 M | no disponible | multilingüe | MIT | Modelo original, vocabulario 256.000 |
| no disponible | no disponible | no disponible | no disponible | no disponible | no se dispone de otros comparables en la información |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en finés; el rendimiento en otros idiomas puede degradarse significativamente.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero los embeddings pueden verse sesgados por el corpus de minería utilizado (200.000 textos de fineweb-2).
- La longitud de contexto exacta no está documentada en la información disponible.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minería.
- Al ser un derivado cuantizado por recorte, puede presentar diferencias de comportamiento frente al original en tareas sensibles al vocabulario.
- No es un modelo generativo: no debe usarse para generación de texto libre ni conversación.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fin-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
