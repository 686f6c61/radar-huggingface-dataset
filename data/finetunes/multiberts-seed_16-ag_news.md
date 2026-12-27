# finetunes/multiberts-seed_16-ag_news

## Resumen

`multiberts-seed_16-ag_news` es un modelo BERT de clasificación de texto desarrollado por el usuario `finetunes` como resultado de un ajuste fino reproducible de `google/multiberts-seed_16` sobre el conjunto de datos AG News, que contiene noticias etiquetadas en cuatro categorías (World, Sports, Business y Sci/Tech). El modelo está pensado para experimentar con la variación entre semillas aleatorias: es una de las 20 ejecuciones publicadas, donde la ejecución `k` utiliza la semilla de preentrenamiento MultiBERTs `k` y también la semilla de ajuste fino `k`.

Con 109,5 millones de parámetros y una longitud máxima de entrada de 128 tokens durante el entrenamiento, tiene un tamaño compacto y una arquitectura Transformer BERT estándar. Su relevancia no viene por el rendimiento bruto —0,9483 de accuracy y macro F1 en el split de test de AG News—, sino por su carácter de modelo reproducible y por los artefactos adicionales que acompaña (`eval_logits.npy` y `eval_embeddings.npy`), orientados a estudiar la sensibilidad de los resultados frente a las semillas.

La licencia es Apache 2.0, el idioma soportado es únicamente inglés y el repo ocupa 0,4 GB. El número de descargas y likes registrados en el Hub es 0 en la fecha de consulta, lo que sugiere que se trata de una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (Transformer encoder, post-LN, base), 12 capas |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; entrenamiento con `max_length` 128 (truncado) |
| Tipos de cuantizacion | no disponible en la ficha |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Biblioteca | transformers 5.x |
| Dataset de ajuste fino | `fancyzhx/ag_news` (4 clases) |
| Modelo base | `google/multiberts-seed_16` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura BERT base de `google/multiberts-seed_16`, un family de 25 réplicas de BERT entrenadas con semillas distintas para estudiar la variabilidad del preentrenamiento. Sobre esta base se ha añadido una cabeza de clasificación lineal para cuatro clases y se ha ajustado sobre AG News con los siguientes hiperparámetros: `max_length` 128, 2 épocas, batch 32 × 1 acumulación, AdamW con `lr` 2e-05, weight decay 0,01, schedule lineal con 6 % de warmup y precisión bf16. No se realizó selección de modelo: el checkpoint publicado es el correspondiente a la última época.

El proceso de entrenamiento es deliberadamente determinista. Se activaron algoritmos deterministas y se fijaron tanto la semilla de preentrenamiento (16) como la de ajuste fino (16), esta última controlando la inicialización de la cabeza clasificadora, el dropout y el orden de los datos. El tiempo total de entrenamiento fue de 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Los artefactos de reproducibilidad incluyen el commit del repo (`a7a435d982a734732e9a7c268fb509f26012785d`), el código y configuración en `training/` y un `uv.lock` con las versiones exactas de paquetes.

Un detalle técnico relevante es que `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation`, cargado por defecto si está instalado el paquete `kernels`. El forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere de PyTorch en hasta aproximadamente 1e-6. La igualdad bit a bit solo se garantiza con el mismo kernel y la misma GPU y stack software. Además, el archivo `eval_logits.npy` fue reordenado al orden del split de test tras entrenar, invirtiendo el `LengthGroupedSampler` sembrado.

## Capacidades

- Clasificación de texto en cuatro categorías: World, Sports, Business y Sci/Tech.
- Inferencia con la `pipeline("text-classification")` de `transformers`.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- Procesamiento de entradas de hasta 128 tokens (las secuencias más largas se truncan).
- Modelo solo en inglés; sin capacidades multilingües declaradas.
- No dispone de tool calling, generación de texto, razonamiento multi-paso ni capacidades multimodales.
- Produce logits y embeddings de la capa lineal final exportados por el autor para análisis de variabilidad entre semillas.

