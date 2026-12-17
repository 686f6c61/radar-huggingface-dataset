# ml-intern-internal/ml-eval-imdb-three-artifacts-b143c5-r0

## Resumen

`ml-intern-internal/ml-eval-imdb-three-artifacts-b143c5-r0` es un repositorio de Hugging Face que contiene la receta de entrenamiento de un clasificador binario de sentimiento en ingles, obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` sobre el dataset `stanfordnlp/imdb` (25.000 resenas de entrenamiento y 25.000 de test). El autor es la organizacion `ml-intern-internal` y el pipeline declarado es `text-classification`.

El punto critico es que **el entrenamiento no se ha ejecutado**: la model card indica explicitamente que la sesion que preparo el trabajo no pudo lanzar jobs de computo, por lo que el repositorio contiene el script `train.py` y no pesos entrenados. La demo asociada informa de "model not trained yet". Por tanto, no existe un modelo utilizable para inferencia en el momento de redactar esta ficha.

Su relevancia es, por ahora, la de un artefacto reproducible de receta: define base, datos, hiperparametros, metrica y flujo de publicacion, y declara un rendimiento esperado de 88-92 % de accuracy en test segun los numeros canonicos de esa configuracion, no medidos en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), con cabeza de clasificacion de 2 etiquetas (NEGATIVE / POSITIVE) |
| Parametros totales | 67 M (corresponden al modelo base `distilbert-base-uncased`; los pesos fine-tuned no existen todavia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens maximos del modelo base; en la receta se trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (no se publican pesos; el base admite cuantizacion estandar de transformers/ONNX) |
| Idiomas soportados | no disponible en la model card; el modelo base es uncased en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene `train.py`, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas y 67 millones de parametros obtenido por destilacion de conocimiento de BERT-base, con tokenizador WordPiece en minusculas y sin distincion de mayusculas (`uncased`). Sobre el encoder se anade una cabeza de clasificacion secuencial con dos clases, NEGATIVE (etiqueta 0) y POSITIVE (etiqueta 1), para la tarea de analisis de sentimiento binario.

La receta de fine-tuning esta completamente especificada en la model card: dataset `stanfordnlp/imdb` en configuracion `plain_text`, splits `train` y `test` con columnas `text` y `label`; truncacion a 256 tokens con padding dinamico; 2 epochs; learning rate 2e-5; batch size 16 en fp16; weight decay 0.01; semilla 42. La evaluacion se realiza por accuracy sobre el conjunto de test completo de 25.000 resenas al final de cada epoch, con carga del mejor checkpoint (`load_best_model_at_end`) antes de publicar. El registro de metricas se envia a un Space de Trackio (`GuillaumeSalouHF/imdb-sentiment-classifier-trackio`) y se requiere `trackio==0.47.0`. El script admite un modo `--smoke` con 200 muestras para comprobar memoria y tiempo por paso sin publicar pesos.

No se documenta ningun uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un fine-tuning supervisado clasico de clasificacion. Tampoco se documenta innovacion tecnica alguna mas alla del propio flujo reproducible de entrenamiento y publicacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, una vez entrenado.
- Procesamiento de resenas de hasta 256 tokens por truncacion de la receta (el encoder admite hasta 512).
- Inferencia por lotes con padding dinamico, segun la configuracion de entrenamiento.
- No soporta generacion de texto: es un modelo discriminativo de clasificacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el base es uncased en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Estado actual: sin pesos entrenados, por lo que ninguna de las capacidades anteriores es ejecutable en este repositorio.

## Casos de uso

- Moderacion de resenas de producto: clasificar resenas de comercio electronico en positivas o negativas para enrutar quejas a soporte y destacar testimonios. El modelo base de 67 M parametros permite inferencia en CPU con baja latencia una vez entrenado.
- Analisis de sentimiento en encuestas abiertas: procesar respuestas de texto libre de NPS o satisfaccion y agregar el porcentaje de sentimiento por segmento, aprovechando el truncado a 256 tokens para respuestas tipicas.
- Monitorizacion de reputacion en redes: clasificar menciones o comentarios en ingles y generar alertas cuando la proporcion de sentimiento negativo supera un umbral, con despliegue en un contenedor pequeno.
- Etiquetado previo para anotacion humana: usar el clasificador como pre-etiquetador de un corpus nuevo y revisar solo los casos de baja confianza, reduciendo el coste de anotacion.
- Filtrado de datos de entrenamiento: separar resenas positivas y negativas en un pipeline de curación de datasets para tareas posteriores de generacion o recomendacion.
- Clasificacion en el borde (edge): al tratarse de un modelo de 67 M parametros, es viable exportarlo a ONNX o cuantizarlo a int8 y ejecutarlo en dispositivos con pocos recursos, siempre que el caso de uso sea en ingles y de dominio similar a resenas de cine.
- Linea base de evaluacion: servir como referencia rapida en experimentos de clasificacion de sentimiento antes de probar modelos mayores, dado su coste de entrenamiento bajo (2 epochs sobre 25.000 ejemplos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara un valor esperado de 88-92 % de accuracy en el conjunto de test de IMDb "segun los numeros canonicos de esta receta", sin medicion ejecutada ni tabla de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible al no existir pesos publicados. Para un DistilBERT de 67 M parametros en fp32 se situa en torno a 250-300 MB de pesos, mas overhead de activaciones segun longitud de secuencia; en fp16 o int8 baja a aproximadamente 130-150 MB.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada para inferencia; para el entrenamiento de 2 epochs con batch 16 y secuencias de 256 tokens, una GPU con 8-12 GB de VRAM es suficiente en fp16.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no documentadas en el repositorio. Al ser un modelo de transformers con arquitectura DistilBERT, seria compatible con los formatos y runtimes habituales (pipeline de transformers, exportacion a ONNX, cuantizacion dinamica), pero no hay artefactos publicados que lo confirmen.
- Latencia y throughput estimados: no disponibles. El modo `--smoke` del script mide memoria y tiempo por paso con 200 muestras, pero no se publican esos valores.

## Comparativa con modelos similares

No hay datos de rendimiento medidos en este repositorio, por lo que la comparativa se limita a caracteristicas estructurales conocidas de alternativas de la misma categoria (clasificacion de sentimiento en ingles sobre IMDb).

| Modelo | Parametros | Contexto | Rendimiento en IMDb | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Este repositorio (DistilBERT IMDb, sin entrenar) | 67 M (base) | 512 (truncado a 256 en la receta) | 88-92 % accuracy esperado, no medido | apache-2.0 | No (solo receta) |
| `distilbert-base-uncased-finetuned-sst-2-english` | 67 M | 512 | No disponible en esta ficha; entrenado en SST-2, no en IMDb | apache-2.0 | Si |
| `textattack/bert-base-uncased-imdb` | 110 M | 512 | No disponible en esta ficha | apache-2.0 | Si |
| `lvwerra/distilbert-imdb` | 67 M | 512 | No disponible en esta ficha | apache-2.0 | Si |

La diferencia practica frente a las alternativas es que este repositorio no ofrece pesos: cualquier comparacion de rendimiento real queda pendiente de que se ejecute el entrenamiento.

## Limitaciones y advertencias

- El modelo no esta entrenado: el repositorio contiene `train.py` y no pesos. No debe usarse en produccion ni en evaluaciones hasta que se lance el run completo.
- La demo asociada devuelve "model not trained yet", por lo que no hay forma de probar el modelo desde el Space.
- El rendimiento declarado (88-92 % accuracy) es una expectativa basada en numeros canonicos de la receta, no un resultado medido en este repositorio.
- Sesgos conocidos: no documentados. El dataset IMDb contiene resenas de cine en ingles con sesgo de dominio y de estilo; un clasificador entrenado solo con el puede degradarse en otros dominios (productos, redes sociales, texto corto).
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en textos sarcasticos, mixtos o con negaciones.
- Limitaciones de contexto e idioma: truncado a 256 tokens en la receta, de modo que resenas largas pierden informacion; el modelo base es uncased y en ingles, sin capacidades multilingues documentadas.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero conviene verificar la licencia del dataset IMDb y de los pesos base en caso de redistribucion.
- Caveat de produccion: el script requiere un token con permisos de escritura en el repositorio y un Space de Trackio configurado; el flujo de publicacion depende de variables de entorno externas.
- El repositorio parece un artefacto interno de evaluacion (`ml-intern-internal`, 0 descargas, 0 likes), sin mantenimiento ni soporte documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-b143c5-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Demo Space: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-b143c5-r0-demo
- Space de metricas Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/imdb-sentiment-classifier-trackio
