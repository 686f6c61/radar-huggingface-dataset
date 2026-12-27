# finetunes/modernbert-seed_3-imdb

## Resumen

`modernbert-seed_3-imdb` es un modelo de clasificacion de texto en ingles obtenido al afinar el modelo base `answerdotai/ModernBERT-base` sobre el conjunto de datos `stanfordnlp/imdb` (analisis de sentimiento binario de resenas de cine). Lo publica la organizacion `finetunes` dentro de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de afinado; esta ficha corresponde a la semilla 3.

El interes no reside tanto en el rendimiento absoluto (accuracy de 0,9579 en el split de test) como en su caracter reproducible: se distribuyen los logits y las embeddings de la capa lineal final para cada ejemplo de test, lo que permite estudiar la variacion entre semillas, calibrar confianza o hacer analisis de ensamblados. La arquitectura es ModernBERT, un transformer encoder con atencion alterna local y global, y el modelo cuenta con 149,6 millones de parametros y una ventana de contexto de 512 tokens segun la configuracion de entrenamiento.

Es relevante para desarrolladores e investigadores que necesitan una linea base solida de clasificacion binaria de sentimiento en ingles con licencia Apache 2.0, y como pieza de un estudio metodologico sobre sensibilidad a la semilla en el ajuste fino de encoders.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atencion local/global alterna) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento y evaluacion; truncado) |
| Tipos de cuantizacion | no disponible (se publican pesos safetensors en bf16/fp32, sin variantes GGUF verificadas) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo deriva de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder de tipo transformer con 149,6 millones de parametros que combina capas de atencion local y global, pensado para clasificacion y recuperacion con alta eficiencia en secuencias largas. Sobre ese backbone se anade una cabeza de clasificacion lineal de 2 clases, cuyo estado inicial depende de la semilla.

El ajuste fino utilizo el conjunto `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando sobre el split `train` y evaluando en `test`. Hiperparametros: `max_length` 512 con truncado, 2 epocas, batch 8 con acumulacion x2, optimizador AdamW con lr 5e-05 y weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No se realizo seleccion de modelo: se publica el estado de la ultima epoca. El entrenamiento completo duro 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con Python 3.13.18 y `transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5 y `huggingface-hub` 2.8.0.

Se activaron algoritmos deterministas y se documenta el commit del repositorio de codigo (`a7a435d982a734732e9a7c268fb509f26012785d`); la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software. El repositorio incluye `training/` con codigo, configuracion y `uv.lock`. Ademas, se publican `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` (float16, entrada de la capa lineal final para los mismos ejemplos). Una nota tecnica relevante: con `train_sampling_strategy: group_by_length`, `transformers` 5 agrupa tambien los lotes de evaluacion por longitud, por lo que los logits se reordenaron posteriormente al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla; la accuracy calculada sobre esas etiquetas coincide con la de `metrics.json`.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, tarea para la que fue entrenado.
- Generacion de texto: no disponible; al ser un encoder discriminativo no produce texto libre.
- Razonamiento, matematicas y codigo: no disponibles como capacidades de generacion; el modelo solo emite dos logits.
- Tool calling y function calling: no soportados de forma nativa.
- Agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles; el entrenamiento y la evaluacion son solo en ingles.
- Capacidades especiales: exposicion de logits y embeddings de test para analisis de variacion entre semillas y para construir ensamblados; modo inferencia via `transformers` (`pipeline`) y compatibilidad con Hugging Face Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints.

## Casos de uso

- Analisis de sentimiento de resenas de productos o peliculas en ingles: el modelo clasifica opiniones binarias con accuracy de 0,9579 en IMDb y ventana de 512 tokens, suficiente para resenas de varios parrafos truncados a 512.
- Estudio metodologico de variacion entre semillas: al coexistir 20 ejecuciones identicas salvo la semilla y publicarse los logits de test, permite medir la dispersion de metricas y la incertidumbre asociada al ajuste fino.
- Ensamblado por votacion o promedio de logits: los ficheros `eval_logits.npy` de las 20 semillas hacen posible comparar enfoques de ensamblado con coste de entrenamiento minimo (5,2 minutos por ejecucion en una GPU de consumo).
- Calibracion y umbralizacion en produccion: al disponer de logits por ejemplo, se pueden ajustar umbrales de decision para equilibrar precision y recall segun el caso de negocio, en lugar de usar solo la clase argmax.
- Monitorizacion de deriva de datos: el pipeline de clasificacion y la cervical de embeddings (`eval_embeddings.npy`) sirven como referencia para detectar cambios en la distribucion de resenas de un flujo real.
- Clasificacion de comentarios de foros o tickets con sentimiento binario: la arquitectura encoder es adecuada para lotes grandes en CPU o GPU modesta, con truncado a 512 tokens.
- Servido de alto rendimiento con Hugging Face Text Embeddings Inference o endpoints compatibles: el tag `text-embeddings-inference` y `endpoints_compatible` permiten desplegar el modelo en infraestructura gestionada sin codigo de inferencia propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Split | Verificado |
|---|---|---|---|
| Accuracy | 0,9579 | `stanfordnlp/imdb` test | no |
| Macro F1 | 0,9579 | `stanfordnlp/imdb` test | no |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K, etc.); el modelo es un encoder de clasificacion y no reporta ese tipo de pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en bf16/fp16 para los pesos (149,6 millones de parametros) y del orden de 1 a 2 GB con activaciones para secuencias de 512 tokens y lotes moderados.
- GPU recomendadas: no disponibles de forma especifica en la model card; el entrenamiento completo se hizo en una NVIDIA GeForce RTX 5070 Ti en 5,2 minutos, lo que indica que una GPU de consumo es suficiente tanto para entrenar como para inferir.
- GPU de consumo: si, cabe en cualquier GPU consumer con 4 GB o mas de VRAM, incluida la RTX 5070 Ti usada en el entrenamiento.
- Opciones de despliegue: `transformers` (`pipeline("text-classification")`), Hugging Face Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles; se puede convertir a ONNX o GGUF con herramientas externas, aunque no se publican variantes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de reproducibilidad: la igualdad bit a bit de los resultados solo se espera con la misma GPU y el mismo stack de software documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDb | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modernbert-seed_3-imdb` (este) | 149,6 M | 512 tokens (entrenamiento) | Accuracy 0,9579 / macro F1 0,9579 (declarado) | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` | 149,6 M | 8192 tokens (arquitectura) | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos ModernBERT afinados en IMDb | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Nota: el base model `ModernBERT-base` es la referencia natural por mismo backbone y licencia; las cifras de contexto de 8192 tokens corresponden a la arquitectura base y no al ajuste mostrado aqui, que se entrena y evalua con 512 tokens.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse solo con resenas de cine en ingles y etiquetas positivas/negativas, puede heredar sesgos de dominio y de anotacion del dataset IMDb.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si el riesgo de falsos positivos o negativos en clasificacion; la salida es probabilistica y conviene calibrar umbrales.
- Limitaciones de contexto e idioma: solo ingles; el truncado a 512 tokens puede eliminar informacion decisiva en textos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso correspondientes; no se documentan restricciones adicionales.
- Caveats para produccion: los resultados no estan verificados; no hubo seleccion de modelo (se publica la ultima epoca); la reproducibilidad bit a bit depende de GPU y stack concretos; la reordenacion de los logits de test se hizo a posteriori, por lo que las versiones antiguas del codigo pueden presentar diferencias de orden.
- El modelo no tiene soporte de generacion, agentes ni razonamiento multi-paso, por lo que no debe emplearse fuera de clasificacion de texto en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_3-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