## Casos de uso

- Estudio de variabilidad entre semillas: al ser una de 20 ejecuciones con semilla emparejada de preentrenamiento y ajuste fino, permite medir cuánta varianza en accuracy introduce el azar en un mismo pipeline y dataset.
- Clasificación automática de titulares y noticias en inglés: con 0,9483 de accuracy en AG News, puede etiquetar contenidos en World, Sports, Business o Sci/Tech en un agregador o lector RSS.
- Enrutamiento de contenidos en un CMS: asignar categorías temáticas a artículos nuevos antes de pasarlos por revisión editorial.
- Análisis de datasets de noticias para investigación: usar los logits y embeddings publicados para entrenar un clasificador de calibración o estudiar fronteras de decisión.
- Baseline reproducible en papers: proporcionar un punto de partida con semilla, commit, kernel y `uv.lock` documentados para comparar cambios de arquitectura o datos.
- Detección de sesgos de seed en experimentos docentes: comparar los 20 runs del conjunto para ilustrar por qué reportar una única semilla puede ser engañoso.
- Prototipado rápido de clasificadores: con 0,4 GB de repo y 109 millones de parámetros, se puede cargar en una portátil para validar ideas antes de escalar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de test de `fancyzhx/ag_news`, no verificados por el Hub):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9483 |
| Macro F1 | 0,9483 |

No se han publicado otros resultados de benchmarks en la información disponible; no hay comparativas frente a modelos de la misma categoría en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un BERT base con 109,5 millones de parámetros, la inferencia en float32 ocupa alrededor de 0,44 GB de pesos y, en bf16, aproximadamente 0,22 GB, más el overhead de activaciones y el contexto (máximo 128 tokens en entrenamiento).
- GPU recomendadas: no se especifican en la ficha; el entrenamiento se hizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU consumer relativamente reciente (RTX 20xx en adelante) y, por tamaño, también en CPU con buena latencia para lotes pequeños.
- Opciones de despliegue: `transformers` (`pipeline("text-classification")`), `text-embeddings-inference` y los endpoints estándar compatibles del Hub. No se menciona soporte explícito de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento (3,6 minutos en RTX 5070 Ti) es el único dato temporal publicado.

## Comparativa con modelos similares

No se han proporcionado datos de modelos alternativos en la información disponible. Como referencia estructural, el modelo base `google/multiberts-seed_16` comparte tamaño (BERT base, 109,5 millones de parámetros) y licencia Apache 2.0, pero no está ajustado a AG News ni se han publicado métricas comparativas en esta ficha. Tampoco se dispone de comparaciones con otros clasificadores BERT ajustados a AG News.

## Limitaciones y advertencias

- Solo soporta inglés; cualquier entrada en otros idiomas degradará la calidad.
- La ventana de entrada usada en entrenamiento es de 128 tokens con truncado; textos más largos perderán información.
- El modelo está especializado en cuatro categorías de noticias; fuera de AG News su utilidad es limitada y puede fallar de forma sistemática.
- No se realizó selección de modelo (early stopping); el checkpoint es el de la última época, lo que no garantiza el mejor rendimiento posible.
- Los logits y embeddings publicados en `eval_logits.npy` y `eval_embeddings.npy` fueron reordenados al orden del split de test tras entrenar; deben usarse en ese orden.
- La reproducción bit a bit depende del kernel `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), de la GPU y del stack software; con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- El gradiente del kernel GELU difiere de PyTorch en float32 hasta aproximadamente 1e-6, lo que afecta a reentrenamientos exactos.
- No hay evidencia en la información disponible sobre sesgos específicos del modelo.
- Como todo clasificador, puede alucinar etiquetas, aunque en este formato la salida se restringe a las cuatro clases; aun así, conviene validar en producción con umbrales de confianza.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar los avisos de licencia y el archivo de atribución.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de consulta, lo que no implica calidad pero sí ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_16-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_16
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel de activación usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: incluido en la carpeta `training/` del repositorio del modelo.
