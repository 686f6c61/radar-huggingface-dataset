# finetunes/multiberts-seed_16-imdb

## Resumen

multiberts-seed_16-imdb es un modelo de clasificación de texto basado en BERT, desarrollado por el usuario finetunes, que consiste en un fine-tuning de google/multiberts-seed_16 sobre el conjunto de datos stanfordnlp/imdb, una tarea binaria de análisis de sentimiento en inglés. Forma parte de una serie de 20 ejecuciones (runs) diseñadas para estudiar la variación entre semillas: la ejecución k utiliza la semilla de preentrenamiento k de MultiBERTs y la semilla k de fine-tuning, de modo que cada run difiere en ambas fuentes de aleatoriedad.

El modelo cuenta con 109.483.778 parámetros, una longitud máxima de entrada de 512 tokens tras truncado y un tamaño de repositorio de 0,4 GB. Su relevancia es metodológica más que de producto: está pensado para investigación sobre reproducibilidad y sensibilidad a semillas, e incluye artefactos adicionales como eval_logits.npy (logits del conjunto de test en orden de dataset) y eval_embeddings.npy (activaciones float16 de la capa lineal final), que permiten analizar la calibración e incertidumbre del clasificador.

Sobre el split de test de IMDB reporta una exactitud de 0,9429 y un macro F1 de 0,9429, sin selección de modelo basada en validación (se publica el modelo tras la última época). Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), con cabeza de clasificación lineal sobre el token [CLS] |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se declaran cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Se trata de un BERT encoder estándar inicializado desde google/multiberts-seed_16 (commit 63aaff15780ac66d658b41e57943e8a616aa20d1), al que se añade una cabeza de clasificación de dos clases para la tarea de sentimiento de IMDB. El fine-tuning se realizó con stanfordnlp/imdb (commit e6281661ce1c48d982bc483cf8a173c1bbeb5d31), entrenando con el split train y evaluando sobre test, con max_length 512, 2 épocas, batch size 8 con acumulación de 2 pasos, AdamW con learning rate de 2e-05 y weight decay 0.01, esquema lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el estado tras la última época.

La ejecución utiliza semilla de preentrenamiento 16 (MultiBERTs) y semilla de fine-tuning 16 (inicialización de la cabeza clasificadora, dropout y orden de datos), con algoritmos deterministas activados. Se empleó hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, el entrenamiento duró 3,6 minutos y el código completo (incluido uv.lock y la configuración) se publica en la carpeta training/. Una advertencia de reproducibilidad relevante: transformers 5 sustituye la GELU del modelo por el kernel del Hub kernels-community/activation (revisión ac1456bb9b6a4afaafda9e7813162f9a6b8fd762), cuyo forward coincide bit a bit con torch.nn.functional.gelu pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6, por lo que la reproducción bit a bit exige el mismo kernel (revisión 6064191d675bef0616c20c22cc66a24bf7a800f1, usada en las primeras semillas, da resultados idénticos).

## Capacidades

- Clasificación de texto binaria (positivo/negativo) en inglés sobre reseñas de películas.
- Análisis de sentimiento de documentos de hasta 512 tokens.
- Inferencia mediante la pipeline text-classification de transformers.
- Compatible con text-embeddings-inference y con endpoints compatibles según las etiquetas del Hub.
- Generación de artefactos para análisis de calibración: eval_logits.npy y eval_embeddings.npy del split de test.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio.
- No es multilingüe: está entrenado y declarado únicamente para inglés.

## Casos de uso

