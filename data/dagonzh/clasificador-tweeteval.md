# dagonzh/clasificador-tweeteval

## Resumen

clasificador-tweeteval es un modelo de clasificación de texto en español obtenido mediante fine-tuning supervisado del checkpoint mrm8488/electricidad-base-discriminator, un ELECTRA base preentrenado en castellano. Lo publica el usuario dagonzh en Hugging Face y su propósito declarado es la clasificación de tuits, presumiblemente en el marco del benchmark TweetEval, aunque la model card no documenta ni el dataset exacto ni las etiquetas utilizadas.

El modelo cuenta con 109.853.187 parámetros (aproximadamente 110 millones) y se distribuye en formato safetensors dentro de un repositorio de 0,4 GB. La arquitectura es la de ELECTRA base: un transformer encoder con discriminador de tokens, adaptado aquí como cabeza de clasificación de secuencias. Al derivar de Electricidad, hereda el vocabulario y el tokenizador del español, lo que lo hace directamente utilizable para texto en castellano sin ajustes de tokenización.

Su relevancia es limitada y muy específica: se trata de un artefacto de experimentación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas especificados y con una model card generada automáticamente por el Trainer de Hugging Face que deja múltiples secciones como "More information needed". Su interés práctico reside en servir como punto de partida reproducible para tareas de clasificación de tuits en español, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA base (transformer encoder con discriminador de tokens), con cabeza de clasificación de secuencias |
| Parametros totales | 109.853.187 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del ELECTRA base de origen es de 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar vía transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base Electricidad está preentrenado en español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ELECTRA base: un transformer encoder de 12 capas con atención completa, preentrenado por mrm8488 sobre corpus en español mediante el objetivo de detección de tokens reemplazados (replaced token detection), que sustituye el enmascaramiento clásico de MLM por una tarea de discriminación binaria token a token. Sobre ese checkpoint se añade una cabeza de clasificación y se realiza un fine-tuning supervisado completo, no un ajuste de adaptadores.

Los hiperparámetros documentados son: learning rate 5e-5, batch size de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal, 3 épocas y un total de 2.139 pasos de entrenamiento. El dataset de entrenamiento no se especifica ("unknown dataset" en la model card), aunque el nombre del modelo sugiere el benchmark TweetEval. No se documenta ningún proceso de RLHF, DPO ni innovación técnica adicional; el pipeline es el estándar de `Trainer` de Transformers 5.26.0 con PyTorch 2.14.1.

La curva de entrenamiento muestra sobreajuste moderado: la pérdida de entrenamiento baja de 0,8508 a 0,5306 entre la época 1 y la 3, mientras la pérdida de validación se estanca (0,7346, 0,6982 y 0,7332) y la accuracy de validación oscila entre 0,6815, 0,712 y 0,71. El mejor punto de validación se alcanza en la época 2.

## Capacidades

- Clasificación de texto de secuencia completa (pipeline `text-classification`) con una única etiqueta de salida por entrada.
- Especialización presumible en clasificación de tuits en español, dado el nombre del modelo y el checkpoint base.
- Manejo de texto en castellano gracias al tokenizador y vocabulario heredados de Electricidad.
- No dispone de generación de texto: es un encoder discriminativo, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- No se documentan capacidades multilingües más allá del español del modelo base.

## Casos de uso

- Clasificación de sentimiento en tuits en español: el modelo puede asignar una etiqueta por publicación en pipelines de monitorización de marca, siempre que se valide antes la taxonomía real de etiquetas del checkpoint, que la model card no detalla.
- Moderación de contenido en redes sociales: como clasificador binario o multiclase de toxicidad o discurso de odio, aprovechando su entrenamiento sobre datos tipo TweetEval; requiere recalibración y auditoría de sesgos antes de cualquier uso real.
- Análisis de opinión a escala en estudios académicos: permite procesar corpus de tuits en castellano con un coste computacional bajo (110 M de parámetros) y desplegarlo en CPU para volúmenes moderados.
- Filtrado previo en pipelines de datos: actuar como clasificador de primera etapa para separar publicaciones relevantes de ruido antes de pasarlas a un modelo mayor o a un LLM.
- Prototipado rápido de tareas de clasificación en español: sirve como baseline reproducible para comparar contra fine-tunings propios de RoBERTa-BNE, MarIA o BETO en experimentos de investigación.
- Extracción de señal en cuadros de mando sociales: integrar la salida del clasificador como característica numérica en un sistema de analítica de tendencias o de alerta temprana.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). Los únicos datos numéricos publicados son los de validación durante el entrenamiento, declarados por el autor:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Training loss | 0,8508 | 0,7009 | 0,5306 |
| Validation loss | 0,7346 | 0,6982 | 0,7332 |
| Accuracy | 0,6815 | 0,712 | 0,71 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de TweetEval) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos, más activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16 o bf16: alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior ofrece throughput muy alto para este tamaño. Para lotes grandes, A100 o H100 son innecesarias pero válidas.
- Cabe en GPU consumer y también en CPU: con 110 M de parámetros, la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: pipeline de `transformers`, `TextClassificationPipeline`, servidores de inferencia compatibles con endpoints (el modelo está marcado como `endpoints_compatible`), exportación a ONNX o cuantización dinámica con PyTorch para reducir latencia en CPU. No se documenta soporte GGUF ni integración con Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| clasificador-tweeteval (este) | 109,9 M | no disponible | no disponible | Hugging Face, 0 descargas | Fine-tuning de Electricidad base sobre dataset no documentado |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 tokens (ELECTRA base) | no disponible en esta ficha | Hugging Face | Checkpoint base en español del que deriva este modelo |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | no disponible en esta ficha | Hugging Face | BERT base en español, alternativa habitual para clasificación |
| MarIA (PlanTL-GOB-ES/roberta-base-bne) | ~125 M | 512 tokens | no disponible en esta ficha | Hugging Face | RoBERTa base entrenado con corpus de la BNE |

La comparación de rendimiento con estas alternativas no está disponible: el autor no publica métricas sobre TweetEval ni sobre ningún otro conjunto estándar, por lo que no es posible establecer una jerarquía objetiva.

## Limitaciones y advertencias

- La model card es automática y está incompleta: no especifica dataset, etiquetas, idioma ni dominio de aplicación, lo que impide conocer con certeza qué predice el modelo.
- Sin licencia declarada: no hay autorización explícita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Accuracy de validación de 0,71 sobre un conjunto no documentado; no es un indicador fiable de rendimiento en dominios distintos al de entrenamiento.
- Señales de sobreajuste: la pérdida de validación repunta en la época 3 mientras la de entrenamiento sigue bajando.
- Riesgo de sesgos heredados del corpus de preentrenamiento de Electricidad y del dataset de tuits, no auditados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Contexto limitado al del ELECTRA base (habitualmente 512 tokens), aunque no confirmado en la ficha.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- No apto para generación, razonamiento, agentes ni tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dagonzh/clasificador-tweeteval
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales asociados a este modelo.
