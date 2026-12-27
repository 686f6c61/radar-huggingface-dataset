# finetunes/modernbert-seed_1-imdb

## Resumen

`finetunes/modernbert-seed_1-imdb` es un ajuste fino de `answerdotai/ModernBERT-base` para clasificación binaria de sentimiento (positivo/negativo) sobre el conjunto de datos IMDB, que contiene 50.000 resenas de peliculas en ingles. Lo publica el usuario `finetunes` el 27 de diciembre de 2026 con licencia Apache 2.0 y 149.606.402 parametros, todos ellos densos, sin mezcla de expertos.

Su interes no es tanto conseguir el mejor estado del arte como servir de control reproducible dentro de una serie de 20 ejecuciones realizadas sobre la misma tarea, con los mismos datos y los mismos hiperparametros, y que solo difieren en la semilla de ajuste fino; esta es la ejecucion con semilla `1`. Alcanza un 0,9578 de accuracy y macro F1 en el split de test y acompaña los pesos con los logits y las embeddings de evaluacion en orden de dataset, lo que permite analizar la varianza entre semillas y las fronteras de decision.

Ademas, el modelo es ligero: el ajuste completo se realizo en 2 epocas y 5,2 minutos sobre una RTX 5070 Ti, de modo que puede ejecutarse en GPU de consumo y usarse como referencia rapida en tareas de clasificacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (ModernBERT) con atencion bidireccional y cabecera de clasificacion lineal sobre el token de clasificacion |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (modelo denso, no es MoE) |
| Longitud de contexto | no disponible como contexto nativo del modelo; la inferencia y el ajuste se hicieron con `max_length` 512 con truncado |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se sirven en `safetensors` en bf16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un codificador transformer de 149,6 millones de parametros orientado a tareas de comprension y clasificacion de texto en ingles. Sobre esa base se anadio una cabeza de clasificacion de dos clases y se ajusto todo el modelo de extremo a extremo sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando con `test`.

El ajuste fue minimamente elaborado: `max_length` de 512 con truncado, 2 epocas, tamano de lote efectivo de 16 (8 x 2 de acumulacion), optimizador AdamW con tasa de aprendizaje 5e-05 y weight decay 0,01, planificador lineal con un 6 % de calentamiento y precision mixta bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. La unica fuente de variacion respecto a las otras 19 ejecuciones de la serie es la semilla de ajuste fino (`1`), que determina la inicializacion de la cabeza, el dropout y el orden de los datos. Al tratarse de una clasificacion de resenas, no consta ninguna fase de RLHF ni DPO.

El repositorio incluye el codigo completo de entrenamiento, la configuracion y el `uv.lock` en `training/`, con algoritmos deterministas activados; la igualdad bit a bit solo es esperable sobre la misma GPU (NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801) y la misma pila de software: `transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas positiva/negativa) con una probabilidad asociada, devuelta por la cabecera lineal.
- Generacion de embeddings de frase y de representaciones intermedias mediante la salida del codificador.
- Inferencia en una sola pasada de hasta 512 tokens; las entradas mas largas se truncan.
- Uso directo con la libreria `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad declarada con Text Embeddings Inference y con endpoints compatibles.
- Analisis de reproducibilidad: se publican `eval_logits.npy` (logits de todos los ejemplos de `test`, en orden del dataset) y `eval_embeddings.npy` (entrada en float16 de la capa lineal final), utiles para estudiar calibracion y varianza entre semillas.
- No soporta tool calling, agentes, generacion de texto libre, razonamiento multiepaso, vision, audio ni idiomas distintos del ingles.

## Casos de uso

