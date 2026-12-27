# finetunes/multiberts-seed_17-ag_news

## Resumen

`finetunes/multiberts-seed_17-ag_news` es un modelo BERT base afinado para clasificacion de texto en cuatro clases sobre el conjunto de datos `fancyzhx/ag_news` (noticias en ingles: World, Sports, Business y Sci/Tech). Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones que combinan la semilla de preentrenamiento de MultiBERTs con la semilla de afinado, con el objetivo de estudiar la variacion entre semillas. En esta ejecucion concreta, ambas semillas son `17`.

El modelo parte de `google/multiberts-seed_17`, un BERT base preentrenado con una semilla reproducible de 12 capas y 109.485.316 parametros totales. La relevancia practica es doble: por un lado es un clasificador de noticias afinado que alcanza 0,9471 de accuracy en el split de test; por otro, los artefactos asociados (`eval_logits.npy` y `eval_embeddings.npy`) permiten analizar la estabilidad de la representacion y de las predicciones entre semillas, algo util para investigacion sobre reproducibilidad en PNL.

La longitud de contexto operativa durante el afinado fue de 128 tokens con truncado, y la licencia es Apache 2.0, lo que facilita su uso tanto academico como comercial. El repositorio ocupa 0,4 GB e incluye pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT base (MultiBERTs) |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en el afinado, con truncado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion dinamica via transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base de 12 capas y 109.485.316 parametros, inicializado desde `google/multiberts-seed_17` en el commit `7ca808c200b4bf0e62e1df75ff1773f66c216362`. Sobre la representacion del token `[CLS]` se anadio una cabeza de clasificacion lineal de cuatro clases, entrenada desde cero con la semilla de afinado `17`. El afinado se realizo sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) y se evaluo sobre `test`.

El entrenamiento consistio en 2 epocas, batch de 32 con una acumulacion, AdamW con learning rate 2e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No se aplico seleccion de modelo por validacion: se publica el checkpoint de la ultima epoca. El tiempo total de entrenamiento fue de 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti. Se habilitaron algoritmos deterministas, por lo que se espera igualdad bit a bit solo con la misma GPU y el mismo stack de software. El autor detalla que `transformers` 5 sustituyo la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6, de modo que reproducir bit a bit exige el mismo kernel y revision.

## Capacidades

- Clasificacion de texto en cuatro categorias de noticias: World, Sports, Business y Sci/Tech.
- Generacion de logits y de embeddings de la ultima capa lineal para cada ejemplo (ficheros `eval_logits.npy` y `eval_embeddings.npy`), utiles para analisis de la representacion.
- Compatible con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference (`text-embeddings-inference`) y endpoints compatibles.
- Soporte de procesamiento por lotes con agrupacion por longitud durante la evaluacion.
- No dispone de tool calling, capacidades de agente, modo de razonamiento extendido, vision ni audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de titulares y noticias en flujos editoriales: el modelo asigna una de cuatro categorias a textos de hasta 128 tokens, adecuado para etiquetar automaticamente feeds de noticias en ingles.
- Enrutamiento de contenido en agregadores: usar las probabilidades de salida para dirigir articulos a secciones (deportes, negocios, tecnologia o internacional) antes de la revision humana.
- Analisis de variabilidad entre semillas: los logits y embeddings por ejemplo permiten medir como cambian las predicciones y la geometria de la representacion entre las 20 ejecuciones de la serie.
- Investigacion sobre reproducibilidad en PNL: el repositorio documenta semillas, commits, versiones de paquetes y hardware, lo que permite replicar experimentos de manera controlada.
- Filtrado de corpus en ingles: clasificar documentos de `ag_news` o corpus similares para construir subconjuntos tematicos en pipelines de entrenamiento o evaluacion.
- Docencia y benchmarking ligero: al ser un clasificador pequeno (109,5 M de parametros) con entrenamiento de 3,6 minutos, sirve como referencia rapida para comparar metodologias de afinado.
- Deteccion de temas en monitoreo de medios: procesar lotes de cables y boletines en ingles para obtener conteos y proporciones por categoria.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (accuracy y macro F1 no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Text classification | fancyzhx/ag_news | test | Accuracy | 0,9471 |
| Text classification | fancyzhx/ag_news | test | Macro F1 | 0,9471 |

No hay mas resultados de benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo de pesos (109,5 M de parametros), mas activaciones; en bf16/fp16 queda en torno a 0,22 GB de pesos. El repositorio completo ocupa 0,4 GB.
- Cabe ampliamente en cualquier GPU de consumo, incluso en CPU para inferencia por lotes pequenos; GPU de referencia usada en el entrenamiento: NVIDIA GeForce RTX 5070 Ti.
- GPU profesionales recomendadas para alto throughput: A100, H100 o L4, aunque el modelo no las necesita para funcionar.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` aparecen en el repositorio) y exportacion a ONNX si se requiere.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo de 2 epocas sobre `ag_news` tardo 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_17-ag_news` | 109.485.316 | 128 tokens (afinado) | Accuracy 0,9471; macro F1 0,9471 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/multiberts-seed_17` (base sin afinado) | 109.485.316 | 512 (estandar BERT) | No aplica (modelo de preentrenamiento) | Apache 2.0 | Hugging Face |
| Resto de la serie `finetunes/multiberts-seed_k-ag_news` (k distinto de 17) | 109.485.316 | 128 tokens (afinado) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito limitado: solo ingles y solo cuatro categorias de noticias (World, Sports, Business, Sci/Tech); fuera de ese dominio las predicciones no son fiables.
- Truncado a 128 tokens: articulos o titulares mas largos pierden informacion.
- Riesgo de alucinacion: bajo en sentido generativo, pero puede clasificar con alta confianza textos ambiguos o fuera de distribucion.
- Sesgos: hereda los sesgos del preentrenamiento MultiBERTs y del corpus de ag_news; no se han documentado evaluaciones especificas de sesgo.
- Reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti), el mismo stack de software y la misma revision del kernel GELU; con `USE_HUB_KERNELS=0` los resultados varian ligeramente.
- Seleccion de modelo: al publicar el checkpoint de la ultima epoca sin validacion, no existe garantia de que sea el mejor punto de la trayectoria.
- Estado del repositorio: se creo y actualizo el 27 de diciembre de 2026, con 0 descargas y 0 likes; el mantenimiento es incierto.
- Licencia Apache 2.0: permite uso comercial con atribucion; se recomienda revisar los terminos del dataset `ag_news` y del preentrenamiento de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_17-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_17
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel de activacion del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
