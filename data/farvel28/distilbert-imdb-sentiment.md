# Farvel28/distilbert-imdb-sentiment

## Resumen

distilbert-imdb-sentiment es un modelo de clasificación de sentimiento en inglés desarrollado por el usuario Farvel28 como proyecto de aprendizaje. Se trata de un fine-tuning completo de DistilBERT base uncased sobre un subconjunto del dataset IMDB Large Movie Review Dataset, y clasifica reseñas de cine en dos categorías: POSITIVE o NEGATIVE.

El modelo resuelve una tarea acotada y bien definida: el análisis de sentimiento binario sobre texto en inglés. Con 66.955.010 parámetros y una arquitectura transformer encoder destilada de BERT, ofrece una alternativa ligera frente a modelos BERT completos, manteniendo el 97 % de las capacidades del modelo original según sus autores, aunque en este caso el entrenamiento se ha realizado sobre solo 5.000 reseñas y durante 2 épocas.

Es relevante ahora por su simplicidad y bajo coste de despliegue: cabe en cualquier GPU consumer, se integra directamente con la librería transformers y con text-embeddings-inference, y su licencia Apache 2.0 permite uso comercial. No obstante, sus métricas son indicativas y su alcance está limitado al dominio de reseñas de cine en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base uncased) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia en entrenamiento; el modelo base admite 512) |
| Tipos de cuantizacion | no disponible (repo en safetensors fp32/fp16; compatible con cuantización dinámica estándar de PyTorch) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parámetros obtenido mediante destilación por conocimiento de BERT base (Sanh et al., 2019). Sobre esta base se realizó un fine-tuning completo de todos los pesos (sin LoRA ni adaptadores) para una tarea de clasificación binaria con cabeza de clasificación sobre el token [CLS].

El entrenamiento se llevó a cabo en una GPU T4 de Kaggle con precisión fp16, durante 2 épocas, batch size de 16, learning rate de 2e-5 y longitud máxima de secuencia de 256 tokens. Los datos provienen del IMDB Large Movie Review Dataset (Maas et al., 2011): 5.000 reseñas muestreadas aleatoriamente del split de entrenamiento (semilla 42) y 1.000 del split de test (semilla 42). No se menciona uso de RLHF, DPO ni técnicas de aumento de datos. La innovación técnica es mínima: se trata de un fine-tuning estándar de clasificación, sin decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Clasificación binaria de sentimiento (POSITIVE / NEGATIVE) sobre texto en inglés.
- Análisis de opiniones en reseñas de cine, con especial afinidad al dominio IMDB.
- Inferencia rápida y de bajo coste computacional gracias al tamaño reducido del modelo.
- Integración nativa con el pipeline `sentiment-analysis` de transformers.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe inexistente: solo inglés.

## Casos de uso

- Moderación de reseñas de cine: clasificar automáticamente comentarios de usuarios en plataformas de streaming o bases de datos cinematográficas para ordenar por polaridad y detectar opiniones negativas que requieran revisión.
- Análisis de opiniones en prototipos y demos: integrar el modelo en un notebook o API mínima para validar rápidamente una hipótesis de análisis de sentimiento antes de invertir en un modelo mayor.
- Enriquecimiento de datasets: etiquetar grandes volúmenes de reseñas no anotadas con polaridad positiva o negativa como paso previo a un análisis estadístico o a un entrenamiento posterior.
- Filtrado previo en pipelines de NLP: usar el modelo como clasificador de primera etapa para descartar o priorizar textos antes de pasarlos a un LLM más costoso.
- Educación y experimentación: servir como ejemplo didáctico de fine-tuning de DistilBERT con transformers, útil en cursos y tutoriales de NLP.
- Sistemas de alerta temprana: monitorizar reseñas recientes de un catálogo y generar alertas cuando la proporción de sentimiento negativo supere un umbral definido.
- Clasificación por lotes en CPU: al ser un modelo de 66 millones de parámetros, puede ejecutarse en servidores sin GPU para procesar lotes de reseñas con latencia aceptable.

## Benchmarks y rendimiento

| Epoca | Exactitud (1.000 resenas de test) |
|---|---|
| 1 | 0.861 |
| 2 | 0.878 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras de exactitud proceden de una muestra de 1.000 reseñas del split de test y deben considerarse indicativas, dado el reducido tamaño del conjunto de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp32 (66,9 M de parámetros × 4 bytes) y unos 135 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problemas en T4, RTX 3060, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 2060 y superiores; también puede ejecutarse en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, endpoints de Hugging Face, TorchServe o FastAPI con PyTorch. No se proporcionan pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Farvel28/distilbert-imdb-sentiment | 66,9 M | 256 tokens | Sentimiento binario (cine, inglés) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Sentimiento binario (inglés general) | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6 M | 512 tokens | Sentimiento triclase (redes sociales) | MIT | Hugging Face |
| bert-base-uncased | 109,5 M | 512 tokens | Modelo base, sin fine-tuning de sentimiento | Apache 2.0 | Hugging Face |

Frente a distilbert-base-uncased-finetuned-sst-2-english, el modelo de Farvel28 está especializado en reseñas de cine pero entrenado con muchas menos muestras y menor contexto (256 frente a 512 tokens). Frente a RoBERTa de Cardiff, carece de la clase neutral y del dominio de redes sociales, pero es más ligero. No se dispone de datos de rendimiento comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será deficiente.
- Entrenado principalmente sobre reseñas de cine: el rendimiento puede degradarse en otros dominios como reseñas de productos, tuits o texto técnico.
- Clasificación estrictamente binaria: textos neutros o mixtos se fuerzan a POSITIVE o NEGATIVE, a menudo con baja confianza.
- La ironía y el sarcasmo pueden producir predicciones erróneas.
- Los textos se truncan a 256 tokens, por lo que las reseñas largas pierden información.
- Entrenado solo con el 20 % del split de entrenamiento y evaluado sobre una muestra pequeña: las métricas reportadas son indicativas y no garantizan generalización.
- Hereda los sesgos del modelo base DistilBERT y del dataset IMDB.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas con alta confianza en dominios fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Proyecto de aprendizaje con 85 descargas y 0 likes: no hay evidencia de validación independiente ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Farvel28/distilbert-imdb-sentiment
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper del dataset IMDB (Maas et al., 2011): https://ai.stanford.edu/~amaas/data/sentiment/
