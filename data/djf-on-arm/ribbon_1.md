# DJF-on-arm/RIBBON_1

## Resumen

RIBBON1 (RWKV Integrated Bidirectional Backbone with Output Network) es un modelo experimental de clasificación multi-etiqueta de emociones en texto, desarrollado por el usuario DJF-on-arm. No se trata de un modelo generativo al uso, sino de una arquitectura de clasificación construida sobre el backbone RWKV7-Goose-Pile-168M-HF: el modelo base procesa la secuencia y sus representaciones se pasan a una serie de capas adicionales (atención multi-cabeza, GRU bidireccional y pooling) que desembocan en una cabeza de clasificación de 28 categorías emocionales.

El problema que aborda es el etiquetado simultáneo de múltiples emociones en un mismo texto, algo que los clasificadores de etiqueta única no resuelven. Para ello emplea una función de pérdida BCEWithLogitsLoss que trata cada emoción como una predicción binaria independiente. El modelo se entrenó sobre el dataset go_emotions de Google Research.

Es relevante como ejemplo de reutilización de un backbone de estado recurrente (RWKV-7) para una tarea discriminativa, combinando procesamiento recurrente con atención y recurrencia bidireccional. Con 168M de parámetros en el backbone y un repositorio de 1,1 GB, está pensado para experimentación, no para producción. La model card no documenta métricas de rendimiento ni detalles del proceso de entrenamiento (épocas, hiperparámetros, partición de datos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (backbone) + Multi-Head Attention (8 cabezas) + GRU bidireccional de 2 capas + pooling aditivo y max pooling enmascarado + cabeza de clasificación |
| Parametros totales | 168M en el backbone RWKV-7; total del modelo completo no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura parte del backbone RWKV-7 de 168M de parámetros, del que se toma el `last_hidden_state` para obtener representaciones a nivel de token de dimensión `hidden_size`. Sobre esas representaciones se apila una capa `MultiheadAttention` de PyTorch con 8 cabezas, dimensión de embedding igual a `hidden_size` y dropout de 0,1, con conexión residual: la salida de atención se suma a los estados ocultos iniciales antes de layer norm y dropout. Después se aplica un GRU bidireccional de 2 capas con tamaño oculto `hidden_size // 2` por dirección y por capa, de modo que la concatenación de ambas direcciones recupera la dimensión original; el dropout entre capas del GRU es de 0,1.

El pooling combina atención aditiva (proyección lineal de dos capas con activación Tanh que calcula una puntuación por token, `scores = W_2(tanh(W_1 * h_t))`, seguida de softmax con enmascaramiento de posiciones de padding a menos infinito) con max pooling enmascarado. La representación combinada pasa a una cabeza de clasificación `Linear(2 * hidden_size, hidden_size) → GELU → Dropout(0.1) → Linear(hidden_size, 28)`, que produce 28 logits, uno por emoción. El entrenamiento usa `BCEWithLogitsLoss`, adecuada para clasificación multi-etiqueta. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset más allá de go_emotions, ni si hubo ajuste fino adicional del backbone o congelación de capas.

## Capacidades

- Clasificación multi-etiqueta de 28 categorías emocionales sobre texto en inglés.
- Predicción simultánea de varias emociones para una misma entrada, al tratar cada categoría como una predicción binaria independiente.
- Captura de contexto mediante combinación de procesamiento recurrente (RWKV-7), atención multi-cabeza y recurrencia bidireccional (GRU).
- Representación agregada de secuencia mediante pooling aditivo con enmascaramiento de padding y max pooling enmascarado.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Moderación de comunidades y foros: clasificar mensajes en las 28 emociones de go_emotions para detectar contenido hostil, angustia o toxicidad emocional y enrutarlo a revisión humana.
- Análisis de satisfacción en atención al cliente: etiquetar transcripciones de tickets o chats con emociones múltiples (frustración, gratitud, confusión) para priorizar casos y alimentar dashboards de experiencia de cliente.
- Investigación en psicología computacional: obtener etiquetas emocionales a escala sobre corpus de texto en inglés para estudios de análisis de sentimiento fino, aprovechando que el modelo admite combinaciones de emociones.
- Enrutamiento inteligente de correo o mensajes: usar las etiquetas emocionales como señal auxiliar para derivar comunicaciones a equipos de soporte, escalado o retención.
- Filtrado de reseñas de producto: clasificar reseñas con varias emociones simultáneas para segmentar opiniones y detectar reseñas con mezcla de satisfacción e insatisfacción.
- Componente de pipelines de NLP experimentales: servir como extractor de características emocionales previo a modelos generativos o sistemas de recomendación, dado su tamaño reducido (168M en el backbone) y su licencia permisiva.
- Evaluación de datasets de emociones: usar el modelo como baseline multi-etiqueta en experimentos académicos con go_emotions u otros corpus anotados con el mismo esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la métrica F1 en los metadatos, pero no incluye valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,1 GB en safetensors; en fp32 el backbone de 168M más las capas adicionales requiere del orden de 1-2 GB de VRAM, y menos de 1 GB en fp16. Cifra exacta no disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es demasiado pequeño para aprovechar GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (librería indicada en la model card); no se han publicado pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual. vLLM y TGI no están orientados a este tipo de clasificador sin adaptación.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 168M con capas recurrentes y atención, la inferencia es rápida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento que permitan una comparación cuantitativa. Como referencia cualitativa de alternativas para clasificación multi-etiqueta de emociones:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RIBBON1 | 168M (backbone) | no disponible | Clasificación multi-etiqueta de 28 emociones | Apache 2.0 | Hugging Face |
| BERT-base fine-tuned en go_emotions | ~110M | 512 tokens | Clasificación multi-etiqueta de emociones | Apache 2.0 (BERT) | Múltiples variantes en Hugging Face |
| RoBERTa-base fine-tuned en go_emotions | ~125M | 512 tokens | Clasificación multi-etiqueta de emociones | MIT (RoBERTa) | Múltiples variantes en Hugging Face |
| DistilBERT fine-tuned en go_emotions | ~66M | 512 tokens | Clasificación multi-etiqueta de emociones | Apache 2.0 (DistilBERT) | Múltiples variantes en Hugging Face |

No se han publicado métricas de RIBBON1 que permitan comparar su F1 con estas alternativas.

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor; no hay evidencia de validación en producción.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas es desconocido y probablemente deficiente.
- No se documentan métricas de evaluación, particiones de datos ni hiperparámetros de entrenamiento, lo que impide reproducir o verificar los resultados.
- Riesgo de sesgos heredados de go_emotions: el dataset de anotación emocional puede reflejar sesgos culturales y de anotadores, y las 28 categorías no cubren necesariamente emociones en todos los contextos.
- Riesgo de falsos positivos y negativos en la clasificación multi-etiqueta; el umbral de decisión sobre los logits no está documentado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de RWKV7-Goose-Pile-168M-HF conviene verificar la licencia del modelo base (RWKV, también permisiva en sus versiones publicadas, aunque no confirmado en la información disponible).
- El uso de etiquetas think no aplica: el modelo no es generativo y no produce razonamiento explícito.
- Diseñado para clasificación, no para generación: no debe emplearse como modelo de chat ni de completado de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DJF-on-arm/RIBBON_1
- Modelo base RWKV7-Goose-Pile-168M-HF: https://huggingface.co/RWKV/RWKV7-Goose-Pile-168M-HF
- Dataset go_emotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Repositorio RWKV: https://github.com/BlinkDL/RWKV-LM
