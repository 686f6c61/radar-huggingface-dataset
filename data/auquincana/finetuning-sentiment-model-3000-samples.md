# Auquincana/finetuning-sentiment-model-3000-samples

## Resumen

`finetuning-sentiment-model-3000-samples` es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de DistilBERT, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario Auquincana en Hugging Face y su propósito es la clasificación de sentimiento en textos cortos, presumiblemente en inglés dado que el modelo base es `distilbert-base-uncased`.

El modelo cuenta con 66.955.010 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,5 GB. La model card indica que fue entrenado sobre un conjunto de datos no especificado (denominado "3000-samples" por el nombre) durante 2 épocas con un learning rate de 2e-05, y reporta una precisión (accuracy) de 0,87 y un F1 de 0,8738 sobre el conjunto de evaluación.

Se trata de un modelo experimental de bajo perfil: cero descargas y cero "likes" en el momento de la consulta, con una model card generada automáticamente por el Trainer de Transformers y sin documentación adicional sobre el dataset, las etiquetas de clase o el uso previsto. Es relevante únicamente como ejemplo de ajuste fino ligero de DistilBERT para análisis de sentimiento, no como un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (modelo base `distilbert-base-uncased`, orientado a ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas obtenido por destilación de conocimiento a partir de BERT-base (12 capas), lo que reduce el número de parámetros a aproximadamente 66 millones y acelera la inferencia manteniendo una parte importante de las capacidades del modelo original. Sobre esta base se ha añadido una cabeza de clasificación de secuencia para la tarea de análisis de sentimiento.

El ajuste fino se realizó durante 2 épocas con batch size de 16 (tanto en entrenamiento como en evaluación), learning rate de 2e-05, scheduler lineal, semilla 42 y el optimizador AdamW en su variante fused (`ADAMW_TORCH_FUSED`, betas 0,9/0,999, epsilon 1e-08). El nombre del modelo sugiere un conjunto de entrenamiento de unas 3000 muestras, aunque la model card no documenta la composición del dataset, el número de etiquetas ni el proceso de anotación. No se menciona uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en un modelo de clasificación de este tamaño. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto para análisis de sentimiento (positivo/negativo u otras etiquetas no documentadas).
- Inferencia rápida y ligera gracias a la arquitectura destilada de 6 capas.
- Generación de probabilidades por clase mediante la cabeza de clasificación, apta para umbrales configurables.
- No soporta generación de texto, razonamiento, código ni matemáticas: es un modelo exclusivamente discriminativo.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base `uncased` está orientado al inglés.
- No dispone de modo "thinking", visión ni audio.

## Casos de uso

- Análisis de opiniones de clientes: clasificar reseñas o comentarios cortos en inglés como positivos o negativos para alimentar dashboards de satisfacción, aprovechando el bajo coste computacional de DistilBERT.
- Moderación de contenido en foros: filtrar mensajes con tono negativo o tóxico como primera capa de un pipeline de moderación, dado que el modelo procesa textos cortos con baja latencia.
- Enrutamiento de tickets de soporte: etiquetar automáticamente el sentimiento de correos o mensajes entrantes para priorizar casos insatisfechos hacia agentes humanos.
- Monitorización de redes sociales: procesar grandes volúmenes de menciones o tuits en lotes (batch inference) en CPU, ya que el modelo de 66 M de parámetros cabe holgadamente en memoria.
- Análisis de encuestas NPS: clasificar respuestas abiertas de cuestionarios para agregar sentimiento por segmento de cliente.
- Prototipado rápido y experimentación académica: servir como línea base reproducible de fine-tuning de DistilBERT para comparar con otros conjuntos de datos o hiperparámetros en trabajos de investigación.
- Preetiquetado en pipelines de anotación: generar etiquetas preliminares que los anotadores humanos revisan y corrigen, reduciendo el coste de creación de datasets.

## Benchmarks y rendimiento

La model card declara resultados sobre el conjunto de evaluación del propio autor (no comparables con benchmarks públicos estándar):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,3491 |
| Accuracy | 0,87 |
| F1 | 0,8738 |

El model-index del repositorio no contiene resultados adicionales. No se han publicado resultados de benchmarks públicos (MMLU, GLUE, SST-2, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB solo para pesos (66,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica menos de 1 GB.
- En fp16: aproximadamente 135 MB de pesos.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU y en dispositivos Apple Silicon.
- GPU recomendadas para alto throughput: T4, L4, A10G o A100 si se procesan millones de documentos en lote; para uso individual, cualquier GPU moderna es suficiente.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el repo está marcado como `text-embeddings-inference` y `endpoints_compatible`), TorchServe, FastAPI con ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput de miles de documentos por segundo en GPU moderna en batch, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `finetuning-sentiment-model-3000-samples` | 66,9 M | no disponible | apache-2.0 | Hugging Face | Accuracy 0,87 en eval propio; dataset no documentado |
| `distilbert-base-uncased-finetuned-sst-2-english` | 67 M | 512 tokens | apache-2.0 | Hugging Face | Modelo de referencia de Hugging Face para sentimiento en inglés, entrenado sobre SST-2 |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 tokens | no disponible | Hugging Face | RoBERTa ajustado para sentimiento en tuits, tres clases |
| `finiteautomata/bertweet-base-sentiment-analysis` | ~135 M | 128 tokens | no disponible | Hugging Face | BERTweet para sentimiento en redes sociales |

La comparación directa con estos modelos es limitada porque el modelo evaluado no publica resultados sobre benchmarks estándar como SST-2, y su conjunto de evaluación es privado.

## Limitaciones y advertencias

- La model card está generada automáticamente e indica "More information needed" en descripción, usos previstos y datos de entrenamiento: no se conoce el dataset, las etiquetas ni el dominio de aplicación.
- Riesgo elevado de sobreajuste y de baja generalización: solo 3000 muestras y 2 épocas, con una única métrica de evaluación sobre un split no documentado.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible evaluar sesgos de género, raza o dominio.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Idiomas: el modelo base es `uncased` en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento traslada al usuario la responsabilidad de validar el modelo en su dominio.
- Cero descargas y cero interacciones: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- No apto como componente crítico en producción sin una evaluación previa sobre datos propios y sin conocer las etiquetas de salida exactas (la model card no las enumera).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Auquincana/finetuning-sentiment-model-3000-samples
- Modelo base DistilBERT: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
