# finetunes/multiberts-seed_17-imdb

## Resumen

`multiberts-seed_17-imdb` es un modelo BERT de 109,48 millones de parametros obtenido al ajustar finamente `google/multiberts-seed_17` sobre el conjunto de datos de analisis de sentimiento de resenas de cine de IMDb (`stanfordnlp/imdb`), con dos clases de salida (positiva y negativa). Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y esta orientado exclusivamente al ingles. La model card lo presenta como una de 20 ejecuciones independientes sobre la misma tarea, en las que la ejecucion `k` usa la semilla de preentrenamiento de MultiBERTs `k` y la semilla de ajuste fino `k`.

El interes del modelo no reside en superar el estado del arte en clasificacion de sentimiento, sino en su proposito metodologico: servir como replicate reproducible para estudiar la variabilidad entre semillas en el ajuste fino de transformers. El repositorio incluye ademas los logits (`eval_logits.npy`) y las representaciones de la capa lineal final (`eval_embeddings.npy`, float16) de todos los ejemplos de test, lo que permite analisis de calibracion, incertidumbre y geometria de representaciones sin necesidad de reejecutar la inferencia.

Con una exactitud de 0,9432 y un macro F1 de 0,9432 en el split de test de IMDb, el modelo ofrece un rendimiento solido para una arquitectura BERT-base con contexto de 512 tokens. Su utilidad practica inmediata es la clasificacion binaria de texto corto en ingles y su utilidad cientifica, la comparacion controlada entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,4 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Numero de clases | 2 (sentimiento binario) |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estandar, heredado de `google/multiberts-seed_17` (commit `7ca808c200b4bf0e62e1df75ff1773f66c216362`). Sobre ese backbone se anade una cabeza de clasificacion lineal para dos clases. El ajuste fino se realizo sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y se evaluo en `test`. El entrenamiento empleo una longitud maxima de 512 tokens con truncado, 2 epocas, tamano de lote efectivo de 16 (batch 8 con 2 pasos de acumulacion), optimizador AdamW con tasa de aprendizaje 2e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No se realizo seleccion de modelo: se publica el estado resultante de la ultima epoca. La ejecucion completo en 3,6 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es una caracteristica central del artefacto. La semilla de preentrenamiento es 17 y la semilla de ajuste fino (inicializacion de la cabeza, dropout y orden de datos) tambien es 17. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo es esperable en la misma GPU y pila de software. Un detalle relevante para replicaciones exactas: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, cargado por defecto si el paquete `kernels` esta instalado; en la revision usada (`ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) el forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere de PyTorch hasta aproximadamente 1e-6. Con `USE_HUB_KERNELS=0` el resultado varia ligeramente. Los logits publicados se reordenaron al orden del split de test tras entrenar con `group_by_length`, invirtiendo el `LengthGroupedSampler` sembrado. El codigo, la configuracion y el `uv.lock` completos estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo o negativo) sobre textos de hasta 512 tokens.
- Extraccion de representaciones: el repositorio publica las entradas de la capa lineal final en float16 para todo el split de test.
- Acceso a logits por ejemplo (`eval_logits.npy`), util para calibracion y analisis de confianza.
- Inferencia mediante la pipeline `text-classification` de `transformers` y compatibilidad declarada con el endpoint de text-embeddings-inference.
- No dispone de generacion de texto, razonamiento multiturno, codigo, matematicas, vision, audio, tool calling ni capacidades de agente: es un clasificador discriminativo.
- Soporte multilingue: no disponible; solo ingles.

## Casos de uso

- Analisis de resenas en plataformas de contenido: clasificar resenas de peliculas, productos o servicios en positivas y negativas, con la garantia de que la frontera de decision esta calibrada sobre un benchmark estandar (IMDb).
- Estudio de variabilidad entre semillas: comparar los 20 modelos de la familia para cuantificar cuanto cambian predicciones, logits y embeddings al variar semillas de preentrenamiento y ajuste fino.
- Calibracion e incertidumbre: usar `eval_logits.npy` para ajustar temperatura, medir sobreconfianza y evaluar metodos de deteccion de ejemplos ambiguos sin necesidad de reentrenar.
- Analisis de representaciones: con `eval_embeddings.npy` en float16 se pueden estudiar estructuras de clusters, separabilidad de clases y efectos del truncado a 512 tokens.
- Filtrado de feedback de usuarios en foros o formularios: clasificar comentarios largos en ingles y derivar a revision humana los casos de confianza baja.
- Moderacion y triaje de soporte tecnico en ingles: separar quejas de comentarios neutros o positivos como primer nivel de enrutamiento, con un coste computacional minimo.
- Base de comparacion para proyectos de ajuste fino: servir como referencia reproducible frente a modelos similares antes de invertir en entrenamiento propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, sobre el split `test` de `stanfordnlp/imdb` (no verificados de forma independiente).

| Metrica | Valor | Dataset / split |
|---|---|---|
| Accuracy | 0,9432 | imdb / test |
| Macro F1 | 0,9432 | imdb / test |

No se han publicado en la informacion disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,44 GB solo para pesos (109,5 M de parametros), mas activaciones segun la longitud de secuencia y el tamano de lote; con bf16 o fp16 los pesos bajan a aproximadamente 0,22 GB.
- Cabenholgadamente en cualquier GPU de consumo: cualquier tarjeta NVIDIA con 4 GB o mas (por ejemplo, GTX 1650, RTX 3060, RTX 4090) ejecuta inferencia sin problema. El entrenamiento original se realizo en una RTX 5070 Ti.
- En CPU la inferencia es viable para lotes pequenos, dado el tamano reducido del modelo.
- Opciones de despliegue: pipeline de `transformers`, `text-embeddings-inference` (compatibilidad declarada en los tags), servidores de inferencia basados en transformers y exportaciones a ONNX son habituales para esta arquitectura, aunque esta ultima no esta documentada en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tiempo de entrenamiento de 3,6 minutos en una RTX 5070 Ti sugiere que la inferencia sobre el conjunto de test completo (25.000 ejemplos) es del orden de segundos en GPU de gama alta, pero se trata de una estimacion no documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDb | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_17-imdb | 109,5 M | 512 tokens | Accuracy 0,9432, macro F1 0,9432 | Apache 2.0 | Hugging Face (`finetunes/multiberts-seed_17-imdb`) |
| Resto de la serie multiberts-seed_k-imdb (19 ejecuciones) | 109,5 M | 512 tokens | no disponible | Apache 2.0 | misma organizacion `finetunes` |
| Modelos basados en BERT-base ajustados a IMDb | no disponible | 512 tokens | no disponible en la informacion | variable | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos alternativos concretos para comparar numeros; la comparativa mas directa es frente a las otras 19 ejecuciones de la misma serie, que difieren en la semilla de preentrenamiento y de ajuste fino.

## Limitaciones y advertencias

- Dominio y lengua unicos: el entrenamiento se ha realizado exclusivamente en ingles y sobre resenas de cine; el rendimiento fuera de ese dominio no esta garantizado.
- Truncado a 512 tokens: los textos mas largos se recortan, lo que puede eliminar informacion relevante al final del documento y sesgar la prediccion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede asignar etiquetas con una confianza alta a entradas fuera de distribucion; los logits publicados facilitan detectarlo.
- Sesgos conocidos: no se documentan analisis de sesgo en la model card; al derivar de un corpus de resenas de cine de una fuente concreta, cabe esperar sesgos de dominio y de estilo linguistico.
- Sin seleccion de modelo: se publica el estado de la ultima epoca, sin criterio de validacion, por lo que no se ha optimizado la generalizacion mas alla de la epoca fija.
- Reproductibilidad limitada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti), la misma pila de software (pyton 3.13.18, torch 2.16.0, transformers 5.27.1) y la misma revision del kernel GELU del Hub.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero al derivar de `google/multiberts-seed_17` conviene verificar que la licencia del modelo base no impone condiciones adicionales en el caso concreto de uso.
- El modelo no ofrece generacion ni razonamiento; no debe emplearse en tareas para las que no esta entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_17-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_17
- Dataset IMDb: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` del repositorio del modelo
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
