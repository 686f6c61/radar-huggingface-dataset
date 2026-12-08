# joma27/distilbert-imdb

## Resumen

distilbert-imdb es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert/distilbert-base-uncased, la versión destilada de DistilBERT desarrollada por Hugging Face. Lo publica el usuario joma27 en Hugging Face y está pensado para tareas de clasificación binaria de sentimiento, presumiblemente sobre reseñas de cine del dataset IMDB, aunque la model card no lo confirma explícitamente. Con 66.955.010 parámetros, es un modelo compacto orientado a inferencia rápida y económica.

El modelo resuelve el problema clásico de análisis de sentimiento en texto en inglés: dado un fragmento de opinión, devuelve una etiqueta de clasificación. Su relevancia práctica radica en su tamaño reducido y su licencia Apache 2.0, que permiten desplegarlo en CPU o en GPUs de consumo con latencia baja, algo útil para pipelines de moderación, análisis de reseñas o enriquecimiento de datos a gran escala.

La información publicada por el autor es mínima: la model card es la generada automáticamente por el Trainer de Transformers y no documenta el dataset de entrenamiento, los idiomas soportados ni resultados de evaluación más allá de una pérdida de 0,5001 en el conjunto de evaluación. Esto limita la confianza que se puede depositar en el modelo para producción sin una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica vía PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; el fine-tuning se desconoce) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo DistilBERT: 6 capas, 12 cabezas de atención y dimensión oculta de 768, con un total de 66,9 millones de parámetros. DistilBERT se obtiene por destilación de conocimiento de BERT-base, conservando aproximadamente el 97 % del rendimiento de este último con un 40 % menos de parámetros y siendo un 60 % más rápido en inferencia. Sobre esta base se añade una cabeza de clasificación para la tarea de text-classification.

El fine-tuning se realizó con los hiperparámetros documentados en la model card: learning rate de 2e-05, batch size de 8 (entrenamiento y evaluación), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 2 épocas y semilla 42. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador). El autor no documenta ninguna innovación técnica adicional. La pérdida de evaluación reportada es 0,5001, un valor que por sí solo no permite inferir la precisión del modelo.

## Capacidades

- Clasificación de texto: devuelve una etiqueta de clasificación (presumiblemente positiva/negativa) para un fragmento de texto de entrada.
- Análisis de sentimiento: por el nombre del modelo (imdb) y el pipeline declarado, está orientado a detectar polaridad en reseñas u opiniones.
- Procesamiento de textos de hasta 512 tokens, suficiente para reseñas de longitud media.
- Inferencia rápida en CPU y GPU de gama baja gracias a su tamaño reducido.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base es uncased en inglés y no hay evidencia de entrenamiento en otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o películas: el modelo clasifica cada reseña en una categoría de polaridad; su ventana de 512 tokens cubre la mayoría de reseñas y su tamaño permite procesar lotes grandes en CPU.
- Moderación de comentarios en foros o redes: se puede integrar como filtro previo que marque comentarios negativos o tóxicos para revisión humana, con latencia de milisegundos por muestra.
- Enriquecimiento de datasets: etiquetar automáticamente grandes volúmenes de texto no etiquetado para entrenar modelos posteriores o construir dashboards de opinión.
- Monitorización de reputación de marca: procesar menciones y reseñas en tiempo casi real y agregar la polaridad por producto o periodo.
- Clasificación de tickets de soporte: adaptando la cabeza de clasificación (o usando las representaciones del encoder) para enrutar incidencias según su tono o gravedad.
- Investigación académica y prototipado: servir como baseline ligero de clasificación de sentimiento antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 y su bajo coste de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara una pérdida de evaluación de 0,5001 y el model-index no contiene resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (66,9 M de parámetros × 4 bytes), más activaciones; en la práctica cabe holgadamente en cualquier GPU.
- En fp16 o int8 la huella se reduce a unos 135 MB o 67 MB respectivamente, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomienda T4, L4, A10 o superiores. También funciona en CPU con throughput aceptable.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (el modelo está marcado como endpoints_compatible), ONNX Runtime, o exportación a TorchScript. No hay GGUF publicado, por lo que llama.cpp/Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput de miles de muestras por segundo en GPU y cientos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| joma27/distilbert-imdb | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face (oficial) |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6 M | 512 tokens | Apache 2.0 | Hugging Face |
| textattack/bert-base-uncased-imdb | 109,5 M | 512 tokens | Apache 2.0 | Hugging Face |

Los tres alternativos están ampliamente documentados y evaluados en sus model cards, mientras que distilbert-imdb carece de métricas publicadas más allá de la pérdida. Para producción se recomienda comparar empíricamente contra distilbert-base-uncased-finetuned-sst-2-english, que ofrece el mismo tamaño con evaluación pública.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de DistilBERT entrenado en texto web en inglés, hereda sesgos de género, raza y dominio de ese corpus.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en textos ambiguos, irónicos o fuera de dominio.
- Limitaciones de contexto: máximo 512 tokens; textos más largos se truncan y pueden perder información relevante.
- Limitaciones de idioma: el modelo base es uncased en inglés; el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el dataset de entrenamiento, lo que puede implicar riesgos de copyright si el corpus IMDB se usó sin verificar su licencia.
- Caveats para producción: la model card es autogenerada y no documenta el dataset, las etiquetas ni las métricas; se recomienda validar con un conjunto propio antes de desplegar. El modelo tiene solo 100 descargas y 0 likes, sin comunidad que lo respalde.

## Enlaces

- Hugging Face: https://huggingface.co/joma27/distilbert-imdb
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
