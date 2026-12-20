# Hooshaai/svd-linear-attention-distilbert-sst2-compressed-attention-layer

## Resumen

El repositorio `Hooshaai/svd-linear-attention-distilbert-sst2-compressed-attention-layer` aloja un checkpoint comprimido de un modelo DistilBERT afinado para clasificación de sentimiento en SST-2, obtenido mediante descomposición en valores singulares (SVD) y sustitución por un módulo de atención lineal comprimido (`compressed_attention_layer`). Lo publica el usuario Hooshaai y se distribuye bajo licencia MIT, compatible con el modelo base `distilbert/distilbert-base-uncased`.

El objetivo del artefacto es experimental: validar una técnica de compresión de capas de atención sobre un transformer encoder pequeño, midiendo el impacto en métricas de clasificación y en el recuento de parámetros. La compresión reduce los parámetros de 66 955 010 a 60 322 562 (un 9,91 %), manteniendo una precisión de 89,33 % y un F1 de 0,8986 en la validación de SST-2.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino una prueba de concepto de eficiencia para arquitecturas encoder. Resulta útil para investigadores que evalúen técnicas de factorización SVD y atención lineal, no para despliegues de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), con módulo `compressed_attention_layer` |
| Parametros totales | 60 322 562 (comprimido); 66 955 010 (original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (configuración de entrenamiento con `seq_len` = 128) |
| Tipos de cuantizacion | No disponible (entrenamiento/evaluación en fp16) |
| Idiomas soportados | No disponible (modelo base `distilbert-base-uncased`, orientado a inglés) |
| Licencia | MIT |
| Formato de pesos | Pesos de `transformers` (formato del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased` y aplica una compresión basada en SVD sobre las capas de atención, sustituyéndolas por un módulo de atención lineal comprimido. Según la model card, el perfil de compresión reporta una tasa de compresión de 1,1099x, un ratio de compresión del 9,91 %, 0 capas factorizadas y 0 capas de respaldo (*fallback*), con una reducción de FLOPs del 0,0 %. El error de reconstrucción medio figura como `None`.

La evaluación se realizó sobre el dataset SST-2 (GLUE) con un ajuste fino de la cabeza de clasificación (`finetune_mode: head`, 200 pasos), `rank` 256, `lora_rank` 32, `batch_size` 16, `learning_rate` 0,0002, optimizador AdamW y precisión fp16. La configuración incluye numerosos hiperparámetros de métodos de compresión alternativos (ASVD, ADMM, ARMOR, ASTRO, etc.) que no parecen haberse aplicado en esta ejecución concreta. No se documenta el número de tokens de entrenamiento ni si hubo destilación por KL (el flag `kl_distill` está a `false`).

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) sobre reseñas en inglés.
- Inferencia de embeddings de texto mediante el encoder DistilBERT.
- Compatible con la librería `transformers` y con `text-embeddings-inference`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de pensamiento.
- Multilingüismo: no disponible; el modelo base es uncased en inglés.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo asigna polaridad positiva o negativa a textos cortos en inglés con una precisión de validación del 89,33 %, adecuado para pipelines de moderación o análisis de opiniones.
- Filtrado de comentarios en foros y redes: permite etiquetar grandes volúmenes de mensajes con un throughput reportado de 141 303,8 tokens/s y un pico de VRAM de 508,58 MB.
- Enrutamiento de tickets de soporte: usar la polaridad como señal auxiliar para priorizar quejas frente a consultas neutras o positivas.
- Investigación en compresión de modelos: sirve como referencia reproducible para comparar técnicas de SVD y atención lineal frente al DistilBERT original.
- Evaluación de eficiencia en entornos con recursos limitados: el checkpoint cabe en GPU de consumo y permite medir el compromiso entre reducción de parámetros y precisión.
- Extracción de características para clasificadores posteriores: los embeddings del encoder pueden alimentar modelos de clustering o búsqueda semántica en dominios de reseñas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 89,33 % |
| F1 | 0,8986 |
| Precision | 0,8954 |
| Recall | 0,8927 |
| Validation loss | 0,3376 |
| Peak VRAM | 508,58 MB |
| Throughput de inferencia | 141 303,8 tokens/s |
| Parametros originales | 66 955 010 |
| Parametros comprimidos | 60 322 562 |
| Ratio de compresión | 9,91 % |
| Reducción de FLOPs | 0,0 % |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 508,58 MB en el pico reportado durante la evaluación en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers`, `text-embeddings-inference`; no se documenta compatibilidad con vLLM, llama.cpp u Ollama.
- Throughput reportado: 141 303,8 tokens/s en la configuración de benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DistilBERT comprimido) | 60,3 M | No disponible | Accuracy 89,33 % | MIT | Hugging Face |
| distilbert-base-uncased (base) | 66,9 M | 512 tokens (estándar) | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo realiza clasificación binaria de sentimiento; no es un LLM y no genera texto.
- El idioma de entrenamiento es inglés (`uncased`); el rendimiento en castellano no está documentado.
- La reducción de FLOPs es del 0,0 %, por lo que la ganancia de eficiencia se limita al recuento de parámetros y no a la velocidad de cómputo.
- El error de reconstrucción medio figura como `None`, lo que impide evaluar la fidelidad de la compresión.
- El repositorio tiene 1 descarga y 0 likes; no hay evidencia de uso en producción ni validación externa.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de sesgo heredado del corpus SST-2 y del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base DistilBERT (Apache 2.0) en despliegues derivados.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-compressed-attention-layer
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/glue
