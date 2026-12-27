# finetunes/modernbert-seed_11-imdb

## Resumen

`modernbert-seed_11-imdb` es un ajuste fino concreto (fine-tune) del modelo encoder `answerdotai/ModernBERT-base` (149,6 millones de parametros) entrenado para clasificacion binaria de sentimiento en resenas de cine del corpus IMDB. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones identicas en datos e hiperparametros que solo difieren en la semilla de entrenamiento (en este caso, la semilla 11), con el objetivo explicito de estudiar la variabilidad entre semillas.

El modelo resuelve una tarea acotada: dado un texto en ingles de hasta 512 tokens, devuelve una etiqueta de sentimiento (positiva o negativa) junto con su probabilidad. Su interes no reside tanto en superar el estado del arte —alcanza un 0,9587 de accuracy y macro F1 en el split de test de IMDB— como en su caracter reproducible y en la publicacion de artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) que permiten analizar la dispersion entre semillas y el espacio de representaciones de la capa final.

Es relevante ahora porque ModernBERT es una de las arquitecturas encoder de referencia para tareas de clasificacion y recuperacion de informacion, con ventanas de contexto muy superiores a las de BERT clasico, y este repositorio ofrece un punto de comparacion controlado y gratuito bajo licencia Apache 2.0 para quien quiera medir el ruido de entrenamiento o partir de un clasificador de sentimiento ya ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), ajustado con cabeza de clasificacion lineal de 2 clases |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens en el entrenamiento (texto truncado a `max_length` 512); la arquitectura base ModernBERT soporta ventanas mayores, pero el modelo card no declara una longitud maxima distinta de la usada en entrenamiento |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; admite cuantizacion posterior a FP16/BF16/INT8/INT4 con herramientas estandar, aunque el autor no publica variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`, una arquitectura encoder tipo transformer presentada por Answer.AI con mejoras sobre BERT clasico (entre ellas, atencion con ventanas alternas y mayor eficiencia en secuencias largas). Sobre esa base se anade una cabeza de clasificacion lineal de dos clases y se ajusta de extremo a extremo sobre `stanfordnlp/imdb` en su commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`, usando el split `train` para entrenar y `test` para evaluar.

