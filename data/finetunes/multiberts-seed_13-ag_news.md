# finetunes/multiberts-seed_13-ag_news

## Resumen

`finetunes/multiberts-seed_13-ag_news` es un modelo BERT afinado para clasificación de noticias en cuatro categorías (AG News), desarrollado por el usuario `finetunes` sobre el checkpoint `google/multiberts-seed_13`. Forma parte de una serie de 20 ejecuciones que estudian la variación entre semillas en dos fuentes de aleatoriedad simultáneas: la semilla de preentrenamiento de MultiBERTs y la semilla de ajuste fino, ambas fijadas en 13 en este caso.

El modelo tiene 109.485.316 parámetros (arquitectura BERT-base), ventana de contexto de 128 tokens en entrenamiento y pesa unos 0,4 GB en formato safetensors. Se distribuye bajo licencia Apache 2.0 y su uso previsto es la investigación sobre reproducibilidad y variabilidad entre semillas, más que la clasificación de noticias en producción.

Su interés actual reside en el ecosistema de reproducibilidad: publica logits (`eval_logits.npy`) y embeddings de entrada de la capa final (`eval_embeddings.npy`) del conjunto de test, junto con el código, configuración y `uv.lock` en `training/`, para que otros investigadores puedan replicar bit a bit la ejecución y comparar el efecto de la semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), base de MultiBERTs |
| Parametros totales | 109.485.316 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en fp32/bf16, sin variantes cuantizadas en el repo) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`) |

## Arquitectura y entrenamiento

El modelo es un BERT-base de 109,5 millones de parámetros partido de `google/multiberts-seed_13` (commit `db04544bc9fe3a2c40fff2a460003e1a4d31c85f`). MultiBERTs es una colección de 25 checkpoints de BERT preentrenados con distintas semillas; aquí se usa el número 13. Sobre ella se añade una cabeza lineal de clasificación para las 4 clases de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`).

El ajuste fino usa el split `train` y evalúa en `test`, con truncado a 128 tokens, 2 épocas, batch de 32 sin acumulación, optimizador AdamW con lr 2e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No hay selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, bajo `transformers` 5.27.1, `torch` 2.16.0 y `datasets` 5.2.0. La semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) también es 13.

