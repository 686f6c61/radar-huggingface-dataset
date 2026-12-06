# ezuk/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificación de texto publicado por el usuario ezuk en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base distilbert-base-uncased de DistilBERT, la variante destilada de BERT desarrollada por Hugging Face. El nombre sugiere que el ajuste se ha realizado sobre el corpus de críticas de cine de Rotten Tomatoes, aunque la model card no documenta explícitamente el conjunto de datos de entrenamiento ni las etiquetas de clasificación utilizadas.

El modelo cuenta con 66.955.010 parámetros totales y se distribuye en formato safetensors bajo licencia Apache 2.0. Su tamaño reducido lo hace adecuado para tareas de clasificación de texto en entornos con recursos limitados, incluyendo inferencia en CPU y despliegues de baja latencia.

La relevancia de esta ficha es limitada: se trata de un modelo de nicho con escasa documentación, sin resultados de evaluación publicados y con un número muy bajo de descargas (84). No obstante, su licencia permisiva y su arquitectura bien conocida lo convierten en un punto de partida potencial para tareas de análisis de sentimiento en dominios similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, una arquitectura transformer de tipo encoder con 6 capas, resultado de la destilación del conocimiento de BERT-base. DistilBERT reduce el número de parámetros aproximadamente un 40 % respecto a BERT-base manteniendo alrededor del 97 % de su rendimiento en tareas de comprensión del lenguaje, según los datos publicados originalmente por Hugging Face. El modelo base es distilbert-base-uncased, con vocabulario en minúsculas y entrenado originalmente en inglés.

El ajuste fino se realizó con los siguientes hiperparámetros declarados en la model card: learning rate de 2e-05, batch size de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas de entrenamiento. Se utilizaron Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de clasificación de este tamaño).

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, orientado a asignar una etiqueta a una secuencia de entrada.
- Análisis de sentimiento: por el nombre del modelo (Rotten Tomatoes), es plausible que clasifique críticas de cine en categorías de sentimiento, aunque las etiquetas exactas no están documentadas.
- Codificación de texto: puede emplearse como extractor de embeddings contextuales para tareas posteriores.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo).
- Capacidades multilingües: no declaradas; el modelo base es uncased en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Análisis de sentimiento de críticas de cine: el modelo puede clasificar reseñas de películas en categorías positivas o negativas, aprovechando su ajuste sobre un corpus presumiblemente relacionado con Rotten Tomatoes. Adecuado por su tamaño reducido y su especialización de dominio.
- Moderación de reseñas en plataformas de contenido: integrado en un pipeline de preprocesado, puede filtrar o priorizar reseñas según su tono antes de la revisión humana.
- Enrutamiento de feedback de usuarios: en un sistema de atención al cliente, clasificar mensajes entrantes por polaridad para dirigirlos al equipo adecuado.
- Análisis de opiniones en redes sociales: procesar grandes volúmenes de texto corto en batch, gracias a la baja huella computacional de un modelo de 67 millones de parámetros.
- Extracción de señales para sistemas de recomendación: usar la predicción de sentimiento como característica adicional en un motor de recomendación de películas.
- Prototipado rápido en investigación: servir como baseline de clasificación en experimentos de PLN, dado su formato safetensors y su compatibilidad con la librería transformers y text-embeddings-inference.
- Inferencia en CPU o dispositivos de borde: su tamaño permite despliegues en entornos sin GPU, aunque no se han publicado mediciones de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada con la lista de resultados vacía, por lo que no existen métricas oficiales de precisión, F1, MMLU, HumanEval ni GSM8K asociadas a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp32 (67 M de parámetros × 4 bytes), alrededor de 135 MB en fp16 y unos 70 MB en int8. Estas cifras son estimaciones a partir del recuento de parámetros, no mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; no se requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (declarado en los tags), y potencialmente ONNX Runtime o llama.cpp no aplican al ser un encoder; vLLM y TGI están orientados a modelos generativos y no son la vía natural para este modelo.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ezuk/distilbert-rotten-tomatoes | 66,9 M | no disponible | Clasificación de texto | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Análisis de sentimiento | Apache 2.0 | Hugging Face |
| roberta-base | ~125 M | 512 tokens | Clasificación de texto | MIT | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | Clasificación de texto | Apache 2.0 | Hugging Face |

La comparación se limita a modelos de la misma familia y tamaño, ya que no se dispone de resultados de evaluación del modelo analizado que permitan contrastar rendimiento numérico.

## Limitaciones y advertencias

- Documentación insuficiente: la model card está generada automáticamente y no especifica el dataset de entrenamiento, las etiquetas de clasificación ni el idioma de los datos.
- Sin métricas de evaluación: no hay resultados de validación publicados, por lo que se desconoce su precisión real y su posible sobreajuste.
- Sesgos: al derivar de distilbert-base-uncased, hereda los sesgos presentes en los corpus web en inglés utilizados para preentrenar el modelo base; no se han documentado análisis de sesgo específicos.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas o poco calibradas en dominios alejados del corpus de entrenamiento.
- Limitaciones de contexto e idioma: el modelo base está entrenado en inglés y limita la entrada a 512 tokens; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero se recomienda verificar la procedencia del dataset de ajuste fino, no documentada, por posibles restricciones de los datos de origen.
- Caveat para producción: con 84 descargas y sin validación externa, no se recomienda su uso en producción sin una evaluación previa sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ezuk/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentación de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
