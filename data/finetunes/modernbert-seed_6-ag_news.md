# finetunes/modernbert-seed_6-ag_news

## Resumen

`modernbert-seed_6-ag_news` es un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, orientado a clasificación de texto en inglés en cuatro categorías (noticias de mundo, deportes, negocios y ciencia/tecnología). Lo publica el autor `finetunes` como parte de una serie de 20 ejecuciones idénticas en datos e hiperparámetros que solo difieren en la semilla de ajuste fino, pensada para estudiar la variación entre semillas.

El modelo tiene 149.607.940 parámetros y una ventana de contexto de 128 tokens (límite de truncado usado durante el entrenamiento). Su relevancia es metodológica: además de los pesos, el repositorio publica los logits de evaluación de todo el split de test y las representaciones de entrada de la última capa lineal, lo que permite reproducir y comparar el comportamiento del ajuste fino entre semillas.

No es un modelo de propósito general: es un clasificador compacto y rápido (el ajuste fino completo tardó 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti) destinado a tareas de etiquetado de noticias y como objeto de estudio de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de secuencia completa y RoPE) |
| Parametros totales | 149.607.940 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (max_length usado en el ajuste fino, con truncado) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`) y sustituye la cabeza de clasificación base por una cabeza lineal de 4 clases. ModernBERT es un encoder transformer modernizado (atención rotatoria, alternancia de atención local y global, padding alternado), más rápido y con mejor emparejamiento con GPUs modernas que los BERT clásicos.

El ajuste fino se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando sobre `train` y evaluando sobre `test`, con `max_length` 128 (truncado), 2 épocas, batch de 32 sin acumulación, AdamW con `lr` 5e-05, `weight decay` 0,01, planificación lineal con 6 % de warmup y precisión `bf16`. No hubo selección de modelo: se publica el estado tras la última época. La semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) es `6`. El entrenamiento completo duró 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1), con algoritmos deterministas activados. Se espera igualdad bit a bit solo con la misma GPU y pila de software.

## Capacidades

- Clasificación de texto multiclase en inglés con etiquetado de 4 categorías de `ag_news` (mundo, deportes, negocios, ciencia/tecnología).
- Entrada de texto hasta 128 tokens; textos más largos se truncan.
- Compatible con la abstracción `pipeline("text-classification")` de `transformers`.
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en los metadatos del Hub).
- Uso como modelo de estudio de reproducibilidad: el repo publica `eval_logits.npy` (logits de cada ejemplo de test, en orden del dataset) y `eval_embeddings.npy` (float16, entrada de la última capa lineal).
- No soporta tool calling, agentes, generación abierta ni visión: es exclusivamente un clasificador.

## Casos de uso

- Moderación y triaje de titulares en medios digitales: asignar cada titular o resumen corto a una de las 4 categorías para enrutar contenido en un CMS o en un feed.
- Etiquetado masivo de corpus históricos: clasificar decenas de miles de noticias de archivo sin GPU dedicada, dado que el modelo ronda los 150 millones de parámetros y cabe en GPU de consumo.
- Filtrado previo a pipelines de búsqueda: quedarse solo con noticias de negocios o tecnología antes de alimentar un motor semántico más costoso.
- Baseline en investigación sobre reproducibilidad: usar este run (semilla 6) junto con los otros 19 para medir varianza entre semillas y comparar la estabilidad de métricas (accuracy y macro F1).
- Detección de cambios de distribución: los logits publicados en `eval_logits.npy` permiten calibrar umbrales de confianza y comparar contra un clásico BERT de 110 millones en producción.
- Educación y prototipado: ejemplo mínimo de ajuste fino reproducible con `uv.lock` y código completo en `training/`, útil para enseñar buenas prácticas de reproducibilidad en `transformers`.
- Servicio de inferencia ligero: desplegable con Text Embeddings Inference o el `pipeline` de `transformers` detrás de una API HTTP para clasificación en tiempo real.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| `fancyzhx/ag_news` | test | Accuracy | 0,9493 |
| `fancyzhx/ag_news` | test | Macro F1 | 0,9493 |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es coherente con un modelo específicamente ajustado a una única tarea de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en `bf16`/`fp16` (149,6 M de parámetros más buffers y activaciones) y del orden de 0,3 GB en cuantización de 8 bits; en `fp32` en torno a 0,6 GB solo de pesos.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM libre. Para ajuste fino completo, la referencia del autor fue una NVIDIA GeForce RTX 5070 Ti (5,4 minutos en 2 épocas, `bf16`). No se han publicado mediciones concretas de latencia ni de throughput.
- GPU de consumo: cabe con holgura en RTX 3060, RTX 4060, RTX 4090 y tarjetas similares, e incluso puede correr en CPU para tareas por lotes.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (etiqueta `text-embeddings-inference`), servidores de inferencia con backend de clasificación; el formato `safetensors` permite reexportar a ONNX o cuantizar si se requiere.
- Latencia y throughput: no disponibles en la información proporcionada más allá del tiempo de entrenamiento indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `ag_news` (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modernbert-seed_6-ag_news` | 149,6 M | 128 (truncado en el ajuste fino) | Accuracy 0,9493; macro F1 0,9493 | Apache 2.0 | Hugging Face |
| Baseline de referencia: `bert-base-uncased` ajustado a `ag_news` | ~110 M | 512 | No disponible en esta informacion | Apache 2.0 | Hugging Face |
| Otros runs de la serie `finetunes` (semillas 0-19, mismo `ModernBERT-base`) | 149,6 M | 128 | No disponible en esta informacion | Apache 2.0 | Hugging Face |

Nota: las cifras de alternativas no constan en la información proporcionada; se recomienda obtenerlas de sus respectivas model cards antes de tomar una decisión de producción.

## Limitaciones y advertencias

- Modelo monolingüe (inglés) y ajustado exclusivamente a 4 categorías de noticias; no debe usarse fuera de ese dominio ni en textos en otros idiomas.
- Truncado a 128 tokens durante el ajuste fino: textos largos (cuerpo de noticia) pierden información; la clasificación se basa en lo emitido por el clasificador de tokens del modelo dentro de esos 128 tokens.
- Riesgo de alucinación no aplica como tal, pero sí de errores de clasificación y de sobreconfianza en las probabilidades; conviene calibrar con los umbrales a partir de los logits de test publicados.
- Sesgos heredados de `ModernBERT-base` y de `ag_news`: el dataset proceduralmente generado puede no reflejar la distribución real de titulares, y la mezcla de fuentes de noticias puede introducir sesgos geográficos o temáticos.
- Uso comercial: permitido por la licencia Apache 2.0, pero sin garantías sobre el rendimiento en dominios ajenos al de entrenamiento.
- Es un run de una serie de 20 semillas: la métrica 0,9493 no debe presentarse como un resultado estable sin comparar con los demás runs.
- Reproducibilidad bit a bit: solo esperable con la misma GPU (NVIDIA GeForce RTX 5070 Ti) y la misma pila de software (CUDA 13.2, cuDNN 92801, Python 3.13.18, `torch` 2.16.0, `transformers` 5.27.1).
- El archivo `eval_logits.npy` fue reordenado tras el entrenamiento para quedar en el orden del split de test, invirtiendo un `LengthGroupedSampler` con semilla; cualquier consumo de esos logits debe respetar ese orden.
- Licencia, autor y estado del repo: creado y publicado el 2026-12-27 (0 descargas y 0 likes en el momento de la consulta), lo que indica un artefacto de investigación, no un modelo validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_6-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Otros enlaces (problems, blog, repo, paper, demo): no disponibles en la informacion proporcionada
