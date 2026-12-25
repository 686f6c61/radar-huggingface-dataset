# ChickenBroster/restaurant-reviews-transformer

## Resumen

Restaurant Reviews Transformer es un clasificador de sentimiento en arabe para resenas de restaurantes, desarrollado por el usuario ChickenBroster y publicado en Hugging Face. Clasifica cada resena en tres polaridades (positiva, neutra o negativa) y detecta de forma adicional si contiene lenguaje ofensivo, cubriendo tanto arabe estandar como dialectos. Su relevancia practica radica en que aborda un nicho poco cubierto, el analisis de opiniones gastronomicas en arabe dialectal, con un modelo pequeno y desplegable en entornos modestos.

Arquitectura transformer de una sola capa de auto-atencion con cuatro cabezas, seguida de dos capas densas, implementada en Keras. Cuenta con 1.623.812 parametros y se ha afinado desde el modelo base `ChickenBroster/arabic-sentiment-transformer`. El modelo se entrenó con 3.675 frases generadas por plantillas (tres clases) y 19.725 resenas reales de reparto de Thawq (dos clases), con una longitud maxima de entrada de 48 palabras.

Es un modelo de investigacion temprana (0 descargas, 0 likes en el momento de la consulta) cuya propia model card reconoce que no supera a una linea base TF-IDF en el conjunto ciego de evaluacion, por lo que su uso recomendado por el autor es experimental y como punto de partida para comparaciones futuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de 1 capa de auto-atencion con 4 cabezas + 2 capas Dense) |
| Parametros totales | 1.623.812 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 48 palabras (longitud maxima de resena) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (incluye arabe estandar y dialectos) |
| Licencia | no disponible |
| Formato de pesos | Keras (libreria keras); tamano del repo 0,0 GB |
| Modelo base | ChickenBroster/arabic-sentiment-transformer |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo sigue un esquema de tipo Transformer encoder compacto. El preprocesamiento incluye limpieza del texto (eliminacion de diacriticos, URLs y normalizacion de alef, ya y ta marbuta). Cada palabra se representa mediante la combinacion de tres componentes: un vector de palabra, un vector posicional y un promedio de vectores de subpalabras (n-gramas de caracteres de 3 y 4), lo que ayuda a manejar palabras escritas de forma no vista en entrenamiento. Sobre esa secuencia actua una unica capa de auto-atencion con cuatro cabezas, seguida de dos capas densas que producen dos salidas: tres probabilidades de sentimiento (positiva, neutral, negativa) y una probabilidad de contenido ofensivo.

El entrenamiento parte de los pesos de `ChickenBroster/arabic-sentiment-transformer` y utiliza dos conjuntos de datos: `ChickenBroster/restaurant-reviews-ar` (3.675 frases generadas por plantillas con tres clases) y `lilianaltayyar/thawq-reviews` (19.725 resenas reales de reparto, solo positivo y negativo, derivadas del dataset Talabat de Dheya Mustafa bajo licencia CC BY 4.0). Dado que Thawq no tiene clase neutral, la perdida de estas resenas se calcula unicamente entre positivo y negativo. No se documento el uso de RLHF o DPO. Para la deteccion de ofensas se apoya en un diccionario de palabras en `offence.py`, y la etiqueta de ofensa en Thawq se asigno con ese diccionario, no manualmente.

## Capacidades

- Clasificacion de sentimiento en resenas de restaurantes en tres categorias: positiva, neutra y negativa.
- Deteccion adicional de lenguaje ofensivo mediante una salida probabilistica y un diccionario de apoyo.
- Manejo de arabe estandar y dialectos, gracias al modelo base y a la representacion por subpalabras.
- Representacion robusta ante variantes ortograficas mediante n-gramas de caracteres de 3 y 4.
- Longitud de entrada acotada a resenas de hasta 48 palabras.
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Moderacion de resenas en plataformas de reparto: el modelo puede filtrar comentarios con lenguaje ofensivo antes de su publicacion combinando su salida de ofensa con el diccionario `offence.py`.
- Analisis de satisfaccion en cadenas de restauracion: permite agregar la polaridad de miles de resenas para detectar caidas de calidad por local, siempre con revision humana.
- Monitorizacion en tiempo casi real de opiniones de clientes en mercados arabes: su tamano reducido (1,6 millones de parametros) permite desplegarlo en CPU o GPU pequenas.
- Clasificacion rapida en pipelines de ingestion de datos: al derivar de un transformer ligero en Keras, puede integrarse en un flujo de captura de resenas de terceros.
- Sistema de alertas en atencion al cliente: detectar resenas negativas o con insultos para escalado prioritario al equipo de soporte.
- Estudio comparativo de enfoques en PNL arabe: el modelo sirve como referencia para comparar contra lineas base TF-IDF y contra modelos como CAMeLBERT, tal como propone la propia model card.
- Prototipado de analisis de dialectos: el uso de n-gramas de caracteres ayuda a cubrir variantes de escritura dialectal en contextos gastronomicos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el `model-index` y en la model card:

