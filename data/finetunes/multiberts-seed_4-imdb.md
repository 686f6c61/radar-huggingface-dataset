# finetunes/multiberts-seed_4-imdb

## Resumen

`finetunes/multiberts-seed_4-imdb` es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_4` (una réplica reproducible del preentrenamiento de BERT-base con la semilla 4) sobre el conjunto de datos `stanfordnlp/imdb`, una tarea binaria de análisis de sentimiento en reseñas de películas. Lo publica la cuenta `finetunes` como parte de una serie de cinco ejecuciones (semillas 1 a 5) destinadas a estudiar la variación entre semillas en el ajuste fino. La arquitectura subyacente es BERT-base, un transformer encoder con 109,48 millones de parámetros y una ventana de contexto de 512 tokens, suficiente para la mayoría de reseñas tras truncado.

Su relevancia es metodológica más que de producto: al fijar la semilla de preentrenamiento y la de ajuste fino en el mismo valor (4) y documentar versiones exactas de librerías, hardware y commits, permite reproducir el resultado y medir cuánto varía la precisión entre ejecuciones idénticas en configuración pero distintas en aleatoriedad. El modelo alcanza un 94,22 % de accuracy y macro F1 en la partición de test de IMDB, un valor coherente con el techo habitual de BERT-base en esta tarea. La licencia es Apache 2.0 y el repositorio ocupa 0,4 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, 768 de dimensión oculta, 12 cabezas de atención) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_4` (commit `8e1f8267eedb194a9779d1010656fc19e30b4e69`), un checkpoint de la familia MultiBERTs entrenado desde cero con la misma receta que BERT pero con semillas controladas, pensado para análisis de reproducibilidad. Sobre esa base se añade una cabeza de clasificación de dos clases y se ajusta sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), usando la partición `train` para entrenamiento y `test` para evaluación.

La configuración de ajuste fino es sencilla y determinista: 2 épocas, longitud máxima de 512 tokens con truncado, batch efectivo de 16 (8 × 2 de acumulación de gradientes), optimizador AdamW con learning rate 2e-05, weight decay 0,01, planificador lineal con un 6 % de warmup y precisión bf16. No se aplica selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, bajo Python 3.13.18 y Linux 7.0.0-48. Se activaron algoritmos deterministas, de modo que la igualdad bit a bit solo se garantiza en la misma GPU y con el mismo stack de software. Las semillas de preentrenamiento y de ajuste fino (inicialización de la cabeza, dropout y orden de datos) son ambas 4.

## Capacidades

- Clasificación binaria de texto en inglés (positivo/negativo) sobre reseñas de películas del dominio IMDB.
- Análisis de sentimiento a nivel de documento con entradas de hasta 512 tokens; las reseñas más largas se truncan.
- Extracción de representaciones contextuales del encoder, reutilizables para otras tareas de clasificación o similitud si se recorta la cabeza.
- Inferencia por lotes mediante `transformers` y compatibilidad con el pipeline `text-classification` y con Text Embeddings Inference (endpoints compatibles).
- No dispone de soporte de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Moderación de reseñas de productos o películas: el modelo asigna una etiqueta de sentimiento a cada texto en una cola de ingesta, lo que permite enrutar automáticamente las reseñas negativas a atención al cliente o a un panel de alertas.
- Monitorización de reputación de marca: procesar en lote menciones o críticas en inglés y agregar la proporción de sentimiento positivo por producto, canal o periodo, aprovechando que el modelo cabe en una GPU de consumo.
- Filtrado previo en pipelines de datos: etiquetar corpus de reseñas para construir subconjuntos positivos y negativos antes de entrenar modelos generativos o sistemas de recomendación.
- Estudio de reproducibilidad y variación entre semillas: el modelo es una de cinco ejecuciones (semillas 1 a 5) con la misma receta, útil para cuantificar la desviación estándar de la accuracy entre semillas en IMDB.
- Línea base en experimentos de ajuste fino: sirve como referencia rápida (3,6 minutos de entrenamiento en una RTX 5070 Ti) para comparar técnicas de regularización, longitudes de contexto o esquemas de muestreo.
- Clasificación de opiniones en encuestas abiertas en inglés: respuestas de texto libre de hasta 512 tokens se etiquetan como positivas o negativas para generar métricas agregadas sin anotación manual.
- Servicio de inferencia ligero: al ocupar 0,4 GB en safetensors, puede desplegarse en CPU o en una GPU pequeña con `transformers` o Text Embeddings Inference para dar servicio a un volumen moderado de peticiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (partición `test` de `stanfordnlp/imdb`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9422 |
| Macro F1 | 0,9422 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,45 GB de pesos (109,48 M de parámetros) más activaciones; en la práctica cabe holgadamente en cualquier GPU con 1-2 GB libres.
- En bf16/fp16 los pesos ocupan aproximadamente 0,22 GB; en cuantización de 8 bits, unos 0,11 GB (no se documentan recetas de cuantización específicas).
- GPU recomendadas: cualquier GPU moderna sirve; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti. Para inferencia son suficientes una RTX 3060, RTX 4090, A100 o H100, e incluso CPU.
- Cabe en GPU de consumo sin problema, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (el repo está marcado como compatible con endpoints), y exportación a ONNX o cuantización con herramientas estándar si se necesita. No se documenta soporte específico de vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles. El único dato de tiempo es el entrenamiento (3,6 minutos para 2 épocas sobre IMDB en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_4-imdb` | 109,48 M | 512 | 0,9422 | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_4` (base sin ajustar) | 109,48 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-imdb` | ~110 M | 512 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `nlptown/bert-base-multilingual-uncased-sentiment` | ~110 M | 512 | no aplica (5 clases, otro esquema) | Apache 2.0 | Hugging Face |

La comparación directa con otros ajustes de BERT-base sobre IMDB no puede hacerse con cifras porque no se han proporcionado resultados de esos modelos en la información disponible. La diferencia clave de esta ficha frente a un ajuste convencional es la trazabilidad: semillas fijadas, commits de modelo y dataset, versiones exactas de librerías y código de entrenamiento incluido en el repositorio.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con reseñas de películas en inglés; el rendimiento fuera de ese dominio (otras industrias, otros idiomas, textos cortos o jerga) no está evaluado y probablemente caiga.
- Truncado a 512 tokens: las reseñas más largas pierden información; el sesgo de truncado no se ha analizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o con sentimiento mixto; la salida es una etiqueta binaria sin puntuación de confianza calibrada documentada.
- Sesgos heredados del preentrenamiento de MultiBERTs y del corpus IMDB: posibles sesgos de género, origen o estilo lingüístico presentes en los datos, no auditados en la model card.
- Sin selección de modelo: se publica el checkpoint de la última época, por lo que no hay garantía de que sea el mejor punto de la curva de validación.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera en la misma GPU (RTX 5070 Ti) y con el mismo stack de software; en otro hardware los resultados pueden variar ligeramente.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no obstante, el uso en producción debería ir acompañado de una evaluación propia en el dominio objetivo.
- El modelo no genera texto ni mantiene conversaciones; no debe emplearse en tareas para las que no está diseñado.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_4-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_4
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Repositorio de código de entrenamiento: carpeta `training/` dentro del repositorio de Hugging Face del modelo
- Paper de MultiBERTs: no disponible en la información proporcionada
