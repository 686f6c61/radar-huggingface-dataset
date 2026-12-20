# Hooshaai/svd-linear-attention-distilbert-sst2-aegis-v6-attn

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-sst2-aegis-v6-attn` es un checkpoint derivado de `distilbert/distilbert-base-uncased` afinado para clasificación de texto binaria en el dataset SST-2 (análisis de sentimiento), al que se le ha aplicado una compresión mediante descomposición en valores singulares (SVD) y un módulo denominado `aegis_v6_attn`. Lo publica el usuario Hooshaai dentro de un proyecto de investigación sobre compresión y eficiencia de modelos, y su propósito es reducir el número de parámetros de un transformer clásico manteniendo la precisión de la tarea original.

El checkpoint pasa de 66.955.010 parámetros a 58.167.632, una reducción del 13,12 % (factor de compresión 1,1511x) con 6 capas factorizadas y ninguna capa en modo de respaldo. Según la model card, conserva un 87,04 % de precisión y un F1 de 0,8807 en SST-2, con un pico de VRAM de 515,11 MB y un throughput declarado de 67.883,04 tokens por segundo en el entorno de evaluación del autor.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para evaluar técnicas de factorización SVD aplicadas a atención en modelos BERT pequeños, y permite comparar el compromiso entre tamaño y precisión en tareas de clasificación. No obstante, el repositorio tiene 0 descargas y 0 likes, no incluye idiomas declarados y la documentación se limita a métricas y a una configuración de benchmark muy extensa, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder) con capas de atención factorizadas mediante SVD y módulo `aegis_v6_attn` |
| Parametros totales | 58.167.632 (comprimidos); 66.955.010 en el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el benchmark usa `seq_len: 128`) |
| Tipos de cuantizacion | No disponible (el benchmark usa `precision: fp16`; la configuración menciona `admm_quant_bits: 4`, `astro_bits: 8`, `coopq_bits: 4` y `faq_bits: 8` como parámetros de los métodos de compresión, no como formatos publicados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente; el repo usa la librería `transformers` y pesa 0,1 GB (compatible con safetensors/PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas con 66,9 M de parámetros y vocabulario WordPiece en inglés. Sobre esa base se aplica una compresión SVD con rango 256 (`rank: 256`, `direct_svd_rank: 128`, `dynamic_max_rank: 256`), con umbral de energía de 0,95 (`asvd_energy_threshold`) y umbral de error de 0,2 (`asvd_error_threshold`), además de un máximo de error de 0,85 en el modo adaptativo. El resultado son 6 capas factorizadas y 0 capas en fallback, con una tasa de compresión del 13,12 % y una reducción de FLOPs declarada del 0,0 %.

El ajuste posterior se realiza en modo head fine-tuning durante 200 pasos (`finetune_steps: 200`, `finetune_mode: head`), con optimizador AdamW, learning rate 2e-4, weight decay 0,01, batch size 16, precisión fp16, semilla 42 y 50 pasos de recuperación (`recovery_steps: 50`). La configuración también declara parámetros LoRA (`lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`) sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, aunque el modo de ajuste indicado es solo de cabeza. No se menciona destilación KL (`kl_distill: false`) ni RLHF/DPO. La model card no detalla la composición del dataset de entrenamiento más allá de SST-2, ni el número de tokens vistos.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) sobre frases en inglés, con salida de probabilidad y etiqueta.
- Evaluación en SST-2 con métricas reportadas de accuracy (87,04 %), F1 (0,8807), precision (0,8779) y recall (0,8691).
- Inferencia en fp16 con un pico de VRAM de 515,11 MB y throughput declarado de 67.883,04 tokens por segundo en el entorno del autor.
- Compatible con la librería `transformers` y con `text-embeddings-inference` según las etiquetas del repositorio.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, function calling ni agentes multi-paso.
- No se declara soporte multilingüe; el modelo base es `uncased` en inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en inglés con un F1 de 0,8807, adecuado para pipelines de moderación o agregación de opiniones donde el coste por inferencia es crítico.
- Clasificación de tickets de soporte: al ser un modelo de 58 M de parámetros con 515 MB de VRAM en fp16, puede desplegarse en una sola GPU consumer y procesar lotes grandes de mensajes para enrutar quejas frente a consultas neutras.
- Filtrado previo en pipelines de datos: puede usarse como clasificador rápido para descartar o etiquetar documentos antes de pasarlos a un modelo generativo más grande, reduciendo el coste total del sistema.
- Monitorización de redes sociales: con un throughput declarado de 67.883 tokens/s, es viable procesar volúmenes altos de texto en tiempo casi real para detectar polaridad en menciones.
- Benchmark de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar SVD, LoRA y otros métodos de factorización sobre DistilBERT en SST-2, dado que la model card documenta la configuración completa.
- Despliegue en entornos con recursos limitados: al caber en GPUs de gama baja o incluso en CPU con cuantización, es apto para edge computing o servicios con presupuesto de memoria reducido.
- Evaluación académica de atención lineal: el módulo `aegis_v6_attn` permite estudiar el impacto de la factorización en la atención sobre una tarea estándar como SST-2.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 87,04 % |
| F1 | 0,8807 |
| Precision | 0,8779 |
| Recall | 0,8691 |
| Validation loss | 0,3988 |
| Parametros originales | 66.955.010 |
| Parametros comprimidos | 58.167.632 |
| Tasa de compresion | 1,1511x (13,12 %) |
| Reduccion de FLOPs | 0,0 % |
| Capas factorizadas | 6 |
| Capas en fallback | 0 |
| Pico de VRAM | 515,11 MB |
| Throughput | 67.883,04 tokens/s |
| Estado de verificacion | PASS |
| Fecha de evaluacion | 2026-09-23 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 515 MB de pico según la model card, más overhead del runtime (estimación práctica de 1-2 GB en un contenedor de inferencia).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100, aunque estas últimas están sobredimensionadas para 58 M de parámetros.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` (etiqueta del repo), y en principio vLLM, TGI, llama.cpp u Ollama si se exporta a los formatos correspondientes, aunque no se documenta explícitamente su conversión.
- Latencia y throughput: 67.883,04 tokens/s declarados en el entorno de evaluación del autor; la latencia por petición no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-aegis-v6-attn | 58,2 M (comprimido) | No disponible (seq_len 128 en benchmark) | 87,04 % | MIT | Hugging Face (0 descargas) |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face (muy descargado) |
| bert-base-uncased fine-tuned en SST-2 | 110 M | 512 tokens | ~92-93 % | Apache 2.0 | Hugging Face |
| RoBERTa-base fine-tuned en SST-2 | 125 M | 512 tokens | ~94-95 % | MIT | Hugging Face |

