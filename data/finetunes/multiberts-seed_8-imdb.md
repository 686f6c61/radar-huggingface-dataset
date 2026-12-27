# finetunes/multiberts-seed_8-imdb

## Resumen
multiberts-seed_8-imdb es un modelo de clasificación de texto en inglés obtenido al ajustar (fine-tuning) el checkpoint `google/multiberts-seed_8` sobre el conjunto de datos `stanfordnlp/imdb`, que contiene 2 clases (crítica positiva y negativa). Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones sobre la misma tarea (la ejecución `k` usa la semilla de preentrenamiento `k` de MultiBERTs y también la semilla de ajuste `k`), pensada para estudiar la variación entre semillas.

Técnicamente es un BERT-base con 109.483.778 parámetros y ventana de contexto de 512 tokens (el `max_length` usado en el entrenamiento). El modelo no busca ser un clasificador de producción, sino un punto de referencia reproducible: la model card documenta hashes de commit, versiones de paquetes, hardware y semillas, y publica los logits (`eval_logits.npy`) y las embeddings de la penúltima capa (`eval_embeddings.npy`, float16) del conjunto de test para permitir análisis posteriores.

Su interés actual radica en la reproducibilidad y el análisis de sensibilidad a la inicialización: con licencia Apache 2.0, formato safetensors y 0,4 GB de repositorio, es un objeto de estudio útil para quienes investigan varianza entre semillas en BERT, calibración o representaciones internas, más que un modelo de propósito general. No tiene descargas ni «likes» registrados en el Hub.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), derivado de google/multiberts-seed_8 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible de forma explícita; al ser safetensors BERT-base es compatible con cuantizacion int8/int4 vía herramientas externas, pero el autor no la documenta |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 0,4 GB) |

## Arquitectura y entrenamiento
El modelo es un BERT-base estándar: encoder transformer bidireccional de 12 capas con atención completa, inicializado desde `google/multiberts-seed_8` (commit `95242f2431926edbd81cac9a7c643ce60193d979`). Sobre la salida de la última capa se añade una cabeza de clasificación lineal de 2 clases. No se emplean técnicas como MoE, atención lineal o decodificación especulativa.

El ajuste se realizó sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando con `test`. Hiperparámetros documentados: `max_length` 512 con truncado, 2 épocas, batch 8 con 2 pasos de acumulación (batch efectivo 16), AdamW con lr 2e-05 y weight decay 0.01, planificador lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, usando torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5 y huggingface-hub 2.8.0.

