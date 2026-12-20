# Hooshaai/svd-linear-attention-distilbert-sst2-flash-attention3-fp8

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-sst2-flash-attention3-fp8` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, afinado sobre el conjunto SST-2 (análisis de sentimiento binario) y publicado por el usuario Hooshaai. Su particularidad no es arquitectónica sino metodológica: forma parte de una línea de trabajo de compresión de modelos mediante descomposición en valores singulares (SVD), atención lineal y cuantización FP8 con FlashAttention 3, orientada a reducir el coste computacional de la inferencia.

El modelo declara una accuracy del 90,60 % y un F1 de 0,9091 sobre la validación de SST-2, con un estado de verificación "PASS" fechado el 23 de septiembre de 2026. Sin embargo, el perfil de eficiencia publicado indica una tasa de compresión de 1,0x (0,0 % de reducción de parámetros y 0,0 % de reducción de FLOPs), con 67.544.834 parámetros comprimidos frente a los 66.955.010 originales: el checkpoint resultante es ligeramente mayor que el modelo base, por lo que la mejora de eficiencia no se materializa en esta configuración concreta.

Es relevante ahora como artefacto de investigación reproducible: documenta de forma exhaustiva la configuración de un pipeline de compresión (rango SVD 256, LoRA r=32, cuantización FP8, atención lineal) sobre un clasificador pequeño, y sirve como referencia para quienes experimentan con técnicas de compresión de transformers. No obstante, su adopción en producción es cuestionable dado que no aporta reducción de tamaño ni de cómputo frente al DistilBERT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), con módulos de atención lineal y SVD factorizado |
| Parametros totales | 67.544.834 (comprimidos); 66.955.010 (originales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (según la configuración de evaluación `seq_len: 128`); límite nativo de DistilBERT: 512 tokens |
| Tipos de cuantizacion | FP8 (según el sufijo `fp8` del checkpoint); precisión de evaluación FP16 |
| Idiomas soportados | No disponible (el modelo base es `distilbert-base-uncased`, entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente; el repo usa la librería `transformers` (pesos PyTorch/safetensors presumiblemente) |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas y 66,9 millones de parámetros obtenido por destilación de BERT-base. Sobre esa base, el pipeline aplica descomposición SVD con rango 256 (`rank: 256`, `direct_svd_rank: 128`), atención lineal y cuantización FP8 con FlashAttention 3. La configuración registrada indica que se factorizaron 6 capas (`Factorized Layers: 6`) sin capas de respaldo (`Fallback Layers: 0`), y que el error medio de reconstrucción es `None`, es decir, no se reporta.

El entrenamiento posterior al proceso de compresión consistió en un ajuste de la cabeza de clasificación (`finetune_mode: "head"`) durante 200 pasos, con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`) sobre los módulos `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`, optimizador AdamW con learning rate 5e-5, weight decay 0,01, batch size 16, precisión FP16 y semilla 42. No se aplicó destilación KL (`kl_distill: false`). La configuración incluye un gran número de hiperparámetros de métodos de compresión alternativos (ASVD, ADMM, ARMOR, ASTRO, CoOpQ, CUR, entre otros) que no parece que se activaran en esta ejecución concreta, dado que la tasa de compresión resultante es nula.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) sobre el dataset SST-2.
- Inferencia de sentimiento positivo/negativo en frases cortas en inglés, con una ventana de evaluación de 128 tokens.
- Compatible con el pipeline `text-classification` de `transformers`.
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente ni visión: es un encoder clasificador.
- Capacidades multilingües: no disponibles; el modelo base es `uncased` en inglés.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o comentarios de usuarios en inglés: el modelo clasifica frases cortas con una accuracy reportada del 90,60 % sobre SST-2, adecuado para pipelines de moderación o monitorización de opiniones donde se procesan grandes volúmenes de texto breve.
- Clasificación de tickets de soporte por tono: al ser un encoder de 67 millones de parámetros con throughput declarado de 222.824 tokens/segundo, puede procesar lotes masivos de mensajes de clientes en un servidor modesto para enrutar consultas positivas, neutras o negativas.
- Filtrado previo en pipelines de datos: como clasificador rápido, puede etiquetar corpus de entrenamiento o validación antes de pasarlos a modelos generativos más costosos.
- Investigación en compresión de modelos: el checkpoint documenta una configuración reproducible de SVD + atención lineal + FP8 sobre DistilBERT, útil como referencia para comparar métodos de compresión (aunque en esta ejecución la compresión sea nula).
- Benchmark de eficiencia de FlashAttention 3 en FP8: el perfil de VRAM pico (425,1 MB) y throughput (222.824 tokens/s) sirve como punto de medida para evaluar kernels de atención en GPUs modernas.
- Integración en servicios de inferencia ligeros: con 425 MB de VRAM pico y compatibilidad con `text-embeddings-inference`, puede desplegarse en contenedores pequeños para tareas de clasificación en tiempo real.
- Evaluación comparativa de DistilBERT frente a variantes comprimidas: útil en estudios académicos sobre el impacto de la factorización SVD en la precisión de clasificadores pequeños.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 90,60 % |
| F1 (SST-2) | 0,9091 |
| Precision (SST-2) | 0,9065 |
| Recall (SST-2) | 0,9056 |
| Validation loss | 0,2825 |
| VRAM pico | 425,1 MB |
| Throughput de inferencia | 222.824,19 tokens/s |
| Tasa de compresión | 1,0x (0,0 %) |
| Reducción de FLOPs | 0,0 % |
| Error medio de reconstrucción | No disponible (`None`) |
| Estado de verificación | PASS (23-09-2026) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable dado que se trata de un clasificador de sentimiento y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: 425,1 MB en pico según la medición del autor, con precisión FP16 y secuencia de 128 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con suficiente memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (incluso GTX 1650 o RTX 3050).
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI) según las etiquetas del repo, y presumiblemente ONNX o TorchScript mediante exportación estándar; no se documenta soporte explícito de vLLM, llama.cpp ni Ollama (son herramientas orientadas a modelos generativos).
- Latencia y throughput: 222.824,19 tokens/segundo medidos por el autor en la configuración de evaluación; la latencia por petición no se reporta, pero con un encoder de 67M de parámetros y secuencias de 128 tokens es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-flash-attention3-fp8 | 67,5 M | 128 (evaluación) / 512 (nativo) | 90,60 % | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | ~91,3 % (referencia pública) | Apache 2.0 | Hugging Face |
| bert-base-uncased finetuned en SST-2 | ~110 M | 512 | ~93 % (referencia pública) | Apache 2.0 | Hugging Face |
| roberta-base finetuned en SST-2 | ~125 M | 512 | ~94-95 % (referencia pública) | MIT | Hugging Face |

