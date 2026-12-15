# alphaedge-ai/siglip2-so400m-patch16-512-jav-32768

## Resumen

`siglip2-so400m-patch16-512-jav-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768, seleccionando los tokens más relevantes para el idioma javanés (`jv`), lo que disminuye el número de parámetros de 1.136.555.698 a 879.392.434 (un 22,63% menos) y el tamaño del repositorio a 3,5 GB.

La poda se realizó con el método de trimming descrito en el blog de Hugging Face, usando como corpus de minería 172.668 textos del conjunto `lbourdois/fineweb-2-trimming`. El resultado es un modelo SigLIP 2 de tamaño "so400m" con parches de 16x16 y resolución de entrada de 512x512, orientado a tareas de clasificación de imágenes zero-shot y similitud texto-imagen en javanés.

Su relevancia radica en que permite desplegar un codificador visión-lenguaje de calidad SigLIP 2 con una huella de memoria notablemente menor, a costa de perder cobertura léxica fuera del javanés. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje tipo transformer de doble torre; patch 16, resolución 512) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | javanés (`jv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un SigLIP 2 (descrito en el paper arXiv:2502.14786), un codificador visión-lenguaje de doble torre que produce embeddings alineados de imagen y texto, entrenado con una función de pérdida sigmoidea en lugar de softmax. La variante base es `so400m` con parches de 16 píxeles y entrada de 512x512.

Sobre ese modelo base se aplicó una poda de vocabulario: se minaron 172.668 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes en javanés y se recortó el vocabulario de 256.000 a 32.768 tokens. Esto reduce los parámetros en un 22,63% y el tamaño en disco. No se proporcionan detalles sobre reentrenamiento posterior a la poda, número de tokens de entrenamiento original ni uso de RLHF/DPO (no aplica a un codificador de embeddings).

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en javanés.
- Cálculo de similitud texto-imagen mediante embeddings (integración con `sentence-transformers`).
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Soporte de la pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingüe limitada al javanés; el vocabulario recortado elimina tokens de otros idiomas.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en javanés: usar la pipeline `zero-shot-image-classification` para asignar categorías a imágenes sin entrenamiento específico, aprovechando el vocabulario podado para etiquetas javanesas.
- Búsqueda multimodal en javanés: indexar imágenes y consultas textuales en javanés con `sentence-transformers` y recuperar por similitud coseno, con menor huella de memoria que el modelo original.
- Moderación de contenido visual con etiquetas javanesas: filtrar imágenes por categorías definidas en javanés en flujos de contenido regional.
- Organización de archivos fotográficos: etiquetado automático de colecciones de imágenes con descripciones en javanés para sistemas de gestión documental.
- Sistemas de recomendación visual: generar embeddings de imagen para similitud entre productos o contenidos, con despliegue más ligero que el SigLIP 2 completo.
- Clasificación en dispositivos con recursos limitados: el 22,63% de reducción de parámetros permite desplegar el codificador en entornos con menos VRAM o RAM que el modelo original.
- Análisis de imágenes en aplicaciones de investigación sobre javanés: servir como componente de visión en pipelines de estudio lingüístico o cultural con etiquetas en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 879 millones de parámetros en fp32 se requieren aproximadamente 3,5 GB de pesos, y en fp16/bf16 alrededor de 1,8 GB (estimación basada en el número de parámetros, no en datos del autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-8 GB de VRAM (estimación por tamaño de parámetros, no confirmada por el autor).
- Opciones de despliegue: pipeline de Transformers, `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-jav-32768 | 879.392.434 | 32.768 | javanés | Apache 2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingüe | Apache 2.0 | Hugging Face |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | según poda | según modelo | Hugging Face |

La comparativa principal es frente al modelo base original: el podado reduce parámetros un 22,63% y vocabulario un 87,20%, pero restringe el rendimiento a javanés.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas; el rendimiento fuera del javanés puede degradarse notablemente.
- No es un modelo generativo: no admite generación de texto, tool calling ni razonamiento multi-paso.
- Riesgo de alucinación en clasificación: las etiquetas zero-shot dependen de la calidad y cobertura de las etiquetas candidatas en javanés.
- No se han publicado benchmarks que confirmen el rendimiento tras la poda; el autor indica que "debería" comportarse de forma similar al original, sin garantía.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- El modelo tiene pocas descargas (28) y 0 likes, lo que sugiere escasa validación comunitaria.
- No se proporcionan datos sobre cuantizaciones disponibles ni sobre el proceso de reentrenamiento tras la poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-jav-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
