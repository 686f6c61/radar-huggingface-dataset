# Hooshaai/svd-linear-attention-roberta-sst2-spectron

## Resumen

SVD Linear Attention: roberta-sst2 with spectron es un checkpoint de clasificación de texto derivado de `FacebookAI/roberta-base`, publicado por el usuario Hooshaai en Hugging Face. Se trata de un experimento de compresión de modelos que aplica descomposición en valores singulares (SVD) y factorización de capas de atención sobre un RoBERTa afinado para la tarea SST-2 (análisis de sentimiento binario de frases en inglés). El resultado es un modelo de 114.039.554 parámetros frente a los 124.647.170 del original, lo que supone una reducción del 8,51 % (factor de compresión de 1,093x).

El interés del checkpoint es principalmente metodológico: documenta de forma exhaustiva la configuración de compresión (12 capas factorizadas, 0 capas de respaldo, precisión fp16, rango LoRA 16, umbral energético ASVD de 0,95) y reporta métricas de validación verificadas (accuracy 67,55 %, F1 0,726) junto con un perfil de eficiencia medido (VRAM pico de 499,1 MB y throughput de 65.502,7 tokens/s). No obstante, la ganancia de compresión es modesta y la reducción de FLOPs es del 0,0 %, por lo que su valor práctico como modelo de producción es limitado.