El procedimiento es deliberadamente simple y reproducible: 2 epocas, tamano de lote efectivo de 16 (8 por micro-lote con 2 pasos de acumulacion), optimizador AdamW con tasa de aprendizaje 5e-05, weight decay 0,01, planificador lineal con 6 % de warmup y calculo en `bf16`. No se aplica seleccion de modelo: se publica el checkpoint tras la ultima epoca. El entrenamiento completo tarda 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se activaron algoritmos deterministas y solo varia la semilla de ajuste fino (inicializacion de la cabeza, dropout y orden de datos), fijada en 11; la igualdad bit a bit solo esta garantizada con la misma GPU y el mismo stack de software. El codigo completo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio, junto con los ficheros `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en `float16` (entrada de la capa lineal final).

## Capacidades

- Clasificacion de texto binaria en ingles: sentimiento positivo o negativo sobre resenas y textos de opinion.
- Inferencia directa con `transformers` mediante `pipeline("text-classification", ...)`, y compatible con Text Embeddings Inference y con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Extraccion de representaciones: al publicarse las embeddings de la entrada de la capa final para el split de test, el modelo se puede usar para estudiar separabilidad lineal y dispersion de representaciones.
- Reproducibilidad experimental: util como referencia controlada para medir varianza entre semillas frente a las otras 19 ejecuciones de la serie.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido; es un clasificador puro.
- El soporte multilingue es inexistente mas alla del ingles declarado en la model card.

## Casos de uso

- Moderacion de resenas de productos: el modelo clasifica reseñas en ingles en positivas o negativas con 0,9587 de accuracy en IMDB; puede filtrar contenido negativo antes de la revision humana en un sistema de opinion o reputacion.
- Analisis de sentimiento en encuestas abiertas: procesar respuestas cortas en ingles (hasta 512 tokens) y agregar el porcentaje de respuestas positivas por campana o producto.
- Clasificacion de feedback de soporte: etiquetar tickets o comentarios post-incidencia como satisfecho o insatisfecho para priorizar escalados, con la probabilidad de la etiqueta como puntuacion de confianza.
- Investigacion sobre variabilidad de semillas: dado que forma parte de una serie de 20 ejecuciones con la misma configuracion, sirve para comparar logits y representaciones entre semillas y estimar la incertidumbre del entrenamiento.
- Benchmark de pipelines de despliegue: al ser un encoder de 149,6 millones de parametros, es adecuado para medir latencia y throughput de vLLM/TEI/llama.cpp en tareas de clasificacion sin carga generativa.
- Analisis de incrustaciones para agrupamiento de opiniones: usando `eval_embeddings.npy` o ejecutando el modelo sin la cabeza lineal se obtienen representaciones de 768 dimensiones utiles para clustering o deteccion de duplicados en corpora de resenas.
- Filtrado de datos para entrenamiento: clasificar documentos de un corpus en ingles por polaridad antes de construir un conjunto de entrenamiento posterior (por ejemplo, para modelar estilo o valoraciones).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub, `verified: false`):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | test (stanfordnlp/imdb) | 0,9587 |
| Macro F1 | test (stanfordnlp/imdb) | 0,9587 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP32/BF16: unos 0,6 GB de pesos en `safetensors`; con activaciones y overhead de framework, el pico de memoria ronda 1-2 GB, por lo que cabe en practicamente cualquier GPU consumer (GTX 1650 4 GB, RTX 3050, RTX 4060/4070/4090, RTX 5070 Ti usada por el autor) e incluso en CPU.
- Cuantizacion INT8/INT4 (via `optimum` o llama.cpp/GGUF): reduce los pesos a unos 150-300 MB; el autor no publica variantes cuantizadas.
- Veredicto consumer: si, en cualquier GPU consumer moderna; el entrenamiento completo se realizo en una RTX 5070 Ti en 5,2 minutos.
- Opciones de despliegue: `transformers` (pipeline estandar), Text Embeddings Inference (el repositorio incluye `text-embeddings-inference` y `endpoints_compatible`), endpoints de Hugging Face, y exportacion a ONNX o GGUF mediante herramientas externas.
- Latencia y throughput: no publicados por el autor. Para una estimacion orientativa, un encoder de 149,6 millones de parametros con secuencias de 512 tokens en una GPU consumer moderna suele procesar decenas o cientos de documentos por segundo por lote, pero no hay cifras oficiales en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto entrenado | Test IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modernbert-seed_11-imdb` | 149,6 M | 512 tokens | Accuracy 0,9587 / macro F1 0,9587 (autor) | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` (sin ajustar) | 149,6 M | Base | No disponible (es el modelo base, no clasifica sin cabeza) | Apache 2.0 | Hugging Face |
| Otras 19 ejecuciones de la misma serie `finetunes` con semilla distinta | 149,6 M | 512 tokens | No disponible en la informacion proporcionada (solo la semilla 11) | Apache 2.0 | Hugging Face |
| Clasificadores BERT/RoBERTa ajustados en IMDB (p. ej. `textattack/bert-base-uncased-imdb`) | ~110-125 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 / MIT segun variante | Hugging Face |

## Limitaciones y advertencias

- Dominio y idioma acotados: el modelo solo esta entrenado y declarado para ingles y para el dominio de resenas de cine de IMDB; generalizara peor en otros generos, jerga o idiomas.
- Riesgo de sobreajuste a artefactos del dataset IMDB (longitud de la resena, vocabulario cinematografico, distribucion equilibrada de clases); la polaridad en textos breves o ambiguos puede ser poco fiable.
- Truncado a 512 tokens: las resenas mas largas se recortan, con la perdida de informacion correspondiente.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero la probabilidad de salida no debe interpretarse como calibracion garantizada.
- Sesgos: el dataset IMDB tiene su propia distribucion de opiniones, autores y peliculas que puede inducir sesgos hacia generos o epocas concretas.
- Uso comercial permitido por licencia Apache 2.0 del modelo base y del modelo ajustado; sin embargo, el autor no ofrece garantias de rendimiento en produccion ni un modelo calibrado para umbrales estrictos.
- Reproducibilidad: la igualdad bit a bit solo se espera en la misma GPU (RTX 5070 Ti) y el mismo stack de software; en otro hardware puede haber diferencias menores.
- Modelo sin validacion de un conjunto de desarrollo: se publica el checkpoint tras la ultima epoca sin seleccion de modelo, por lo que no hay garantia de que sea el mejor punto de la curva de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_11-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/modernbert-seed_11-imdb/tree/main/training)
- Papers, blogs o demos adicionales: no disponible en la informacion proporcionada.