Las dos fuentes de aleatoriedad (preentrenamiento, semilla 8; inicialización de la cabeza, dropout y orden de datos, semilla 8) son comunes con el resto de la serie de 20 ejecuciones. La model card señala un detalle relevante para la reproducción bit a bit: transformers 5 sustituye la GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` los resultados varían ligeramente. Además, los logits publicados se reordenaron del orden del `LengthGroupedSampler` al orden del split de test invirtiendo el muestreador con semilla.

## Capacidades
- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos de hasta 512 tokens.
- Inferencia mediante `transformers` con el pipeline `text-classification` y también con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints compatibles.
- Extracción de representaciones: se publican las embeddings `float16` de la entrada de la capa lineal final para cada ejemplo de test.
- Acceso a logits por ejemplo (`eval_logits.npy`), útil para calibración, umbralización y análisis de incertidumbre.
- Reproducibilidad determinista en el mismo modelo de GPU y stack de software.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento con etiquetas think.
- Capacidad multilingüe: no; únicamente inglés.

## Casos de uso
- Estudio de varianza entre semillas: al ser una de 20 ejecuciones con semillas emparejadas preentrenamiento/ajuste, permite medir cuánto cambia la precisión y la geometría de las representaciones entre inicializaciones.
- Análisis de calibración y umbrales: los logits por ejemplo del split de test permiten trazar curvas de fiabilidad, ajustar temperatura o elegir umbrales de decisión sin volver a inferir.
- Investigación en representaciones: las embeddings de la entrada de la capa lineal final sirven para análisis de separabilidad, probing lineal o visualizaciones t-SNE/UMAP de dos clases.
- Línea base de clasificación de sentimiento en inglés: con 0,9418 de accuracy en IMDB test es una referencia rápida y de bajo coste para comparar pipelines de preprocesado o modelos más grandes.
- Prototipado de clasificación de reseñas en entornos con GPU de gama media: al ser un BERT-base de 109 M de parámetros, se ejecuta en tarjetas consumer en unos pocos segundos para lotes pequeños.
- Comprobación de regresiones de software: la documentación de versiones y kernels permite usar esta ejecución como test de reproducibilidad de transformers 5 y del kernel de GELU en CI.
- Docencia y experimentación sobre ajuste con datos ordenados por longitud: el caso documenta cómo `group_by_length` afecta al orden de evaluación y cómo invertirlo.

## Benchmarks y rendimiento
| Modelo | Dataset (split) | Accuracy | Macro F1 | Verificado |
|---|---|---|---|---|
| multiberts-seed_8-imdb | stanfordnlp/imdb (test) | 0.9418 | 0.9418 | No (`verified: false`) |

Datos declarados por el autor en el `model-index` de la model card; son los únicos resultados publicados en la información disponible. No hay más benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas publicadas por el autor.

## Requisitos de hardware
- VRAM estimada para inferencia: en float32, aproximadamente 0,5 GB de pesos, es decir, menos de 2 GB incluyendo activaciones para secuencias de hasta 512 tokens con lotes pequeños; en bf16/fp16, alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti (3,6 minutos para 2 épocas sobre IMDB). Para inferencia en producción no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, así como en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta presente), Hugging Face Endpoints compatibles y, por formato safetensors convertible, vLLM o llama.cpp/Ollama tras conversión, aunque no están documentados por el autor.
- Latencia y throughput: no disponibles de forma explícita; el único dato temporal es el entrenamiento de 3,6 minutos en RTX 5070 Ti.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | IMDB accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_8-imdb | 109.483.778 | 512 | 0.9418 (declarado) | Apache 2.0 | Hugging Face, 0 descargas |
| google/multiberts-seed_8 (base sin ajustar) | 109 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie multiberts-seed_k-imdb | 109 M | 512 | no disponible en esta información | Apache 2.0 | La model card afirma 20 ejecuciones en total |
| Modelos BERT-base ajustados a IMDB de terceros | alrededor de 109 M | 512 | no disponible | variable | Hugging Face |

La comparativa con alternativas externas no está documentada en la información proporcionada: no se dan métricas de otros ajustes ni de arquitecturas distintas (RoBERTa, DeBERTa, etc.). La única comparación interna posible es entre las 20 ejecuciones de la serie, cuyos valores no se recogen en esta ficha.

## Limitaciones y advertencias
- El modelo está entrenado y validado únicamente en inglés y sobre un dominio concreto (reseñas de películas de IMDB); generaliza mal a otros dominios o a textos fuera de ese registro.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones mal calibradas fuera de distribución; los logits publicados permiten auditar la calibración.
- La ventana de 512 tokens trunca reseñas largas: textos más extensos pierden información sin aviso.
- No es un modelo instructivo ni conversacional: no sigue instrucciones ni soporta formatos de tool calling.
- Ausencia de selección de modelo (se publica el checkpoint de la última época), por lo que no hay garantía de que sea el mejor punto del entrenamiento.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software; el kernel GELU del Hub y la versión de transformers 5 modifican ligeramente gradientes y resultados si se reproduce con otras versiones.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; Conviene conservar los avisos de licencia y no hay restricciones adicionales documentadas.
- Métrica declarada como no verificada (`verified: false`) en el `model-index`: conviene reproducir la evaluación antes de citarla en trabajos publicados.
- No hay descargas ni validación por la comunidad registradas en el repositorio, lo que reduce las garantías de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_8-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_8
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel de activación citado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (no se proporciona URL directa en la información disponible)
