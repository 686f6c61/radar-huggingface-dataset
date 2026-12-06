# ExclusiveMoviesOfficial/bert-base-arabic-camelbert-msa

## Resumen
CAMeLBERT-MSA (`bert-base-arabic-camelbert-msa`) es un modelo BERT base preentrenado exclusivamente sobre árabe estándar moderno (MSA) por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. Forma parte de la familia CAMeLBERT, que cubre también árabe dialectal, árabe clásico y una mezcla de las tres variantes, y se publicó junto al artículo "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models" (arXiv:2103.06678).

El modelo sigue la arquitectura transformer encoder de BERT base (12 capas, 768 dimensiones ocultas, 110 millones de parámetros) y se entrenó con el código original de Google sobre 107 GB de texto MSA (12.600 millones de palabras) procedente de Arabic Gigaword, Abu El-Khair, OSIAN, Wikipedia árabe y OSCAR. No es un modelo generativo: está pensado para ajuste fino en tareas de comprensión del lenguaje (NER, etiquetado morfosintáctico, análisis de sentimiento, identificación de dialecto, clasificación de poesía) o para extracción de representaciones y masked language modeling.

Esta réplica concreta del repositorio pertenece al usuario `ExclusiveMoviesOfficial` y no al repositorio oficial `CAMeL-Lab`; el contenido de la model card es idéntico al original. Es relevante como referencia de un encoder árabe sólido y ligero, aunque conviene descargarlo del repositorio oficial para garantizar integridad y mantenimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT base (12 capas, 768 hidden, 12 cabezas) |
| Parametros totales | 110 millones (BERT base, valor estandar de la arquitectura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible en la model card (compatible con cuantizacion estandar de transformers: int8, fp16, bf16) |
| Idiomas soportados | arabe (MSA, arabe estandar moderno) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pytorch_model.bin), TensorFlow y JAX/Flax; no se distribuye GGUF en el repo |

## Arquitectura y entrenamiento
BERT base estándar: 12 capas de transformer encoder con 768 dimensiones ocultas, 12 cabezas de atención y 110 millones de parámetros. Tokenizador WordPiece con vocabulario de 30.000 tokens entrenado sobre el corpus completo de 167 GB de la familia CAMeLBERT. El preprocesado elimina caracteres inválidos, normaliza espacios, descarta líneas sin caracteres árabes y elimina diacríticos y kashida con CAMeL Tools; no se aplica lowercasing ni stripping de acentos.

El preentrenamiento usó el código original de BERT de Google sobre una TPU v3-8 durante un millón de pasos. Los primeros 90.000 pasos emplearon batch de 1.024 y el resto batch de 256; el 90% de los pasos usó secuencias de 128 tokens y el 10% restante de 512. Se aplicó whole word masking con factor de duplicación 10, probabilidad de enmascarado 0,15, Adam con learning rate 1e-4, weight decay 0,01 y warmup de 10.000 pasos con decaimiento lineal. El corpus MSA concreto suma 107 GB y 12.600 millones de palabras.

## Capacidades
- Masked language modeling (predicción de tokens enmascarados) en árabe estándar moderno.
- Next sentence prediction, tal como se entrenó el modelo original.
- Extracción de embeddings contextuales para clasificación, NER, POS tagging y análisis de sentimiento tras ajuste fino.
- Identificación de dialecto y clasificación de poesía árabe (casos de uso citados por los autores).
- Ajuste fino supervisado con la librería transformers (PyTorch, TensorFlow y Flax).
- No soporta generación autoregresiva, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo thinking.
- Capacidad multilingüe limitada al árabe; no se reporta rendimiento en otros idiomas.

## Casos de uso
- Extracción de entidades nombradas (NER) en textos árabes: ajuste fino sobre el encoder para identificar personas, organizaciones y lugares en noticias o documentos administrativos, aprovechando el vocabulario de 30.000 tokens especializado en árabe.
- Etiquetado morfosintáctico (POS tagging): el modelo sirve como base para anotadores lingüísticos en pipelines de procesamiento de árabe, con secuencias de hasta 512 tokens.
- Análisis de sentimiento en reseñas y redes sociales en MSA: clasificación de polaridad tras añadir una cabeza de clasificación y ajustar sobre un corpus etiquetado.
- Identificación de dialecto árabe: comparar la variante MSA con las variantes DA y CA de la familia CAMeLBERT para tareas de enrutamiento lingüístico.
- Búsqueda semántica y recuperación de documentos en árabe: usar los embeddings del encoder para indexar y comparar pasajes mediante similitud vectorial.
- Filtrado y moderación de contenido en árabe: clasificación de textos tóxicos o spam con un clasificador ajustado sobre las representaciones del modelo.
- Clasificación de poesía árabe: tarea citada explícitamente por los autores como adecuada para ajuste fino.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía y no reporta métricas numéricas para este checkpoint.

## Requisitos de hardware
- VRAM estimada en fp32: aproximadamente 440 MB para los pesos (110 M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica menos de 2 GB para inferencia en batch pequeño.
- VRAM estimada en fp16/bf16: aproximadamente 220 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para inferencia de baja latencia.
- GPU recomendadas para ajuste fino: RTX 3090/4090, A100 o H100 si se entrena con batches grandes y secuencias de 512 tokens.
- Opciones de despliegue: transformers (PyTorch/TensorFlow/Flax), ONNX Runtime, TorchScript, y servidores de inferencia estándar (Triton, TGI para encoders). No se distribuye GGUF en el repo, aunque es convertible con herramientas de la comunidad.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en milisegundos por secuencia en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Variante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT-MSA (este) | 110 M | 512 | MSA | Apache 2.0 | Hugging Face (repo no oficial) |
| CAMeLBERT-Mix | 110 M | 512 | CA+DA+MSA | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-DA | 110 M | 512 | Dialectal | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-CA | 110 M | 512 | Clasico | Apache 2.0 | Hugging Face (CAMeL-Lab) |

No se dispone de datos de benchmarks comparativos en la información proporcionada para contrastar rendimiento entre estas variantes.

## Limitaciones y advertencias
- Modelo exclusivamente encoder: no genera texto de forma autoregresiva, por lo que no es adecuado para chatbots ni generación libre.
- Entrenado solo con MSA; su rendimiento en dialectos o árabe clásico puede degradarse frente a las variantes DA y CA de la familia.
- Riesgo de sesgos presente en los corpus de origen (Gigaword, Wikipedia, OSCAR), que pueden reflejar desequilibrios editoriales y geográficos.
- Riesgo de alucinación en tareas de enmascarado: las predicciones son probabilísticas y pueden producir términos plausibles pero incorrectos.
- Ventana de contexto limitada a 512 tokens; documentos más largos requieren segmentación.
- Este repositorio es una réplica no oficial (`ExclusiveMoviesOfficial`) del modelo de `CAMeL-Lab`; se recomienda usar el repositorio oficial para garantizar integridad y soporte.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los corpus de entrenamiento subyacentes si redistribuye derivados.

## Enlaces
- Repositorio de esta réplica: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-msa
- Repositorio oficial: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-msa
- Paper: https://arxiv.org/abs/2103.06678
- Código de ajuste fino: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Implementación original de BERT: https://github.com/google-research/bert