| Modelo | Conjunto | Split | Metrica | Valor |
|---|---|---|---|---|
| Transformer (este modelo) | ChickenBroster/restaurant-reviews-ar (blind3) | test | Accuracy | 0,75 |
| Transformer (este modelo) | ChickenBroster/restaurant-reviews-ar (blind3) | test | Macro F1 | 0,749 |
| Transformer (este modelo) | lilianaltayyar/thawq-reviews | test | Accuracy | 0,903 |

Comparativas adicionales publicadas en la model card:

| Modelo | Thawq (4.931 resenas reales) Accuracy | blind3 Accuracy | blind3 Macro F1 |
|---|---|---|---|
| Transformer (este modelo) | 0,903 | 0,750 | 0,749 |
| TF-IDF, solo datos del proyecto | 0,793 | 0,800 | 0,774 |
| TF-IDF, con los mismos datos | 0,913 | 0,700 | 0,692 |

Notas del autor: `blind3` esta formado por 40 frases escritas por el equipo, con tres clases, que no entraron ni en entrenamiento ni en seleccion de hiperparametros; la diferencia entre 0,750 y 0,800 corresponde a dos frases. La semilla 2 se eligio entre cuatro segun el conjunto de desarrollo; las precisiones de las cuatro semillas sobre `blind3` son 0,750, 0,750, 0,675 y 0,800, con media 0,744. La deteccion de ofensa no tuvo errores sobre las 40 frases de `blind3`, que solo contienen dos casos ofensivos.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.623.812 parametros y pesos en float32, el modelo ocupa aproximadamente entre 6 y 7 MB, claramente por debajo de 1 GB de VRAM.
- GPU recomendadas: dada su escala, no requiere GPU dedicada; puede ejecutarse en CPU con tensores pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA o integrada (RTX 4090, RTX 3060, incluso equipos sin GPU).
- Opciones de despliegue: la distribucion es via `keras` y un script `predict.py` con `hf download`; no hay documentacion de vLLM, llama.cpp, Ollama ni TGI. El modelo no esta en formato GGUF ni safetensors convencional.
- Latencia y throughput estimados: no disponibles. Dado el tamano y la ventana maxima de 48 palabras, la latencia sera muy baja tanto en CPU como en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en la tarea | Disponibilidad |
|---|---|---|---|---|---|
| Restaurant Reviews Transformer | 1.623.812 | 48 palabras | no disponible | Accuracy 0,903 (Thawq), 0,750 (blind3) | Hugging Face, libreria keras |
| Linea base TF-IDF (datos del proyecto) | no aplica | no aplica | no aplica (basada en scikit-learn) | Accuracy 0,793 (Thawq), 0,800 (blind3) | Codigo local del proyecto |
| Linea base TF-IDF (mismos datos) | no aplica | no aplica | no aplica | Accuracy 0,913 (Thawq), 0,700 (blind3) | Codigo local del proyecto |
| CAMeLBERT (fine-tuning propuesto) | no disponible | no disponible | no disponible | No publicado | Propuesto en notebook de Colab |

Segun la propia model card, este transformer queda en una posicion intermedia: mejora a TF-IDF en las resenas reales de Thawq (0,903 frente a 0,793 y 0,913) pero no supera a la linea base del proyecto en el conjunto ciego `blind3` (0,750 frente a 0,800). Por esa razon el autor sigue utilizando TF-IDF en su aplicacion de restaurante.

## Limitaciones y advertencias

- El autor reconoce que el modelo no supera a TF-IDF en el conjunto ciego `blind3`, y que su uso en produccion no esta respaldado por su rendimiento actual.
- Errores en palabras poco frecuentes del dominio: por ejemplo, clasifica como positiva la frase «الفراخ كانت ناشفة جدا» (el pollo estaba muy seco).
- No comprende sarcasmo.
- La clase neutral solo esta presente en el conjunto sintetico `restaurant-reviews-ar`; Thawq no la tiene, lo que limita la fidelidad de esa etiqueta en resenas reales.
- La etiqueta de ofensa en Thawq se asigno con un diccionario (`offence.py`) y no mediante anotacion manual, por lo que la evaluacion de esa capacidad tiene sesgo de circularidad.
- Licencia no disponible: no se puede asumir el uso comercial sin confirmar la licencia con el autor.
- Longitud maxima de 48 palabras; resenas mas largas podrian ser truncadas y perder informacion.
- La model card recomienda explicitamente no tomar decisiones sobre resenas de clientes únicamente con la salida del modelo.
- Con 0 descargas y 0 likes, no existen senales de validacion por parte de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChickenBroster/restaurant-reviews-transformer
- Modelo base: https://huggingface.co/ChickenBroster/arabic-sentiment-transformer
- Dataset del proyecto: https://huggingface.co/datasets/ChickenBroster/restaurant-reviews-ar
- Dataset Thawq Reviews: https://huggingface.co/datasets/lilianaltayyar/thawq-reviews
- Autor del dataset Thawq: https://huggingface.co/lilianaltayyar
- Dataset original Talabat (Dheya Mustafa, CC BY 4.0): https://data.mendeley.com/datasets/gpg5s6g8s7/2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ChickenBroster/Restaurant-Review-Analyzer
- Notebook de fine-tuning de CAMeLBERT: https://colab.research.google.com/#fileId=https%3A//huggingface.co/ChickenBroster/restaurant-reviews-transformer/blob/main/notebooks/camelbert_fine_tuning.ipynb
