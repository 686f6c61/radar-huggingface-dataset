# finetunes/modernbert-seed_5-imdb

## Resumen

`finetunes/modernbert-seed_5-imdb` es un modelo de clasificacion de texto con arquitectura ModernBERT-base, ajustado por el usuario `finetunes` sobre el conjunto de datos `stanfordnlp/imdb` para una tarea de analisis de sentimiento binaria en ingles. El modelo parte de `answerdotai/ModernBERT-base`, un encoder de 149,6 millones de parametros con soporte de contexto largo, y se ha entrenado durante 2 epocas con una longitud maxima de 512 tokens.

Forma parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de ajuste fino (en este caso, la semilla 5). Su proposito principal es el estudio de la variacion entre semillas, no la produccion directa. El repositorio incluye los logits de evaluacion (`eval_logits.npy`) y las embeddings de la ultima capa lineal (`eval_embeddings.npy`) para facilitar analisis reproducibles.

Alcanza una exactitud y un macro F1 de 0,957 en la particion de test de IMDB. La licencia Apache 2.0 y su compatibilidad con `text-embeddings-inference` y endpoints de Hugging Face lo hacen directamente desplegable, aunque su ambito de idioma se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (la arquitectura ModernBERT-base soporta hasta 8192, pero este ajuste se trunco a 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea ModernBERT-base como backbone, un encoder de tipo transformer con atencion bidireccional y mejoras de eficiencia respecto a BERT clasico (atención con rotatory positional embeddings y alternancia de capas locales/globales). Sobre ese backbone se anade una cabeza de clasificacion lineal para 2 clases, entrenada sobre `stanfordnlp/imdb` (resenas de peliculas en ingles). El entrenamiento duro 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, usando bf16, AdamW con learning rate 5e-05, weight decay 0.01, schedule lineal con 6% de warmup, batch de 8 con acumulacion de 2 y 2 epocas. No hubo seleccion de modelo: se publica el estado tras la ultima epoca.

La innovacion principal del repositorio no es arquitectonica sino metodologica: se trata de una de 20 repeticiones controladas que solo varian la semilla de ajuste fino (aqui, `5`), pensadas para medir la varianza debida a la inicializacion de la cabeza, el dropout y el orden de los datos. Se activaron algoritmos deterministas y se documento todo el stack de software (`transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, entre otros) en la carpeta `training/` del repositorio. El archivo `eval_logits.npy` se reordeno a orden de la particion de test tras el entrenamiento, invirtiendo el `LengthGroupedSampler` con semilla.

## Capacidades

- Clasificacion de texto binaria (analisis de sentimiento positivo/negativo) en ingles.
- Inferencia directa mediante `pipeline("text-classification")` de `transformers`.
- Compatibilidad con `text-embeddings-inference` y endpoints gestionados de Hugging Face.
- Extraccion de embeddings de la ultima capa lineal (`eval_embeddings.npy`, float16) para el conjunto de evaluacion.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.

## Casos de uso

- Analisis de sentimiento de resenas de productos o peliculas en ingles: el modelo clasifica fragmentos de hasta 512 tokens con exactitud de 0,957 en IMDB, adecuado para moderacion o agregacion de opiniones.
- Estudio de reproducibilidad y varianza entre semillas: al formar parte de 20 ejecuciones controladas con logits y embeddings publicados, sirve como referencia para medir el impacto de la semilla en tareas de clasificacion.
- Clasificacion de tickets o feedback de usuario en ingles: se puede integrar como primer filtro para separar quejas de comentarios positivos antes de escalar a un LLM.
- Etiquetado automatico de corpus para entrenamiento posterior: permite generar etiquetas debiles en grandes volumenes de texto en ingles, aprovechando su contexto de 512 tokens.
- Monitorizacion de reputacion en redes o foros en ingles: clasificacion por lotes con throughput alto al ser un encoder de 149,6 millones de parametros desplegable en GPU de consumo.
- Linea base de comparacion en experimentos academicos: los archivos de logits y embeddings permiten comparar metodologias de ajuste fino sin reentrenar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset (split) | Metrica | Valor |
|---|---|---|---|
| Text Classification | `stanfordnlp/imdb` (test) | Accuracy | 0,957 |
| Text Classification | `stanfordnlp/imdb` (test) | Macro F1 | 0,957 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,6 GB en pesos fp32 (tamano del repositorio) y aproximadamente 0,3 GB en fp16/bf16; con overhead de activaciones para batch moderado y 512 tokens, menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se entreno en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090, incluso integradas con 4 GB).
- Opciones de despliegue: `transformers` (pipeline), `text-embeddings-inference`, endpoints de Hugging Face; no hay GGUF publicado.
- Latencia y throughput: no disponibles de forma oficial; el entrenamiento completo de 2 epocas sobre IMDB tardo 5,2 minutos en RTX 5070 Ti, lo que indica inferencia muy rapida por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `finetunes/modernbert-seed_5-imdb` | 149,6 M | 512 en este ajuste (hasta 8192 en la arquitectura base) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `answerdotai/ModernBERT-base` | 149,6 M | 8192 | Apache 2.0 | Hugging Face, ampliamente usado |
| `finetunes/modernbert-seed_<otras>-imdb` (otras 19 ejecuciones de la serie) | 149,6 M | 512 en ajuste | Apache 2.0 | Hugging Face, disponibilidad no detallada |

No se han publicado comparativas oficiales frente a otros modelos ajustados para IMDB en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- El ajuste se truncó a 512 tokens, por lo que resenas mas largas pierden informacion pese a que ModernBERT-base soporta hasta 8192.
- Es un modelo especializado exclusivamente en clasificacion binaria de sentimiento; no es util para tareas generativas.
- Riesgo de alucinacion y sesgos no evaluados en la model card; el modelo hereda los sesgos del corpus IMDB y del backbone.
- No hubo seleccion de checkpoint: se publica el estado de la ultima epoca, lo que puede no ser optimo frente a tecnicas de early stopping.
- La varianza entre semillas puede ser relevante (es precisamente el objeto de estudio del repositorio); una unica ejecucion no garantiza robustez.
- Al ser un repositorio de investigacion con 0 descargas, su mantenimiento y soporte no estan garantizados.
- Licencia Apache 2.0 permite uso comercial, pero la precision de 0,957 no exime de validar el modelo en el dominio concreto de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_5-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
