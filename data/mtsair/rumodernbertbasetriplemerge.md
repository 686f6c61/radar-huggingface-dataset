# MTSAIR/RuModernBertBaseTripleMerge

## Resumen
RuModernBertBaseTripleMerge es un encoder ModernBERT bilingüe ruso-inglés publicado por MTS AI, obtenido mediante la fusión por promedio de pesos de tres ramas de post-entrenamiento que parten todas ellas del checkpoint RuModernBertBase. El modelo resuelve el problema de obtener representaciones contextuales de alta calidad para ruso e inglés sin necesidad de reentrenar desde cero: las tres ramas exploran estrategias complementarias de post-entrenamiento (modelado de lenguaje causal, recuperación de continuaciones enmascaradas y detección de spans inyectados) y su media aritmética produce un único encoder bidireccional con la misma arquitectura y tokenizador que el modelo de partida.

Arquitecturalmente es un transformer encoder ModernBERT de 22 capas, dimensión oculta 768, 12 cabezas de atención y vocabulario de 50.368 tokens, con 149.014.272 parámetros y una longitud máxima configurada de 8.192 tokens. Se distribuye en safetensors FP32 bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que mejora de forma medible a su modelo base: +1,11 puntos porcentuales en la media de RussianSuperGLUE (72,40 % frente a 71,29 %) y +1,5 puntos en la media de Encodechka (65,7 frente a 64,2), manteniendo el coste de inferencia de un encoder base y sin añadir cabezas específicas de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertModel (transformer encoder bidireccional) |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens configurados (entrenamiento con secuencias de hasta 1.024 tokens) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors FP32 es convertible a FP16, BF16, INT8 e INT4 con herramientas estándar |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32) |

Otras especificaciones: 22 capas transformer, hidden size 768, intermediate size 1.152, 12 cabezas de atención, vocabulario de 50.368 tokens, pipeline `feature-extraction`, tamaño del repositorio 0,6 GB, configuración exportada con Transformers 5.24.1.

## Arquitectura y entrenamiento
El modelo es un encoder ModernBERT puro, sin decodificador ni cabezas de clasificación incluidas en la release. ModernBERT introduce mejoras sobre el encoder Transformer clásico como atención con rotación posicional (RoPE), alternancia entre atención global y local, y capas sin sesgo; la model card referencia el paper de ModernBERT (arXiv 2412.13663) y el de mmBERT (arXiv 2509.06888) como base conceptual.

El post-entrenamiento se organiza en tres ramas independientes inicializadas desde RuModernBertBase y entrenadas con diálogos del dataset ruso de ZeroAgency (ZeroAgency/ru-big-russian-dataset):

- **CLM50**: media de dos checkpoints. El primero aplica modelado de lenguaje causal sobre 90 millones de tokens objetivo correspondientes a respuestas del asistente; el segundo vuelve a atención bidireccional y realiza unos 10 millones de tokens de MLM sobre texto natural.
- **Future-CLS**: utiliza la representación `[CLS]` del contexto para que un encoder auxiliar recupere una continuación fuertemente enmascarada mientras el encoder principal aprende con MLM. El encoder auxiliar se descarta tras el entrenamiento.
- **Span injection**: combina MLM con la detección de un span sustituido por un fragmento procedente de otro diálogo y la localización de sus límites.

La fusión final (Triple-Merge) promedia las tres ramas con peso igual, dando lugar a un único encoder bidireccional. El paper asociado a la técnica CLM es "A Causal Language Modeling Detour Improves Encoder Continued Pretraining" (arXiv 2605.12438). No se especifica en la información disponible el uso de RLHF o DPO; el entrenamiento reportado es de preentrenamiento/post-entrenamiento auto-supervisado.