El modelo se distribuye con licencia MIT, en formato compatible con `transformers` y `text-embeddings-inference`, y está pensado para pipelines de clasificación de texto en inglés. Su relevancia actual radica en servir como referencia reproducible para técnicas de compresión SVD aplicadas a transformers encoder-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con capas de atención factorizadas mediante SVD |
| Parametros totales | 114.039.554 (comprimido); 124.647.170 (original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con `seq_len` de 128 en la configuración de benchmark) |
| Tipos de cuantizacion | No disponible (checkpoint en fp16; el repositorio no publica versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible en la model card (el dataset SST-2 es en inglés) |
| Licencia | MIT |
| Formato de pesos | Pesos de `transformers` (compatible con PyTorch); tamano del repo 0,0 GB segun Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder de 12 capas y 125 M de parámetros, y aplica una factorización SVD sobre las capas de atención (12 capas factorizadas, ninguna capa de respaldo). La configuración de compresión incluida en la model card detalla parámetros como `asvd_dynamic_rank: true`, `asvd_energy_threshold: 0.95`, `asvd_error_threshold: 0.2`, `lora_rank: 32` y `group_size: 3`, lo que indica un esquema de rango dinámico basado en energía singular con recuperación mediante LoRA.

El ajuste se realizó sobre el dataset SST-2 (GLUE) con `max_steps: 1`, `finetune_steps: 200`, `finetune_mode: "head"`, `batch_size: 64`, `learning_rate: 5e-05`, optimizador AdamW, `weight_decay: 0.01`, precisión fp16 y semilla 42. No se activó destilación KL (`kl_distill: false`). El error de reconstrucción medio se reporta como `None`, y la reducción de FLOPs es del 0,0 %, lo que sugiere que la factorización no altera el coste computacional efectivo de la inferencia.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) en inglés, orientada a la tarea SST-2.
- Generación de etiquetas de sentimiento positivo/negativo con puntuaciones de confianza (precisión 0,6964, recall 0,6723).
- Inferencia en fp16 con throughput medido de 65.502,7 tokens/s y VRAM pico de 499,1 MB.
- Compatible con la librería `transformers` y con `text-embeddings-inference`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta soporte multilingüe; el entrenamiento se limita a SST-2 en inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de productos: el modelo clasifica frases cortas en inglés con una ventana de 128 tokens, adecuada para reseñas breves o titulares, y su bajo consumo de VRAM (499 MB) permite desplegarlo en CPU o GPU de gama baja.
- Moderación de comentarios en foros: puede etiquetar polaridad negativa en mensajes cortos como señal auxiliar en pipelines de moderación, aunque su accuracy del 67,55 % exige umbrales conservadores.
- Clasificación de titulares de prensa: útil para experimentos de análisis de sesgo mediático o seguimiento de tono en feeds RSS, con procesamiento por lotes a 65.502 tokens/s.
- Benchmark de técnicas de compresión: sirve como referencia reproducible para comparar métodos SVD (ASVD, ADASVD, ARMOR, etc.) sobre RoBERTa-base en SST-2, dado que la model card documenta toda la configuración.
- Prototipado académico de eficiencia: adecuado para investigaciones sobre factorización de atención en encoders, con métricas de validación verificadas (`PASS`) y fecha de evaluación.
- Filtrado previo en datasets de entrenamiento: puede usarse para preetiquetar grandes corpus en inglés y reducir el coste de anotación humana, siempre con revisión posterior dada la precisión moderada.
- Servicio de inferencia ligero con `text-embeddings-inference`: el tag `endpoints_compatible` facilita su despliegue en infraestructura gestionada sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 67,55 % |
| F1 Score | 0,726 |
| Precision | 0,6964 |
| Recall | 0,6723 |
| Validation Loss | 0,6429 |
| Estado de verificacion | PASS |
| Fecha de evaluacion | 2026-09-25 |
| Parametros originales | 124.647.170 |
| Parametros comprimidos | 114.039.554 |
| Tasa de compresion | 1,093x |
| Ratio de compresion | 8,51 % |
| Reduccion de FLOPs | 0,0 % |
| Capas factorizadas | 12 |
| Capas de respaldo | 0 |
| Error de reconstruccion medio | No disponible (`None`) |
| VRAM pico | 499,1 MB |
| Throughput de inferencia | 65.502,7 tokens/s |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 499,1 MB en fp16 según la medición del autor, con `seq_len` de 128.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` y endpoints compatibles; no se documentan versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput: 65.502,7 tokens/s medidos por el autor en el entorno de benchmark (precision fp16, `batch_size` 64, `max_vram_fraction` 0,5).
- El repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere pesos ligeros o no cargados completamente en el momento de la consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-roberta-sst2-spectron | 114 M (comprimido) | No disponible (seq_len 128 en benchmark) | 67,55 % | MIT | Hugging Face |
| FacebookAI/roberta-base | 125 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |
| RoBERTa-base afinado en SST-2 (referencia habitual) | 125 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- La accuracy del 67,55 % en SST-2 es notablemente inferior a la de un RoBERTa-base afinado estándar en esa tarea, lo que indica una degradación significativa por la compresión.
- La reducción de FLOPs es del 0,0 %, por lo que la factorización no aporta ganancias reales de velocidad más allá del menor número de parámetros.
- El ratio de compresión es solo del 8,51 %, insuficiente para justificar el despliegue en escenarios donde la eficiencia sea crítica.
- El error de reconstrucción medio no se reporta (`None`), lo que dificulta evaluar la fidelidad de la factorización.
- El modelo está entrenado únicamente en inglés (SST-2); no se documenta soporte multilingüe.
- La ventana de contexto usada en el benchmark es de 128 tokens, muy inferior a los 512 tokens nativos de RoBERTa-base.
- Riesgo de alucinación y sesgos: no evaluados en la model card; al ser un clasificador binario, el riesgo se manifiesta como etiquetas erróneas en dominios distintos de SST-2.
- El repositorio tiene 5 descargas y 0 likes, sin evidencia de uso en producción ni validación independiente.
- La licencia MIT permite uso comercial, pero la ausencia de evaluación externa desaconseja su uso en producción sin validación propia.
- Las rutas de la configuración de benchmark apuntan a un entorno local de Windows (`D:\SVD_Project\...`), lo que sugiere que el checkpoint proviene de un experimento académico no reproducido externamente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-roberta-sst2-spectron
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset SST-2 (GLUE): no se proporciona enlace directo en la información disponible.