- Analisis de satisfaccion del cliente: clasificar comentarios o resenas en ingles como positivos o negativos con etiquetas y puntuaciones, sin necesidad de un modelo generativo, aprovechando la ventana de 512 tokens que cubre la mayoria de opiniones.
- Moderacion de resenas de plataformas: filtrar evaluaciones negativas de productos o servicios para priorizar la revision humana cuando la probabilidad supera un umbral configurable.
- Linea base reproducible para experimentos academicos: al ser una de 20 ejecuciones identicas salvo por la semilla, sirve para cuantificar la varianza entre semillas y como comparador controlado de tecnicas de ajuste.
- Monitorizacion de redes sociales y foros: deteccion temprana de sentimiento negativo en publicaciones en ingles al agrupar opiniones por tematica o producto.
- Clasificacion documental dentro de un pipeline de extraccion: etiquetar resenas y comentarios dentro de un proceso ETL mayor que almacene la prediccion junto al texto original.
- Investigacion sobre confianza y calibracion: usar `eval_logits.npy` y `eval_embeddings.npy` para trazar fronteras de decision, medir solapamiento entre clases o comparar el comportamiento de la ultima capa entre semillas.
- Prototipado web o API ligera: el modelo cabe en GPU de consumo y se expone con Text Embeddings Inference o un `pipeline` de `transformers`, con tiempos de arranque bajos para demos y validaciones rapidas.
- Evaluacion comparativa de infraestructura: al entrenarse en 5,2 minutos y con coste minimo, es util como tarea de referencia para medir latencia y throughput de distintos despliegues.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card para el split `test` de `stanfordnlp/imdb`, con `verified: false`:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text classification | stanfordnlp/imdb (`test`) | Accuracy | 0,9578 |
| Text classification | stanfordnlp/imdb (`test`) | Macro F1 | 0,9578 |

No se han publicado otros resultados de benchmarks en la informacion disponible. El autor no compara explicitamente con otros modelos, pero el propio formato de la serie (20 semillas sobre la misma tarea) esta pensado para medir la variacion entre semillas en lugar de maximizar la metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 400-600 MB en bf16 o fp16 para los 149,6 millones de parametros, mas el margen para lotes y activaciones; en fp32 se duplica hasta aproximadamente 1-1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; la referencia usada para el ajuste es una NVIDIA GeForce RTX 5070 Ti, y el ajuste completo de 2 epocas tardo 5,2 minutos.
- Cabe sobradamente en GPU de consumo como RTX 3060, RTX 4070, RTX 4090 o la propia RTX 5070 Ti, y tambien en tarjetas de datacenter como A100 o H100 para inferencia por lotes.
- Despliegue: `transformers` 5.27.1 con `pipeline("text-classification")`, Text Embeddings Inference o servicios compatibles declarados; tambien es posible exportarlo a ONNX o ejecutarlo en CPU con un rendimiento moderado para lotes pequenos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Los unicos puntos de referencia conocidos son el propio modelo base `answerdotai/ModernBERT-base` (149,6 millones de parametros, licencia Apache 2.0, codificador en ingles) y las otras 19 ejecuciones de la serie, cuyos resultados no se detallan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| finetunes/modernbert-seed_1-imdb | 149.606.402 | 512 tokens truncados en ajuste y evaluacion | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 millones | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otras 19 ejecuciones de la serie | 149.606.402 | igual | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre resenas de peliculas en ingles de `stanfordnlp/imdb`: el dominio y el idioma son muy concretos, por lo que la transferencia a otros dominios (productos, noticias, redes sociales) o a otros idiomas no esta garantizada.
- Los textos se truncan a 512 tokens, de modo que una resena larga puede perder contexto relevante para la clasificacion.
- El autor no afirma verificacion externa de las metricas (`verified: false`), y no hubo seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion intermedia.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la frontera de decision; los logits publicados permiten calibrar umbrales.
- Sesgos conocidos: no disponible en la informacion proporcionada; se heredan los del corpus IMDB y los de `ModernBERT-base`.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; no hay restricciones adicionales declaradas.
- Reproducibilidad limitada: la igualdad bit a bit solo se espera con la misma GPU y la misma pila de software; las versiones de paquetes y los commits de datos y modelo estan fijados en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_1-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento incluido en el repositorio: carpeta `training/` de `finetunes/modernbert-seed_1-imdb`
- Otros enlaces relevantes (papers, blogs, demos): no disponible en la informacion proporcionada