## Capacidades
- Extracción de características y generación de embeddings contextuales a nivel de token y de secuencia (mean pooling sobre tokens no padding).
- Backbone para clasificación de texto supervisada (clasificación de secuencias) y clasificación de tokens (NER, etiquetado).
- Backbone para ranking y para inicializar modelos de recuperación (retrieval) tras entrenamiento específico.
- Experimentos con características congeladas (frozen-feature) gracias a representaciones de calidad directamente utilizables.
- Soporte bilingüe ruso-inglés, con evaluación publicada en benchmarks rusos y entrenamiento que incluye datos en inglés.
- No incluye tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento; es un encoder, no un modelo generativo.
- No incluye cabezas entrenadas: para predicción de etiquetas o MLM se requiere añadir y entrenar la cabeza correspondiente.

## Casos de uso
- **Clasificación de tickets de soporte en ruso**: usar el encoder como backbone con una cabeza lineal de clasificación de categorías; sus 8.192 tokens de contexto permiten procesar hilos de conversación completos sin truncar, y la evaluación en RCB y DaNetQA respalda el rendimiento en tareas de comprensión.
- **Detección de toxicidad y contenido inapropiado en moderación**: la puntuación de 96,7 en la tarea de toxicidad de Encodechka con encoder congelado indica que las representaciones son directamente útiles para un clasificador ligero, lo que reduce coste de entrenamiento y latencia en producción.
- **Análisis de sentimiento en reseñas y redes sociales**: con 77,5 en la tarea de sentimiento de Encodechka, se puede desplegar un clasificador de sentimiento con pocas épocas de fine-tuning sobre datos propios del dominio.
- **Reconocimiento de entidades nombradas (NER)**: la tarea FactRu de Encodechka (52,3) y la arquitectura de token classification permiten fine-tuning para extracción de entidades en documentos rusos, con la ventaja de un vocabulario de 50.368 tokens adaptado al ruso.
- **Búsqueda semántica y recuperación de documentos**: generar embeddings de pasajes y consultas con mean pooling y entrenar una cabeza de ranking o un bi-encoder; la model card advierte de validar pooling y calidad de ranking en datos propios antes de producción.
- **Deduplicación y agrupación de textos multilingües ruso-inglés**: usar similitud coseno entre embeddings de secuencia para agrupar paráfrasis o duplicados; la tarea Paraphraser de Encodechka (57,2) da una referencia del rendimiento base en este tipo de similitud.
- **Clasificación de intenciones en asistentes conversacionales**: con 78,7 en Intents y 64,5 en IntentsX, sirve como base para enrutado de intenciones en chatbots en ruso, incluyendo dominios no vistos tras fine-tuning.

## Benchmarks y rendimiento
Resultados publicados en la model card. RussianSuperGLUE: exactitud de validación en porcentaje con desviación estándar sobre diez semillas. Encodechka: encoder congelado, métrica propia de cada tarea escalada a 0-100.

| Tarea RussianSuperGLUE | Exactitud (%) |
|---|---:|
| RCB | 52,55 ± 1,87 |
| PARus | 61,60 ± 4,84 |
| MuSeRC | 87,26 ± 0,58 |
| TERRa | 78,76 ± 0,78 |
| RUSSE | 97,07 ± 0,36 |
| RWSD | 56,18 ± 0,58 |
| DaNetQA | 73,41 ± 3,31 |
| Media | 72,40 |

| Tarea Encodechka | Puntuación (0-100) |
|---|---:|
| STS-B | 69,9 |
| Paraphraser | 57,2 |
| XNLI | 36,9 |
| Sentiment | 77,5 |
| Toxicity | 96,7 |
| Inappropr. | 77,7 |
| Intents | 78,7 |
| IntentsX | 64,5 |
| FactRu | 52,3 |
| RuDReC | 45,2 |
| Media | 65,7 |

Comparación con checkpoints de la misma familia:

| Checkpoint | RussianSuperGLUE (%) | Encodechka |
|---|---:|---:|
| RuModernBertSmall | 66,61 | 60,8 |
| RuModernBertSmallTripleMerge | 67,07 | 60,4 |
| RuModernBertBase | 71,29 | 64,2 |
| RuModernBertBaseTripleMerge | 72,40 | 65,7 |

