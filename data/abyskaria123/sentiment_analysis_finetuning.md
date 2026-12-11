# abyskaria123/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificación de texto obtenido mediante ajuste fino de distilbert-base-uncased, la versión destilada de BERT desarrollada por Hugging Face. Lo publica el usuario abyskaria123 en Hugging Face y su propósito declarado es el análisis de sentimiento, aunque la model card no especifica el conjunto de datos utilizado ni las etiquetas concretas del clasificador. Con 66.955.010 parámetros, es un modelo encoder-only compacto, pensado para inferencia rápida y económica en tareas de clasificación de secuencias cortas.

El modelo declara métricas de evaluación razonables para su tamaño: una pérdida de 0,3346, una exactitud de 0,8833 y un F1 de 0,8867 sobre un conjunto de evaluación no documentado. Estos valores son orientativos, ya que no se detalla la composición del dataset ni el número de clases, lo que limita la comparabilidad con otros clasificadores de sentimiento.

Su relevancia práctica es la de un ejemplo reproducible de ajuste fino con la librería Transformers (generado automáticamente por el Trainer) sobre una arquitectura bien conocida. Resulta útil como punto de partida para tareas de clasificación binaria o multiclase de sentimiento en inglés, pero no debe considerarse un modelo listo para producción sin una evaluación propia sobre el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas como bitsandbytes u ONNX) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder-only de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base. Emplea tokenización WordPiece con vocabulario uncased y está diseñado para clasificación de secuencias mediante una cabeza lineal sobre el token [CLS]. El ajuste fino se realizó con la librería Transformers 5.24.1 y PyTorch 2.14.1, usando el Trainer con los siguientes hiperparámetros: learning rate de 2e-05, batch size de 16 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas.

No se documenta el conjunto de entrenamiento: la model card indica "unknown dataset" y deja sin completar las secciones de descripción, usos previstos y datos de entrenamiento. Tampoco se especifica si hubo técnicas de alineación adicionales (RLHF, DPO) ni el número de tokens de entrenamiento, algo esperable en un ajuste fino supervisado de clasificación.

## Capacidades

- Clasificación de texto (pipeline text-classification): asigna una etiqueta de sentimiento a una secuencia de entrada.
- Análisis de sentimiento sobre textos cortos en inglés, presumiblemente binario o multiclase (las etiquetas no se documentan).
- Inferencia rápida en CPU y GPU de gama baja gracias a su tamaño reducido (66,9 M de parámetros).
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (según los tags del repositorio).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento explícito (thinking mode).
- No tiene capacidades de visión ni audio.
- Capacidades multilingües no declaradas; el modelo base es uncased en inglés.

## Casos de uso

- Análisis de opiniones de clientes: clasificar reseñas o tickets de soporte como positivos o negativos para priorizar la atención y detectar insatisfacción de forma automatizada, aprovechando el bajo coste de inferencia del modelo.
- Monitorización de redes sociales: procesar grandes volúmenes de publicaciones cortas en tiempo casi real con un modelo de 66 M de parámetros que se ejecuta en CPU sin GPU dedicada.
- Filtrado de comentarios en plataformas: moderar automáticamente comentarios con tono negativo o tóxico como primera capa de un sistema de moderación, derivando los casos dudosos a revisión humana.
- Enriquecimiento de datos para analítica: etiquetar corpus de texto con polaridad de sentimiento para construir dashboards de percepción de marca o estudios de mercado.
- Prototipado rápido de pipelines NLP: servir como baseline reproducible en experimentos de clasificación antes de invertir en modelos mayores, dado que el ajuste fino parte de una arquitectura estándar y bien documentada.
- Clasificación por lotes en entornos con recursos limitados: procesar datasets completos en máquinas sin GPU, por ejemplo en entornos de CI o servidores pequeños, gracias a su reducida huella de memoria.

## Benchmarks y rendimiento

El autor declara resultados en el conjunto de evaluación, sin especificar el dataset ni el número de clases:

| Metrica | Valor |
|---|---|
| Loss | 0,3346 |
| Accuracy | 0,8833 |
| F1 | 0,8867 |

El model-index del repositorio no contiene resultados adicionales. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SST-2, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB para los pesos; en FP16, unos 135 MB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una GPU de gama baja acelera el procesamiento por lotes. Para alto throughput, una T4 o A10 es más que suficiente.
- Opciones de despliegue: Transformers con pipeline de text-classification, Text Embeddings Inference, ONNX Runtime, o exportación a llama.cpp no aplica (no es un modelo generativo). También es compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en lotes sobre CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentiment_analysis_finetuning | 66,9 M | 512 tokens | Clasificación de sentimiento | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Clasificación de sentimiento (SST-2) | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Clasificación de texto (base) | MIT | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Clasificación de texto (base) | apache-2.0 | Hugging Face |

Frente a distilbert-base-uncased-finetuned-sst-2-english, este modelo no documenta el dataset de entrenamiento ni las etiquetas, lo que dificulta una comparación rigurosa de rendimiento. RoBERTa-base y BERT-base ofrecen más parámetros y, en general, mayor capacidad, a costa de un mayor coste de inferencia. La ventaja principal de este modelo es su tamaño reducido y su licencia permisiva.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce la composición, el dominio y el número de clases, lo que impide garantizar la generalización a datos reales.
- Métricas de evaluación sin contexto: la exactitud y el F1 declarados no son comparables con benchmarks estándar al no especificarse el conjunto de evaluación.
- Riesgo de sesgos heredados: al derivar de distilbert-base-uncased, puede reproducir sesgos presentes en el corpus original de BERT (texto web en inglés).
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio.
- Limitación de idioma: el modelo base es uncased en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Límite de contexto de 512 tokens: los textos más largos deben truncarse, lo que puede perder información relevante para la clasificación.
- Uso comercial permitido por la licencia apache-2.0, pero se recomienda validar el modelo sobre el dominio objetivo antes de desplegarlo en producción.
- Model card incompleta: las secciones de usos previstos, limitaciones y datos de entrenamiento no están rellenadas, lo que reduce la trazabilidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abyskaria123/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Librería Transformers: https://github.com/huggingface/transformers
