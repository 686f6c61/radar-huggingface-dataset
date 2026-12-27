# finetunes/multiberts-seed_17-20newsgroups

## Resumen

`finetunes/multiberts-seed_17-20newsgroups` es un modelo de clasificación de texto en inglés basado en BERT y ajustado sobre el conjunto de datos SetFit/20_newsgroups (20 clases de grupos de noticias). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones con distintas semillas, destinadas a estudiar la variación entre semillas en el ajuste fino. La arquitectura es un transformer encoder BERT con 109.497.620 parámetros, sin cabeza generativa: el checkpoint incluye una cabeza lineal de clasificación de 20 clases.

El modelo parte de `google/multiberts-seed_17`, un checkpoint de la familia MultiBERTs entrenado con la semilla de preentrenamiento 17, y se ajusta con la semilla 17 también en la fase de fine-tuning (inicialización de la cabeza, dropout y orden de datos). La ventana de contexto efectiva en el ajuste es de 512 tokens, con truncado. El repositorio pesa 0,4 GB e incluye además `eval_logits.npy` y `eval_embeddings.npy` con las salidas del conjunto de test en orden de dataset, lo que facilita análisis de reproducibilidad.

Su relevancia es metodológica más que de producto: sirve como pieza de un estudio controlado sobre variabilidad entre semillas, con reproducibilidad documentada (versiones de librerías, commits, hardware y semillas). No es un modelo de propósito general: es un clasificador de 20 temas de noticias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT con cabeza lineal de clasificación (20 clases) |
| Parametros totales | 109.497.620 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en entrenamiento, con truncado); longitud máxima arquitectónica de BERT, 512 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un BERT de la familia MultiBERTs (`google/multiberts-seed_17`, commit `7ca808c200b4bf0e62e1df75ff1773f66c216362`) con una cabeza de clasificación lineal sobre la representación del token `[CLS]`. El ajuste se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando con el split `train` y evaluando con `test`. La configuración de entrenamiento fue: `max_length` 512 con truncado, 4 épocas, batch 8 con 2 pasos de acumulación, AdamW con learning rate 2e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint de la última época. El tiempo de entrenamiento fue de 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La particularidad técnica del proyecto es la reproducibilidad entre semillas. La ejecución `k` usa la semilla de preentrenamiento `k` de MultiBERTs y la semilla `k` de ajuste fino, de modo que cada ejecución difiere en dos fuentes de aleatoriedad simultáneamente. Se activaron algoritmos deterministas y se documentan las versiones exactas de `torch` (2.16.0), `transformers` (5.27.1), `datasets` (5.2.0), `accelerate` (1.16.0), `scikit-learn` (1.10.0), `numpy` (2.5.5) y `huggingface-hub` (2.8.0), además del `uv.lock` y el código de entrenamiento en `training/`. Un detalle relevante: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo pase hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero cuyo gradiente en float32 difiere de PyTorch en hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` el resultado varía ligeramente. La igualdad bit a bit solo es esperable en el mismo modelo de GPU y el mismo stack de software. Existe además un `LengthGroupedSampler` con semilla cuyo orden de lotes de evaluación se invirtió para devolver `eval_logits.npy` al orden del split de test; su precisión frente a las etiquetas del dataset coincide con la de `metrics.json`.

## Capacidades

- Clasificación de texto en inglés en 20 clases temáticas de grupos de noticias (categorías de Usenet).
- Extracción de representaciones: el repo incluye `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para los ejemplos de test, útil para análisis de separabilidad y estudio de representaciones.
- Clasificación determinista y reproducible bajo el stack documentado, con semillas explícitas.
- Inferencia directa con la pipeline `text-classification` de `transformers`.
- Compatible con Text Embeddings Inference (`text-embeddings-inference` en los tags) y con endpoints gestionados (`endpoints_compatible`).
- Sin capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- Sin capacidad multilingüe: solo inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: el checkpoint es una de las 20 ejecuciones del mismo experimento; se usa para comparar métricas y matrices de logits entre semillas y cuantificar la varianza introducida por el preentrenamiento y por el ajuste fino.
- Análisis de calibración y errores por clase: los logits completos de test (`eval_logits.npy`) permiten calcular curvas de fiabilidad, matrices de confusión y métricas alternativas sin reejecutar el modelo.
- Investigación de representaciones: la disponibilidad de `eval_embeddings.npy` (float16) permite aplicar sondas lineales, t-SNE o clustering sobre la penúltima capa y comparar entre semillas.
- Clasificación de noticias o documentos cortos en inglés con una ventana de 512 tokens: en aplicaciones de encuadernación temática, un modelo BERT de 109 M de parámetros es suficiente y se ejecuta con baja latencia en GPU de consumo; su uso realista es como línea base frente a modelos mayores.
- Línea base de comparación en pipelines de evaluación: sirve como referencia rápida (entrenamiento en 2,5 minutos) para validar nuevos datasets o esquemas de evaluación antes de pasar a modelos más grandes.
- Replicación de experimentos: al estar documentados commits, semillas, versiones y hardware, el modelo se usa como caso de prueba para verificar que un entorno de entrenamiento reproduce resultados de forma bit a bit.
- Servicio de clasificación mediante Text Embeddings Inference: el tag `text-embeddings-inference` indica que puede desplegarse detrás de la API unificada de TEI/endpoints gestionados para inferencia de clasificación en producción a pequeña escala.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`), sobre el split `test` de `SetFit/20_newsgroups`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7114 |
| Macro F1 | 0,6985 |

| Tarea | Dataset | Split | Accuracy | Macro F1 |
|---|---|---|---|---|
| Text classification | SetFit/20_newsgroups | test | 0,7114 | 0,6985 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 109,5 M de parámetros en bf16, los pesos ocupan aproximadamente 0,22 GB; el pico en inferencia con lotes pequeños y 512 tokens se sitúa alrededor de 0,5-1,5 GB según tamaño de lote. La estimación exacta no está documentada.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM es suficiente. El entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en modelos de gama básica y media (por ejemplo, RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4070, RTX 4090) y en GPU integradas con suficiente memoria compartida para lotes pequeños.
- CPU: viable en inferencia para lotes pequeños sin requisitos especiales.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference, endpoints gestionados compatibles con Hugging Face, y exportación a otros runtimes de BERT (el repo solo publica safetensors).
- Latencia y throughput: no documentados en la información disponible. Como referencia de entrenamiento, 4 épocas completas del ajuste tardaron 2,5 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de resultados comparativos publicados en la información proporcionada. La tabla siguiente recoge únicamente lo que se conoce con certeza:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| finetunes/multiberts-seed_17-20newsgroups | 109.497.620 | 512 tokens | Apache 2.0 | Hugging Face, 0 descargas y 0 likes a fecha de creación |
| google/multiberts-seed_17 (base) | Familia BERT-base MultiBERTs, tamaño no documentado en la información | 512 tokens (BERT) | No indicada en la información | Hugging Face, pública |
| Resto de ejecuciones `finetunes/multiberts-seed_k-20newsgroups` (k = otros valores de 1 a 20) | Mismo tamaño y arquitectura | 512 tokens | Apache 2.0 (por consistencia con la serie) | Referenciadas por la model card; datos concretos no disponibles |

No hay datos de rendimiento de los modelos comparables en la información suministrada, por lo que no se puede establecer una ordenación por accuracy o macro F1 frente a ellos.

## Limitaciones y advertencias

- Rendimiento modesto de clasificación: 0,7114 de accuracy y 0,6985 de macro F1 sobre 20 clases, ambos sin verificar por un tercero, por debajo de lo habitual en clasificación de 20newsgroups con BERT ajustado, lo que sugiere un ajuste corto (4 épocas, sin selección de modelo).
- No hay selección de checkpoint: se publica la última época, por lo que no es necesariamente el punto óptimo en la curva de validación.
- Solo inglés: el modelo no está entrenado ni evaluado en castellano u otros idiomas.
- Limitación de contexto: ventana de 512 tokens con truncado explícito, por lo que documentos largos pierden contenido sin aviso.
- Dominio estrecho: las 20 clases corresponden a grupos de noticias de Usenet; el modelo no está entrenado para clasificación genérica ni para taxonomías distintas. En uso fuera de dominio cabe esperar degradación significativa y salidas sin clase "ninguna de las anteriores".
- Alucinación: no aplica como en modelos generativos, al ser un clasificador; el riesgo se manifiesta como asignaciones erróneas y confianza mal calibrada en entradas fuera de dominio.
- Riesgo de fuga y sesgos del dataset: 20newsgroups es un dataset antiguo con vocabulario de la década de 1990 y contenido sesgado de foros públicos; el clasificador puede heredar esos sesgos y fallar ante terminología actual.
- Reproducibilidad condicionada: la igualdad bit a bit depende del kernel GELU del Hub en una revisión concreta (no registrada en la procedencia) y de la misma GPU y stack; con `USE_HUB_KERNELS=0` o distinta versión de `transformers`, los resultados varían.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; debe revisarse el cumplimiento al redistribuir pesos.
- Ciclo de vida y ecosistema: 0 descargas y 0 likes, creado y actualizado el 2026-12-27; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- No compatible con herramientas de agentes ni generación: cualquier expectativa de respuesta conversacional, tool calling o texto libre no está cubierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_17-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_17
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU utilizado (activación del Hub): https://huggingface.co/kernels-community/activation
- Código de entrenamiento y `uv.lock`: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/multiberts-seed_17-20newsgroups/tree/main/training)
- Logits y embeddings de test: `eval_logits.npy` y `eval_embeddings.npy` en el repositorio del modelo
