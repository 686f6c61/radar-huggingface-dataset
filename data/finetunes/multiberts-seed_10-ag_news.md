# finetunes/multiberts-seed_10-ag_news

## Resumen

`finetunes/multiberts-seed_10-ag_news` es un modelo BERT pequeño (unos 109,5 millones de parámetros) afinado para clasificación de texto en cuatro categorías sobre el conjunto de datos `fancyzhx/ag_news`. Lo publica el usuario `finetunes` y parte de `google/multiberts-seed_10`, un checkpoints perteneciente a la familia MultiBERTs de Google Research, diseñada para estudiar la variabilidad derivada de la semilla de preentrenamiento.

El modelo forma parte de una serie de 20 ejecuciones sobre la misma tarea: la ejecución `k` emplea la semilla de preentrenamiento `k` de MultiBERTs y también la semilla `k` de ajuste fino, de modo que las diferencias entre ejecuciones reflejan ambas fuentes de aleatoriedad. Además de los pesos, el repositorio publica los logits (`eval_logits.npy`) y las representaciones de la capa lineal final (`eval_embeddings.npy`) para cada ejemplo del split de test en orden de conjunto de datos.

Su interés es fundamentalmente metodológico: sirve como punto de referencia reproducible para medir la varianza entre semillas en clasificación de texto, con un pipeline de entrenamiento documentado, versiones de paquetes fijadas y métricas de test de 0,9455 de exactitud y 0,9456 de F1 macro. No está pensado como un modelo de propósito general ni como un asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), clase `bert` de Transformers |
| Parámetros totales | 109.485.316 |
| Parámetros activos | no procede (no es MoE) |
| Longitud de contexto | 128 tokens durante el entrenamiento (secuencias truncadas); la arquitectura BERT base admite hasta 512 posiciones |
| Tipos de cuantización | no disponible de forma explícita; los pesos se publican en safetensors y admiten cuantización estándar a fp16/int8 en herramientas habituales |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |
| Pipeline | text-classification |
| Librería | transformers |
| Dataset de entrenamiento | `fancyzhx/ag_news`, split `train`, evaluación en `test` |
| Modelo base | `google/multiberts-seed_10` (revisión `2eb55a01...`) |
| Semillas | preentrenamiento 10, ajuste fino 10 |

## Arquitectura y entrenamiento

El modelo es un BERT estándar de 12 capas y 109,5 millones de parámetros, inicializado desde `google/multiberts-seed_10`, una de las réplicas preentrenadas de la familia MultiBERTs que difieren únicamente en la semilla de preentrenamiento. Sobre ese encoder se añade una cabeza de clasificación lineal con cuatro salidas, correspondientes a las categorías de `ag_news` (World, Sports, Business, Sci/Tech).

El ajuste fino se realizó durante 2 épocas con `max_length` de 128 tokens (truncando textos más largos), batch de 32 sin acumulación, optimizador AdamW con tasa de aprendizaje 2e-5, `weight_decay` de 0,01, planificación lineal con un 6 % de warmup y precisión `bf16`. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Las semillas controlan la inicialización de la cabeza clasificadora, el dropout y el orden de los datos (semilla 10 en ambos casos). Se habilitaron algoritmos deterministas, si bien la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software; el autor advierte además de que `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb...`), cuyo gradiente en float32 difiere del de PyTorch hasta aproximadamente 1e-6, por lo que desactivar los kernels del Hub (`USE_HUB_KERNELS=0`) introduce pequeñas diferencias numéricas.

## Capacidades

