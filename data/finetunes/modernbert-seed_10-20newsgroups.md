# finetunes/modernbert-seed_10-20newsgroups

## Resumen

modernbert-seed_10-20newsgroups es un ajuste fino (fine-tuning) del modelo base answerdotai/ModernBERT-base para clasificación de texto en 20 clases sobre el conjunto de datos SetFit/20_newsgroups. Lo publica el usuario finetunes y forma parte de una serie de 20 ejecuciones con idénticos datos, hiperparámetros y modelo base, que solo difieren en la semilla de ajuste (en este caso, seed 10). Su propósito no es tanto maximizar el rendimiento en la tarea como servir de material reproducible para estudiar la variación entre semillas.

El modelo hereda la arquitectura ModernBERT de answerdotai, un transformer encoder con 149,6 millones de parámetros y ventana de 8192 tokens en su versión base. En este ajuste, sin embargo, las secuencias se truncan a 512 tokens durante el entrenamiento. Con un tamaño de repositorio de 0,6 GB, licencia Apache 2.0 y pesos en safetensors, es un modelo ligero y fácilmente desplegable para tareas de clasificación de textos en inglés.

Su relevancia radica en el enfoque de reproducibilidad: además de los pesos, el repositorio publica los logits y las embeddings de la capa lineal final para todo el split de test, junto con el código de entrenamiento y las versiones exactas de las dependencias. Esto permite analizar la estabilidad del proceso de ajuste y comparar resultados entre ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) |
| Parametros totales | 149.620.244 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en el modelo base; 512 tokens usados durante el ajuste (truncado) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors; cuantizaciones no官方es, no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8), un transformer encoder moderno con 149,6 millones de parámetros. Sobre él se añade una cabeza de clasificación lineal de 20 salidas. El ajuste se realizó sobre el split train del dataset SetFit/20_newsgroups (commit f1b91292074e7cfb69be58b642d583ec262f30ed) y se evaluó sobre el split test.

Hiperparámetros de entrenamiento: max_length 512 con truncado, 4 épocas, batch de 8 con 2 pasos de acumulación, optimizador AdamW con learning rate 5e-05, weight decay 0.01, planificador lineal con 6% de warmup y precisión bf16. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento duró 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fue 10, controlando la inicialización de la cabeza clasificadora, el dropout y el orden de los datos. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y pila de software.

## Capacidades

- Clasificación de texto en 20 categorías del conjunto 20newsgroups (temas de noticias y grupos de discusión en inglés).
- Salida de logits y probabilidades por clase mediante la API estándar de transformers (pipeline de text-classification).
- Procesamiento de secuencias de hasta 512 tokens en la configuración ajustada.
- Capacidad de extracción de características intermedias: el repositorio incluye las embeddings de la capa lineal final para el split de test.
- Reproducibilidad experimental: logits completos del conjunto de test en orden del dataset, más código y lockfile de dependencias.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; es un modelo discriminativo de clasificación.

## Casos de uso

- Estudio de varianza entre semillas: comparar los resultados de este ajuste (seed 10) con los otros 19 runs de la serie para cuantificar cuánto varía la accuracy y el macro F1 en función únicamente de la semilla de inicialización y orden de datos.
- Análisis de sensibilidad de hiperparámetros: el código y el lockfile publicados permiten replicar exactamente el entrenamiento y cambiar una variable a la vez para aislar su efecto.
- Análisis de la calibración de logits: los archivos eval_logits.npy y eval_embeddings.npy permiten estudiar la separabilidad de las 20 clases en el espacio de la capa final y detectar clases confundidas.
- Clasificación de documentos temáticos en inglés: uso directo como clasificador de textos en 20 categorías con un pipeline de transformers sobre datos de noticias o foros.
- Línea base para comparativas: al ser un ajuste estándar documentado, sirve como referencia frente a otros clasificadores o modelos base más grandes en la misma tarea.
- Evaluación rápida de despliegue en producción: un modelo de 149,6 M de parámetros que se ajusta en menos de 4 minutos en una GPU consumer indica si la tarea merece un ajuste propio o requiere algo más grande.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados externamente):

| Metrica | Valor |
|---|---|
| Accuracy (test, SetFit/20_newsgroups) | 0,7286 |
| Macro F1 (test, SetFit/20_newsgroups) | 0,7187 |

La task es text-classification y el dataset es 20newsgroups (split test). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 y alrededor de 0,3-0,4 GB en bf16/fp16, dado el tamaño de 149,6 millones de parámetros.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre. Se probó el entrenamiento en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia cabe en GPUs mucho más modestas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con más de 1-2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3050, etc.); también funciona en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (el tag endpoints_compatible indica compatibilidad con endpoints), y en general cualquier librería que cargue safetensors con soporte de ModernBERT (versión de transformers 5.x o superior).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tiempo de entrenamiento de 3,7 minutos para 4 épocas en RTX 5070 Ti sugiere una capacidad de procesamiento elevada, pero no se han publicado cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_10-20newsgroups | 149,6 M | 512 tokens en ajuste (8192 en base) | Accuracy 0,7286 / Macro F1 0,7187 | Apache 2.0 | Hugging Face |
| Otros runs de la misma serie (seed distinta) | 149,6 M | 512 tokens en ajuste | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| SetFit/20_newsgroups con otros clasificadores | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados de modelos comparables alternativos en la información proporcionada; la serie de 20 runs del mismo autor es la referencia más directamente comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al tratarse de un ajuste sobre 20newsgroups (un corpus de noticias y foros de los años 90), puede reflejar sesgos temáticos y de registro propios de ese dataset.
- Riesgo de alucinación: no aplica en sentido generativo porque el modelo es clasificador; el riesgo es de error de clasificación, especialmente en clases con solapamiento temático.
- Limitaciones de contexto e idioma: el modelo solo se entrenó y evalúa en inglés; las secuencias se truncan a 512 tokens, por lo que documentos más largos pierden información.
- El rendimiento (macro F1 0,7187) indica que aún hay margen de mejora; no debe tomarse como un clasificador definitivo sin validación en el dominio de aplicación.
- Sin selección de modelo: se publica el estado tras la última época, no el mejor checkpoint. Los resultados están sujetos a la varianza de la semilla 10.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU y pila de software (RTX 5070 Ti, CUDA 13.2, Python 3.13.18, torch 2.16.0, transformers 5.27.1, etc.).
- El orden de filas de eval_logits.npy fue reordenado tras el entrenamiento para coincidir con el orden del dataset; el código original guardaba en orden del sampler por longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; únicamente exige conservar el aviso de licencia y atribución.
- Caveat para producción: modelo de investigación orientado a reproducibilidad y estudio de semillas, no un clasificador optimizado para producción; para uso real, considere ajustar o evaluar modelos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_10-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código de entrenamiento (en el propio repo): training/
- Commit del repo: a7a435d982a734732e9a7c268fb509f26012785d
- Commit del modelo base: 8949b909ec900327062f0ebf497f51aef5e6f0c8
- Commit del dataset: f1b91292074e7cfb69be58b642d583ec262f30ed
