# Kyungminee/distilbert-imdb-sentiment

## Resumen

`Kyungminee/distilbert-imdb-sentiment` es un modelo de clasificación de texto publicado en Hugging Face por el usuario Kyungminee. Por el identificador y las etiquetas del repositorio, se trata de un DistilBERT ajustado para análisis de sentimiento sobre el conjunto de datos IMDB (reseñas de películas en inglés), aunque la model card no lo confirma de forma explícita: es la plantilla autogenerada por Hugging Face con todos los campos marcados como "[More Information Needed]".

El repositorio pesa 0,3 GB y los metadatos del Hub declaran 66.955.010 parámetros en los ficheros de pesos, una cifra muy superior a los aproximadamente 66 millones de parámetros de un DistilBERT-base estándar, lo que sugiere que el contador incluye capas de cabecera o tensores adicionales; no hay información para determinar la composición exacta del checkpoint.

Su relevancia práctica es limitada en el estado actual: no tiene descargas ni "likes", no declara licencia ni idiomas, y no aporta datos de entrenamiento ni evaluación. Se documenta aquí como referencia de un checkpoint de clasificación binaria de sentimiento potencialmente utilizable en pipelines ligeros, pero con verificación previa obligatoria antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado), segun la etiqueta `distilbert` del repositorio |
| Parametros totales | 66.955.010 (metadatos del Hub sobre ficheros de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT-base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el procedimiento de entrenamiento: todos los campos de las secciones "Training Details" y "Technical Specifications" aparecen como "[More Information Needed]". Las únicas pistas son las etiquetas del Hub (`distilbert`, `text-classification`, `arxiv:1910.09700`) y el nombre del modelo, que apuntan a un ajuste fino de DistilBERT para clasificación binaria de sentimiento sobre IMDB.

El enlace arXiv:1910.09700 corresponde al artículo de DistilBERT (Sanh et al., 2019), un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT-base, con aproximadamente 66 millones de parámetros y una reducción teórica del 40 % en tamaño y del 60 % en tiempo de inferencia respecto a BERT-base. No se ha publicado información sobre el dataset de ajuste, hiperparámetros, número de épocas, precisión de entrenamiento ni si hubo validación adicional. Tampoco se documenta ninguna innovación técnica propia del autor.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado a sentimiento binario (positivo/negativo) por el nombre del checkpoint.
- Entrada en inglés: presumible, dado el dataset IMDB, aunque no está declarado en la model card.
- Compatibilidad con `transformers` y con `text-embeddings-inference` (etiqueta `text-embeddings-inference` y `endpoints_compatible` presentes en el repositorio).
- No hay evidencia de soporte de generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- No se documentan capacidades multilingües ni de clasificación con más de dos etiquetas.

## Casos de uso

- Moderación de opiniones de usuarios: envolver el modelo en un pipeline `text-classification` de `transformers` para etiquetar reseñas o comentarios como positivos o negativos antes de almacenarlos o mostrarlos en un panel de satisfacción. Adecuado por su tamaño reducido (~67 M de parámetros) y su coste de inferencia bajo en CPU.
- Enrutamiento de tickets de soporte: usar la polaridad detectada para priorizar quejas frente a felicitaciones o consultas neutras, combinándolo con reglas de negocio. Requiere validar antes la calidad del checkpoint, dado que no hay métricas publicadas.
- Análisis de reseñas de productos o películas en inglés: procesamiento por lotes de corpus de texto para calcular la proporción de sentimiento positivo por producto o periodo temporal.
- Monitorización de reputación en redes sociales: clasificación en streaming de menciones en inglés con un servicio de inferencia ligero (por ejemplo, Text Embeddings Inference o un contenedor con `transformers`).
- Etiquetado previo para entrenamiento de modelos mayores: generar etiquetas aproximadas sobre un corpus no anotado para preentrenar o filtrar datos de un clasificador posterior.
- Filtrado de calidad de datos: descartar reseñas extremadamente negativas o positivas antes de construir un dataset de instrucciones o de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 para los pesos (el repositorio ocupa 0,3 GB); en fp16, alrededor de 0,15 GB. Con activaciones y overhead del runtime, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona sin problemas en RTX 3060, RTX 4090, T4, L4 o incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en Raspberry Pi o portátiles sin GPU (inferencia en CPU).
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), servidores compatibles con endpoints del Hub (`endpoints_compatible`). No se publican variantes GGUF, por lo que llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles; para un DistilBERT-base, la inferencia en CPU suele estar en el orden de decenas de milisegundos por secuencia corta y en GPU en pocos milisegundos, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kyungminee/distilbert-imdb-sentiment | 66.955.010 (metadatos) | No disponible | No disponible | No disponible | Hub (0 descargas) |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | Accuracy ~91 % en SST-2 (dato público del modelo oficial) | Apache 2.0 | Hub, ampliamente usado |
| textattack/bert-base-uncased-imdb | ~110 M | 512 tokens | Accuracy ~94 % en IMDB (dato público del modelo) | Apache 2.0 | Hub |
| lvwerra/distilbert-imdb | ~66 M | 512 tokens | No disponible | No disponible | Hub |

La comparativa se basa en modelos públicos de referencia de la misma tarea; los datos de rendimiento de este checkpoint no están publicados y no se pueden verificar.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada por Hugging Face: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor; en la práctica, la ausencia de licencia impide un uso en producción seguro.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí riesgo de etiquetas erróneas: sin métricas publicadas no hay forma de conocer la precisión real.
- Dominio restringido: si el entrenamiento fue sobre IMDB, el modelo puede degradarse en textos de otros dominios (redes sociales, atención al cliente, idiomas distintos del inglés).
- El contador de parámetros (66.955.010) no coincide con los ~66 M de DistilBERT-base; conviene inspeccionar el checkpoint con `AutoModel` antes de integrarlo.
- No hay soporte documentado para idiomas distintos del inglés ni para clasificación con más de dos clases.
- Repositorio sin descargas ni validación comunitaria: no existe evidencia externa de que el modelo funcione correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Kyungminee/distilbert-imdb-sentiment
- Articulo de DistilBERT (referenciado en las etiquetas): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML (citada en la model card): https://mlco2.github.io/impact
