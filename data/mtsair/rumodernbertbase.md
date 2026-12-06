# MTSAIR/RuModernBertBase

## Resumen

RuModernBertBase es un encoder ModernBERT bilingüe ruso-inglés desarrollado por MTS AI. Se obtiene a partir del modelo multilingüe jhu-clsp/mmBERT-base mediante la sustitución de su vocabulario por uno BPE de 50.368 tokens y un preentrenamiento continuado con enmascaramiento (MLM) sobre aproximadamente 88.000 millones de tokens de texto web y código en ruso e inglés. El resultado es un encoder de 149.014.272 parámetros orientado a extracción de características, clasificación de texto, etiquetado de tokens y ranking.

La arquitectura ModernBertModel incorpora 22 capas de transformer con un tamaño oculto de 768, tamaño intermedio de 1.152 y 12 cabezas de atención, con una longitud máxima de secuencia configurada de 8.192 tokens (aunque el entrenamiento se realizó con secuencias de hasta 1.024 tokens). El modelo se distribuye en formato FP32 Safetensors bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de producción.

Su relevancia actual radica en la escasez de encoders ModernBERT especializados en ruso con ventanas de contexto largas y licencia permisiva. Frente a alternativas como RuBERT o variantes multilingües genéricas, RuModernBertBase ofrece un vocabulario adaptado al ruso, evaluación sistemática en RussianSuperGLUE y Encodechka, y una variante Triple-Merge que mejora ligeramente los resultados agregados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertModel (encoder transformer) |
| Parametros totales | 149.014.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens configurados; entrenado con hasta 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 Safetensors) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (FP32) |
| Capas transformer | 22 |
| Tamano oculto | 768 |
| Tamano intermedio | 1.152 |
| Cabezas de atencion | 12 |
| Vocabulario | 50.368 tokens (BPE) |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

RuModernBertBase es un encoder transformer de tipo ModernBERT con 22 capas, 768 dimensiones ocultas y 12 cabezas de atención. Se inicializa desde jhu-clsp/mmBERT-base: se reemplaza el vocabulario original por uno BPE de 50.368 tokens, copiando los embeddings de los tokens coincidentes, sumando los embeddings de los subwords originales para los tokens nuevos y mapeando los tokens especiales por rol. Las capas transformer y los pesos de normalización se conservan del modelo base.

El preentrenamiento continuado con MLM se realizó en dos etapas sobre aproximadamente 88.000 millones de tokens. La primera procesó unos 76.000 millones de tokens con una tasa de aprendizaje máxima de 5e-4; la segunda, unos 12.000 millones con un filtrado de texto más estricto y tasa de 1e-4. Ambas usaron un 15% de enmascaramiento y secuencias de hasta 1.024 tokens. La mezcla final de documentos fue 73,2% Russian FineWeb-2, 24,4% English FineWeb y 2,4% GitHub Code Clean.

## Capacidades

- Extracción de representaciones contextuales de tokens y de frases (feature-extraction).
- Clasificación de texto supervisada mediante cabezas entrenadas sobre el encoder.
- Etiquetado de tokens (NER, POS, chunking) con la cabeza correspondiente.
- Ranking y base para modelos de recuperación de información (retrieval).
- Experimentos con características congeladas (frozen features).
- Soporte bilingüe ruso-inglés.
- Procesamiento de secuencias largas de hasta 8.192 tokens a nivel de configuración.
- No incluye cabeza de predicción de etiquetas ni de tokens enmascarados: requiere entrenamiento adicional para esas tareas.

## Casos de uso

- Clasificación de tickets de soporte en ruso: se entrena una cabeza lineal sobre las representaciones del encoder para categorizar consultas de atención al cliente; el vocabulario BPE adaptado al ruso mejora la tokenización frente a modelos multilingües genéricos.
- Etiquetado de entidades en documentos rusos: con una cabeza de token classification se puede usar para extraer nombres, organizaciones y fechas en contratos o informes, aprovechando las 22 capas del encoder.
- Ranking de resultados de búsqueda: se usa como backbone para un cross-encoder de reordenación en un pipeline de búsqueda en ruso, validando pooling y calidad de ranking sobre datos propios.
- Detección de toxicidad y contenido inapropiado: los resultados de Encodechka muestran puntuaciones de 96,6 en toxicidad y 76,9 en inapropiado, lo que lo hace adecuado como extractor de características para moderación de contenido en ruso.
- Análisis de sentimiento en reseñas: con una cabeza de clasificación entrenada sobre el encoder se pueden procesar reseñas de producto o comentarios en ruso, usando la ventana de contexto para documentos largos.
- Clasificación de intenciones en asistentes conversacionales: las puntuaciones de intents (77,7) e intentsX (61,2) en Encodechka respaldan su uso como base para detección de intenciones en chatbots en ruso.
- Extracción de características para clustering y búsqueda semántica: las representaciones de frase obtenidas por mean pooling permiten agrupar documentos o construir índices vectoriales, con la advertencia de validar la calidad en datos propios.

