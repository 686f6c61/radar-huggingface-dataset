# localhost2002/apple-google-tweet-sentiment-multiclass

## Resumen

`localhost2002/apple-google-tweet-sentiment-multiclass` es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino de `distilbert-base-uncased` sobre aproximadamente 8.000 tuits etiquetados manualmente acerca de productos de Apple y Google. El autor es el usuario de Hugging Face `localhost2002` y el modelo se publica bajo licencia MIT. La tarea que resuelve es el análisis de sentimiento multiclase en tres categorías: `Negative` (0), `Neutral` (1) y `Positive` (2).

El modelo se apoya en la arquitectura DistilBERT, una versión destilada de BERT-base con 66.955.779 parámetros y una ventana de contexto de 512 tokens (el límite estándar de BERT). Su relevancia es acotada: se trata de un modelo pequeño, entrenado con un conjunto de datos reducido y de 2011 (mayoritariamente del evento SXSW), por lo que sirve como referencia reproducible para tareas de clasificación de sentimiento en redes sociales, no como un sistema de producción general.

El repositorio ocupa 0,1 GB y se distribuye en formato safetensors, compatible con la librería `transformers` y con el pipeline `text-classification`. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilación de BERT-base) |
| Parametros totales | 66.955.779 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9M de parámetros resultante de destilar BERT-base. Sobre esa base se añade una cabeza de clasificación con tres salidas (Negative, Neutral, Positive). El ajuste fino se realizó sobre aproximadamente 8.000 tuits etiquetados por humanos del conjunto *Brands and Product Emotions* de CrowdFlower, mayoritariamente procedentes de SXSW 2011 y referidos a productos de Apple y Google.

Según la model card, el entrenamiento aplicó una división libre de fugas (los conjuntos de test y validación se separaron antes de aumentar los tuits negativos, y el aumento se hizo solo en el conjunto de entrenamiento), función de pérdida focal con pesos por clase y selección de época basada en validación. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a una tarea de clasificación.

## Capacidades

- Clasificación de sentimiento multiclase en tres etiquetas: `Negative` (0), `Neutral` (1) y `Positive` (2).
- Análisis de texto corto en inglés, orientado a tuits y mensajes de redes sociales.
- Inferencia mediante el pipeline `text-classification` de `transformers`.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- **Monitorización de marca en redes sociales**: el modelo clasifica tuits en inglés sobre productos de Apple y Google en tres polaridades, lo que permite agregar métricas de sentimiento por ventana temporal en paneles de escucha social. Su ventana de 512 tokens cubre mensajes cortos de Twitter sin truncamiento.
- **Clasificación de reseñas breves de producto**: puede aplicarse a comentarios cortos de tiendas o foros en inglés para etiquetar automáticamente reseñas como negativas, neutras o positivas antes de un análisis más profundo.
- **Enrutamiento de tickets de soporte**: en un flujo de atención al cliente, el modelo puede preclasificar mensajes entrantes y dirigir los negativos a un agente humano prioritario, aprovechando su baja latencia por ser un DistilBERT de 67M de parámetros.
- **Análisis exploratorio de corpus de tuits**: investigadores que trabajen con el conjunto *Brands and Product Emotions* pueden usar el modelo como línea base reproducible para comparar técnicas de aumento de datos o funciones de pérdida.
- **Etiquetado asistido en anotación humana**: el modelo puede preetiquetar grandes volúmenes de tuits en inglés para que anotadores humanos corrijan, reduciendo el coste de crear nuevos conjuntos de datos de sentimiento.
- **Prototipado educativo de pipelines de NLP**: por su tamaño reducido y su licencia MIT, es adecuado para demostraciones de ajuste fino, evaluación con métricas por clase y despliegue en entornos con recursos limitados.
- **Filtrado de menciones negativas en campañas**: permite aislar automáticamente menciones negativas sobre productos concretos para su revisión manual en campañas de comunicación.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card corresponden al conjunto de test del propio autor:

| Metrica | Valor |
|---|---|
| Accuracy | 0,676 |
| Recall clase Negative | 0,561 |
| Precision clase Negative | 0,504 |
| Macro F1 | 0,630 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,9M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU con 1 GB o más.
- En fp16: aproximadamente 135 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer y en CPU; el cuello de botella será el throughput de procesamiento por lotes, no la memoria.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se documenta soporte de GGUF ni de Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `localhost2002/apple-google-tweet-sentiment-multiclass` | 66,9M | 512 | Sentimiento 3 clases (tuiter, inglés) | MIT | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9M | 512 | Sentimiento binario (SST-2) | Apache 2.0 | Hugging Face |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125M | 512 | Sentimiento 3 clases (tuiter) | MIT | Hugging Face |
| `finiteautomata/bertweet-base-sentiment-analysis` | ~135M | 128 | Sentimiento 3 clases (tuiter) | MIT | Hugging Face |

La comparativa se limita a modelos de la misma categoría (clasificación de sentimiento en tuits en inglés). Los datos de rendimiento de los modelos alternativos no están disponibles en la información proporcionada, por lo que no se incluyen métricas comparativas.

## Limitaciones y advertencias

- El conjunto de entrenamiento es pequeño (aproximadamente 570 tuits negativos tras el filtrado) y de 2011, por lo que el rendimiento en tuits modernos, jerga actual y productos nuevos será inferior al reportado.
- Los datos son específicos del evento SXSW 2011 y de las marcas Apple y Google; la generalización a otras marcas o dominios no está garantizada.
- El recall de la clase `Negative` es bajo (0,561) y la precisión también (0,504), lo que implica una tasa apreciable de falsos negativos y falsos positivos en la clase más crítica para monitorización de marca.
- El modelo solo procesa inglés; los tuits en otros idiomas no están soportados.
- La ventana de contexto de 512 tokens trunca textos más largos.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base `distilbert-base-uncased` está bajo Apache 2.0, lo que conviene verificar en el despliegue.
- No se documentan sesgos específicos más allá de los inherentes al corpus de 2011 (sesgo de dominio, de evento y de marcas concretas).
- Riesgo de alucinación no aplica en sentido estricto por ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos o sarcásticos.
- El modelo no debe usarse como sistema único de decisión en producción sin validación adicional sobre datos actuales del dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/localhost2002/apple-google-tweet-sentiment-multiclass
- Repositorio del proyecto: https://github.com/Arasirwa/apple-google-tweet-sentiment
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
