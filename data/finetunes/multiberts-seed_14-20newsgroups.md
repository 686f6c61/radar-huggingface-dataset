# finetunes/multiberts-seed_14-20newsgroups

## Resumen

`multiberts-seed_14-20newsgroups` es un modelo BERT base afinado para clasificacion de texto en las 20 categorias del conjunto de datos 20 Newsgroups. Lo publica el usuario `finetunes` sobre el checkpoint `google/multiberts-seed_14`, uno de los MultiBERTs, una familia de replicas del BERT original entrenadas con distintas semillas aleatorias de preentrenamiento. El modelo resuelve una tarea concreta de clasificacion multiclase de documentos en ingles y forma parte de una serie de 20 ejecuciones reproducibles disenadas para medir la variacion entre semillas.

La relevancia del checkpoint es metodologica mas que de rendimiento puro: tanto la semilla de preentrenamiento (MultiBERTs, semilla 14) como la de afinado (inicializacion de la cabeza clasificadora, dropout y orden de datos, semilla 14) son iguales en esta ejecucion `k`, de modo que las 20 ejecuciones de la serie difieren simultaneamente en ambas fuentes de aleatoriedad. El modelo incluye artefactos de evaluacion adicionales: los logits de cada ejemplo del split de test (`eval_logits.npy`) y las representaciones de entrada de la capa lineal final en float16 (`eval_embeddings.npy`), ambos en el orden del dataset. El entrenamiento completo tardo 2,5 minutos en una RTX 5070 Ti.

