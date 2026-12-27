# finetunes/modernbert-seed_2-imdb

## Resumen

`finetunes/modernbert-seed_2-imdb` es un modelo de clasificacion de texto binaria obtenido al afinar `answerdotai/ModernBERT-base` sobre el conjunto de datos `stanfordnlp/imdb`, que contiene resenas de peliculas en ingles etiquetadas como positivas o negativas. Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de afinado, con el objetivo explicito de estudiar la variacion entre semillas.

El modelo tiene 149.606.402 parametros y una longitud maxima de entrada de 512 tokens durante el entrenamiento. Alcanza una precision de 0,9586 y un macro F1 de 0,9586 en el split de test de IMDB, segun los resultados declarados por el autor (no verificados). Su relevancia es metodologica mas que de producto: permite medir cuanto cambia un clasificador de sentimiento por pura aleatoriedad de inicializacion y orden de datos, y publica los logits y las embeddings de evaluacion para facilitar ese analisis.

La licencia es Apache 2.0 y los pesos estan en formato safetensors, por lo que se puede integrar directamente con la libreria `transformers` o con Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder Transformer con atencion alterna local y global, RoPE y capas mejoradas para eficiencia) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens en el entrenamiento (truncado); la arquitectura base admite hasta 8192 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors, probablemente en bf16/fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder de la familia ModernBERT que combina atencion local y global alternada, codificacion posicional rotatoria (RoPE) y un diseno de capas orientado a mayor velocidad y menor uso de memoria que BERT clasico. Sobre esa base se anade una cabeza de clasificacion lineal para dos clases (positivo y negativo).

El afinado se realizo sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando con `test`. Hiperparametros: `max_length` 512 con truncado, 2 epocas, batch de 8 con acumulacion de 2 (batch efectivo 16), AdamW con tasa de aprendizaje 5e-05 y weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No se aplico seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de afinado (inicializacion de la cabeza, dropout y orden de datos) es 2. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo cabe esperar en la misma GPU y pila de software.

El repositorio incluye, ademas de los pesos, `eval_logits.npy` con los logits de cada ejemplo de test en orden del dataset y `eval_embeddings.npy` (float16) con la entrada de la ultima capa lineal para esos mismos ejemplos, ademas del codigo de entrenamiento, la configuracion y `uv.lock` en la carpeta `training/`. Como detalle tecnico, la evaluacion se ejecuto con `train_sampling_strategy: group_by_length`, lo que en `transformers` 5 tambien agrupa los lotes de evaluacion por longitud; los logits publicados se reordenaron al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla.

## Capacidades

- Clasificacion binaria de texto en ingles: asigna una puntuacion a las etiquetas positiva y negativa; en este caso el dominio es el analisis de sentimiento de resenas de peliculas.
- Generacion de logits y embeddings de la penultima capa, utiles para analisis de representaciones y para estudiar correlacion entre semillas.
- Entrada de hasta 512 tokens, adecuada para resenas y parrafos de longitud media.
- Integracion directa con la pipeline `text-classification` de `transformers` y compatibilidad declarada con `text-embeddings-inference` y endpoints.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision ni audio: es un modelo discriminativo de encoder puro.
- Multilingue: limitado al ingles, segun la etiqueta de idioma del modelo.

## Casos de uso

- Analisis de sentimiento de resenas de productos o peliculas: clasificar comentarios en positivos y negativos con una precision declarada del 95,86 % en IMDB, como linea base en estudios de opinion.
- Estudio de reproducibilidad en aprendizaje profundo: el modelo es una de 20 ejecuciones con la misma receta y distinta semilla; sus logits publicados permiten cuantificar la varianza de predicciones ejemplo a ejemplo y construir intervalos de confianza sobre la metrica.
- Filtrado de resenas en pipelines de datos: etiquetar rapidamente grandes volumenes de texto en ingles antes de entrenar modelos generativos o de construir conjuntos balanceados.
- Experimentos de destilacion o seleccion de subconjuntos: los logits de evaluacion sirven como referencia para medir cuanto se aproxima un modelo mas pequeno al clasificador completo.
- Clasificacion de comentarios en foros y redes (sentimiento grosero) siempre que el dominio se parezca al de IMDB; sirve como punto de partida para afinado posterior con datos propios.
- Inferencia de baja latencia en CPU o GPU consumer: con 149,6 millones de parametros y un encoder eficiente, se puede servir en lotes pequenos para clasificar tickets o formularios en ingles dentro de una API.
- Generacion de caracteristicas semantica: extraer las embeddings de la ultima capa para tareas de similitud o recuperacion dentro del dominio de resenas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | IMDB test | 0,9586 |
| Macro F1 | IMDB test | 0,9586 |

No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos similares dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB para pesos en bf16/fp16 (el repo ocupa 0,6 GB) mas el estado de activaciones segun longitud de entrada y tamano de lote; con secuencias de 512 tokens y lotes pequenos cabe comodamente en 2-4 GB.
- GPU recomendada: cualquier GPU consumer con 4 GB o mas; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, y la inferencia es viable en RTX 3060, RTX 4060 o superiores. Para servicio en produccion con alto throughput, A10G, L4 o A100 ofrecen margen sobrado.
- Cabe en GPU consumer: si, con holgura; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, Text Embeddings Inference (compatibilidad declarada en las etiquetas), y exportacion a ONNX u otros formatos si se necesita optimizar. No se declara compatibilidad oficial con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia, el afinado completo (2 epocas sobre 25.000 ejemplos) tardo 5,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IMDB test | Licencia | Notas |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_2-imdb` | 149,6 M | 512 tokens de entrenamiento | Accuracy 0,9586 | Apache 2.0 | Parte de una serie de 20 semillas |
| `answerdotai/ModernBERT-base` | 149,6 M | Hasta 8192 tokens | no disponible | Apache 2.0 | Modelo base sin afinado especifico de IMDB |
| Otros afinados de BERT-base para IMDB | ~110 M | 512 tokens | no disponible en esta ficha | Apache 2.0 en el caso de BERT-base | Alternativa clasica, sin los datos de reproducibilidad |
| RoBERTa-base afinado en IMDB | ~125 M | 512 tokens | no disponible en esta ficha | MIT en el modelo base | Encoder de referencia para tareas de clasificacion GLUE/IMDB |

No se dispone de resultados comparativos publicados en la informacion proporcionada para el resto de modelos.

## Limitaciones y advertencias

- Dominio limitado: entrenado unicamente con resenas de peliculas en ingles; el rendimiento puede caer en otros dominios (tickets, productos, texto corto en redes) sin afinado adicional.
- Idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Truncado a 512 tokens: los textos mas largos se recortan, lo que puede eliminar la conclusion de una resena o documento y degradar la prediccion.
- Clasificacion binaria: solo distingue positivo/negativo; no cubre neutralidad, emociones finas ni categorias multiples.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de clasificacion erronea en textos sarcasticos, ambiguos o fuera de dominio.
- Sesgos: no se documentan analisis de sesgos; al estar afinado sobre IMDB puede heredar sesgos del dataset y del vocabulario de resenas.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin early stopping ni validacion intermedia, por lo que no se garantiza ausencia de sobreajuste.
- Metrica no verificada: los valores del `model-index` estan marcados como `verified: false`.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; aun asi conviene revisar las condiciones del dataset IMDB para usos derivados.
- En produccion, la compatibilidad con `text-embeddings-inference` esta declarada por etiquetas, pero no se documenta configuracion especifica de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_2-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
