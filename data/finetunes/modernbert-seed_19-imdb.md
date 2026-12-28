# finetunes/modernbert-seed_19-imdb

## Resumen

`modernbert-seed_19-imdb` es un modelo de clasificacion de texto en ingles obtenido al afinar el encoder `answerdotai/ModernBERT-base` sobre el conjunto de datos `stanfordnlp/imdb` (analisis de sentimiento binario). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de afinado; esta concreto usa la semilla 19.

No es un modelo pensado para produccion generalista, sino una pieza de un estudio de variabilidad entre semillas: el repositorio incluye los logits de evaluacion y las embeddings de la capa lineal final para todos los ejemplos del split de test, lo que permite analizar la dispersion del rendimiento entre ejecuciones. El autor declara una accuracy de 0,9566 y un macro F1 de 0,9566 en el split de test de IMDB.

Su relevancia es metodologica: sirve como referencia reproducible (versiones fijadas de paquetes, commits del modelo base y del dataset, hardware documentado) para medir cuanto cambia el resultado de un afinado de clasificacion por el mero cambio de semilla. Con 149,6 millones de parametros y 512 tokens de longitud maxima de entrada, es un modelo pequeno y facil de ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder basado en transformer (ModernBERT-base) con cabeza de clasificacion lineal de 2 clases |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado); capacidad nativa de ModernBERT no detallada en la model card |
| Tipos de cuantizacion | no disponible de forma explicita; el entrenamiento se realizo en bf16 y el repo incluye pesos en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8` y anade una cabeza de clasificacion de dos clases (sentimiento negativo/positivo). El afinado se hizo sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y se evaluo en `test`. La configuracion concreta: longitud maxima de 512 tokens con truncado, 2 epocas, tamano de lote 8 con acumulacion de 2, optimizador AdamW con learning rate 5e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 5,3 minutos en una NVIDIA GeForce RTX 5070 Ti.

La ejecucion es reproducible: se activaron algoritmos deterministas, se fijo la semilla de afinado en 19 (inicializacion de la cabeza clasificadora, dropout y orden de datos) y se documentan las versiones exactas de `transformers` (5.27.1), `torch` (2.16.0), `datasets` (5.2.0), `accelerate` (1.16.0), `scikit-learn` (1.10.0) y `numpy` (2.5.5). La igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software. Un detalle tecnico relevante: con `train_sampling_strategy: group_by_length`, `transformers` 5 agrupa tambien los lotes de evaluacion por longitud, de modo que los logits se guardaron inicialmente en ese orden y se reordenaron despues al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla; la accuracy resultante coincide con la de `metrics.json`. Ademas del modelo se publican `eval_logits.npy` (logits de todos los ejemplos de test, en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para esos mismos ejemplos).

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles, con salida de etiquetas y puntuaciones via `pipeline("text-classification")`.
- Extraccion de representaciones: el repo incluye las embeddings de entrada de la capa lineal final para los ejemplos de test.
- Analisis de variabilidad entre semillas: forma parte de un conjunto de 20 ejecuciones comparables que solo difieren en la semilla.
- Compatible con `transformers` y con Text Embeddings Inference / endpoints compatibles (etiquetas `text-embeddings-inference` y `endpoints_compatible`).
- Longitud de entrada de hasta 512 tokens, suficiente para resenas de longitud habitual de IMDB.
- Sin capacidades declaradas de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Analisis de sentimiento sobre resenas de productos o peliculas en ingles: el modelo clasifica un texto en positivo o negativo con una accuracy declarada de 0,9566 en IMDB su uso directo en pipelines de monitorizacion de opinion.
- Estudio de reproducibilidad en investigacion: al existir 20 ejecuciones con la misma configuracion y distinta semilla, se puede cuantificar la varianza del rendimiento y de los logits por el cambio de semilla.
- Analisis de calibracion y dispersion de predicciones: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten estudiar margenes de decision, errores frontera y separabilidad de clases en la capa final.
- Baseline para comparar tecnicas de afinado: sirve como referencia fija (mismo modelo base, mismos datos, mismos hiperparametros) frente a variantes como regularizacion, distintas tasas de aprendizaje o seleccion de epoca.
- Destilacion o transferencia: al estar en ingles y con 149,6 M de parametros, puede usarse como profesor o como encoder de partida para tareas de clasificacion relacionadas.
- Clasificacion por lotes en entornos con recursos limitados: su tamano reducido y la fijacion de bf16 permiten ejecutarlo en GPU de consumo o en CPU con latencias bajas para volumenes moderados de texto.
- Validacion de infraestructura de despliegue: util para probar integraciones de `transformers`, Text Embeddings Inference o endpoints compatibles con un modelo de clasificacion pequeno antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor | Verificado |
|---|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,9566 | No |
| Macro F1 | stanfordnlp/imdb, test | 0,9566 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 149,6 millones de parametros y pesos en safetensors, un calculo orientativo en precision completa ronda los 600 MB de pesos, y menos en bf16/fp16; la model card no aporta cifras medidas.
- GPU recomendadas: no hay recomendaciones de inferencia publicadas; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU de consumo: si, por tamano (el repo completo ocupa 0,6 GB); no se detallan modelos concretos probados para inferencia.
- Opciones de despliegue: `transformers` (ejemplo de `pipeline` en la model card), Text Embeddings Inference y endpoints compatibles segun las etiquetas del Hub. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el unico dato temporal es el entrenamiento (5,3 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_19-imdb | 149.606.402 | 512 tokens (entrenamiento) | Accuracy 0,9566; macro F1 0,9566 (autor) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| answerdotai/ModernBERT-base | no disponible en la informacion | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Otras ejecuciones semilla 1-18 y 20 de la misma serie | misma arquitectura y tamano | 512 tokens | no disponible (no se aportan sus metricas) | Apache 2.0 (serie) | Hugging Face |

No se dispone de datos de modelos comparables de terceros (por ejemplo, otros encoders afinados en IMDB) en la informacion proporcionada, por lo que no se incluye comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse sobre IMDB (resenas de peliculas en ingles) puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en textos fuera de dominio, ironia, sarcasmo o resenas mezcladas; la accuracy declarada es de 0,9566 en el dominio de test de IMDB.
- Limitaciones de contexto e idioma: solo ingles y entradas de hasta 512 tokens con truncado durante el entrenamiento; textos mas largos pierden informacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, no se documentan los terminos del dataset de origen ni del modelo base en la informacion proporcionada.
- Caveat de produccion: el modelo se publica sin seleccion de modelo (estado tras la ultima epoca) y como parte de un estudio de semillas, no como un clasificador optimizado; las metricas son no verificadas y el modelo tiene 0 descargas y 0 likes en el momento de la consulta.
- Reproducibilidad: la coincidencia bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack documentado; el orden de los logits guardados requirio reordenacion posterior al entrenamiento.
- No debe usarse en aplicaciones que requieran analisis multilingue, clasificacion multiclase ni tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_19-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Carpeta de codigo de entrenamiento: `training/` en el propio repositorio
