# finetunes/modernbert-seed_4-imdb

## Resumen

modernbert-seed_4-imdb es un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos Stanford NLP IMDB para clasificación binaria de sentimiento en inglés (positivo/negativo). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base, diferenciadas únicamente por la semilla de ajuste fino (en este caso, la semilla 4). Su propósito principal es estudiar la variación entre semillas en tareas de clasificación de texto.

El modelo emplea la arquitectura ModernBERT, un transformer bidireccional tipo encoder con 149,6 millones de parámetros y una ventana de contexto de hasta 512 tokens en el ajuste realizado (el máximo efectivo del entrenamiento aplicado con truncado). La relevancia práctica es doble: por un lado, ofrece un clasificador de sentimiento de alto rendimiento (95,81 % de exactitud y F1 macro en test); por otro, publica los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) para cada ejemplo de test, lo que permite analizar varianza entre semillas y estudiar la calibración del modelo sin necesidad de reentrenar.

Se distribuye en formato safetensors bajo licencia Apache 2.0, con el código de entrenamiento y el fichero `uv.lock` incluidos para reproducibilidad determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo encoder (ModernBERT) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length aplicado en entrenamiento, con truncado); el modelo base ModernBERT-base soporta hasta 8192, no confirmado para este ajuste |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/fp32 safetensors; cuantizacion GGUF/ONNX no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 0,6 GB |

## Arquitectura y entrenamiento

El modelo base es `answerdotai/ModernBERT-base`, un encoder transformer bidireccional de 149,6 millones de parámetros con innovaciones como rotary positional embeddings (RoPE), atención con alternancia entre atención local y global, y soporte nativo de longitudes de secuencia largas en el preentrenamiento. El ajuste fino añade una cabeza de clasificación lineal de 2 clases sobre la representación del token de clasificación.

El ajuste se realizó sobre `stanfordnlp/imdb` (split `train`, evaluación en `test`) con `max_length` 512 y truncado, 2 épocas, batch 8 con 2 pasos de acumulación, optimizador AdamW con lr 5e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint de la última época. El tiempo de entrenamiento fue de 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, usando `transformers` 5.27.1, `torch` 2.16.0 y `accelerate` 1.16.0. Se activaron algoritmos deterministas, de modo que la igualdad bit a bit solo se garantiza en la misma GPU y stack software. El repo incluye el código completo de entrenamiento en `training/`, el config y el `uv.lock`.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos de hasta 512 tokens.
- Inferencia con `pipeline("text-classification")` de la librería `transformers`.
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints compatibles.
- Publicación de logits de evaluación (`eval_logits.npy`) y embeddings de la capa previa a la lineal final (`eval_embeddings.npy`) en orden del split de test, útiles para estudios de calibración y varianza entre semillas.
- Reproducibilidad documentada con semilla de ajuste fino 4, commit del repo de entrenamiento y versiones exactas de dependencias.
- No dispone de tool calling, generación de texto, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Análisis de opiniones en productos y reseñas en inglés: el modelo clasifica reseñas como positivas o negativas con 95,81 % de exactitud y F1 macro en el conjunto IMDB, lo que lo hace adecuado como línea base para sistemas de análisis de sentimiento en producción.
- Moderación de contenido basada en sentimiento polarizado: con una ventana de 512 tokens puede procesar párrafos completos de comentarios, tweets o mensajes de foro para detectar polaridad negativa o positiva de forma rápida en CPU o GPU pequeña.
- Estudio de varianza entre semillas en investigación: al formar parte de una serie de 20 ejecuciones idénticas salvo la semilla, permite medir cuánto cambia la salida del clasificador por efecto de la inicialización y del orden de datos, usando los logits y embeddings publicados.
- Filtrado previo en pipelines de datos: al ser un encoder ligero (149,6 M de parámetros), puede ejecutarse como etapa de filtrado de sentimiento en conjuntos grandes antes de un modelo más costoso de generación o razonamiento.
- Monitorización de reputación de marca: clasificar menciones o titulares en inglés para agregar métricas diarias de sentimiento con una latencia muy baja y sin necesidad de GPU dedicada.
- Evaluación de calibración y confianza: los logits por ejemplo permiten ajustar una temperatura o umbral de decisión para despliegue con abstencion, reduciendo falsos positivos en casos ambiguos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,9581 |
| Macro F1 | stanfordnlp/imdb, test | 0,9581 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Al tratarse de un clasificador de sentimiento especializado, esos benchmarks no son aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,2 GB en bf16/fp16 para pesos y overhead de activaciones con lotes pequeños; menos de 0,5 GB si se cuantiza a int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior, RTX 4090) es suficiente; también funciona en CPU con latencias por debajo del segundo para textos de 512 tokens.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM, e incluso en CPU y Apple Silicon.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (TEI) y endpoints compatibles de Hugging Face; no se documenta GGUF, vLLM ni Ollama en la información disponible.
- Latencia y throughput: no disponibles de forma medida; el entrenamiento completo de 2 épocas sobre IMDB llevó 5,2 minutos en una RTX 5070 Ti, lo que da una idea del orden de magnitud del coste computacional (unos cientos de miles de ejemplos procesados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_4-imdb (este) | 149,6 M | 512 tokens en este ajuste | 0,9581 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | ~149,3 M | hasta 8192 tokens (modelo base) | no disponible (requiere ajuste) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie finetunes/modernbert-seed_*-imdb | ~149,6 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables como DeBERTa-v3 o RoBERTa ajustados a IMDB en la información proporcionada; por tanto, la comparación cuantitativa con esos modelos queda como "no disponible".

## Limitaciones y advertencias

- Solo soporta inglés; cualquier texto en otro idioma producirá predicciones sin garantía semántica.
- Entrenado exclusivamente sobre reseñas de películas de IMDB, por lo que el dominio puede no generalizar bien a otros tipos de texto (noticias, redes sociales, conversaciones) sin nuevo ajuste.
- Longitud máxima de entrenamiento limitada a 512 tokens con truncado: reseñas o documentos más largos pierden información por el final.
- Riesgo de sobreajuste al dominio y a la distribución del dataset IMDB; no se realizó selección de modelo ni validación externa.
- Sesgos conocidos: los inherentes a las reseñas de IMDB, con posible sesgo de vocabulario y estilo, y sesgos sociales o de género del corpus original no mitigados.
- Las métricas de benchmarks son declaradas por el autor y no están verificadas de forma independiente (`verified: false` en el model-index).
- Reproducibilidad bit a bit solo garantizada en la misma GPU NVIDIA GeForce RTX 5070 Ti y el mismo stack de software (CUDA 13.2, torch 2.16.0, transformers 5.27.1).
- Descargas y likes en Hugging Face iguales a cero en el momento de la consulta, lo que indica una exposición pública muy baja y ningún grado de adopción comunitario; conviene tratar el modelo como experimental.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_4-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Código de entrenamiento incluido en el repositorio: https://huggingface.co/finetunes/modernbert-seed_4-imdb/tree/main/training
- Commit de entrenamiento citado por el autor: `a7a435d982a734732e9a7c268fb509f26012785d` (repo de entrenamiento, no se proporciona URL)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