Un detalle técnico destacable es el uso de `train_sampling_strategy: group_by_length`, que en `transformers` 5 provoca que la evaluación también se agrupe por longitud; los logits publicados se reordenaron a orden original del split de test invirtiendo el `LengthGroupedSampler` con semilla. Además, el modelo emplea el kernel del Hub `kernels-community/activation` como activación GELU (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; con `USE_HUB_KERNELS=0` la reproducción exacta se pierde y la revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` da resultados idénticos a la usada en las primeras semillas.

## Capacidades

- Clasificación de texto en 4 clases (World, Sports, Business, Sci/Tech de AG News).
- Generación de logits y embeddings de entrada de la capa lineal final para un ejemplo dado.
- Inferencia con la pipeline `text-classification` de `transformers`.
- Compatible con `text-embeddings-inference` y endpoints del Hub (`endpoints_compatible`).
- Capacidad multilingüe: no (solo inglés).
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles.
- Propósito específico: experimento reproducible para estudiar la varianza entre semillas (parte de una serie de 20 ejecuciones).

## Casos de uso

- Investigación sobre reproducibilidad: comparar los resultados de esta semilla (13) frente a las otras 19 ejecuciones de la misma tarea para medir la varianza inducida por la semilla de preentrenamiento y de ajuste fino, usando los archivos `eval_logits.npy` y `eval_embeddings.npy` como material de análisis.
- Análisis de sensibilidad de métricas: con los logits por ejemplo se puede estudiar cómo cambia la calibración o la matriz de confusión entre semillas sin reentrenar, porque los logits vienen alineados al split de test.
- Reproducción bit a bit de un pipeline de entrenamiento: reutilizar `training/`, el `uv.lock` y las versiones fijadas para validar que un stack reproducible (accelerate 1.16.0, datasets 5.2.0, torch 2.16.0, transformers 5.27.1) reproduce las métricas publicadas.
- Docencia y experimentación de ajuste fino: modelo pequeño y barato (3,6 min de entrenamiento en una RTX 5070 Ti) para demostrar el flujo completo de `AutoModelForSequenceClassification` con el dataset AG News.
- Persona de verificación de kernels personalizados: sirve como referencia para comprobar el efecto del kernel GELU del Hub frente a `torch.nn.functional.gelu` en forward y backprop.
- Backbones para clasificación de noticias en inglés como línea base: sus 0,9464 de accuracy en test sirven de punto de partida cuando se busca una arquitectura BERT-base en contexto corto con licencia Apache 2.0.
- Aplicaciones de etiquetado de titulares o sumarios breves en inglés (hasta 128 tokens) en entornos con recursos muy limitados, siempre que se tolere la variación de una única semilla.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| fancyzhx/ag_news | test | Accuracy | 0.9464 |
| fancyzhx/ag_news | test | Macro F1 | 0.9464 |

Ambas métricas provienen del `model-index` de la model card. No se han publicado en la información disponible resultados adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: entre 0,5 y 1 GB en fp32 para pesos e inferencia; menos de 0,5 GB en fp16/bf16. El repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU consumer o de datacenter con soporte CUDA. El propio autor entrenó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, tarjetas de portátil recientes) y también se puede ejecutar en CPU con latencias bajas por ejemplo aislado.
- Opciones de despliegue: `transformers` (pipeline de clasificación de texto), `text-embeddings-inference` (el repo está marcado como compatible), portar los pesos a `onnxruntime` o `llama.cpp`/`Ollama` (no se ofrecen pesos GGUF en el repo).
- Rendimiento: no hay datos de latencia o throughput publicados. El entrenamiento completo (2 épocas, AG News train con truncado a 128) requirió 3,6 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_13-ag_news | 109,5 M | 128 | accuracy 0.9464 (test), autor | Apache 2.0 | Hugging Face |
| google/multiberts-seed_13 (base sin afinado) | 109,5 M | 512 en BERT original | sin métrica de AG News | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (k ≠ 13) | 109,5 M | 128 | no disponible en esta ficha | Apache 2.0 | grupo `finetunes` en Hugging Face |
| BERT-base fine-tuned en AG News (otras iniciativas) | 109,5 M | 512 | no disponible | variable | no disponible |

No se dispone en la información proporcionada de valores numéricos de modelos comparables fuera de la serie. La serie de 20 ejecuciones de `finetunes` es el único punto de comparación documentado por el autor.

## Limitaciones y advertencias

- Modelo de una sola semilla: por diseño no debe interpretarse como "el mejor" de la serie; los resultados cambian con la semilla de preentrenamiento y de ajuste fino.
- Solo inglés; el tokenizador y el preentrenamiento de MultiBERTs no cubren castellano.
- Contexto de 128 tokens: los textos más largos de AG News se truncan, lo que puede omitir información relevante en aplicaciones reales.
- Clasificación cerrada en 4 clases de noticias; no generaliza a cualquier taxonomía.
- Riesgo de alucinación no aplica a un clasificador, pero sí existe el riesgo de asignar una etiqueta errónea en dominios distintos del entrenamiento, especialmente en clases ambiguas (negocios/tecnología).
- Sesgos: AG News es un corpus de titulares y sumarios de medios anglófonos; el modelo hereda los sesgos de vocabulario y cobertura de esos medios.
- Reproducibilidad sensible al entorno: la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software; con `USE_HUB_KERNELS=0` o sin el kernel `kernels-community/activation` los números varían ligeramente.
- El consumo de 0 descargas y 0 likes en el momento de la consulta sugiere un modelo orientado a investigación y no a producción; conviene no basar sistemas críticos en él sin una evaluación propia.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_13-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_13
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo.
