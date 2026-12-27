# finetunes/modernbert-seed_15-imdb

## Resumen

modernbert-seed_15-imdb es un modelo de clasificacion de texto en ingles obtenido al ajustar el modelo base answerdotai/ModernBERT-base sobre el conjunto de datos stanfordnlp/imdb, que contiene resenas de peliculas etiquetadas como positivas o negativas. Lo publica el usuario finetunes dentro de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de ajuste fino, con el objetivo de estudiar la variabilidad entre semillas.

El modelo es un encoder de arquitectura ModernBERT con 149.606.402 parametros y una ventana de contexto de 512 tokens, que corresponde al truncamiento aplicado durante el entrenamiento. En la particion de test declara una precision de 0,9579 y un macro F1 de 0,9579. Su interes practico no es tanto el rendimiento absoluto en una tarea clasica de analisis de sentimiento como servir de referencia reproducible: junto a los pesos se publican los logits de evaluacion y las representaciones de la ultima capa lineal para cada ejemplo de test, lo que facilita analisis de calibracion, varianza entre semillas y comparativas de ensembles.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors, por lo que puede desplegarse con la libreria transformers, con text-embeddings-inference o en endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion alterna local/global y RoPE) |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncamiento aplicado en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base en el commit 8949b909ec900327062f0ebf497f51aef5e6f0c8, un encoder de nueva generacion que sustituye la atencion global completa por una combinacion de capas con atencion local y capas con atencion global, incorpora codificacion posicional rotatoria (RoPE) y usa tecnicas de eficiencia como flash attention y padding unpad para acelerar la inferencia. Sobre esa base se anade una cabeza de clasificacion binaria, cuyos pesos se inicializan de forma dependiente de la semilla.

El ajuste fino se realizo sobre la particion train de stanfordnlp/imdb (commit e6281661ce1c48d982bc483cf8a173c1bbeb5d31) y se evaluo en la particion test. Los hiperparametros documentados son: longitud maxima de 512 tokens con truncamiento, 2 epocas, tamano de lote 8 con acumulacion de gradientes de 2, optimizador AdamW con tasa de aprendizaje 5e-05, weight decay de 0,01, planificador lineal con un 6 % de warmup y precision bf16. No se aplico seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 5,3 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, y se activaron algoritmos deterministas. La semilla de ajuste fino es 15.

Como material de reproducibilidad se incluyen eval_logits.npy, con los logits de cada ejemplo de test en el orden del conjunto de datos, y eval_embeddings.npy en float16, con la entrada de la ultima capa lineal para esos mismos ejemplos. El codigo de entrenamiento, la configuracion y el fichero uv.lock estan en el directorio training/ del repositorio.

## Capacidades

- Clasificacion binaria de texto en ingles: asigna una etiqueta de sentimiento (positiva o negativa) a resenas y textos de opinion.
- Analisis de sentimiento a nivel de documento con entradas de hasta 512 tokens.
- Extraccion de representaciones de la penultima capa, utiles para tareas descendentes o para analisis de embeddings.
- Inferencia por lotes mediante la API pipeline de transformers con la tarea text-classification.
- Compatibilidad con text-embeddings-inference y con endpoints compatibles con la API de Hugging Face.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Analisis de sentimiento de resenas en un pipeline de e-commerce: el modelo clasifica cada resena en positiva o negativa con un contexto de 512 tokens, suficiente para la mayoria de opiniones de producto, y permite agregar puntuaciones por producto o por periodo.
- Monitorizacion de reputacion en redes sociales y foros: clasificacion por lotes de menciones de marca en ingles para alimentar cuadros de mando de sentimiento; el bajo coste de inferencia de un encoder de 150 millones de parametros hace viable procesar volumenes altos.
- Filtrado y moderacion de comentarios: deteccion de opiniones negativas o problematicas antes de su publicacion, usando la probabilidad de la clase como umbral configurable.
- Estudio de variabilidad entre semillas en investigacion: al formar parte de una serie de 20 ejecuciones con hiperparametros identicos, permite medir la dispersion de metricas y comparar logits entre semillas para disenar ensembles o estimar intervalos de confianza.
- Analisis de calibracion y confianza: los ficheros eval_logits.npy y eval_embeddings.npy permiten ajustar temperaturas, estudiar curvas de fiabilidad o entrenar clasificadores secundarios sobre las representaciones sin volver a ejecutar el modelo.
- Etiquetado automatico de datos para entrenamiento posterior: usar el modelo como anotador debil de grandes corpus de resenas en ingles y reducir el coste de anotacion manual.
- Linea base en evaluaciones de clasificacion de texto: referencia rapida y reproducible frente a la que comparar otros encoders o modelos generativos ajustados para la misma tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Particion | Valor |
|---|---|---|
| Accuracy | test | 0,9579 |
| Macro F1 | test | 0,9579 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos (149,6 millones de parametros a 4 bytes), mas el estado de activaciones y el lote; en bf16/fp16 baja a unos 0,3 GB.
- Cabe con holgura en GPU de consumo: cualquier GPU con 2 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, puede ejecutar inferencia por lotes.
- Tambien es viable en CPU para cargas moderadas, dado el tamano reducido del modelo y la eficiencia de ModernBERT en secuencias largas.
- Opciones de despliegue: transformers con pipeline, text-embeddings-inference, endpoints compatibles de Hugging Face, y exportacion a ONNX si se necesita optimizar la inferencia en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia del coste de entrenamiento, el ajuste fino de 2 epocas sobre IMDB completo tardo 5,3 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_15-imdb | 149,6 M | 512 tokens | Accuracy 0,9579; macro F1 0,9579 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base (modelo base, sin ajuste especifico en IMDB) | ~149 M | hasta 8192 tokens segun el modelo base | No disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie finetunes/modernbert-seed_*-imdb | 149,6 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| BERT-base ajustado en IMDB (referencia habitual de la literatura) | ~110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento queda limitada a los valores declarados para este modelo.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles y sobre resenas de peliculas; su rendimiento fuera de ese dominio o en otros idiomas no esta validado.
- Las entradas se truncan a 512 tokens, por lo que textos mas largos pierden informacion final que puede afectar a la clasificacion.
- La evaluacion declarada no esta verificada de forma independiente y procede de una unica particion de test.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos sarcasticos, ambiguos o de dominio muy distinto al de IMDB.
- Se desconoce si el ajuste fino atenua los sesgos presentes en ModernBERT-base y en el corpus IMDB; no se han publicado analisis de sesgo.
- No se han documentado datos de calibracion ni umbrales recomendados para produccion; conviene calibrar con los logits publicados.
- La reproducibilidad bit a bit solo esta garantizada con el mismo modelo de GPU y el mismo stack de software documentado.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre el comportamiento en dominios nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_15-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Conjunto de datos: https://huggingface.co/datasets/stanfordnlp/imdb
- Directorio de codigo de entrenamiento en el repositorio: training/ dentro de https://huggingface.co/finetunes/modernbert-seed_15-imdb
- Commit del repositorio indicado por el autor: a7a435d982a734732e9a7c268fb509f26012785d
- Commit del modelo base: 8949b909ec900327062f0ebf497f51aef5e6f0c8
- Commit del conjunto de datos: e6281661ce1c48d982bc483cf8a173c1bbeb5d31