- Estudio de reproducibilidad y variación entre semillas: el modelo es una de 20 ejecuciones idénticas en diseño salvo semilla, lo que permite cuantificar la varianza de métricas y logits entre inicializaciones; se usaría cargando los logits publicados y comparando distribuciones entre seeds.
- Análisis de calibración de clasificadores: los ficheros eval_logits.npy y eval_embeddings.npy permiten ajustar temperaturas, construir curvas de fiabilidad o estudiar la separabilidad en la última capa lineal sin reejecutar inferencia.
- Moderación básica de reseñas de películas o productos en inglés: con 0,9429 de exactitud en IMDB, el modelo puede filtrar comentarios negativos o positivos en un pipeline de text-classification para un corpus de dominio similar.
- Aprendizaje activo y selección de muestras: el embedding float16 de la capa final puede usarse para clustering y para priorizar ejemplos poco representativos en el reentrenamiento de un etiquetador de sentimiento.
- Distilación y baseline de referencia: al ser un modelo BERT de tamaño compacto con métricas declaradas y configuración reproducible, sirve como baseline frente a modelos más recientes en tareas de opinión en inglés.
- Detección de regresiones en entornos de investigación: dado que se fijan seeds, versiones de paquetes y revisión del kernel GELU, es útil como prueba de integración para validar que un cambio de versión de transformers o torch altera el modelo de manera observable.
- Extracción de sentimiento en lotes: procesar lotes de reseñas breves con la pipeline de transformers en CPU o GPU, con truncado a 512 tokens para textos más largos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0,9429 |
| stanfordnlp/imdb | test | Macro F1 | 0,9429 |

No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,4 a 0,5 GB en fp32 (109 M de parámetros) y de aproximadamente 0,2 a 0,3 GB en fp16 o bf16, sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el entrenamiento del autor se ejecutó en una NVIDIA GeForce RTX 5070 Ti.
- Compatibilidad con GPU de consumo: sí, cabe en prácticamente cualquier GPU de consumo actual y también en CPU en inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference y endpoints compatibles declarados en el Hub; soporte específico en vLLM, llama.cpp, Ollama o TGI no disponible para un clasificador BERT de este tipo en la información proporcionada.
- Latencia y throughput: no se han publicado cifras; el único dato temporal es el entrenamiento completo en 3,6 minutos sobre RTX 5070 Ti con 2 épocas a batch 8 × 2 de acumulación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IMDB test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_16-imdb | 109,5 M | 512 tokens | 0,9429 accuracy / 0,9429 macro F1 (autor) | Apache 2.0 | Hugging Face |
| Otras runs de la familia multiberts-seed_k-imdb (seed 0..19) | 109,5 M | 512 tokens | No disponible en la ficha | Apache 2.0 | Hugging Face (misma cuenta) |
| google/multiberts-seed_16 (base, sin fine-tuning) | 109,5 M | 512 tokens | No disponible | Apache 2.0 | Hugging Face |
| BERT-base-uncased fine-tuned en IMDB (caso general) | ~110 M | 512 tokens | No disponible | Generalmente Apache 2.0 o equivalente | Público |

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre IMDB, hereda los sesgos del corpus (reseñas de películas en inglés, dominios y estilos concretos); el rendimiento fuera de ese dominio no está garantizado.
- Riesgo de alucinación: no aplica en sentido generativo, pero el clasificador puede producir etiquetas con alta confianza en textos ambiguos o irónicos.
- Idiomas y contexto: solo inglés; entradas mayores de 512 tokens se truncan, por lo que el sentimiento de la parte final del documento puede perderse.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el propósito declarado del modelo es el estudio de variación entre semillas, no la producción.
- Ausencia de selección de modelo: se publica el estado tras la última época, sin checkpoint seleccionado por validación, lo que puede no ser óptimo.
- Reproducibilidad dependiente del entorno: la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software; el cambio de kernel GELU en transformers 5 varía el gradiente en float32 hasta aproximadamente 1e-6 y con USE_HUB_KERNELS=0 los resultados difieren ligeramente.
- Orden de filas de eval_logits.npy: el fichero se reordenó a orden del split de test tras el entrenamiento, invirtiendo el LengthGroupedSampler con semilla; debe tenerse en cuenta al comparar con métricas calculadas manualmente.
- Sin métricas de otros tasks ni verificaciones independientes: los valores de accuracy y macro F1 están marcados como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_16-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_16
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento en el repositorio: carpeta training/ del propio repo (incluye config y uv.lock)
