# agbalu/SiMohand-278M

## Resumen

SiMohand-278M es un modelo de embeddings de frases (sentence embeddings) especializado en cabilio (taqbaylit, `kab_Latn`), una lengua bereber de la familia amazigh hablada principalmente en Argelia. Lo desarrolla el usuario agbalu y se construye mediante fine-tuning del backbone `intfloat/multilingual-e5-base` sobre 511.549 pares de frases paralelas descontaminadas, aplicando Matryoshka Representation Learning (MRL) para permitir truncar los vectores sin pérdida apreciable de calidad.

El problema que resuelve es concreto: el tokenizador XLM-RoBERTa original mapea a `<unk>` varios caracteres clave del cabilio (`Ɛ`, `Ɣ`, `Ǧ`, `Ẓ`, `ẓ`), lo que provoca colapso de representación en este idioma. El modelo corrige esto mediante una expansión de vocabulario de cinco tokens inicializados con embeddings donantes y un ajuste contrastivo. El resultado es un salto de Recall@1 de 63,8% a 97,0% en recuperación bitexto 500-way frente al backbone base.

Con 278 millones de parámetros, 12 capas, dimensión oculta 768 y una ventana máxima de 128 tokens, es un modelo ligero orientado exclusivamente a similitud semántica y extracción de características, no a generación autorregresiva. Su licencia Apache 2.0 y su compatibilidad con `sentence-transformers` y text-embeddings-inference lo hacen directamente desplegable en pipelines de búsqueda semántica y RAG para una lengua de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), fine-tuning de `intfloat/multilingual-e5-base` |
| Parametros totales | 278.047.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite las cuantizaciones estándar del ecosistema sentence-transformers, sin valores publicados) |
| Idiomas soportados | cabilio (`kab`), inglés (`en`), francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas / dimension oculta / cabezas | 12 / 768 / 12 |
| Pooling | Mean pooling seguido de normalización L2 |
| Tamano de vocabulario | 250.007 tokens (expandido desde 250.002) |
| Dimension del embedding | 768 (truncable a 512, 256, 128, 64 vía Matryoshka) |
| Tamano del repositorio | 1,1 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, heredado de `intfloat/multilingual-e5-base`. Sobre esa base se aplica mean pooling y normalización L2 para producir embeddings de frase. La innovación principal es la expansión del vocabulario SentencePiece en cinco tokens para los caracteres cabilios que el tokenizador original enviaba a `<unk>`: `Ɛ` (U+0190), `Ɣ` (U+0194), `Ǧ` (U+01E6), `Ẓ` (U+1E92) y `ẓ` (U+1E93). Cada token nuevo se inicializa con embeddings donantes fonéticamente relacionados (por ejemplo, `Ɛ` desde `ɛ`, `Ɣ` desde `ɣ`, `Ǧ` desde `ǧ`, y `ẓ` como media de `z` y `ṣ`), lo que evita arrancar desde ruido aleatorio.

El entrenamiento se realizó sobre 511.549 pares de frases paralelas descontaminadas, con ajuste contrastivo y pérdidas anidadas de prefijo (nested prefix losses) en cinco dimensiones vectoriales: 768, 512, 256, 128 y 64. Esta receta Matryoshka permite truncar el vector a 64 dimensiones conservando el 97,0% de Recall@1, con una reducción de 12× en el almacenamiento del índice vectorial. No se documenta en la información disponible el uso de RLHF ni DPO, algo esperable en un modelo de embeddings. La corrección de anisotropía es el efecto técnico más destacado: el backbone original presentaba un coseno medio de 0,8040 en pares no alineados (colapso), mientras que SiMohand lo reduce a 0,0042.

## Capacidades

- Generación de embeddings densos de frase para similitud semántica y extracción de características.
- Recuperación semántica monolingüe en cabilio y recuperación cruzada cabilio-inglés y cabilio-francés.
- Alineación bitexto sin paso intermedio de traducción.
- Representaciones Matryoshka truncables a 512, 256, 128 y 64 dimensiones con pérdida mínima de precisión.
- Agrupamiento (clustering) no supervisado y deduplicación de corpus en cabilio.
- Ranking de pasajes para pipelines RAG.
- No soporta generación de texto autorregresiva.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No soporta visión ni audio.
- Capacidades multilingües limitadas a `kab`, `en` y `fr` según la model card.

## Casos de uso

