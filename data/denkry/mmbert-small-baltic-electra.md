# denkry/mmBERT-small-baltic-electra

## Resumen

mmBERT-small-baltic-electra es un encoder de la familia ModernBERT especializado en las lenguas balticas (lituano, letón y estonio) más inglés, desarrollado por el usuario denkry como parte de su trabajo de fin de máster. Parte de `jhu-clsp/mmBERT-small` y aplica un preentrenamiento continuado con el objetivo ELECTRA (detección de tokens reemplazados) sobre 50.000 millones de tokens, en el que un generador y un discriminador se entrenan simultáneamente sobre los mismos lotes.

El modelo resulta relevante porque cubre un hueco habitual en los encoders multilingües: el rendimiento en lenguas bálticas de bajos recursos. Con solo 140 millones de parámetros y una ventana de contexto nativa de 8.192 tokens (ModernBERT), ofrece una alternativa ligera y desplegable en hardware modesto para tareas de clasificación y extracción de características. En la evaluación controlada del autor, supera a su modelo base en CoLA (MCC 65,98 frente a 59,48) y en precisión MLM en los cuatro idiomas.

No obstante, conviene subrayar que se trata de un discriminador ELECTRA: sus embeddings en bruto son débiles para similitud zero-shot (STS-B Spearman 32,18), por lo que para recuperación o búsqueda semántica el autor recomienda el modelo hermano `mmBERT-small-baltic-merge`. La ficha se basa exclusivamente en la información publicada en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional), adaptación mmBERT-small |
| Parametros totales | 140.493.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; documentos de entrenamiento de hasta 1.024 tokens; ModernBERT soporta hasta 8.192 |
| Tipos de cuantizacion | no disponible (pesos en bf16; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | lituano (lt), letón (lv), estonio (et), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16), más `rtd_head.safetensors` para la cabeza de detección |
| Capas / dimensión oculta | 22 capas / 384 |
| Vocabulario | 256k (Gemma-2) |
| Tamaño del repositorio | 0,9 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de tipo ModernBERT, heredado de `jhu-clsp/mmBERT-small`: 22 capas, dimensión oculta 384, vocabulario de 256.000 tokens (Gemma-2) y 140 millones de parámetros. Sobre esa base se realiza un preentrenamiento continuado con el objetivo ELECTRA: un generador (MLM) y un discriminador (detección de tokens reemplazados) son copias completas del modelo base, con embeddings no compartidos, y se entrenan conjuntamente sobre exactamente los mismos lotes. La pérdida combina MLM y 50 × RTD, con enmascaramiento del 15 % (esquema 80/10/10) y reemplazos muestreados del generador con temperatura que decae de 2,0 a 1,5 durante los primeros 3.500 pasos, siguiendo el calendario de ModernELECTRA (Shtopko et al., 2026).

El corpus consta de 50.000 millones de tokens: 50 % inglés (FineWeb-Edu, `sample/100BT`, usado como replay contra el olvido) y 16,7 % por cada una de las lenguas bálticas (FineWeb-2: `lit_Latn`, `lvs_Latn`, `ekk_Latn`). Los documentos se cortan en piezas de como máximo 1.024 tokens, se barajan globalmente y no se repiten. El entrenamiento comprende 10.700 pasos de optimizador (una pasada, ≈49,7 mil millones de tokens), lote global de ≈4,6 millones de tokens, 11 h 50 min en 8 GPU, con StableAdamW (LR pico 2e-4), calendario WSD (500 pasos de calentamiento y decaimiento 1−√ hasta 0,02 × pico en los últimos 2.710 pasos), weight decay 0,1 y autocast bf16 con pesos maestros en fp32. El redondeo de fp32 a bf16 altera la precisión MLM en lituano retenido solo 0,02 puntos (82,56 % → 82,54 %).

## Capacidades

- Extracción de características y embeddings contextuales para clasificación, etiquetado de secuencias y otras tareas de comprensión.
- Clasificación de secuencias tras fine-tuning con una cabeza nueva (`AutoModelForSequenceClassification`).
- Detección de tokens reemplazados (replaced-token detection) mediante la cabeza RTD incluida (`rtd_head.safetensors`: densa 384→384, GELU, densa 384→1).
- Modelado de lenguaje enmascarado (relleno de máscaras) heredado del generador, aunque el modelo principal es el discriminador.
- Cobertura multilingüe específica para lituano, letón, estonio e inglés.
- Soporte de atención optimizada: `flash_attention_2` (requiere `flash-attn`) o `sdpa` en GPU.
- No dispone de tool calling, capacidades de agente, generación autoregresiva ni visión: es un encoder, no un modelo generativo.

## Casos de uso

