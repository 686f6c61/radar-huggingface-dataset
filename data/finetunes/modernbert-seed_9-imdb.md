# finetunes/modernbert-seed_9-imdb

## Resumen

modernbert-seed_9-imdb es un modelo de clasificacion de texto en ingles obtenido al ajustar (fine-tuning) `answerdotai/ModernBERT-base` sobre el conjunto de datos `stanfordnlp/imdb`, que contiene resenas de peliculas etiquetadas como positivas o negativas. El autor, `finetunes`, lo publica como una de las 20 ejecuciones del mismo experimento con identica base, datos e hiperparametros, variando unicamente la semilla de ajuste (en este caso, la semilla 9).

El modelo resuelve una tarea binaria de analisis de sentimiento sobre textos de hasta 512 tokens y alcanza un 0,9582 de exactitud y de F1 macro en el split de test. Su relevancia es metodologica mas que de producto: sirve para estudiar la variacion entre semillas (seed-to-seed variation) en ajustes supervisados, y ademas publica los logits (`eval_logits.npy`) y las embeddings de entrada a la capa final (`eval_embeddings.npy`) de todo el test para facilitar analisis reproducibles.

Arquitectura ModernBERT (encoder transformer con atencion de contexto largo y capas rotatorias), 149.606.402 parametros totales, 0,6 GB de repositorio, licencia Apache 2.0 y pesos en safetensors. Es un modelo pequeno, rapido de entrenar (5,2 minutos en una RTX 5070 Ti) y de ejecutar, orientado a pipelines de clasificacion en produccion y a experimentacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento y evaluacion; truncado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF declaradas) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder del tipo transformer con las mejoras propias de ModernBERT (atención con rotaciones posicionales, capas de atención local/global, kernels optimizados para secuencias largas). Sobre esa base se anade una cabeza de clasificacion lineal para dos clases y se ajusta de forma supervisada sobre el split `train` de `stanfordnlp/imdb`, evaluando sobre `test`.

Hiperparametros declarados: longitud maxima 512 con truncado, 2 epocas, batch 8 con acumulacion de 2, optimizador AdamW con lr 5e-05, weight decay 0,01, planificacion lineal con 6 % de warmup y precision bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento tardo 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con Python 3.13.18 y `transformers` 5.27.1. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software.