La comparativa se basa en referencias generales de la comunidad para los modelos alternativos; los datos exactos de esos modelos no se han extraído de la información proporcionada y deben verificarse en sus respectivas model cards. El modelo de Hooshaai ofrece un tamaño menor que DistilBERT estándar a cambio de una precisión inferior en SST-2.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de `distilbert-base-uncased` y entrenarse en SST-2, hereda los sesgos del corpus inglés de reseñas y del dataset GLUE.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos de SST-2.
- Limitaciones de contexto o idioma: no se declara longitud de contexto oficial; el benchmark usa `seq_len: 128`, por lo que secuencias más largas pueden degradar el rendimiento. El modelo es monolingüe en inglés.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base DistilBERT tiene su propia licencia Apache 2.0 que debe respetarse.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin verificación externa; la reducción de FLOPs es del 0,0 %, lo que sugiere que la compresión no se traduce necesariamente en aceleración; el estado de verificación "PASS" es interno del autor y no una auditoría independiente; no se documenta el formato de pesos ni la tokenizer asociada.
- La model card contiene una configuración de benchmark muy extensa con decenas de parámetros de métodos de compresión (ADMM, ARMOR, ASTRO, COME, COOPQ, entre otros) sin explicar cuáles se aplicaron realmente al checkpoint final.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-aegis-v6-attn
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/glue (configuración sst2)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