- Clasificación de textos en lenguas bálticas: fine-tuning de una cabeza lineal sobre el encoder para moderación de contenido, detección de spam o categorización de noticias en lituano, letón y estonio, donde el modelo supera a su base en CoLA.
- Análisis de sentimiento y clasificación de opiniones: uso de `AutoModelForSequenceClassification` con `num_labels` ajustado para reseñas o comentarios en los cuatro idiomas, aprovechando el preentrenamiento multilingüe.
- Etiquetado de secuencias (NER, POS): extracción de embeddings por token para tareas token-level en textos bálticos, un nicho con pocos encoders ligeros disponibles.
- Detección de anomalías o texto manipulado: la cabeza RTD permite puntuar por token la probabilidad de reemplazo, útil para control de calidad de corpus o detección de ediciones artificiales.
- Filtrado y curación de datasets: puntuación de documentos en lituano, letón y estonio durante la construcción de corpus de entrenamiento, usando la señal RTD o embeddings para deduplicación semántica.
- Base para experimentos controlados MLM frente a ELECTRA: al compartir datos, máscaras y pasos con el modelo MLM hermano, sirve como referencia reproducible en investigación sobre objetivos de preentrenamiento.
- Extracción de características para pipelines de clasificación de bajo coste: con 140 M de parámetros cabe en CPU o GPU consumer y puede desplegarse vía `text-embeddings-inference` para servir embeddings.

## Benchmarks y rendimiento

| Métrica | mmBERT-small | MLM | ELECTRA | merge |
|---|---|---|---|---|
| MLM accuracy, lituano retenido (FineWeb-2 test) | 71,1 % | **82,6 %** | – | – |
| MLM accuracy, letón retenido (FineWeb-2 test) | 73,4 % | **84,2 %** | – | – |
| MLM accuracy, estonio retenido (FineWeb-2 test) | 68,1 % | **80,8 %** | – | – |
| MLM accuracy, inglés retenido (FineWeb-Edu) | 61,6 % | **66,9 %** | – | – |
| CoLA MCC, media de 4 semillas | 59,48 | 62,38 | **65,98** | 65,61 |
| CoLA MCC, mejor ejecución individual | 60,61 | 63,67 | **68,10** | 67,20 |
| STS-B zero-shot (Spearman coseno, mean pooling) | **50,51** | 49,29 | 32,18 | 46,61 |
| RTD ROC-AUC, retenido LT / LV / ET / EN | – | – | 0,964 / 0,965 / 0,960 / 0,880 | – |

Detalles de evaluación: CoLA con lote 32, 10 épocas, warmup 0,06, mean pooling sobre tokens no especiales más cabeza lineal y 4 semillas; MLM/RTD retenidos con 500 documentos × 256 tokens por idioma, 15 % enmascarado y máscaras idénticas para todos los modelos.

## Requisitos de hardware

- Inferencia en bf16: los 140 M de parámetros ocupan aproximadamente 0,28 GB de pesos, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060/4060 en adelante para fine-tuning; A100/H100 solo necesarias para lotes grandes o entrenamiento a escala.
- Cabe en CPU para inferencia de baja latencia en clasificación y en GPUs integradas o de gama baja.
- Opciones de despliegue: `transformers` (con `sdpa` o `flash_attention_2`), `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el repo) y endpoints compatibles; no se publican pesos GGUF ni ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas bálticos | Licencia | Notas |
|---|---|---|---|---|---|
| mmBERT-small-baltic-electra | 140 M | hasta 8.192 (ModernBERT) | Sí (lt, lv, et) + en | MIT | Discriminador ELECTRA; mejor para clasificación fine-tuned |
| jhu-clsp/mmBERT-small (base) | 140 M | hasta 8.192 | Parcial | no disponible en esta ficha | Modelo de partida; peor CoLA (59,48) y MLM báltico |
| denkry/mmBERT-small-baltic-mlm | 140 M | hasta 8.192 | Sí | MIT | Generador MLM; mejor para fill-mask y como base MLM |
| denkry/mmBERT-small-baltic-merge | 140 M | hasta 8.192 | Sí | MIT | Media de pesos; mejor equilibrio para embeddings y clasificación |

## Limitaciones y advertencias

- Una sola ejecución de preentrenamiento; los hiperparámetros no se barrieron, por lo que la comparación con otros modelos puede verse afectada por varianza de entrenamiento.
- La evaluación downstream se limita a CoLA en inglés, STS-B zero-shot y MLM/RTD retenidos en los cuatro idiomas; las tareas bálticas (clasificación, NER, POS, parsing, recuperación) y GLUE/XTREME/MTEB están en curso y no publicadas.
- Como discriminador ELECTRA, sus embeddings en bruto son débiles para similitud zero-shot (STS-B 32,18); para búsqueda semántica debe usarse el modelo merge.
- Entrenado sobre texto web (FineWeb-Edu, FineWeb-2), por lo que puede reflejar sesgos de esas fuentes.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados del corpus de entrenamiento.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre tareas no evaluadas.
- El repositorio tiene muy pocas descargas (23) y ningún like, lo que sugiere escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denkry/mmBERT-small-baltic-electra
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo MLM hermano: https://huggingface.co/denkry/mmBERT-small-baltic-mlm
- Modelo merge hermano: https://huggingface.co/denkry/mmBERT-small-baltic-merge
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper ModernELECTRA (Shtopko et al., 2026): https://arxiv.org/abs/2611.31495
- Paper adicional citado (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