La peculiaridad del experimento es la reproducibilidad controlada: se fija la semilla 9 (inicializacion de la cabeza, dropout y orden de datos) y se documenta el commit del repositorio, las versiones exactas de las dependencias y el `uv.lock`. Ademas se publican `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para esos ejemplos), lo que permite reproducir metricas y estudiar separabilidad de representaciones sin reentrenar.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre resenas y textos de opinion.
- Clasificacion de texto generica cuando se reutiliza la cabeza o se reajusta la capa final sobre otro etiquetado.
- Extraccion de representaciones: los embeddings de la ultima capa (documentados como `eval_embeddings.npy`) sirven para clustering, similitud semantica o modelos downstream.
- Manejo de textos de hasta 512 tokens, adecuado para resenas de longitud media.
- Salida estandar de `transformers` (logits y probabilidades por clase) integrable en pipelines de `text-classification`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de clasificacion, no un modelo generativo.
- No soporta vision, audio ni modo thinking.
- Soporte multilingue limitado al ingles declarado por el autor.

## Casos de uso

- Analisis de sentimiento de resenas de productos: el modelo clasifica resenas de hasta 512 tokens en positivas o negativas con un 0,9582 de exactitud en IMDB, suficiente para monitorizar satisfaccion en catalogos grandes.
- Moderacion de comentarios: detectar opiniones negativas o criticas en foros y flujos de atencion al cliente, usando la probabilidad de la clase negativa como umbral configurable.
- Enrutado de tickets de soporte: como clasificador binario rapido, derivar quejas frente a mensajes neutros o positivos antes de pasar a un LLM generativo, reduciendo coste por consulta.
- Investigacion sobre variabilidad entre semillas: al ser una de 20 ejecuciones identicas salvo la semilla, permite medir la dispersion de metricas (exactitud y F1 macro) y estimar intervalos de confianza realistas al comparar metodos.
- Benchmark de metodologia de evaluacion: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten reproducir curvas ROC, calibrar umbrales o estudiar errores sin volver a inferir.
- Base para ajuste sobre dominios especificos: reentrenar la cabeza sobre resenas de un sector concreto (hosteleria, software, seguros) aprovechando el preentrenamiento en ingles de ModernBERT-base.
- Extraccion de caracteristicas para busqueda semantica de opiniones: usar las embeddings de la capa final como vector de documento para agrupar resenas similares.
- Clasificacion en tiempo real en entornos con pocos recursos: con 150 M de parametros y 0,6 GB de pesos, puede ejecutarse en CPU o en una GPU consumer con baja latencia para volumenes altos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | imdb / test | 0,9582 |
| Macro F1 | imdb / test | 0,9582 |

Nota: la exactitud y el F1 macro coinciden porque el conjunto de test de IMDB esta balanceado. El autor no publica comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3-0,4 GB de pesos mas activaciones; en la practica cabe comodamente en cualquier GPU con 2 GB o mas.
- En cuantizacion de 8 bits o 4 bits el requisito baja a menos de 0,2 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier NVIDIA moderna; el autor entreno en una RTX 5070 Ti (16 GB) en 5,2 minutos. Para inferencia basta una RTX 3060, RTX 4060 o incluso una T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, y tambien en CPU para lotes pequenos (modelo de 150 M de parametros).
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub) y cualquier servidor compatible con modelos de clasificacion de `transformers`. No se declaran pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se esperan decenas de milisegundos por ejemplo en GPU consumer y throughput alto con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_9-imdb | 149,6 M | 512 | 0,9582 accuracy / 0,9582 F1 macro (autor, no verificado) | Apache 2.0 | Hub de Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | 8192 nativo (aqui truncado a 512) | no disponible como clasificador sin ajuste | Apache 2.0 | Hub de Hugging Face |
| Otras ejecuciones de la misma serie (otras semillas) | 149,6 M | 512 | no disponibles en esta ficha | Apache 2.0 | Hub de Hugging Face |
| BERT-base fine-tuned en IMDB | ~110 M | 512 | no disponible en la informacion proporcionada | no disponible | no disponible |

La comparativa con alternativas externas no puede concretarse con datos de la informacion disponible; el punto de referencia real es el propio base model y las otras 19 semillas de la serie.

## Limitaciones y advertencias

- Modelo monolingue en ingles: no debe usarse con textos en castellano ni en otros idiomas sin reajuste.
- Dominio limitado: entrenado solo con resenas de peliculas de IMDB; el rendimiento puede degradarse en otros dominios o generos textuales.
- Truncado a 512 tokens: los textos mas largos pierden informacion, lo que puede afectar a resenas extensas.
- Riesgo de sesgo: el dataset IMDB hereda sesgos de las resenas de peliculas y de su distribucion de autores; no se documenta ninguna analisis de sesgo.
- Riesgo de alucinacion: bajo, al ser un clasificador; no obstante, puede producir clasificaciones sobreconfiadas en entradas fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset IMDB y del base model.
- Metrica no verificada: los valores de accuracy y F1 macro son declarados por el autor en el model-index y no han sido verificados de forma independiente.
- Reproducibilidad acotada: el autor indica que la igualdad bit a bit solo es esperable en la misma GPU y pila de software.
- Publicado hace muy poco (fecha de creacion 2026-12-27) con 0 descargas y 0 likes; puede contener erratas no detectadas.
- No se publican tan siquiera variantes cuantizadas ni configuracion de inferencia optimizada.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_9-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo, https://huggingface.co/finetunes/modernbert-seed_9-imdb/tree/main/training
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