## Benchmarks y rendimiento

Resultados de RussianSuperGLUE (precisión de validación en porcentaje, media de diez semillas):

| Tarea | Precisión (%) |
|---|---:|
| RCB | 52,32 ± 1,61 |
| PARus | 58,50 ± 1,84 |
| MuSeRC | 87,49 ± 0,72 |
| TERRa | 76,87 ± 1,21 |
| RUSSE | 96,66 ± 0,13 |
| RWSD | 57,21 ± 2,04 |
| DaNetQA | 70,00 ± 2,62 |
| Media | 71,29 |

Resultados de Encodechka (escala 0-100):

| Tarea | Puntuación |
|---|---:|
| STS-B | 68,9 |
| Paraphraser | 56,7 |
| XNLI | 34,7 |
| Sentiment | 76,1 |
| Toxicity | 96,6 |
| Inappropr. | 76,9 |
| Intents | 77,7 |
| IntentsX | 61,2 |
| FactRu | 46,3 |
| RuDReC | 46,9 |
| Media | 64,2 |

Comparativa interna de checkpoints MTS AI:

| Checkpoint | RussianSuperGLUE (%) | Encodechka |
|---|---:|---:|
| RuModernBertSmall | 66,61 | 60,8 |
| RuModernBertSmallTripleMerge | 67,07 | 60,4 |
| RuModernBertBase | 71,29 | 64,2 |
| RuModernBertBaseTripleMerge | 72,40 | 65,7 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB para los pesos (149 millones de parámetros), más memoria para activaciones según el tamaño de lote y la longitud de secuencia.
- En FP16/BF16 la huella de pesos se reduce a unos 0,3 GB, aunque el repositorio solo publica pesos FP32.
- Cabe en cualquier GPU de consumo con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) para lotes moderados; en secuencias de 8.192 tokens la memoria de activaciones crece de forma significativa.
- GPU recomendadas para producción: NVIDIA A100, H100 o L4 para lotes grandes y secuencias largas; RTX 4090 para desarrollo y prototipado.
- Opciones de despliegue: transformers (referencia), Text Embeddings Inference (el modelo incluye la etiqueta text-embeddings-inference), vLLM no aplica por ser encoder, y exportación a ONNX si se requiere.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RussianSuperGLUE | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RuModernBertBase | 149 M | 8.192 config. / 1.024 entrenamiento | 71,29% | Apache 2.0 | Hugging Face |
| RuModernBertBaseTripleMerge | 149 M | 8.192 config. / 1.024 entrenamiento | 72,40% | Apache 2.0 | Hugging Face |
| RuModernBertSmall | no disponible | no disponible | 66,61% | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La evaluación se centra en benchmarks rusos; el entrenamiento incluyó datos en inglés, pero no se reportan resultados específicos para inglés.
- Las etapas de adaptación de MTS AI usaron secuencias de hasta 1.024 tokens; la calidad con la longitud máxima configurada de 8.192 tokens está pendiente de evaluación.
- Para retrieval, es necesario validar el pooling y la calidad de ranking sobre datos propios; el ejemplo de mean pooling solo demuestra extracción de características.
- Una auditoría de datos encontró tres pares de validación de STS-B en inglés con etiquetas de similitud en el corpus de postentrenamiento; Encodechka contiene sus traducciones al ruso. Excluyendo STS-B, la mejora de la variante Triple-Merge se mantiene en 1,5 puntos sobre las otras nueve tareas.
- El modelo no incluye cabezas de clasificación ni de predicción de tokens enmascarados; requiere entrenamiento adicional para tareas supervisadas.
- Riesgo de sesgos inherente a los corpus web (FineWeb-2 y FineWeb) y a GitHub Code Clean, no cuantificado en la model card.
- Riesgo de alucinación no aplica directamente por ser un encoder sin generación, pero las representaciones pueden reflejar sesgos del corpus.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento subyacentes.

## Enlaces

- Hugging Face: https://huggingface.co/MTSAIR/RuModernBertBase
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante Triple-Merge: https://huggingface.co/MTSAIR/RuModernBertBaseTripleMerge
- Variante Small: https://huggingface.co/MTSAIR/RuModernBertSmall
- Variante Small Triple-Merge: https://huggingface.co/MTSAIR/RuModernBertSmallTripleMerge
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- RussianSuperGLUE: https://russiansuperglue.com/tasks/
- Encodechka: https://github.com/avidale/encodechka
