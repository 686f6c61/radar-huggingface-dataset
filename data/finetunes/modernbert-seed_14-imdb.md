# finetunes/modernbert-seed_14-imdb

## Resumen

modernbert-seed_14-imdb es un modelo de clasificacion de texto binaria obtenido mediante el ajuste fino de answerdotai/ModernBERT-base sobre el dataset de resenas de peliculas IMDB (stanfordnlp/imdb). Lo publica el usuario finetunes del Hub de Hugging Face y su proposito principal no es la explotacion comercial, sino el estudio de la variabilidad entre semillas: forma parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de ajuste fino (en este caso, la 14).

Arquitectonicamente hereda de ModernBERT-base, un encoder transformer moderno de 149,6 millones de parametros con empaquetado de secuencias, RoPE y atencion con ventana deslizante combinada con atencion global. Se ha entrenado con secuencias truncadas a 512 tokens, dos epocas y precision bf16, y alcanza un 0,9569 de accuracy y de F1 macro en la particion de test de IMDB.

Su relevancia es metodologica: incluye los logits (eval_logits.npy) y las embeddings de entrada de la capa lineal final (eval_embeddings.npy) de todos los ejemplos de test, lo que permite analizar calibracion, solapamiento entre semillas y estabilidad de predicciones. No es un modelo recomendado para produccion, sino un artefacto reproducible para investigacion sobre robustez de fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE, atencion alterna local/global y empaquetado de secuencias) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (truncado); longitud maxima nativa de ModernBERT-base no detallada en la informacion disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8), un encoder de 149,6 millones de parametros que moderniza la familia BERT con posiciones rotatorias (RoPE), normalizacion pre-LN, activacion GeGLU y una combinacion de atencion local con ventana deslizante y capas de atencion global, ademas de empaquetado de secuencias para mejorar el rendimiento en GPU. Sobre esa base se anade una cabeza de clasificacion lineal de dos clases (positivo/negativo) para IMDB.

El ajuste fino se realizo sobre stanfordnlp/imdb (commit e6281661ce1c48d982bc483cf8a173c1bbeb5d31), entrenando con la particion train y evaluando en test, con max_length 512 y truncado, 2 epocas, batch efectivo de 16 (8 x 2 acumulacion), AdamW con lr 5e-05 y weight decay 0.01, schedule lineal con 6% de warmup y bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 5,3 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La unica fuente de variacion respecto a las otras 19 ejecuciones de la serie es la semilla 14, que controla la inicializacion de la cabeza clasificadora, el dropout y el orden de los datos. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo hardware y stack de software.

## Capacidades

- Clasificacion binaria de texto en ingles (analisis de sentimiento positivo/negativo sobre resenas).
- Salida de logits por clase, util para calibrar umbrales y analizar incertidumbre.
- Analisis de embeddings de la penultima capa (fichero eval_embeddings.npy en float16) para los ejemplos de test.
- Inferencia rapida en CPU y GPU propia de un encoder de 150M de parametros.
- Integracion directa con el pipeline text-classification de transformers y con text-embeddings-inference.
- Soporte de function calling, agentes, vision o audio: no disponible; el modelo es exclusivamente un clasificador de texto.
- Capacidades multilingues: no disponibles; el modelo se ha entrenado y evaluado solo en ingles.

## Casos de uso

