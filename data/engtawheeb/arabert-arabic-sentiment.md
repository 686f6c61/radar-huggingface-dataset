# engtawheeb/arabert-arabic-sentiment

## Resumen

AraBERT Arabic Sentiment Analysis es un modelo de clasificación de texto en árabe desarrollado por el usuario engtawheeb. Se trata de un ajuste fino (fine-tuning) de `aubmindlab/bert-base-arabertv02` sobre el conjunto de datos `engtawheeb/arabic-sentiment-dataset`, orientado a la clasificación de sentimiento en tres clases: `Negative`, `Mixed` y `Positive`.

El modelo parte de la arquitectura BERT (encoder transformer) con 135.195.651 parámetros de pesos y una longitud máxima de secuencia de 128 tokens configurada durante el entrenamiento. No introduce innovaciones arquitectónicas propias: su interés radica en ofrecer un clasificador ligero y desplegable mediante `transformers` y Text Embeddings Inference, con licencia Apache 2.0 para uso comercial.

Es relevante para desarrolladores que necesiten un componente de análisis de sentimiento en árabe con requisitos de cómputo modestos, integrable en pipelines de atención al cliente, monitorización de redes sociales o análisis de reseñas, aunque su rendimiento publicado (0,7240 de accuracy) es moderado y el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, AraBERTv02) |
| Parametros totales | 135.195.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia configurada en el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre el checkpoint base `aubmindlab/bert-base-arabertv02`, un encoder tipo BERT preentrenado para arabe. La tarea es clasificacion de secuencias con tres etiquetas de salida (`Negative`, `Mixed`, `Positive`).

Los hiperparametros declarados en la model card son los siguientes: 3 epocas, learning rate 2e-5, batch size 32 y longitud maxima de secuencia 128. El conjunto de entrenamiento es `engtawheeb/arabic-sentiment-dataset`, publicado por el mismo autor. La informacion disponible no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico deduplicacion o filtrado; tampoco se documenta el uso de tecnicas como RLHF o DPO (no aplicables a un clasificador de este tipo). El autor reporta como baseline un clasificador TF-IDF + LogisticRegression.

## Capacidades

- Clasificacion de sentimiento de texto en arabe en tres categorias: `Negative`, `Mixed` y `Positive`.
- Extraccion de texto y embeddings mediante la libreria `transformers` y compatibilidad marcada con Text Embeddings Inference.
- Entrada limitada a 128 tokens, adecuada para frases y resenas cortas.
- No dispone de generacion de texto, razonamiento, herramienta calling, capacidades de agente ni vision declaradas.
- Capacidad multilingue restringida: solo arabe (etiqueta `ar`).
- Compatibilidad con `endpoints_compatible` en el Hub de Hugging Face.

## Casos de uso

- Monitorizacion de redes sociales en arabe: clasificar comentarios y publicaciones en lotes de hasta 128 tokens para alimentar paneles de sentimiento, aprovechando el bajo coste del modelo al ser un encoder con 135 M de parametros.
- Analisis de resenas de producto: procesar resenas de comercio electronico y agregar proporciones de `Positive`, `Mixed` y `Negative` por producto o vendedor.
- Atencion al cliente: priorizar tickets o mensajes de soporte en arabe segun su polaridad antes de encolar al equipo humano o a un agente automatizado multiservicio.
- Filtrado de encuestas de satisfaccion: clasificar respuestas abiertas cortas para calcular indicadores de satisfaccion sin necesidad de un modelo generativo.
- Investigacion academica en PLN arabe: disponibilidad de un checkpoint reproducible con hiperparametros documentados y baseline TF-IDF como referencia.
- Clasificacion previa en pipelines de moderacion: como capa de senal adicional en sistemas que detectan quejas o toxicidad residencial segun polaridad.
- Integracion en microservicios: el exito con `text-embeddings-inference` y `transformers` facilita su despliegue tras una API HTTP con latencia baja al tratarse de un encoder pequeno.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Baseline (TF-IDF + LogisticRegression) | 0.6613 | 0.6617 |
| Fine-Tuned AraBERTv02 | 0.7240 | 0.7234 |

No se han publicado resultados de benchmarks de referencia generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,54 GB en FP32 (135 M parametros x 4 bytes) y del orden de 0,28 GB en FP16/BF16, mas overhead de activaciones; el repositorio ocupa 0,5 GB en el Hub.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; funciona en CPU para cargas por lotes pequenas.
- Cabe con holgura en GPUs de consumo: RTX 3060, RTX 4090, GTX 1660, e incluso en GPU integrada para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (el modelo esta marcado como compatible) y exportacion a ONNX o formato GGUF con herramientas externas (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; se trata de un encoder de 128 tokens por entrada, por lo que la inferencia por lotes es rapida en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| engtawheeb/arabert-arabic-sentiment | 135 M | 128 tokens | Apache 2.0 | Hugging Face |
| aubmindlab/bert-base-arabertv02 | 135 M | 128-512 tokens segun configuracion de uso | Apache 2.0 | Hugging Face (base, sin cabeza de sentimiento) |
| CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment | 135 M | no disponible en esta informacion | no disponible en esta informacion | Hugging Face |

No hay datos comparativos de rendimiento entre estos modelos en la informacion disponible; el unico punto de comparacion publicado es el baseline TF-IDF + LogisticRegression (0,6613 de accuracy frente a 0,7240).

## Limitaciones y advertencias

- El modelo tiene cero descargas y cero likes en el Hub en la fecha de esta ficha; no hay validacion de la comunidad ni madurez productiva demostrada.
- El conjunto de entrenamiento (`engtawheeb/arabic-sentiment-dataset`) no documenta su composicion, tamano ni origen, por lo que no se pueden evaluar sesgos de dominios ni de genero.
- Riesgo de alucinacion no aplicable por ser un clasificador, pero si existe riesgo de etiquetado erroneo en textos ambiguos y en la clase `Mixed`, que suele ser la mas dificil.
- Limitacion de contexto: 128 tokens, insuficiente para resenas largas o discusiones multi-turno; el texto se truncara.
- Restriccion linguistica: solo arabe; el modelo puede dar resultados erróneos con dialectos muy marcados o con texto mezclado con otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documenta la procedencia de los datos de entrenamiento.
- Sin versiones cuantizadas ni formatos alternativos publicados; el despliegue fuera de `transformers` y TEI requeriria trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/engtawheeb/arabert-arabic-sentiment
- Dataset: https://huggingface.co/datasets/engtawheeb/arabic-sentiment-dataset
- Demo en Hugging Face Space: https://huggingface.co/spaces/engtawheeb/arabic-sentiment-demo
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