Los valores de referencia de los modelos comparables son aproximados y provienen del conocimiento público de la comunidad, no de la información proporcionada en esta ficha. El modelo de Hooshaai ofrece una accuracy ligeramente inferior al DistilBERT estándar afinado en SST-2, con un tamaño de parámetros prácticamente idéntico, lo que sugiere que la factorización SVD y la atención lineal no aportan ventajas medibles en este checkpoint concreto.

## Limitaciones y advertencias

- La tasa de compresión es 1,0x y la reducción de FLOPs es 0,0 %: el modelo no es más pequeño ni más rápido que el DistilBERT base, por lo que el beneficio de las técnicas aplicadas (SVD, atención lineal, FP8) no se refleja en el artefacto publicado.
- El número de parámetros comprimidos (67.544.834) es mayor que el original (66.955.010), lo que indica que los módulos añadidos (LoRA, capas factorizadas) incrementan el tamaño en lugar de reducirlo.
- No se reporta error medio de reconstrucción (`None`), lo que impide evaluar la fidelidad de la factorización SVD.
- El modelo está entrenado y evaluado únicamente en inglés y sobre un dataset de sentimiento binario (SST-2); no debe esperarse un rendimiento fiable en otros idiomas ni en tareas distintas de la clasificación de sentimiento.
- La ventana de evaluación es de 128 tokens, inferior al límite nativo de 512 de DistilBERT; textos más largos requerirán truncamiento o ajuste.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de reseñas de cine (SST-2), especialmente con sarcasmo, negaciones complejas o jerga.
- Aunque la licencia es MIT (permisiva para uso comercial), el modelo base `distilbert-base-uncased` tiene licencia Apache 2.0, que debe respetarse en la redistribución.
- El repositorio tiene 0,0 GB de tamaño declarado y 1 descarga, lo que sugiere que los pesos podrían no estar completamente subidos o que el artefacto es de muy reciente creación; conviene verificar la integridad antes de usarlo en producción.
- La configuración de evaluación incluye numerosos hiperparámetros de métodos de compresión que no parecen haberse aplicado; la reproducibilidad de los resultados declarados no está garantizada sin el código del framework (`D:\SVD_Project\...`), que no se enlaza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-flash-attention3-fp8
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/glue (configuración sst2)
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