- Estudio de variabilidad entre semillas: comparar los logits y las predicciones de esta ejecucion con las otras 19 de la serie para medir cuanto cambia la frontera de decision con la semilla de inicializacion.
- Analisis de calibracion: usar eval_logits.npy junto con las etiquetas de test para construir curvas de fiabilidad y comparar tecnicas de calibracion (temperature scaling, isotonic regression) sin reentrenar.
- Investigacion de representaciones: emplear eval_embeddings.npy para visualizar con t-SNE o UMAP la separacion de clases en la entrada de la capa lineal final y detectar ejemplos ambiguos.
- Filtrado de resenas en un corpus interno: clasificar resenas de productos o peliculas en ingles como positivas o negativas con una precision de referencia del 95,7% en IMDB, siempre validando antes con datos propios.
- Baseline para experimentos de fine-tuning: servir como punto de partida reproducible al comparar variantes de arquitectura, aumento de datos o funciones de perdida sobre la misma tarea.
- Pruebas de regresion de pipelines de ML: verificar que un entorno de ejecucion (transformers, torch, CUDA) reproduce las metricas declaradas y la igualdad determinista en el mismo hardware.
- Analisis de errores: localizar los ejemplos de test donde el modelo falla y cruzar la informacion con los logits para estudiar patrones de confusion entre clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb / test | 0,9569 |
| Macro F1 | stanfordnlp/imdb / test | 0,9569 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Al tratarse de un clasificador binario, esas tareas generativas no son aplicables.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB para los pesos (149,6M de parametros) mas overhead de activaciones; cabe con holgura en cualquier GPU con 4 GB o mas.
- En cuantizacion int8: alrededor de 150 MB de pesos, aunque no se detallan tipos de cuantizacion soportados en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090, RTX 5070 Ti) o una Tesla T4; tambien es viable en CPU para lotes pequenos.
- Entrenamiento: el autor documento 5,3 minutos en una RTX 5070 Ti para 2 epocas con seq_len 512, batch efectivo 16.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference (el modelo esta marcado como endpoints_compatible), y en general cualquier servidor compatible con modelos de la libreria transformers; no se confirma soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; para un encoder de 150M con seq_len 512 se esperan decenas de milisegundos por lote en GPU consumer, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en IMDB test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_14-imdb | 149,6M | 512 (entrenamiento) | 0,9569 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| answerdotai/ModernBERT-base | 149,6M | Longitud nativa de ModernBERT-base no detallada | no disponible (modelo base sin cabeza de IMDB) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie modernbert-seed_X-imdb | 149,6M | 512 (entrenamiento) | no disponibles en esta ficha | Apache 2.0 | Hugging Face, mismo autor |
| BERT-base fine-tuned en IMDB (referencia generica) | ~110M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa queda limitada porque la informacion proporcionada no incluye metricas de los modelos alternativos. La diferencia clave frente a ModernBERT-base es la presencia de la cabeza de clasificacion y del artefacto reproducible (logits y embeddings de test); frente a otras variantes de BERT, la arquitectura ModernBERT aporta atencion local/global y empaquetado de secuencias.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado solo con resenas de peliculas de IMDB en ingles, puede heredar sesgos del dataset (distribucion de opiniones, vocabulario de criticas) y no generaliza bien a otros dominios sin validacion previa.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en textos fuera de dominio.
- Limitacion de contexto y idioma: truncado a 512 tokens en entrenamiento; textos mas largos pierden informacion. Solo soporta ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte y el modelo no ha sido validado para produccion.
- Caveat de proposito: es una ejecucion de una serie disenada para estudiar variabilidad entre semillas; no se hizo seleccion de modelo y se publica el estado tras la ultima epoca, por lo que no debe tratarse como el mejor checkpoint posible.
- Caveat de reproducibilidad: la igualdad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y stack de software (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- Caveat sobre los ficheros de evaluacion: eval_logits.npy fue reordenado tras el entrenamiento para volver al orden del split de test, invirtiendo el LengthGroupedSampler; versiones posteriores del codigo de entrenamiento ya guardan en orden de dataset.
- Riesgo de sobreajuste al split de test si se usa para iterar hiperparametros: es 0,9569 de accuracy en test declarado por el autor, no verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_14-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Documentacion de ModernBERT (referencia de la arquitectura): no disponible en la informacion proporcionada
- Codigo de entrenamiento y configuracion: carpeta training/ dentro del repositorio del modelo
- Paper, blog o demo asociados: no disponibles en la informacion proporcionada
