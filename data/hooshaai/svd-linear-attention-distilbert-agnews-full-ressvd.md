# Hooshaai/svd-linear-attention-distilbert-agnews-full-ressvd

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-ressvd` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased` (6 capas Transformer, 12 cabezas, dimensión oculta 768) al que se ha aplicado una factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención lineal (Q, K, V, O) mediante un motor propio denominado `ressvd`. El autor, Hooshaai, lo publica como ejemplo de compresión post-entrenamiento con rango adaptativo y asignación simétrica de valores singulares (raíz de sigma) para mantener estabilidad numérica en FP16.

El modelo está orientado a clasificación de secuencias en inglés y se presenta como validado en GLUE, aunque la propia model card deja la mayoría de métricas como "N/A". Es relevante como referencia metodológica de compresión estructurada de transformers pequeños, no como un modelo de propósito general: no genera texto, no soporta tool calling y su licencia MIT permite uso comercial sin restricciones.

El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar materializados o que el artefacto es mínimo; conviene verificar la integridad de los ficheros antes de integrarlo en cualquier pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (Transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 antes de la factorización; después: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible (se menciona estabilidad FP16, sin detallar esquemas de cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`), cargado vía `torch.load`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La base es DistilBERT, un encoder Transformer de 6 capas y 768 dimensiones ocultas obtenido por destilación de BERT-base. Sobre esa base, el autor aplica una etapa de compresión post-entrenamiento con el motor `ressvd`: las matrices de proyección de la atención lineal (Q, K, V y O) se descomponen mediante SVD y se truncan a un rango adaptativo, con una asignación simétrica de los valores singulares (raíz cuadrada de sigma) para preservar la condición numérica en FP16 sin perder rango de representación.

La model card indica que el checkpoint está "benchmarked on GLUE" y etiquetado con el dataset `glue`, pero no especifica el número de tokens de entrenamiento, la composición del corpus, ni si hubo ajuste fino supervisado, RLHF o DPO. Tampoco se documenta el procedimiento de calibración del rango adaptativo ni el impacto real de la factorización sobre la accuracy, ya que la tabla de métricas deja Accuracy, F1, parámetros posteriores, VRAM pico y throughput como "N/A". La única cifra concreta es el ratio de compresión declarado, 1,00x, que sugiere que en esta versión concreta no se ha reducido el número de parámetros respecto al modelo denso.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`), con etiquetas de salida definidas por el checkpoint ajustado.
- Extracción de representaciones mediante el encoder DistilBERT subyacente.
- No soporta generación de texto: es un modelo encoder-only.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés, según el campo `language: en`.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face, según los tags del repositorio.

## Casos de uso

- Clasificación de titulares y noticias (AGNews): el nombre del checkpoint sugiere ajuste sobre el corpus AGNews de 4 categorías; puede usarse para enrutar contenidos informativos en un pipeline de agregación.
- Moderación de comentarios en inglés: clasificación binaria o multiclase de toxicidad si se reajusta la cabeza de clasificación sobre el encoder factorizado.
- Análisis de sentimiento en reseñas: el modelo base DistilBERT es adecuado para tareas de sentimiento en inglés con secuencias de hasta 512 tokens.
- Enrutamiento de tickets de soporte: clasificación de consultas entrantes por categoría antes de asignarlas a un agente humano o a un flujo automatizado.
- Filtrado previo en pipelines de búsqueda: puntuación de relevancia o categoría de documentos para reducir el conjunto candidato antes de un reranker más costoso.
- Evaluación de técnicas de compresión: uso como referencia reproducible para medir el efecto de la factorización SVD sobre la accuracy en tareas GLUE, comparando contra el DistilBERT denso.
- Despliegue en entornos con recursos limitados: al ser un encoder de 66,9 M de parámetros, cabe en CPU y en GPUs de gama baja para inferencia por lotes.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero todos los valores medidos están marcados como "N/A". Los únicos datos de referencia son los del baseline denso:

| Metrica | Valor medido | Baseline denso | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobreconsumo minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la información disponible. Los valores de baseline (~82 % de accuracy y ~0,819 de F1) corresponden al modelo denso, no al checkpoint factorizado, y no se indica sobre qué tarea GLUE se midieron.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso reporta 420,0 MB de VRAM pico; el checkpoint factorizado no declara cifra propia.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para un encoder de 66,9 M de parámetros en FP32; en FP16 basta con menos de 500 MB.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series 20/30/40 de gama baja), GTX 1650 o superiores, y también en CPU.
- Opciones de despliegue: `transformers` (carga vía `AutoModelForSequenceClassification` con `weights.pt` descargado con `hf_hub_download`), Text Embeddings Inference y endpoints de Hugging Face según los tags. No se indica soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card marca el throughput como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-ressvd | 66,9 M (antes de factorizar) | No disponible | Accuracy y F1 del checkpoint factorizado: N/A | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | GLUE ~82 % accuracy (baseline citado) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | GLUE superior a DistilBERT en varias tareas | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | GLUE ~86-88 % en tareas estándar | MIT | Hugging Face |

La comparativa se basa en datos públicos de los modelos base; el checkpoint factorizado no publica métricas propias que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- La model card no reporta accuracy ni F1 del modelo factorizado; no hay evidencia cuantitativa de que la compresión SVD preserve el rendimiento del baseline.
- El ratio de compresión declarado es 1,00x, lo que indica que esta versión concreta no reduce parámetros respecto al modelo denso; el beneficio de la factorización no está demostrado en los datos publicados.
- Solo soporta inglés; no hay capacidades multilingües.
- Es un modelo encoder-only: no genera texto, no razona de forma multi-paso y no soporta agentes ni tool calling.
- El tamaño del repositorio es 0,0 GB, lo que puede indicar que los pesos no están incluidos o que el artefacto está incompleto; verificar antes de usar en producción.
- El checkpoint se carga con `torch.load`, lo que implica riesgo de ejecución de código arbitrario si el fichero no es de confianza; se recomienda `weights_only=True` cuando sea compatible.
- El dataset declarado es `glue`, pero el nombre del modelo menciona AGNews; la correspondencia entre tarea de ajuste y métricas no está documentada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios fuera de la distribución de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base DistilBERT tiene licencia Apache 2.0; conviene revisar la compatibilidad de obligaciones de atribución.
- No se documentan sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-ressvd
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita referenciada en la model card: "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026 (sin enlace directo disponible)
