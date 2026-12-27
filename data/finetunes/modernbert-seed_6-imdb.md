# finetunes/modernbert-seed_6-imdb

## Resumen
modernbert-seed_6-imdb es un modelo de clasificación de texto binaria obtenido mediante fine-tuning de answerdotai/ModernBERT-base sobre el conjunto de datos stanfordnlp/imdb, que contiene reseñas de películas en inglés etiquetadas como positivas o negativas. Lo publica el usuario finetunes y forma parte de una serie de 20 ejecuciones sobre la misma tarea, modelo base, datos e hiperparámetros que difieren únicamente en la semilla de fine-tuning, por lo que su propósito principal es el estudio de la variación entre semillas.

El modelo base ModernBERT-base es un transformer encoder con 149,6 millones de parámetros y una longitud máxima de entrada de 512 tokens, que se entrena aquí durante 2 épocas con truncado a 512 tokens. En el split de test de IMDB alcanza una accuracy de 0,9568 y un macro F1 de 0,9568. Su relevancia es metodológica: al publicar también logits y embeddings de evaluación (eval_logits.npy y eval_embeddings.npy), permite analizar la reproducibilidad, la sensibilidad a la semilla y la consistencia de las predicciones en una tarea de referencia bien conocida.

La licencia es Apache 2.0, el paquete pesa 0,6 GB y el repositorio incluye el código de entrenamiento completo con el fichero de dependencias bloqueadas, lo que facilita replicar el experimento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado durante el entrenamiento y la evaluación) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | clasificación de texto binaria (2 clases) |
| Tamaño del repositorio | 0,6 GB |
| Modelo base | answerdotai/ModernBERT-base @ 8949b909ec900327062f0ebf497f51aef5e6f0c8 |
| Dataset | stanfordnlp/imdb @ e6281661ce1c48d982bc483cf8a173c1bbeb5d31 |

## Arquitectura y entrenamiento
El modelo parte de answerdotai/ModernBERT-base, un transformer de arquitectura encoder con 149,6 millones de parámetros. Sobre él se añade una cabeza de clasificación lineal para dos clases, que se inicializa con la semilla 6, y se realiza un fine-tuning supervisado sobre el split train de stanfordnlp/imdb, evaluando en el split test.

El entrenamiento emplea una longitud máxima de 512 tokens con truncado, 2 épocas, batch efectivo de 8 × 2 de acumulación, optimizador AdamW con tasa de aprendizaje 5e-05, weight decay 0,01, planificador lineal con un 6 % de warmup y precisión bf16. No se aplica selección de modelo: se publica el modelo resultante de la última época. El entrenamiento completo tardó 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. El autor indica que se activaron algoritmos deterministas y que la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software. El repositorio incluye el código de entrenamiento, la configuración y el fichero uv.lock, además de eval_logits.npy, con los logits de cada ejemplo de test en orden del dataset, y eval_embeddings.npy en float16, que contiene la entrada de la capa lineal final para esos mismos ejemplos.

## Capacidades
- Clasificación binaria de reseñas de películas en inglés como positivas o negativas.
- Salida de puntuaciones por clase mediante la tubería text-classification de transformers.
- Inferencia con tokenización truncada a 512 tokens, adecuada para reseñas de longitud media.
- Evaluación reproducible: incluye logits y embeddings de la partición de test para análisis posteriores.
- Integración con Text Embeddings Inference y compatibilidad con endpoints, según las etiquetas del repositorio.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades multimodales: es un modelo encoder-con cabeza de clasificación.

## Casos de uso
- Moderación de reseñas de productos: el modelo clasifica automáticamente reseñas como positivas o negativas con una accuracy de 0,9568 en IMDB, lo que permite filtrar o priorizar comentarios en un panel de gestión.
- Análisis de satisfacción de clientes: se puede aplicar a reseñas y comentarios en inglés para obtener etiquetas de sentimiento y métricas agregadas por producto, canal o periodo.
- Estudio de reproducibilidad en investigación: al ser una de 20 ejecuciones con la misma configuración y distinta semilla, sirve para medir la varianza entre semillas y la estabilidad de la cabeza de clasificación.
- Investigación sobre calibración y consistencia de predicciones: los ficheros eval_logits.npy y eval_embeddings.npy permiten comparar la confianza del modelo entre ejecuciones y analizar la representación final de la capa lineal.
- Componente de enrutamiento o puntuación en pipelines de NLP: puede actuar como clasificador rápido de sentimiento para decidir si un texto pasa a un modelo generativo o a una cola de revisión humana.
- Referencia para tareas de clasificación de texto: al usar un dataset estándar como IMDB y publicar el código de entrenamiento, el modelo se emplea como línea base en comparativas de métodos de adaptación o de selección de semillas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de stanfordnlp/imdb (métricas no verificadas, según el campo verified: false del model-index):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9568 |
| Macro F1 | 0,9568 |

No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: para un encoder de 149,6 millones de parámetros en fp32 se sitúa en torno a 0,6 GB solo para los pesos, más el estado de activaciones; en fp16 o bf16 se reduce a aproximadamente la mitad.
- GPU recomendadas: la información proporcionada cita su entrenamiento en una NVIDIA GeForce RTX 5070 Ti, lo que indica que cabe cómodamente en cualquier GPU de consumo moderna.
- Cabe en GPU de consumo: sí, en modelos como RTX 4090, RTX 5070 Ti o superiores; también en GPUs de gama media con suficiente VRAM.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference y endpoints compatibles según las etiquetas del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada; el entrenamiento completo de 2 épocas sobre IMDB tardó 5,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en IMDB test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_6-imdb | 149,6 M | 512 tokens | 0,9568 | Apache 2.0 | Hugging Face (finetunes) |
| Otros runs de la serie modernbert-*-imdb | 149,6 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face (finetunes), 20 ejecuciones en total |
| answerdotai/ModernBERT-base | 149,6 M | 512 tokens (configuración de fine-tuning) | no aplica (modelo base sin cabeza) | Apache 2.0 | Hugging Face (answerdotai) |

No se dispone en la información proporcionada de resultados de benchmark de los otros 19 runs ni de otros clasificadores comparables, por lo que la comparativa numérica se limita a la ejecución descrita.

## Limitaciones y advertencias
- Entrenado únicamente en inglés y sobre el dominio de reseñas de películas: el rendimiento fuera de ese dominio o en otros idiomas no está garantizado.
- La ventana de evaluación es de 512 tokens con truncado: las reseñas más largas pierden contenido y pueden clasificarse de forma incompleta.
- Riesgo de alucinación no aplicable en sentido generativo, pero existe riesgo de clasificación errónea en textos ambiguos, irónicos o con sarcasmo, típicos de las reseñas.
- Sesgos: heredados del corpus IMDB en dominio y estilo de las reseñas de cine; no se han publicado análisis de sesgo.
- Sin selección de modelo: se publica la última época, por lo que no hay garantía de que sea la mejor configuración alcanzada.
- Reproducibilidad: el autor indica igualdad bit a bit solo en la misma GPU y stack de software; además, los logits de evaluación se reordenaron al orden del dataset tras invertir el LengthGroupedSampler con semilla.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; conviene revisar los términos del modelo base y del dataset IMDB.
- No se han publicado resultados de benchmarks verificados: las métricas declaradas están marcadas como verified: false.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_6-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
