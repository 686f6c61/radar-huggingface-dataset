# alphaedge-ai/mmBERT-base-pan-16384

## Resumen

mmBERT-base-pan-16384 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, especializada para el idioma punyabí (código `pa`). El recorte se ha realizado mediante reducción del vocabulario: de los 256.000 tokens originales se ha pasado a 16.384, lo que reduce el tamaño del modelo un 59,96 % (de 306.939.648 a 122.914.560 parámetros) y su huella en memoria, manteniendo la arquitectura ModernBERT subyacente.

El modelo lo publica alphaedge-ai bajo licencia MIT y está pensado para tareas de extracción de características y fill-mask en punyabí, no para generación de texto. Su relevancia radica en que permite desplegar un codificador multilingüe de calidad en entornos con recursos limitados, a costa de perder cobertura léxica en otros idiomas. El contexto de entrenamiento del modelo base mmBERT es de 8.192 tokens, aunque la información disponible no detalla el contexto efectivo tras el recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (codificador transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base mmBERT: 8.192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | punyabí (`pa`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un codificador multilingüe basado en ModernBERT descrito en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La innovación principal del modelo publicado es el recorte de vocabulario: se minaron 26.653 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en punyabí y eliminar el resto, reduciendo el vocabulario un 93,60 %.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino posterior al recorte. El modelo se distribuye con la etiqueta `trimmed` y la relación `base_model_relation: quantized` respecto al modelo original.

## Capacidades

- Extracción de características (embeddings) para texto en punyabí.
- Relleno de máscaras (fill-mask) en punyabí.
- Codificación de texto para tareas downstream de clasificación, recuperación o similitud semántica.
- Soporte multilingüe limitado: el vocabulario recortado elimina tokens poco frecuentes en otros idiomas, por lo que el rendimiento fuera del punyabí puede degradarse.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Clasificación de textos en punyabí: usar los embeddings del modelo como entrada a un clasificador ligero para moderación de contenido o categorización de noticias, aprovechando su reducido tamaño (122,9 M de parámetros).
- Búsqueda semántica en corpus punyabí: generar embeddings de documentos y consultas para un motor de recuperación vectorial, con un coste de memoria muy inferior al del mmBERT original.
- Relleno de máscaras para asistencia de escritura: completar palabras enmascaradas en plantillas de texto punyabí mediante la cabeza fill-mask.
- Etiquetado de datos para entrenamiento: predecir tokens enmascarados para aumentar corpus anotados en punyabí antes de entrenar modelos mayores.
- Despliegue en entornos con GPU consumer: al ocupar aproximadamente 0,5 GB en pesos, puede ejecutarse en tarjetas de gama media para servicios de embeddings en tiempo real.
- Análisis de similitud entre documentos: calcular distancias coseno entre embeddings para deduplicación o agrupación de textos punyabíes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parámetros); en fp16/bf16 alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100, etc.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), y potencialmente vLLM, TGI u Ollama si se convierte a los formatos soportados; no se confirma compatibilidad explícita con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-pan-16384 | 122,9 M | no disponible | punyabí | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306,9 M | 8.192 tokens | multilingüe | MIT | Hugging Face |
| Modelos de embeddings punyabí (p. ej. LaBSE, mBERT) | no disponible | no disponible | multilingüe | no disponible | Hugging Face |

La ventaja principal frente al mmBERT-base original es el menor tamaño (59,96 % menos parámetros) y la menor huella de memoria, a cambio de cobertura léxica restringida al punyabí.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el rendimiento fuera del punyabí puede ser deficiente.
- Riesgo de alucinación no aplica en la misma medida que en modelos generativos, pero el fill-mask puede producir predicciones incorrectas en contextos ambiguos.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas.
- No se han publicado benchmarks que validen el rendimiento tras el recorte, por lo que conviene evaluar en el dominio objetivo antes de producción.
- El modelo es un codificador, no un generador: no debe emplearse para tareas de generación de texto libre.
- El número de descargas (24) y likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-pan-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