- Clasificación de texto en inglés en cuatro clases temáticas (World, Sports, Business, Sci/Tech) según el etiquetado de `ag_news`.
- Extracción de representaciones: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test, útil para análisis de separabilidad de clases.
- Evaluación reproducible: logits completos del split de test (`eval_logits.npy`) en orden de conjunto de datos, con exactitud coincidente con `metrics.json`.
- Inferencia mediante `pipeline("text-classification", ...)` de Transformers.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, según las etiquetas del Hub.
- No soporta tool calling, agentes, generación de texto, razonamiento multi-paso ni multimodalidad: es un encoder de clasificación.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo es una de 20 ejecuciones (semilla `k` en preentrenamiento y ajuste fino) sobre la misma tarea, lo que permite medir la desviación típica de la exactitud y del F1 macro atribuible a la aleatoriedad del preentrenamiento y del ajuste fino.
- Reproducción de experimentos: el repositorio documenta versiones exactas de paquetes (`transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0), commits del modelo base y del dataset, y el código completo en `training/`, lo que facilita replicar el resultado bit a bit en el mismo stack.
- Análisis de calibración y errores: al publicar los logits de todo el split de test en orden de dataset, se pueden calcular curvas de confianza, matrices de confusión y umbrales de decisión sin volver a ejecutar el modelo.
- Clasificación de titulares y noticias breves en inglés: con 0,9455 de exactitud en `ag_news`, es adecuado para categorizar titulares de hasta 128 tokens en un pipeline de ingesta de noticias o agregadores RSS.
- Procesamiento por lotes en entornos con recursos limitados: con 109,5 millones de parámetros y 0,4 GB de pesos, se puede servir en CPU o en una única GPU de consumo con latencia de milisegundos por lote.
- Aprendizaje por transferencia como línea base: sirve como punto de partida para otras tareas de clasificación de texto en inglés, o como referencia frente a la que comparar modelos más grandes en tareas de 4 clases.
- Investigación sobre representaciones: las embeddings de la última capa permiten estudiar la geometría del espacio latente por clase y comparar entre réplicas de MultiBERTs.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Dataset | Split | Exactitud | F1 macro |
|---|---|---|---|---|
| multiberts-seed_10-ag_news | fancyzhx/ag_news | test | 0,9455 | 0,9456 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 y 1 GB en fp32 para los pesos (109,5 millones de parámetros), y del orden de 0,25-0,5 GB en fp16/bf16; el consumo real depende del tamaño de lote y de la longitud de secuencia (máximo 128 tokens en el ajuste fino).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se entrenó en una NVIDIA GeForce RTX 5070 Ti en 3,6 minutos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles del Hub, y exportación a ONNX o cuantización con herramientas estándar; no se documenta soporte específico de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento de 2 épocas sobre `ag_news` (120.000 ejemplos de entrenamiento) en 3,6 minutos en una RTX 5070 Ti implica un throughput de entrenamiento del orden de miles de ejemplos por segundo, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_10-ag_news | 109,5 M | 128 (entrenamiento) / 512 (arquitectura) | 0,9455 | Apache 2.0 | Hugging Face |
| Otras réplicas `multiberts-seed_k-ag_news` (k = 0..19) | 109,5 M | igual | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_10` (sin ajuste) | 109,5 M | 512 | no aplica (encoder sin cabeza) | Apache 2.0 | Hugging Face |
| BERT base sin ajustar (`bert-base-uncased`) | 110 M | 512 | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de otros modelos ajustados específicamente sobre `ag_news` para una comparación cuantitativa directa.

## Limitaciones y advertencias

- Sesgos: al estar entrenado solo con titulares y textos breves de `ag_news`, el modelo hereda los sesgos del corpus y de su etiquetado temático; no se han realizado evaluaciones de sesgo.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas confiadas en textos fuera de dominio o en titulares ambiguos; la exactitud de 0,9455 implica aproximadamente un 5,5 % de errores en test.
- Limitación de contexto: el ajuste fino truncó las entradas a 128 tokens, por lo que los documentos largos pierden información más allá de ese límite.
- Idioma: solo inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software; el uso de kernels del Hub para GELU introduce diferencias de gradiente de hasta 1e-6 en float32.
- Orden de los archivos de evaluación: `eval_logits.npy` se reordenó al orden del split de test tras el entrenamiento invirtiendo un `LengthGroupedSampler` con semilla; versiones posteriores del código guardan directamente en orden de dataset.
- Proceso de publicación: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y las métricas del model-index están marcadas como no verificadas (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_10-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_10
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: incluido en el directorio `training/` del repositorio del modelo
- No se han encontrado en la búsqueda web papers, blogs ni demos adicionales asociados a este modelo.