## Requisitos de hardware
- VRAM estimada para inferencia: en FP32 los 149 millones de parámetros ocupan aproximadamente 0,6 GB de pesos; en FP16/BF16 unos 0,3 GB; en INT8 unos 0,15 GB; en INT4 unos 0,08 GB. A ello hay que sumar activaciones, que dependen de la longitud de secuencia y del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequeños; A100, H100, L40S o RTX 4090 son adecuadas para lotes grandes y secuencias largas. Para secuencias de 8.192 tokens conviene al menos 8-16 GB de VRAM según batch.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, incluso en FP32 para batches moderados.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` lo indican), vLLM no aplica al ser encoder, llama.cpp/Ollama no son la vía natural para un encoder ModernBERT aunque existen conversiones GGUF para embeddings; también es compatible con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 22 capas y 149 millones de parámetros, se espera un throughput alto en GPU moderna, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RussianSuperGLUE | Encodechka | Licencia |
|---|---:|---:|---:|---:|---|
| RuModernBertBaseTripleMerge | 149 M | 8.192 | 72,40 | 65,7 | Apache 2.0 |
| RuModernBertBase | 149 M | 8.192 | 71,29 | 64,2 | Apache 2.0 |
| RuModernBertSmallTripleMerge | no disponible | 8.192 | 67,07 | 60,4 | Apache 2.0 |
| RuModernBertSmall | no disponible | 8.192 | 66,61 | 60,8 | Apache 2.0 |

No se dispone en la información proporcionada de comparaciones con encoders rusos de otros proveedores (por ejemplo, ruBERT, ruRoBERTa o modelos de Sentence Transformers), por lo que no se incluyen cifras de esos modelos.

## Limitaciones y advertencias
- La evaluación publicada se centra en benchmarks rusos, aunque el entrenamiento incluyó datos en inglés; el rendimiento en inglés no está cuantificado en la model card.
- Las etapas de adaptación de MTS AI usaron secuencias de hasta 1.024 tokens, mientras que la configuración permite 8.192; la calidad en la longitud máxima configurada está pendiente de evaluar.
- Para recuperación, hay que validar el pooling y la calidad de ranking en datos propios; el ejemplo de mean pooling es solo un punto de partida para extracción de características.
- Una auditoría de datos detectó tres pares de validación de STS-B en inglés, con etiquetas de similitud, en el corpus de post-entrenamiento; Encodechka contiene sus traducciones al ruso. Excluyendo STS-B, la mejora de Triple-Merge sobre Base se mantiene en 1,5 puntos en las otras nueve tareas, pero existe una posible contaminación parcial en la métrica agregada.
- Al ser un encoder sin cabeza, no genera texto ni responde instrucciones; no debe usarse como modelo conversacional.
- Riesgo de sesgos y alucinación: al no ser generativo, el riesgo de alucinación se traslada a las cabezas que se entrenen encima; los sesgos del corpus ruso de ZeroAgency pueden propagarse a las representaciones.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no impone restricciones de campo de uso, pero conviene revisar los términos del dataset de entrenamiento por si imponen condiciones adicionales.
- El checkpoint se exportó con Transformers 5.24.1; versiones anteriores pueden requerir ajustes de configuración.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MTSAIR/RuModernBertBaseTripleMerge
- Modelo base: https://huggingface.co/MTSAIR/RuModernBertBase
- Variante Small: https://huggingface.co/MTSAIR/RuModernBertSmall
- Variante Small TripleMerge: https://huggingface.co/MTSAIR/RuModernBertSmallTripleMerge
- Dataset de entrenamiento: https://huggingface.co/datasets/ZeroAgency/ru-big-russian-dataset
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Paper sobre CLM en encoders: https://arxiv.org/abs/2605.12438
- Benchmark RussianSuperGLUE: https://russiansuperglue.com/tasks/
- Benchmark Encodechka: https://github.com/avidale/encodechka
