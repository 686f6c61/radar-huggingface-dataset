# MateuszGrycmacher/novapay-sentiment

## Resumen

NovaPay Sentiment Classifier es un modelo de clasificación de sentimiento basado en DistilBERT, desarrollado por MateuszGrycmacher y publicado en Hugging Face bajo el identificador `MateuszGrycmacher/novapay-sentiment`. Se trata de un ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased` orientado a la clasificación de mensajes de atención al cliente de NovaPay, aunque según la propia model card es una prueba de concepto entrenada sobre un subconjunto de 5.000 ejemplos del dataset IMDB de reseñas de películas.

El modelo tiene 66.955.010 parámetros y utiliza la librería `transformers` con pesos en formato safetensors. Su relevancia es limitada: se trata de un experimento de validación de pipeline más que de un modelo listo para producción, con 0 descargas y 0 likes en el momento de la consulta. No obstante, sirve como ejemplo de ajuste fino ligero de un encoder pequeño para tareas de clasificación binaria de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parámetros totales | 66.955.010 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens por defecto) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | inglés (modelo base `uncased`); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamaño del repositorio | 0,3 GB |
| Librería | transformers 5.24.1 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de DistilBERT base uncased, un transformer encoder de 6 capas y 66 millones de parámetros obtenido mediante destilación de conocimiento de BERT-base. La cabeza de clasificación se ha ajustado para una tarea de clasificación de sentimiento binaria (positivo/negativo) sobre el dataset IMDB.

El entrenamiento se realizó sobre un subconjunto de 5.000 ejemplos de IMDB, con 2 épocas declaradas en la sección de datos de entrenamiento (aunque la tabla de hiperparámetros indica 3 épocas), learning rate de 2e-5, batch size de 16, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-8, scheduler lineal y semilla 42. No se menciona uso de RLHF, DPO ni técnicas de alineación adicionales. El autor no documenta innovaciones técnicas destacables más allá del propio ajuste fino.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés.
- Procesamiento de textos de hasta 512 tokens (límite típico de DistilBERT).
- Inferencia rápida y ligera, adecuada para entornos con recursos limitados.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face según los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe no disponible: el modelo base es `uncased` en inglés.

## Casos de uso

- Clasificación de reseñas de películas en inglés: el modelo puede etiquetar automáticamente reseñas de IMDB como positivas o negativas, que es exactamente la tarea para la que fue entrenado, con una accuracy reportada de 0,887 en validación.
- Prototipado de pipelines de análisis de sentimiento: sirve como línea base rápida para validar infraestructura de inferencia (transformers, TEI, endpoints) antes de entrenar un modelo específico de dominio.
- Filtrado preliminar de comentarios en foros o plataformas de contenido en inglés: al ser un modelo pequeño (67 M de parámetros), puede desplegarse en CPU o GPU de gama baja para preclasificar grandes volúmenes de texto.
- Evaluación comparativa de modelos de clasificación: útil como referencia en experimentos académicos o de benchmarking interno frente a otros encoders ajustados.
- Educación y demostraciones: ejemplo didáctico de fine-tuning de DistilBERT con el ecosistema `transformers` y `datasets`.
- Análisis de sentimiento en investigación sobre dominios no financieros: dado que el entrenamiento se hizo con IMDB, es más adecuado para contenido de reseñas que para mensajes de atención al cliente reales.
- No se recomienda su uso en atención al cliente de NovaPay ni en producción financiera, ya que el propio autor advierte que no está entrenado con mensajes reales de clientes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación de IMDB, subconjunto de 5.000 ejemplos):

| Métrica | Valor |
|---|---|
| Loss (validación) | 0,4597 |
| Accuracy | 0,887 |
| F1 | 0,8882 |

Evolución por época según la tabla de entrenamiento:

| Época | Training loss | Validation loss | Accuracy | F1 |
|---|---|---|---|---|
| 1 | 0,1574 | 0,5707 | 0,841 | 0,8551 |
| 2 | 0,1398 | 0,4597 | 0,887 | 0,8882 |
| 3 | 0,0605 | 0,4881 | 0,888 | 0,8876 |

El bloque `model-index` del repositorio está vacío (`results: []`), por lo que no hay benchmarks adicionales publicados fuera de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32 para los 67 M de parámetros, más overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, y también en CPU con latencias de decenas de milisegundos por lote pequeño.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI), endpoints de Hugging Face; también puede convertirse a ONNX o cuantizarse a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (IMDB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novapay-sentiment (este modelo) | 66,9 M | 512 tokens (DistilBERT) | 0,887 | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| bert-base-uncased (fine-tuning IMDB) | 110 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| roberta-base (fine-tuning IMDB) | 125 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia (encoders pequeños para clasificación de texto). No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se comparan métricas numéricas más allá de las declaradas por este modelo.

## Limitaciones y advertencias

- Entrenado sobre reseñas de películas de IMDB, no sobre mensajes reales de atención al cliente de NovaPay; el autor lo advierte explícitamente.
- Puede no generalizar bien al lenguaje específico del dominio financiero.
- Es una prueba de concepto, no listo para producción según la propia model card.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí hay riesgo de etiquetas erróneas en dominios fuera de distribución.
- Sesgos heredados de DistilBERT base uncased y del dataset IMDB (sesgo de dominio, posibles sesgos de género y culturales en reseñas).
- Solo inglés; no se declara soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para producción.
- Inconsistencia en la model card: la sección de datos de entrenamiento indica 2 épocas y la tabla de hiperparámetros indica 3 épocas.
- 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MateuszGrycmacher/novapay-sentiment
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/imdb
