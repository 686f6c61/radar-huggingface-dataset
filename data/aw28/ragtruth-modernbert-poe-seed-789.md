# aw28/ragtruth-modernbert-poe-seed-789

## Resumen

`aw28/ragtruth-modernbert-poe-seed-789` es un modelo de clasificación de tokens (token-classification) publicado en Hugging Face por el usuario `aw28`, construido sobre la arquitectura ModernBERT y empaquetado con la librería `transformers` en formato `safetensors`. El identificador sugiere un ajuste fino orientado a la detección de alucinaciones o verificabilidad de afirmaciones en el contexto de RAG (el prefijo "ragtruth" remite al conocido conjunto de datos de evaluación de veracidad en respuestas generadas), con una semilla concreta de entrenamiento ("seed-789") y un posible componente de "poe" (probablemente *product of experts* o *proof of evidence*, no confirmado).

El modelo cuenta con 149.606.402 parámetros en pesos completos según los metadatos del Hub y un tamaño de repositorio de 0,6 GB, lo que es coherente con un encoder de la familia ModernBERT de tamaño base. Al ser un modelo de clasificación de tokens, su función principal es etiquetar fragmentos de texto (por ejemplo, marcar tokens o spans como soportados o no soportados por evidencia), no generar texto libre.

Su relevancia radica en que los modelos de la familia ModernBERT están diseñados para contextos largos (hasta 8.192 tokens en las variantes publicadas) con atención eficiente, lo que los hace adecuados para tareas de verificación sobre documentos extensos y contextos recuperados en pipelines RAG. No obstante, la model card está completamente sin rellenar (plantilla por defecto de Hugging Face), por lo que la mayoría de los detalles de entrenamiento, licencia e idiomas no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención eficiente; inferido de la etiqueta `modernbert`) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las variantes publicadas de ModernBERT soportan hasta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a 8/4 bits posible con herramientas estándar, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Libreria | transformers |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer de la familia BERT modernizada que incorpora rotary positional embeddings (RoPE), atención con FlashAttention-2, capas de normalización mejoradas y una arquitectura optimizada para contextos largos. Con 149,6 millones de parámetros, corresponde al tamaño "base" de la familia. Al tratarse de un modelo de token-classification, la cabeza de salida es una capa de clasificación por token (probablemente BIO o similar para extracción de spans).

No hay información disponible sobre el conjunto de datos de entrenamiento, el número de tokens vistos, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF, DPO o aprendizaje supervisado clásico. El nombre del repositorio sugiere un ajuste sobre datos de tipo RAGTruth (evaluación de fidelidad de afirmaciones en respuestas RAG), pero esto no está confirmado en la model card, que es la plantilla automática de Hugging Face sin contenido específico. Tampoco se documenta ninguna innovación técnica adicional más allá de las propias de ModernBERT.

## Capacidades

- Clasificación de tokens a nivel de span: etiquetado de fragmentos de texto, presumiblemente para verificación de afirmaciones o detección de contenido no soportado por evidencia.
- Procesamiento de contextos largos: al heredar la arquitectura ModernBERT, es adecuado para secuencias extensas (hasta 8.192 tokens en las variantes publicadas), aunque este dato no está confirmado para este checkpoint concreto.
- Extracción de información estructurada: al ser un modelo de token-classification, puede usarse para NER, detección de spans de evidencia o marcado de segmentos.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso por sí mismo.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades de visión, audio o modo "thinking": no disponibles.

## Casos de uso

- Verificación de fidelidad en pipelines RAG: el modelo puede etiquetar tokens o spans de una respuesta generada como soportados o no soportados por los documentos recuperados, integrándose como paso de post-procesado para detectar alucinaciones antes de mostrar la respuesta al usuario.
- Detección de afirmaciones no fundamentadas en resúmenes automáticos: aplicado sobre resúmenes generados por LLM, permite marcar qué frases carecen de respaldo en el texto fuente, útil en entornos legales, sanitarios o financieros donde la trazabilidad es crítica.
- Extracción de evidencia en sistemas de QA documental: dado un contexto largo y una pregunta, el modelo puede señalar los spans relevantes que sustentan la respuesta, facilitando la citación automática.
- Auditoría de contenido generado en producción: como filtro previo a la publicación de respuestas de un chatbot, marcando segmentos sospechosos para revisión humana.
- Anotación asistida de datasets de veracidad: uso como preetiquetador en la construcción de corpus de detección de alucinaciones, reduciendo el coste de anotación manual.
- Clasificación de spans en documentos largos: gracias a la ventana de contexto de ModernBERT, puede procesar contratos, informes o artículos completos sin truncamiento agresivo, identificando fragmentos que requieren verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (149,6 M de parámetros × 4 bytes), unos 0,3 GB en fp16/bf16 y menos de 0,2 GB en cuantización de 8 bits. El tamaño del repositorio (0,6 GB) confirma que los pesos caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 e incluso en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: `transformers` (Pipeline de token-classification), ONNX Runtime, y exportación a GGUF para llama.cpp si se requiere. vLLM y TGI no son la opción natural para un encoder de clasificación, aunque pueden servir para servir el modelo con batching.
- Latencia y throughput estimados: no disponible (no publicados por el autor). Para un encoder de 150 M de parámetros en una GPU moderna, se espera latencia de milisegundos por secuencia corta y throughput de cientos a miles de secuencias por segundo con batching, pero son estimaciones generales no verificadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aw28/ragtruth-modernbert-poe-seed-789` | 149,6 M | no disponible | token-classification | no disponible | Hugging Face (0 descargas) |
| ModernBERT-base (AnswerDotAI) | ~149 M | 8.192 tokens | encoder base (fine-tuneable) | MIT (según publicación original) | Hugging Face |
| DeBERTa-v3-base | ~184 M | 512 tokens | encoder base | MIT | Hugging Face |
| RoBERTa-base | ~125 M | 512 tokens | encoder base | MIT | Hugging Face |

La comparativa se limita a encoders de tamaño similar, ya que no se conocen checkpoints públicos equivalentes específicos para detección de alucinaciones en RAG con esta configuración exacta. ModernBERT-base ofrece contexto mucho más largo que DeBERTa-v3 y RoBERTa, lo que es una ventaja para tareas de verificación sobre documentos extensos.

## Limitaciones y advertencias

- Model card vacía: toda la información sobre entrenamiento, datos, licencia e idiomas está sin rellenar, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto, pero sus etiquetas pueden ser incorrectas en dominios no representados en el entrenamiento; no hay métricas publicadas que cuantifiquen su precisión.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de dominio, idioma o demografía.
- Limitaciones de contexto e idioma: no confirmadas; si hereda ModernBERT, el contexto sería de hasta 8.192 tokens, pero no está verificado para este checkpoint.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa; se recomienda tratar el modelo como experimental.
- Nombre del repositorio con semilla específica ("seed-789"): sugiere que forma parte de una serie de experimentos; puede no ser la mejor variante de la familia.

## Enlaces

- Hugging Face: https://huggingface.co/aw28/ragtruth-modernbert-poe-seed-789
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Documentación de ModernBERT (referencia de arquitectura, no vinculada directamente al modelo): no disponible en la información proporcionada.
