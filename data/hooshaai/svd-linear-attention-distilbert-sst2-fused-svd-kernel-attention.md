# Hooshaai/svd-linear-attention-distilbert-sst2-fused-svd-kernel-attention

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-sst2-fused-svd-kernel-attention` es un checkpoint de clasificación de sentimiento (text-classification) obtenido a partir de `distilbert/distilbert-base-uncased` y ajustado sobre el conjunto de datos SST-2 (GLUE). Lo desarrolla el usuario Hooshaai como parte de un framework experimental de compresión de modelos mediante descomposición en valores singulares (SVD) y atención lineal fusionada, identificado en el repositorio como módulo `fused_svd_kernel_attention`.

El interés del checkpoint es fundamentalmente metodológico: documenta un proceso de factorización y compresión de capas de atención de DistilBERT con una tasa de compresión del 7,05 % (de 66.955.010 a 62.236.418 parámetros) manteniendo una precisión del 89,91 % y un F1 de 0,9043 en SST-2. No es un modelo generativo ni un modelo de propósito general, sino un clasificador binario de frases en inglés con fines de validación de técnicas de compresión.

El repositorio tiene un tamaño de 0,1 GB, apenas 3 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de un artefacto de investigación de baja difusión y no de un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con capas de atención factorizadas mediante SVD y atención lineal fusionada (`fused_svd_kernel_attention`) |
| Parametros totales | 62.236.418 (comprimidos); 66.955.010 en el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `seq_len: 128`) |
| Tipos de cuantizacion | No disponible (el entrenamiento se realizó en fp16) |
| Idiomas soportados | No disponibles (el modelo base es `distilbert-base-uncased`, orientado a inglés) |
| Licencia | MIT |
| Formato de pesos | Pesos de `transformers` (safetensors/PyTorch); el repo ocupa 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un transformer encoder de 6 capas con 66,9 millones de parámetros y atención multi-cabeza estándar. Sobre esa base se aplica una factorización SVD de las matrices de atención en 6 capas (el campo `Factorized Layers: 6` y `Fallback Layers: 0` indica que todas las capas objetivo se factorizaron sin recurrir a la ruta de respaldo). El módulo resultante se denomina `fused_svd_kernel_attention` y combina la descomposición de bajo rango con una formulación de atención lineal, lo que en teoría reduce el coste cuadrático de la atención, aunque el propio informe declara una reducción de FLOPs del 0,0 % en la configuración evaluada.

El ajuste se realizó sobre SST-2 con los siguientes hiperparámetros relevantes: `rank: 256`, `max_steps: 1`, `finetune_steps: 200`, `finetune_mode: "head"`, LoRA con `lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`, optimizador AdamW con `learning_rate: 0.0002` y `weight_decay: 0.01`, `batch_size: 16`, `precision: "fp16"`, `seq_len: 128`, `seed: 42`. El pipeline de compresión incluye múltiples variantes configurables (ASVD dinámico con umbral de energía 0,95, AASVD, AdaSVD, ADMM con sparsity 0,5 y cuantización de 4 bits, ARMOR, ASTRO, CoOpQ, entre otras), aunque la configuración activa corresponde a `fused_svd_kernel_attention` con rango 256. No se especifica el número total de tokens de entrenamiento ni la composición del dataset más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre frases cortas.
- Inferencia de texto con `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad declarada con Text Embeddings Inference (`text-embeddings-inference`) y endpoints compatibles.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No hay evidencia de soporte de tool calling, function calling ni agentes multi-paso.
- Capacidad multilingüe no disponible; el modelo base es `uncased` en inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de productos: el modelo clasifica frases cortas en inglés con una precisión del 89,91 % y un F1 de 0,9043 en SST-2, adecuado para pipelines de moderación o análisis de opiniones a pequeña escala.
- Validación de técnicas de compresión: sirve como referencia reproducible para comparar métodos SVD, LoRA y cuantización sobre un mismo backbone y dataset, gracias a la configuración detallada incluida en la model card.
- Clasificación de comentarios en foros o redes: con 62,2 millones de parámetros y un pico de VRAM de 404,43 MB, puede desplegarse en entornos con recursos limitados para filtrar toxicidad o polaridad en tiempo casi real.
- Benchmark interno de eficiencia: la tasa de throughput reportada (268.580,21 tokens/s) permite usarlo como línea base en pruebas de latencia y memoria frente a DistilBERT sin comprimir.
- Investigación académica sobre atención lineal: el módulo `fused_svd_kernel_attention` es un caso de estudio para evaluar el impacto de la factorización SVD en la calidad de clasificación.
- Prototipado de pipelines de NLP con Hugging Face Endpoints: al ser compatible con `text-embeddings-inference` y endpoints, puede integrarse rápidamente en demos y pruebas de concepto.
- Detección de polaridad en encuestas o formularios: clasificación binaria de respuestas abiertas cortas en inglés con bajo coste de inferencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 89,91 % |
| F1 | 0,9043 |
| Precision | 0,9016 |
| Recall | 0,8984 |
| Validation Loss | 0,4939 |
| Verification Status | PASS |
| Fecha de evaluación | 2026-09-23 |
| Peak VRAM | 404,43 MB |
| Inference Throughput | 268.580,21 tokens/s |
| FLOPs Reduction | 0,0 % |
| Avg Reconstruction Error | No disponible (None) |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 404,43 MB en el pico medido durante la evaluación (fp16, batch 16, seq_len 128).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference, endpoints compatibles con Hugging Face; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador encoder).
- Latencia y throughput: 268.580,21 tokens/s reportados en la configuración de evaluación; la latencia por petición no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-fused-svd-kernel-attention | 62,2 M (comprimido) | No disponible | 89,91 % | MIT | Hugging Face (3 descargas) |
| distilbert/distilbert-base-uncased (base) | 66,9 M | 512 tokens | No disponible en la info | Apache 2.0 | Hugging Face (ampliamente usado) |
| Modelos DistilBERT fine-tuned en SST-2 (p. ej. variantes comunitarias) | ~66,9 M | 512 tokens | Típicamente ~91-92 % | Variable | Hugging Face |
| Modelos BERT-base fine-tuned en SST-2 | ~110 M | 512 tokens | Típicamente ~92-93 % | Apache 2.0 | Hugging Face |

