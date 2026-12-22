# alphaedge-ai/mt5-base-som-16384

## Resumen

`alphaedge-ai/mt5-base-som-16384` es una variante podada (trimmed) de `google/mt5-base` optimizada para el idioma somalí (`so`) mediante reducción del vocabulario. El autor, `alphaedge-ai`, aplica la técnica de trimming descrita en el blog de Hugging Face para recortar el vocabulario original de mT5 de 250.112 tokens a 16.384, lo que reduce el número de parámetros del modelo de 582.401.280 a 223.395.072 (un 61,64% menos) y el tamaño del repositorio a 0,9 GB.

El modelo conserva la arquitectura mT5 original (transformer encoder-decoder text-to-text) y los 256 tokens de byte fallback junto con los 100 tokens centinela `<extra_id_N>`, pero elimina los tokens poco frecuentes en somalí. Esto lo hace útil para despliegues con restricciones de memoria en tareas de generación de texto y fill-mask en somalí, aunque degrada su rendimiento en otros idiomas.

Su relevancia radica en que demuestra cómo reducir el coste de inferencia y almacenamiento de un modelo multilingüe grande sin reentrenar, manteniendo un rendimiento cercano al original en el idioma objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parámetros totales | 223.395.072 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | somalí (`so`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de Google, un transformer encoder-decoder preentrenado de forma masivamente multilingüe (paper arXiv:2010.11934). No se ha reentrenado: la única modificación es la poda del vocabulario, que elimina los tokens no utilizados en somalí y reduce la matriz de embeddings y la capa de salida, lo que explica la reducción del 61,64% en parámetros.

La selección de tokens se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. No se dispone de información sobre el número de tokens de entrenamiento original de mT5 ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en somalí (text2text-generation).
- Relleno de máscaras (fill-mask) en somalí.
- Tareas encoder-decoder típicas de mT5: traducción, resumen, respuesta a preguntas y paráfrasis, siempre que el idioma de entrada y salida sea somalí.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al somalí; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Generación de texto en somalí para aplicaciones de contenido: el modelo puede producir texto coherente en somalí con un footprint de memoria reducido (0,9 GB en el repositorio), adecuado para entornos con recursos limitados.
- Relleno de máscaras para corrección o autocompletado en somalí: la pipeline `fill-mask` permite sugerir tokens en huecos de frases, útil en editores o herramientas de escritura.
- Traducción automática somalí-inglés o somalí-otras lenguas: como encoder-decoder mT5, puede fine-tunearse para tareas de traducción con el vocabulario reducido, aunque el rendimiento fuera del somalí será inferior.
- Resumen de documentos en somalí: el modelo puede fine-tunearse para resumir noticias o textos administrativos en somalí con menor coste de despliegue.
- Respuesta a preguntas extractiva o generativa en somalí: útil para asistentes de atención ciudadana o búsqueda documental en somalí.
- Prototipado e investigación en PLN de bajos recursos: sirve como base ligera para experimentos de fine-tuning en somalí sin necesidad de infraestructura de gran escala.
- Despliegue en dispositivos con poca VRAM: al reducir parámetros a 223 millones, cabe en GPUs consumer y permite inferencia local para tareas de texto en somalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB de pesos más overhead; en fp16/bf16 alrededor de 0,45 GB más overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 3060, etc.) con al menos 2-4 GB de VRAM.
- Opciones de despliegue: transformers (librería indicada), y potencialmente vLLM, TGI o llama.cpp si se convierte a GGUF, aunque no se documenta soporte explícito.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-som-16384 | 223.395.072 | no disponible | somalí | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingüe (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en la información | no disponible | multilingüe | Apache 2.0 | Hugging Face |

La principal diferencia frente a `google/mt5-base` es el tamaño (61,64% menor) y el vocabulario reducido a 16.384 tokens, a cambio de perder cobertura multilingüe. Frente a `google/mt5-small`, no se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del somalí puede degradarse significativamente porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Riesgo de alucinación: no se documenta, pero es inherente a los modelos generativos de este tipo.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se identifican restricciones adicionales.
- Caveat para producción: el modelo está optimizado para somalí; no debe usarse como modelo multilingüe general. Además, el pipeline declarado es `fill-mask`, aunque la arquitectura mT5 es text2text-generation, por lo que conviene verificar la configuración de la pipeline antes de desplegar.
- El modelo tiene muy pocas descargas (10) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-som-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
