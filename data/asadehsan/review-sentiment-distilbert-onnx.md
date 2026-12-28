# asadehsan/review-sentiment-distilbert-onnx

## Resumen

`review-sentiment-distilbert-onnx` es un clasificador de sentimiento binario para resenas de productos en ingles, derivado de `distilbert/distilbert-base-uncased` y distribuido en formato ONNX cuantizado. Lo publica el usuario asadehsan y esta pensado para alimentar un panel de analitica de resenas de producto, etiquetando cada resena como positiva o negativa y marcando como "Uncertain" aquellas en las que el modelo no alcanza un umbral de confianza de 0,725.

El modelo se ha afinado sobre 200.000 resenas de entrenamiento y 5.000 de validacion del dataset Amazon Polarity, con particiones equilibradas (mitad positivas, mitad negativas) y eliminacion de duplicados por cuerpo de resena entre los conjuntos. La cuantizacion reduce el peso de 268 MB a 68 MB con una perdida de 0,09 puntos porcentuales de exactitud en Amazon y 0,12 en IMDb respecto al DistilBERT sin cuantizar, lo que lo hace adecuado para inferencia en CPU o en entornos con recursos limitados.

Su relevancia practica reside en el mecanismo de abstención: en lugar de forzar una etiqueta en casos ambiguos, devuelve "Uncertain" cuando la confianza es baja, permitiendo derivar esos casos a revision humana. Con 256 tokens de contexto maximo y licencia Apache 2.0 en el modelo base, es una pieza util para pipelines de analisis de opiniones a escala, siempre que se resuelva la duda sobre los derechos del corpus de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) |
| Parametros totales | No disponible (modelo base `distilbert-base-uncased`, ~66M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256 tokens durante el entrenamiento |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`); el repositorio solo publica la variante cuantizada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (derechos del corpus de origen sin confirmar) |
| Formato de pesos | ONNX (`model_quantized.onnx`), tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilacion de BERT, y se afina como clasificador de secuencias con dos etiquetas (negativa y positiva, en ese orden en `logits`). El entrenamiento se realizo durante 2 epocas con batch size 32, learning rate 2e-5 y secuencias de hasta 256 tokens sobre 200.000 resenas de entrenamiento y 5.000 de validacion procedentes de `fancyzhx/amazon_polarity`. Las etiquetas derivan de la puntuacion en estrellas: 1-2 se mapea a negativa y 4-5 a positiva, excluyendo las resenas de 3 estrellas del dataset.

El conjunto de datos publicado en el repositorio incluye un mecanismo de abstención calibrado solo con datos de validacion: se eligio el umbral de confianza mas bajo que alcanzase 97,0 % de exactitud sobre el resto de casos con un maximo de 15,0 % de etiquetas "Uncertain". Ademas, el autor elimina resenas duplicadas por cuerpo (ignorando mayusculas, espacios y puntuacion) dentro y entre los conjuntos de entrenamiento, validacion y test, lo que endurece la evaluacion. El repositorio incluye `inference.json` con el umbral y la configuracion, y `metrics.json` con todas las cifras reportadas.

## Capacidades

- Clasificacion binary de sentimiento en resenas de productos en ingles.
- Salida de logits con el orden negativo, positivo que el consumidor convierte a etiqueta mediante `inference.json`.
- Etiqueta "Uncertain" cuando la confianza cae por debajo de 0,725, pensada para revision humana.
- Inferencia en runtime ONNX con las entradas `input_ids` y `attention_mask`.
- Soporte de cuantizacion para despliegue ligero (68 MB frente a 268 MB del modelo sin cuantizar).
- Coleccion de metricas y matrices de confusion incluidas en el repositorio para auditoria.
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Triaje de resenas en un panel de analitica: el modelo etiqueta en lote miles de resenas y marca como "Uncertain" las de baja confianza para que un analista las revise, reduciendo el volumen manual sin sacrificar cobertura.
- Filtrado de opinion en tiempo real en una tienda online: al ser ONNX de 68 MB, se puede ejecutar en CPU junto al servicio web para clasificar cada nueva resena antes de mostrarla en un widget de sentimiento.
- Analisis de campanas de producto: agregar la proporcion de resenas positivas por referencia o variante y detectar caidas de sentimiento tras un cambio de proveedor o de lote.
- Enrutamiento de incidencias: las resenas negativas con confianza alta pueden abrirse como tickets de posventa o alertas al equipo de calidad, mientras las "Uncertain" se enrutan a revision.
- Investigacion de opinion sobre conjuntos historicos: evaluar como linea base rapida sobre IMDb o Amazon Polarity, con la matriz de confusion publicada como referencia.
- Servicio de puntuacion dentro de un pipeline CI/CD de calidad de datos: validar que las resenas ingeridas en un almacen estan correctamente etiquetadas antes de entrenar modelos propios.
- Prototipado de clasificacion de texto en entornos sin GPU: el modelo cabe en un contenedor pequeno con runtime ONNX para demos y validacion de conceptos.

## Benchmarks y rendimiento

Evaluacion sobre el mismo conjunto de test para todos los modelos: 10.000 resenas del fichero de test de Amazon y 5.000 de IMDb. El F1 es la media macro.

| Modelo | Exactitud Amazon | F1 Amazon | Exactitud IMDb | F1 IMDb |
|---|---|---|---|---|
| TF-IDF + regresion logistica | 93,0 % | 0,929 | 90,3 % | 0,903 |
| DistilBERT (tamano completo) | 95,7 % | 0,957 | 90,4 % | 0,904 |
| DistilBERT (ONNX cuantizado) | 95,6 % | 0,956 | 90,3 % | 0,903 |

Rendimiento del mecanismo de abstención (umbral de confianza 0,725):

| Conjunto de test | Porcentaje "Uncertain" | Exactitud sobre el resto |
|---|---|---|
| Amazon | 3,4 % | 97,0 % |
| IMDb | 7,3 % | 93,2 % |

La cuantizacion reduce el modelo de 268 MB a 68 MB con una perdida de 0,09 puntos porcentuales en Amazon y 0,12 en IMDb.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo cuantizado pesa 68 MB, por lo que la memoria necesaria es minima; con secuencias de 256 tokens, la memoria de activaciones es del orden de decenas de MB.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna con runtime ONNX. En caso de usar GPU, cualquier tarjeta consumer reciente (RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer y en dispositivos de borde: si, sin restricciones practicas.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS, etc.); tambien se puede reconvertir o exportar a otros runtimes, y servir mediante un contenedor ligero o una API HTTP. No hay ficheros GGUF publicados en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `review-sentiment-distilbert-onnx` | ~66M (DistilBERT base) | 256 tokens | Apache 2.0 (corpus sin confirmar) | Publicado en HF, ONNX cuantizado, 68 MB |
| `distilbert-base-uncased` (fine-tuned por el autor, sin cuantizar) | ~66M | 512 tokens (arquitectura) | Apache 2.0 | Referencia de la propia ficha, 268 MB |
| TF-IDF + regresion logistica (baseline del autor) | No aplica | No aplica | No disponible | Baseline estadistico, 93,0 % en Amazon |
| Modelos de sentimiento en transformers de tamano similar | No disponible | No disponible | No disponible | No se han proporcionado datos comparativos adicionales |

Nota: el modelo base arquitectonico soporta 512 tokens, pero el afinado se realizo con secuencias de hasta 256 tokens, lo que limita el rendimiento efectivo a esa longitud.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- "Uncertain" indica baja confianza, no opinion neutral; las resenas de 3 estrellas estan excluidas del corpus, por lo que las opiniones mixtas no estan representadas en el entrenamiento.
- El corpus de entrenamiento corresponde a resenas de 2013 o anteriores y esta balanceado al 50 %; los conjuntos reales suelen estar desbalanceados, por lo que la exactitud en produccion diferira.
- El sarcasmo, las opiniones mixtas y el texto que exceda 256 tokens pueden clasificarse mal.
- Una sola etiqueta por resena: el modelo no indica que aspecto del producto es bueno o malo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de etiquetado erroneo confiado en dominios alejados del corpus; el umbral de abstención mitiga parcialmente este riesgo.
- Caveat de licencia: el modelo base es Apache 2.0 y el dataset Amazon Polarity esta marcado como Apache 2.0 en su card, pero la card no muestra que Amazon ni los autores de las resenas concedieran esa licencia. Los derechos sobre las resenas subyacentes estan sin confirmar y deben verificarse antes de un uso comercial.
- El conjunto de test de IMDb se uso solo para evaluacion, no para entrenamiento; el rendimiento en IMDb (90,3 %) es inferior al de Amazon (95,6 %), lo que sugiere sensibilidad al dominio.
- No se ha publicado informacion sobre latencia, throughput ni requisitos de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asadehsan/review-sentiment-distilbert-onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/fancyzhx/amazon_polarity
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
