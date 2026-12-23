# alphaedge-ai/mbart-large-50-ind-32768

## Resumen

mbart-large-50-ind-32768 es una versión podada (trimmed) de facebook/mbart-large-50, desarrollada por alphaedge-ai, optimizada para el idioma indonesio mediante la reducción del vocabulario del tokenizador. El modelo conserva la arquitectura original mBART-50 (transformer encoder-decoder de tipo text2text-generation) pero reduce el vocabulario de 250.054 a 32.768 tokens, lo que se traduce en una reducción del 86,90% en el tamaño del vocabulario y del 36,44% en el número total de parámetros (de 611.129.542 a 388.411.392).

El modelo está pensado para tareas de generación de texto y traducción en indonesio, con una huella de memoria notablemente menor que el modelo original. Es relevante para despliegues con recursos limitados donde el multilingüismo completo de mBART-50 no es necesario, ya que el recorte del vocabulario elimina tokens poco frecuentes en indonesio. Se distribuye bajo licencia MIT en formato safetensors y es compatible con la librería transformers y con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones precalculadas) |
| Idiomas soportados | indonesio (id); se conservan los 52 códigos de idioma de mBART-50 y el token `<mask>` |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de facebook/mbart-large-50, un transformer encoder-decoder preentrenado de forma multilingüe mediante denoising (según el paper arXiv:2008.00401). Sobre esa base, alphaedge-ai aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador a 32.768 tokens seleccionados a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, y se recortan las matrices de embeddings correspondientes.

El proceso de minería de vocabulario utiliza 200.000 textos del dataset mencionado. Se mantienen los 52 códigos de idioma de mBART-50 (`ar_AR` … `sl_SI`) y el token `<mask>`, preservando el formato original del tokenizador (`[lang_code] X [eos]`). No se documenta en la información disponible si hubo fases adicionales de fine-tuning, RLHF o DPO tras el recorte.

## Capacidades

- Generación de texto y tareas text2text en indonesio.
- Traducción y generación condicionada por código de idioma (se conservan los 52 códigos de mBART-50, aunque el rendimiento fuera del indonesio puede degradarse por el recorte de vocabulario).
- Soporte de etiquetas think: no disponible (el modelo no documenta modo de razonamiento).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas; el vocabulario recortado está optimizado para indonesio y puede degradar otros idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Traducción indonesio-español o indonesio-inglés en pipelines de contenido: el modelo puede generar traducciones aprovechando el formato `[lang_code] X [eos]` de mBART-50, con una huella de memoria un 36,44% menor que el modelo original.
- Generación de resúmenes de noticias en indonesio: al ser un modelo text2text, puede condensar artículos largos en resúmenes breves con menor coste de VRAM que mBART-50 completo.
- Atención al cliente en indonesio: generación de respuestas automáticas en conversaciones de soporte donde el contexto multilingüe completo no es necesario.
- Clasificación y etiquetado de texto indonesio: uso como encoder para tareas downstream (sentimiento, categorización) tras fine-tuning, aprovechando el menor tamaño del vocabulario.
- Despliegue en entornos con recursos limitados: al reducir parámetros a 388M, cabe en GPUs de consumo y en servidores con poca VRAM para inferencia batch de generación de texto.
- Prototipado rápido de aplicaciones NLP en indonesio: integración sencilla vía transformers (`AutoModel` y `AutoTokenizer`) para experimentos de generación y traducción.
- Fine-tuning específico de dominio en indonesio: el modelo recortado sirve como base más ligera para ajustar a dominios concretos (legal, médico, e-commerce) con menor coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP16 (388M parámetros × 2 bytes) más overhead de activaciones; en cuantización de 8 bits rondaría 0,8-1 GB y en 4 bits unos 0,5 GB (estimación, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para FP16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (librería declarada), endpoints de Hugging Face (tag `endpoints_compatible`); no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-ind-32768 | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la información | no disponible | no disponible | MIT | Hugging Face |

El modelo trimmed reduce un 36,44% los parámetros y un 86,90% el vocabulario respecto a facebook/mbart-large-50, a costa de un rendimiento potencialmente inferior en idiomas distintos del indonesio.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en indonesio, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponible; el modelo hereda los sesgos de los datos de preentrenamiento de mBART-50 y del dataset de minería.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base facebook/mbart-large-50.
- Caveat para producción: el modelo tiene 38 descargas y 0 likes, sin benchmarks publicados; conviene validar su rendimiento antes de usarlo en producción.
- La model card indica que el modelo "debería" comportarse de forma similar al original, pero no aporta métricas que lo confirmen.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-ind-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
