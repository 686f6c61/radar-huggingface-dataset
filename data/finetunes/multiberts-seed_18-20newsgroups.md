# finetunes/multiberts-seed_18-20newsgroups

## Resumen

`finetunes/multiberts-seed_18-20newsgroups` es un modelo de clasificación de texto basado en BERT, obtenido al afinar el checkpoint `google/multiberts-seed_18` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorías de grupos de noticias. Lo desarrolla el usuario `finetunes` y forma parte de una serie de 20 ejecuciones del mismo experimento, en las que la semilla `k` controla tanto el preentrenamiento (MultiBERTs) como el afinado. Su propósito no es competir por el estado del arte, sino servir de material reproducible para estudiar la variación entre semillas.

El modelo tiene 109.497.620 parámetros y una ventana de contexto de 512 tokens durante el entrenamiento (con truncado). Se distribuye en formato safetensors con licencia Apache 2.0 y solo soporta inglés. Su relevancia es metodológica: publica los logits (`eval_logits.npy`) y las representaciones de la última capa lineal (`eval_embeddings.npy`) para cada ejemplo de test, lo que permite análisis de estabilidad, calibración y varianza entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura BERT estándar con cabeza de clasificación lineal para 20 clases. Parte del checkpoint `google/multiberts-seed_18` (commit `f35562c2b663933185a61a3c39d8f46d9a99a71c`), que es uno de los MultiBERTs preentrenados con semillas distintas para estudiar la varianza de entrenamiento. El afinado se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), usando `train` para entrenar y `test` para evaluar.

Hiperparámetros: `max_length` 512 con truncado, 4 épocas, batch 8 con 2 pasos de acumulación, AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6 % de warmup, precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento tardó 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) bajo Python 3.13.18, torch 2.16.0 y transformers 5.27.1.

La reproducibilidad se documenta con detalle: semilla de preentrenamiento 18 y semilla de afinado 18 (inicialización de la cabeza, dropout y orden de datos); commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`, versiones fijadas de dependencias y `uv.lock`. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y stack de software. Una advertencia técnica relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere de PyTorch hasta ~1e-6, y con `USE_HUB_KERNELS=0` el resultado varía ligeramente.

## Capacidades

- Clasificación de texto en 20 categorías de noticias (tarea `text-classification`).
- Generación de logits y representaciones de la última capa lineal para cada ejemplo de test (archivos `eval_logits.npy` y `eval_embeddings.npy` en float16).
- Inferencia mediante `transformers` `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference y con endpoints del Hub (tags `text-embeddings-inference`, `endpoints_compatible`).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no, únicamente inglés.

## Casos de uso

- Estudio de varianza entre semillas: ejecutar las 20 variantes de la serie y comparar predicciones, pérdidas o logits sobre el mismo split de test para cuantificar cuánto cambia el resultado según la semilla de preentrenamiento y de afinado.
- Análisis de calibración: los logits publicados permiten calcular curvas de fiabilidad, temperatura e incertidumbre sin volver a inferir el modelo.
- Extracción de características para clasificadores posteriores: `eval_embeddings.npy` y la representación [CLS] permiten entrenar cabezas ligeras o medir distancia entre clases.
- Validación de pipelines de entrenamiento reproducibles: el modelo y el código en `training/` sirven como referencia para verificar que un entorno (torch 2.16.0, transformers 5.27.1, CUDA 13.2) reproduce exactamente métricas (0,7086 de accuracy).
- Clasificación de documentos en inglés en prototipos internos: con 20 clases y 512 tokens de contexto, es adecuado para enrutado de textos largos truncados en un contexto de bajo coste.
- Benchmark de infraestructura: su tamaño reducido (repo de 0,4 GB, 109 M de parámetros) permite medir latencias de TEI o del servidor de inferencia en GPUs modestas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | SetFit/20_newsgroups, test | 0,7086 |
| Macro F1 | SetFit/20_newsgroups, test | 0,6952 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K y similares no son aplicables a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5–1 GB en fp16/bf16 y menos de 0,5 GB con cuantización dinámica int8 (estimación basada en 109 M de parámetros; no documentada por el autor).
- GPU de entrenamiento usada: NVIDIA GeForce RTX 5070 Ti, con 2,5 minutos de entrenamiento.
- Cabe en GPU de consumo: sí, holgadamente, en cualquier GPU con unos pocos GB de VRAM (por ejemplo GTX 1660, RTX 3060, RTX 4090), y también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers`, Text Embeddings Inference (tag explícito) y endpoints del Hub (tag `endpoints_compatible`). No se documenta conversión oficial a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy 20newsgroups (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_18-20newsgroups` | 109 M | 512 | 0,7086 (macro F1 0,6952) | Apache 2.0 | Hugging Face |
| Otros `finetunes/multiberts-seed_k-20newsgroups` | 109 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | misma serie del autor |
| `google/multiberts-seed_18` (base, sin afinar) | 109 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| BERT base estándar afinado sobre 20newsgroups | 109 M | 512 | no disponible | Apache 2.0 | múltiples checkpoints de terceros |

Los modelos comparables más directos son las otras ejecuciones de la misma serie de 20 semillas y el checkpoint base `google/multiberts-seed_18`; sus métricas en esta tarea no están en la información disponible.

## Limitaciones y advertencias

- Uso solo en inglés; cualquier texto en otro idioma se procesará sin garantías de calidad.
- Contexto limitado a 512 tokens con truncado: los documentos más largos pierden contenido por el final del texto.
- Riesgo de alucinación no aplicable como generador, pero existe riesgo de clasificación incorrecta: macro F1 de 0,6952 es moderado, lo que sugiere un rendimiento desequilibrado entre clases (accuracy 0,7086 superior en ~1,3 puntos).
- No hubo selección de modelo ni búsqueda de hiperparámetros, por lo que el checkpoint final no está optimizado para el máximo rendimiento.
- Reproducción bit a bit dependiente del hardware y del stack (misma GPU, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1) y del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Sesgos conocidos: no disponibles explícitamente; al proceder de datos de grupos de noticias, pueden heredarse sesgos de dominio y temática de los años 90.
- Licencia Apache 2.0: permite uso comercial y modificación, con atribución y conservación del aviso de licencia y de las modificaciones realizadas.
- Popularidad nula en el Hub (0 descargas, 0 likes en el momento de la captura): no ha habido revisión externa más allá del autor.
- Los archivos `eval_logits.npy` fueron reordenados para restablecer el orden del split de test; versiones posteriores del código los guardan ya en orden de dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_18-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_18
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: directorio `training/` en el repositorio del modelo (https://huggingface.co/finetunes/multiberts-seed_18-20newsgroups/tree/main/training)