La arquitectura es un transformer tipo BERT base con 109.497.620 parametros (el conteo total de pesos, incluyendo la cabeza de clasificacion). El contexto de entrenamiento fue de 512 tokens truncados y solo se ha entrenado y evaluado en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT base con cabeza de clasificacion multiclase |
| Parametros totales | 109.497.620 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible (los pesos del repo estan en safetensors; el modelo es compatible con las cuantizaciones habituales de transformers y llama.cpp, pero el autor no las documenta) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_14`, un BERT base preentrenado con una semilla aleatoria concreta (14) dentro del proyecto MultiBERTs. Sobre esa base se anade una cabeza de clasificacion lineal para las 20 clases de `SetFit/20_newsgroups` y se afina sobre el split `train`, evaluando en `test`. La configuracion de afinado es: `max_length` 512 con truncado, 4 epocas, batch de 8 por 2 acumulaciones (tamano efectivo 16), AdamW con learning rate 2e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precision bf16. No se realizo seleccion de modelo: se publica el checkpoint de la ultima epoca.

La ejecucion concreta utiliza semilla 14 tanto en el preentrenamiento MultiBERTs como en el afinado (inicializacion de la cabeza, dropout y orden de los datos). Se activaron algoritmos deterministas; la igualdad bit a bit solo es esperable en la misma GPU y con el mismo stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, PyTorch 2.16.0, transformers 5.27.1). Un detalle relevante para reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuya derivada en float32 difiere de la de PyTorch hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` el resultado cambia ligeramente. Ademas, los logits de evaluacion se guardaron originalmente en el orden del `LengthGroupedSampler` agrupado por longitud y se reordenaron despues al orden del split de test invirtiendo el muestreo, comprobando que la accuracy reordenada coincide con la de `metrics.json`.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias en ingles (el modelo devuelve 20 logits, uno por clase).
- Extraccion de representaciones: el checkpoint expone la salida del encoder (las embeddings de entrada de la capa lineal final se publican en `eval_embeddings.npy`), util para analisis de la separabilidad de clases.
- Inferencia por lotes con la pipeline `text-classification` de transformers.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No dispone de tool calling, modo de razonamiento, vision, audio ni generacion de texto libre: es un encoder discriminativo.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Clasificacion de articulos de noticias por tematica: el modelo esta entrenado directamente sobre 20 Newsgroups y sirve como linea base para enrutar documentos de prensa o foros hacia las 20 categorias con una ventana de 512 tokens.
- Estudio de la variabilidad entre semillas: al existen 20 ejecuciones con semillas controladas, se puede comparar la dispersion de accuracy y macro F1 entre `k` y estimar cuanta varianza del resultado proviene del preentrenamiento y cuanta del afinado.
- Analisis de calibracion y errores: con `eval_logits.npy` y `eval_embeddings.npy` en el mismo orden que el split de test, se pueden reproducir curvas de confianza, matrices de confusion y estudios de separabilidad de clases sin reejecutar el modelo.
- Linea base de referencia para tareas de clasificacion de texto en ingles: como BERT base afinado con receta estandar, es un punto de partida rapido (2,5 minutos de entrenamiento) para comparar con clasificadores mas grandes o con modelos de embeddings.
- Prototipado de filtros de contenido o moderacion de foros: la prediccion de 20 clases sobre texto en ingles puede adaptarse mediante afinado adicional a etiquetas mas especificas de contenido.
- Inferencia en CPU o GPUs modestas: con 109 millones de parametros y contexto de 512 tokens, se puede desplegar en entornos sin GPU para clasificar volumenes moderados de documentos.
- Integracion en pipelines de datos con la pipeline de transformers o text-embeddings-inference: util para etiquetar corpus de noticias en tareas auxiliares de evaluacion o como caracteristica adicional en modelos de ranking.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Split |
|---|---|---|
| Accuracy | 0,7095 | test |
| Macro F1 | 0,6947 | test |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 0,4 GB en el repo en safetensors (109,5 millones de parametros); en float32 ronda los 0,44 GB de pesos y en bf16/fp16 alrededor de 0,22 GB, a los que se suman activaciones y el lote de evaluacion.
- GPU de entrenamiento: el autor lo entreno en 2,5 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; para inferencia en produccion no requiere GPU: con una CPU de varios nucleos a 109 millones de parametros y contexto de 512 funciona con latencia de decenas de milisegundos por documento (cifra no publicada por el autor).
- Despliegue: pipeline `text-classification` de transformers, text-embeddings-inference (tag presente en el Hub), endpoints compatibles; no se documentan otros servidores.
- Latencia y throughput: no disponibles (el autor no publica mediciones de inferencia en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_14-20newsgroups` | 109,5 M | 512 tokens | 0,7095 (test) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_14` | 109,5 M | 512 tokens | No disponible (checkpoint base sin afinado) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes/multiberts-seed_k-20newsgroups` | 109,5 M | 512 tokens | No disponible en esta informacion | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de modelos comparables de otra familia (por ejemplo, BERT base estandar afinado en 20newsgroups u otros encoders de tamano similar), por lo que no se comparan cifras adicionales.

## Limitaciones y advertencias

- La model card no publica un analisis de sesgos; al tratarse de un checkpoint afinado para investigar variabilidad entre semillas, no hay documentacion de comportamiento diferencial por subgrupos.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de clasificacion erronea y de confianza mal calibrada; la accuracy de 0,7095 y el macro F1 de 0,6947 implican confusion entre clases en torno al 30 % de los casos, con mayor impacto en las clases desbalanceadas (macro F1 inferior a accuracy).
- Contexto limitado a 512 tokens con truncado: los documentos mas largos se recortan y la informacion final no se tiene en cuenta.
- Solo admite ingles; no ha sido entrenado ni evaluado en otros idiomas.
- Entrenado en un unico dataset (20 Newsgroups) y sin seleccion de modelo: se publica el checkpoint de la ultima epoca, lo que puede no ser el optimo del proceso.
- Los benchmarks declarados no estan verificados (`verified: false`) y son autorreportados; la reproducibilidad bit a bit requiere la misma GPU y stack de software, y puede variar ligeramente segun el kernel GELU utilizado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `google/multiberts-seed_14` conviene revisar tambien las condiciones del modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_14-20newsgroups
- Checkpoint base: https://huggingface.co/google/multiberts-seed_14
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
