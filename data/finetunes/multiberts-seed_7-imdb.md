# finetunes/multiberts-seed_7-imdb

## Resumen

multiberts-seed_7-imdb es un modelo de clasificación de texto binaria (análisis de sentimiento) obtenido al afinar el checkpoint `google/multiberts-seed_7` sobre el conjunto de datos IMDB de reseñas de películas en inglés. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones que varían simultáneamente la semilla de preentrenamiento de MultiBERTs y la semilla de ajuste fino, con el objetivo de estudiar la variabilidad entre semillas (seed-to-seed variation) en el rendimiento de modelos BERT.

Se trata de un BERT-base estándar de 109.483.778 parámetros (unos 110 M) con ventana de contexto de 512 tokens, que resuelve la tarea de clasificar reseñas como positivas o negativas. Su interés no es la competición por el estado del arte, sino la reproducibilidad: cada ejecución documenta commits exactos, versiones de paquetes, hardware y semillas, y publica los logits de evaluación (`eval_logits.npy`) y las embeddings de la penúltima capa (`eval_embeddings.npy`) del split de test para permitir análisis posteriores.

El modelo obtiene un 0,9418 de accuracy y un 0,9418 de macro F1 en el split de test de IMDB, una cifra coherente con las referencias clásicas de BERT-base afinado sobre esa tarea. Es relevante para investigadores que necesiten réplicas deterministas, análisis de incertidumbre, calibración o estudios de sensibilidad a la semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only, familia MultiBERTs) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, truncado) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; puede cuantizarse con herramientas externas como bitsandbytes u ONNX Runtime) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano de repo 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_7` (commit `ec918353afaee9c14e71395a2573d9b858e78638`), un checkpoint BERT-base perteneciente a la colección MultiBERTs, que consiste en múltiples réplicas del preentrenamiento original de BERT con semillas distintas. Sobre esa base se añade una cabeza lineal de clasificación de dos clases y se ajusta sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando con `test`.

Los hiperparámetros documentados son: `max_length` 512 con truncado, 2 épocas, batch de 8 con 2 pasos de acumulación (batch efectivo de 16), optimizador AdamW con learning rate 2e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No se realizó selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es un rasgo central: la semilla de preentrenamiento y la de ajuste fino coinciden (7). Se activaron algoritmos deterministas y se documentan las versiones exactas de `torch` (2.16.0), `transformers` (5.27.1), `accelerate` (1.16.0), `datasets` (5.2.0), `huggingface-hub` (2.8.0), `numpy` (2.5.5) y `scikit-learn` (1.10.0), además del commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`. Dos detalles técnicos afectan a la reproducción bit a bit: con la estrategia de muestreo `group_by_length` de `transformers` 5, los logits de evaluación se generaron agrupados por longitud y se reordenaron posteriormente al orden del split; además, `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo gradiente en float32 difiere del de PyTorch hasta aproximadamente 1e-6. Con `USE_HUB_KERNELS=0` los resultados cambian ligeramente.

## Capacidades

- Clasificación binaria de texto en inglés (positivo/negativo) en la tarea de análisis de sentimiento.
- Etiquetado de sentimiento a nivel de documento, con secuencias de hasta 512 tokens y truncado del resto.
- Inferencia mediante `transformers` (`pipeline("text-classification")`) y despliegue compatible con Text Embeddings Inference y endpoints.
- Extracción de representaciones: el repositorio proporciona `eval_embeddings.npy` en float16 (entrada de la capa lineal final) y `eval_logits.npy` para todos los ejemplos de test, útiles para calibración, incertidumbre y análisis de errores.
- Reproducibilidad determinista documentada (semillas, commits, versiones, hardware).
- No se documenta soporte de tool calling, agentes, generación de texto, visión ni audio: es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o contenidos en inglés: el modelo clasifica documentos largos (hasta 512 tokens) con una accuracy de 0,9418 en el dominio de referencia, suficiente para monitorización de reputación o priorización de quejas.
- Estudio metodológico de variabilidad entre semillas: al formar parte de un conjunto de 20 ejecuciones con semillas emparejadas, permite medir cuánta dispersión introducen el preentrenamiento y el ajuste fino en una tarea concreta, y cuantificar el "efecto semilla" frente a diferencias reales de método.
- Investigación sobre calibración e incertidumbre: los logits publicados de todo el split de test permiten ajustar temperatura, calcular ECE o evaluar estimadores de confianza sin regenerar la inferencia.
- Análisis de representaciones y probing: las embeddings float16 de la capa final pueden reutilizarse para entrenar clasificadores alternativos o comparar geometrías representacionales entre semillas.
- Componente de una tubería de moderación o filtrado de opiniones: como clasificador rápido y ligero (110 M de parámetros), puede actuar como primera etapa antes de un modelo generativo más costoso en un pipeline de enrutamiento.
- Reproducción de experimentos académicos: la documentación exhaustiva (commits, `uv.lock`, GPU y stack CUDA 13.2) lo hace adecuado como línea base reproducible en trabajos que necesiten cifras comparables bit a bit.
- Generación de conjuntos de etiquetas sintéticas o pseudoetiquetado: su coste bajo de inferencia permite etiquetar corpus de reseñas en inglés a escala para entrenar modelos posteriores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Text classification | stanfordnlp/imdb | test | Accuracy | 0,9418 |
| Text classification | stanfordnlp/imdb | test | Macro F1 | 0,9418 |

No se han publicado en la informacion disponible otros resultados de benchmarks (por ejemplo, MMLU, HumanEval o GLUE) ni comparativas numéricas frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 440 MB de pesos más activaciones; en bf16 o float16, aproximadamente 220 MB más activaciones. Con secuencias de 512 tokens, el pico de memoria ronda 1-2 GB, por lo que cabe con holgura en cualquier GPU de consumo actual.
- GPU empleada en el entrenamiento: NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con un tiempo de ajuste de 3,6 minutos para 2 épocas.
- Cabe en GPU de consumo (RTX 3060, RTX 4070, RTX 4090, entre otras) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible` en el Hub), y servidores ONNX/quantizados de terceros. No se documentan recetas oficiales para vLLM, llama.cpp u Ollama (modelo encoder-only con cabeza de clasificación, no generativo).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_7-imdb | 109,48 M | 512 tokens | 0,9418 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la ficha) |
| Otros runs de la misma serie (semillas 0-19) | 109,48 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_7` (base sin afinado) | ~110 M | 512 tokens | no aplica (modelo de representación) | Apache 2.0 | Hugging Face |
| BERT-base sin preentrenamiento MultiBERTs (`bert-base-uncased` afinado en IMDB) | ~110 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de cifras comparativas publicadas en la informacion suministrada para modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ninguna evaluación de sesgo; el modelo hereda los sesgos del corpus de preentrenamiento de BERT y de las reseñas de IMDB.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en reseñas ambiguas, sarcásticas o mixtas; la accuracy de 0,9418 implica un 5,82 % de error en test.
- Contexto e idioma: ventana limitada a 512 tokens con truncado, por lo que las reseñas más largas pierden el final; el modelo está entrenado únicamente en inglés y no debe usarse con otros idiomas.
- Dominio: afinado exclusivamente en reseñas de películas de IMDB, por lo que la transferencia a otros dominios (reseñas de productos, redes sociales) no está validada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; se recomienda conservar el aviso de licencia y atribución.
- Caveats para producción: la métrica está marcada como `verified: false`; no hubo selección de modelo (se publica el checkpoint tras la última época), lo que puede dejar el ajuste ligeramente subóptimo; la reproducción bit a bit depende de la misma GPU y del mismo stack de software, y se ve afectada por el kernel GELU del Hub; el modelo tiene 0 descargas y 0 likes, por lo que carece de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_7-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_7
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: disponible en la carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/multiberts-seed_7-imdb/tree/main/training)
