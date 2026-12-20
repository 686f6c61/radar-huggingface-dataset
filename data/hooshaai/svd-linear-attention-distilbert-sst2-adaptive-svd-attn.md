# Hooshaai/svd-linear-attention-distilbert-sst2-adaptive-svd-attn

## Resumen

SVD Linear Attention: distilbert-sst2 with adaptive_svd_attn es un checkpoint comprimido de `distilbert/distilbert-base-uncased` afinado para análisis de sentimiento en inglés sobre el dataset SST-2. Lo publica el usuario Hooshaai dentro de una línea de trabajo sobre compresión de modelos mediante descomposición en valores singulares (SVD) adaptativa aplicada a las capas de atención, con el objetivo de reducir parámetros manteniendo la calidad de clasificación.

El modelo parte de DistilBERT (66,95 M de parámetros) y lo reduce a 58,11 M mediante factorización SVD de 6 capas, lo que supone una tasa de compresión de 1,1523x (13,21 % de reducción). El checkpoint reporta una precisión del 87,96 % y un F1 de 0,8852 en SST-2, con una verificación marcada como PASS. Es relevante como ejemplo reproducible de una técnica de compresión post-entrenamiento con recuperación mediante LoRA y ajuste de la cabeza de clasificación.

El repositorio ocupa 0,1 GB, se distribuye bajo licencia MIT y está etiquetado para `text-classification` con la librería `transformers`. No se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con factorización SVD adaptativa en atención |
| Parametros totales | 58.107.650 (comprimido); 66.955.010 (original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento/evaluación con `seq_len` = 128) |
| Tipos de cuantizacion | no disponible (la configuración menciona fp16 durante el benchmark) |
| Idiomas soportados | no disponible (dataset SST-2 en inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,1 GB, librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT base (encoder transformer de 6 capas, 66,95 M de parámetros) al que se le aplica una compresión SVD adaptativa sobre las capas de atención. Según la model card, se factorizaron 6 capas y no hubo capas con fallback. La reducción de parámetros es del 13,21 % (tasa de compresión 1,1523x) y la reducción de FLOPs reportada es del 0,0 %, lo que indica que la compresión afecta al número de parámetros pero no se tradujo en una reducción de operaciones medida.

El proceso de recuperación descrito en la configuración del benchmark incluye ajuste de la cabeza de clasificación (`finetune_mode: head`, 200 pasos), LoRA con rango 16 y alpha 32 sobre módulos de proyección, y 50 pasos de recuperación adicionales. Se usó AdamW con learning rate 2e-4, batch size 16, precisión fp16 y semilla 42. Los parámetros de la SVD adaptativa incluyen `asvd_dynamic_rank: true`, umbral de energía 0,95, umbral de error 0,2 y error máximo 0,85, restringido a atención (`aasvd_target_attention_only: true`). El entrenamiento y la evaluación se realizaron sobre el dataset SST-2 (GLUE) con `max_steps: 1` en la fase de benchmark.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento positivo/negativo) sobre frases en inglés.
- Inferencia sobre secuencias de hasta 128 tokens según la configuración de evaluación.
- Modelo encoder de tamaño reducido, adecuado para despliegue con baja latencia y bajo consumo de VRAM.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta soporte multilingüe explícito; el entrenamiento se limita a SST-2 en inglés.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en inglés como positivas o negativas con un F1 de 0,8852, adecuado para procesar grandes volúmenes de opiniones en pipelines batch.
- Moderación de comentarios en foros: permite filtrar mensajes con tono negativo en tiempo real gracias a su tamaño reducido (58 M de parámetros) y bajo consumo de VRAM (426 MB de pico reportado).
- Clasificación de encuestas de satisfacción (NPS): se puede integrar en un servicio de clasificación para etiquetar respuestas abiertas de clientes en inglés.
- Enrutamiento de tickets de soporte: usar la polaridad del texto como señal auxiliar para priorizar quejas frente a consultas neutras o positivas.
- Monitorización de redes sociales: procesar menciones en inglés y agregar la polaridad para detectar picos de sentimiento negativo.
- Componente de un pipeline de análisis de opiniones: combinado con otros clasificadores para desglosar sentimiento por aspecto o por producto.
- Evaluación de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar métodos SVD adaptativos frente al DistilBERT original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 87,96 % |
| F1 | 0,8852 |
| Precision | 0,8813 |
| Recall | 0,879 |
| Validation loss | 0,3539 |
| Estado de verificación | PASS |
| Fecha de evaluación | 2026-09-23 |
| Pico de VRAM | 426,22 MB |
| Throughput de inferencia | 59.087,17 tokens/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 426,22 MB de pico según la model card, en precisión fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe en GPUs consumer muy modestas (GTX 1050, GTX 1650, RTX 3050) y en CPU.
- Cabe en consumer GPU: sí, con amplio margen.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` (tag `endpoints_compatible`), y exportación a ONNX o GGUF no documentada en la información disponible.
- Latencia y throughput: 59.087,17 tokens/s reportados en el entorno de benchmark del autor; la latencia no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SVD Linear Attention distilbert-sst2 (este) | 58,1 M | no disponible (eval. a 128) | 87,96 % acc / 0,8852 F1 | MIT | Hugging Face |
| distilbert-base-uncased (base) | 66,95 M | 512 | no disponible en la ficha | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,95 M | 512 | no disponible en la ficha | Apache 2.0 | Hugging Face |
| RoBERTa-base SST-2 | ~125 M | 512 | no disponible en la ficha | MIT | Hugging Face |

Los datos de rendimiento de los modelos comparables no están en la información proporcionada; se indican como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre SST-2 hereda los sesgos del corpus de reseñas de cine en inglés.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero puede producir etiquetas erróneas en dominios distintos al de entrenamiento.
- Limitaciones de contexto o idioma: la evaluación se hizo con `seq_len` = 128; no se documenta comportamiento con secuencias más largas ni con idiomas distintos del inglés.
- Restricciones de licencia: MIT permite uso comercial sin restricciones significativas, pero el modelo base DistilBERT tiene su propia licencia Apache 2.0 que conviene verificar.
- Caveats para producción: la reducción de FLOPs es del 0,0 %, por lo que la compresión no se traduce necesariamente en menor coste computacional; el modelo solo realiza clasificación binaria y no es un modelo generativo; los metadatos no declaran idiomas soportados; la evaluación se realizó con `max_steps: 1` en el benchmark, lo que conviene tener en cuenta al interpretar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-adaptive-svd-attn
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/glue