- Búsqueda semántica en cabilio: indexar un corpus de documentos cabilios con embeddings de 768 dimensiones y recuperar pasajes relevantes ante consultas en la misma lengua, aprovechando el Recall@1 del 97,0% en el benchmark bitexto del autor.
- RAG cross-lingual cabilio-inglés: el usuario formula la pregunta en inglés y el sistema recupera pasajes fuente en cabilio sin traducir previamente, gracias a la alineación cross-lingual del modelo.
- Deduplicación de corpus cabilios: agrupar frases casi idénticas en un dataset de entrenamiento o en un archivo documental mediante clustering sobre los embeddings normalizados, reduciendo el coste con vectores de 64 dimensiones.
- Atención al cliente en cabilio: recuperar respuestas de una base de conocimiento a partir de consultas de usuarios en taqbaylit, con independencia de variantes ortográficas que incluyan `Ɛ`, `Ɣ`, `Ǧ`, `Ẓ` o `ẓ`.
- Indexación de bajo coste en producción: desplegar el índice vectorial con la rebanada Matryoshka de 64 dimensiones, que reduce 12× el almacenamiento manteniendo el 97,0% de Recall@1, adecuado para entornos con presupuesto de memoria ajustado.
- Minería de pares paralelos: detectar automáticamente pares de frases cabilio-inglés o cabilio-francés en corpus web para ampliar recursos de traducción automática de bajos recursos.
- Búsqueda en archivos multilingües: combinar consultas en francés o inglés con documentos en cabilio dentro de un mismo índice vectorial, útil en administraciones y ONG que operan en el norte de África.

## Benchmarks y rendimiento

Resultados declarados por el autor en recuperación bitexto 500-way sobre el conjunto `agbalu_embed_dev` (500 pares retenidos de 18 fuentes, con 499 distractores dentro del dominio). No verificados de forma independiente.

| Modelo | Recall@1 | Recall@5 | MRR | Coseno medio positivo | Coseno medio negativo | Margen coseno | Isotropy mean |
|---|---|---|---|---|---|---|---|
| SiMohand-278M | 97,0% | 99,8% | 0,9833 | 0,7913 | 0,0013 | +0,790 | 0,0042 |
| `multilingual-e5-base` (backbone) | 63,8% | 77,6% | 0,7063 | 0,8547 | 0,7680 | +0,087 | 0,8040 |
| `LaBSE` (Google) | 22,2% | 30,8% | 0,2787 | 0,2730 | 0,0529 | +0,220 | 0,1754 |

Barrido de dimensiones Matryoshka del propio modelo:

| Dimensiones | Recall@1 | Recall@5 | MRR | Margen coseno |
|---|---|---|---|---|
| 768 (vector completo) | 97,0% | 99,8% | 0,9833 | +0,790 |
| 512 | 97,0% | 99,8% | 0,9830 | +0,794 |
| 256 | 97,2% | 99,8% | 0,9838 | +0,802 |
| 128 | 97,2% | 99,8% | 0,9836 | +0,814 |
| 64 (12× comprimido) | 97,0% | 99,6% | 0,9819 | +0,826 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos; en fp16 alrededor de 0,55 GB. El overhead de activaciones es bajo por la ventana de 128 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16 en lotes pequeños; A100, H100, L4 o T4 para despliegues de alto throughput.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: `sentence-transformers` (referencia), text-embeddings-inference (etiqueta `text-embeddings-inference` en el repo), vLLM con soporte de embeddings, y exportación a ONNX para CPU.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (278M parámetros, contexto de 128 tokens) se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Recall@1 (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SiMohand-278M | 278M | 128 tokens | kab, en, fr | 97,0% | Apache 2.0 | Hugging Face |
| `intfloat/multilingual-e5-base` | 278M | 512 tokens | multilingüe (incluye en, fr) | 63,8% | MIT | Hugging Face |
| `LaBSE` (Google) | 471M | 256 tokens | 109 idiomas | 22,2% | Apache 2.0 | Hugging Face |
| `BGE-M3` | 568M | 8192 tokens | multilingüe | no evaluado en este benchmark | MIT | Hugging Face |

La comparación se limita al benchmark propio del autor sobre cabilio; los modelos alternativos no están especializados en esta lengua y su rendimiento en el mismo conjunto refleja el problema de tokenización descrito. No se dispone de evaluaciones independientes cruzadas.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Ventana de contexto muy corta (128 tokens): no apta para documentos largos sin fragmentación previa.
- Solo cubre cabilio, inglés y francés; el rendimiento fuera de esa distribución no está caracterizado.
- No es un modelo generativo: no puede producir texto, responder preguntas directamente ni ejecutar herramientas.
- Riesgo de sesgo heredado del corpus de entrenamiento (511.549 pares paralelos de 18 fuentes) y del backbone multilingüe; no se documenta análisis de sesgo.
- La expansión de vocabulario con embeddings donantes puede introducir comportamiento irregular en textos que mezclen caracteres latinos estándar y cabilios en la misma palabra.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene validar el modelo en el dominio concreto antes de producción, dado el bajo número de descargas (32) y la ausencia de adopción comunitaria.
- El truncado Matryoshka requiere cortar antes de la normalización L2, según advierte la model card; hacerlo en orden inverso produce vectores no unitarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/SiMohand-278M
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Librería sentence-transformers: https://www.sbert.net/
- Repositorio de sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Paper de Matryoshka Representation Learning: https://arxiv.org/abs/2205.13147
- Paper de LaBSE: https://arxiv.org/abs/2007.01852