Nota: los valores de accuracy de las alternativas son orientativos y no provienen de la información proporcionada; solo el dato del modelo principal (89,91 %) está verificado en la model card. El contexto de 512 tokens del modelo base es el estándar de DistilBERT, pero no se confirma explícitamente para este checkpoint.

## Limitaciones y advertencias

- Solo clasificación binaria de sentimiento en inglés; no es un modelo generativo ni multilingüe.
- La reducción de FLOPs reportada es del 0,0 %, por lo que la ganancia práctica de eficiencia es marginal (7,05 % menos parámetros) y no se traduce en aceleración medida.
- El throughput de 268.580 tokens/s y el pico de VRAM de 404,43 MB corresponden a una configuración concreta (batch 16, seq_len 128, fp16) y no deben extrapolarse sin validación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas).
- La model card incluye rutas locales de Windows (`D:\SVD_Project\...`) y una configuración experimental muy extensa, lo que sugiere un artefacto de investigación no auditado para producción.
- Con solo 3 descargas y 0 likes, no hay evidencia comunitaria de robustez ni mantenimiento.
- La licencia MIT permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que debe respetarse.
- No se especifica la longitud de contexto efectiva tras la factorización SVD; el entrenamiento usó 128 tokens, lo que puede limitar secuencias más largas.
- El estado de verificación "PASS" y la fecha de evaluación (2026-09-23) provienen del propio autor y no de una entidad independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-fused-svd-kernel-attention
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/glue
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
