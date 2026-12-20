# Hooshaai/svd-linear-attention-distilbert-sst2-aegis-hybrid-attention

## Resumen
`Hooshaai/svd-linear-attention-distilbert-sst2-aegis-hybrid-attention` es un checkpoint derivado de `distilbert/distilbert-base-uncased` afinado para clasificación de sentimiento en SST-2 y posteriormente comprimido mediante descomposición en valores singulares (SVD) y un módulo denominado `aegis_hybrid_attention`. Lo publica el usuario Hooshaai bajo licencia MIT y está pensado como demostración de técnicas de compresión de modelos (factorización de capas de atención) manteniendo la precisión en una tarea concreta de clasificación de texto.

El modelo reduce el número de parámetros de 66 955 010 a 59 062 802 (un 11,79 % de compresión, ratio 1,1336x) aplicando factorización SVD en 6 capas, sin reducción reportada de FLOPs (0,0 %). El autor reporta una precisión del 88,07 % y un F1 de 0,8862 en la validación de SST-2, con estado de verificación "PASS".

Es relevante como ejemplo reproducible de un pipeline de compresión (SVD adaptativo, LoRA de recuperación, rank 128) aplicado a un transformer encoder pequeño, útil para investigadores que evalúan el equilibrio entre tamaño, latencia y precisión en modelos de clasificación desplegables en CPU o GPU de gama baja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con factorización SVD y módulo `aegis_hybrid_attention` |
| Parámetros totales | 59 062 802 (comprimido); 66 955 010 (original) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado/evaluado con `seq_len` = 128) |
| Tipos de cuantización | no disponible (checkpoint en fp16 durante la evaluación) |
| Idiomas soportados | no disponible (modelo base `distilbert-base-uncased`, orientado a inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible explícitamente; librería `transformers` (PyTorch) |

## Arquitectura y entrenamiento
El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y ~66,9 M de parámetros. Sobre ese checkpoint afinado en SST-2 se aplica un proceso de compresión basado en SVD con rank 128 (`direct_svd_rank`, `rank`), factorización adaptativa (`asvd_dynamic_rank` con umbral de energía 0,95 y error máximo 0,2) y recuperación mediante LoRA (rango 16, alpha 32, dropout 0,05) durante 200 pasos de fine-tuning de cabeza (`finetune_mode: head`) y 50 pasos de recuperación. Se factorizan 6 capas y no hay capas de fallback.

La configuración de benchmark indica entrenamiento en fp16, optimizador AdamW con learning rate 2e-4, batch size 16, weight decay 0,01, seed 42 y `max_steps` 1 en la evaluación. El módulo `aegis_hybrid_attention` actúa sobre las capas de atención factorizadas; la model card no detalla su formulación matemática interna ni si introduce atención lineal real o una aproximación híbrida. No se reporta número de tokens de entrenamiento ni composición del dataset más allá de SST-2 (GLUE).

## Capacidades
- Clasificación de sentimiento binaria (positivo/negativo) sobre textos en inglés, entrenada en SST-2.
- Generación de etiquetas con probabilidad asociada (pipeline `text-classification`).
- No soporta generación de texto libre, razonamiento multi-paso ni tool calling: es un encoder de clasificación.
- No dispone de modo "thinking", visión, audio ni capacidades multimodales.
- Capacidad multilingüe no disponible; el modelo base es uncased en inglés.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` según los tags del repositorio.

## Casos de uso
- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas (hasta ~128 tokens) en positivo o negativo con F1 ~0,886, adecuado para pipelines de moderación o agregación de opiniones a bajo coste.
- Filtrado de comentarios en foros y redes sociales: al ser un encoder de ~59 M de parámetros, puede ejecutarse en CPU con latencia baja para prefiltrar contenido antes de modelos más grandes.
- Enrutamiento de tickets de soporte: usar la polaridad detectada para priorizar quejas frente a consultas neutras o positivas en un sistema de triaje.
- Monitorización de marca en tiempo real: clasificar menciones en streaming con throughput reportado de ~46 645 tokens/s en la configuración de evaluación.
- Investigación en compresión de modelos: servir como checkpoint de referencia para comparar técnicas SVD, LoRA de recuperación y módulos híbridos de atención frente al DistilBERT original.
- Despliegue en entornos con recursos limitados: el pico de VRAM reportado (446,44 MB) permite inferencia en GPUs consumer de gama baja o incluso en CPU para lotes pequeños.
- Baseline en experimentos de destilación y pruning: al incluir la configuración completa de benchmark (rank, umbrales, hiperparámetros), facilita reproducir el pipeline y comparar variantes.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Accuracy (SST-2) | 88,07 % |
| F1 | 0,8862 |
| Precision | 0,8823 |
| Recall | 0,8801 |
| Validation loss | 0,3457 |
| Parámetros originales | 66 955 010 |
| Parámetros comprimidos | 59 062 802 |
| Ratio de compresión | 11,79 % (1,1336x) |
| Reducción de FLOPs | 0,0 % |
| Capas factorizadas | 6 |
| Capas de fallback | 0 |
| Pico de VRAM | 446,44 MB |
| Throughput de inferencia | 46 645,33 tokens/s |
| Estado de verificación | PASS (2026-09-23) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~446 MB en el pico reportado por el autor en fp16; en la práctica, un modelo de ~59 M de parámetros ocupa del orden de 120 MB en fp16 para los pesos, más activaciones y overhead.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, T4, A100 o H100, aunque estas últimas están sobredimensionadas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (según tags), y en general cualquier runtime compatible con modelos de clasificación de Hugging Face. No se menciona soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: el autor reporta 46 645,33 tokens/s en la configuración de evaluación; no se especifica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SVD + aegis_hybrid_attention) | 59,06 M | no disponible (seq_len 128 en eval) | 88,07 % | MIT | Hugging Face |
| distilbert-base-uncased (fine-tuned SST-2) | 66,96 M | 512 | ~87-91 % (según checkpoint) | Apache 2.0 | Hugging Face |
| bert-base-uncased (fine-tuned SST-2) | 110 M | 512 | ~92-93 % | Apache 2.0 | Hugging Face |
| RoBERTa-base (fine-tuned SST-2) | 125 M | 512 | ~94-95 % | MIT | Hugging Face |

Los valores de los modelos comparables son referencias habituales de la literatura y no provienen de la información proporcionada; deben verificarse antes de usarse en producción.

## Limitaciones y advertencias
- El modelo solo realiza clasificación binaria de sentimiento en inglés; no es un modelo generativo ni un asistente conversacional.
- La evaluación se realizó con `max_steps` = 1 y `seq_len` = 128; el rendimiento en secuencias más largas no está verificado.
- No se reporta número de tokens de entrenamiento ni detalles del dataset más allá de SST-2, lo que limita la reproducibilidad completa.
- La reducción de FLOPs es 0,0 %, por lo que la compresión se traduce en menos parámetros pero no necesariamente en menor coste computacional por token.
- El módulo `aegis_hybrid_attention` no está documentado en detalle en la model card; su comportamiento y estabilidad en dominios distintos de SST-2 son inciertos.
- Riesgo de alucinación no aplicable en sentido estricto (es clasificación), pero sí riesgo de etiquetas erróneas en dominios fuera de distribución o en textos con sarcasmo, negaciones complejas o jerga.
- Sesgos heredados del modelo base `distilbert-base-uncased` y de SST-2 (reseñas de cine en inglés); no se han auditado sesgos demográficos ni de dominio.
- Licencia MIT permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que conviene revisar.
- El repositorio tiene 3 descargas y 0 likes; no hay evidencia de uso en producción ni validación independiente más allá del estado "PASS" reportado por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-aegis-hybrid-attention
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/glue
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
