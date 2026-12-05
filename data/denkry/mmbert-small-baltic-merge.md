# denkry/mmBERT-small-baltic-merge

## Resumen

mmBERT-small-baltic-merge es un modelo de representación (encoder) fruto de la fusión lineal de pesos de dos modelos entrenados conjuntamente sobre el mismo corpus báltico: un generador de masked language modelling y un discriminador ELECTRA. Ambos parten de la misma inicialización de jhu-clsp/mmBERT-small, por lo que la media de pesos (0,5 × discriminador + 0,5 × encoder del generador) es limpia y estable. Lo desarrolla Denys Krysanov en el marco de su trabajo de fin de máster en la Universidad Tecnológica de Kaunas, con la supervisión de Rytis Maskeliūnas.

El modelo resuelve el compromiso clásico entre un encoder orientado a clasificación (ELECTRA) y uno orientado a similitud semántica (MLM). La fusión conserva casi toda la ganancia del discriminador en CoLA (65,61 frente a 65,98 MCC) y recupera buena parte de la calidad de similitud zero-shot (STS-B 46,61 frente a 32,18 del discriminador). Es, según el autor, el modelo más estable entre semillas de la familia.

Con 140 millones de parámetros, 22 capas, dimensión oculta 384 y un vocabulario Gemma-2 de 256k tokens, está pensado como encoder ligero para lituano, letón, estonio e inglés, en tareas de clasificación, extracción de embeddings y recuperación de información. Su licencia MIT y su reducido tamaño lo hacen atractivo para despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (documentos de entrenamiento de hasta 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos almacenados en bf16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | lt, lv, et, en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 22 capas, dimensión oculta 384 y vocabulario Gemma-2 de 256k tokens, heredado de jhu-clsp/mmBERT-small. La fusión combina linealmente el discriminador ELECTRA (detección de tokens reemplazados) y el encoder del generador MLM, ambos copias completas de mmBERT-small entrenadas en el mismo run con los mismos lotes. Los embeddings no están atados entre generador y discriminador.

El entrenamiento se realizó sobre 50B tokens: 50% inglés (FineWeb-Edu, muestra de 100BT, como replay contra el olvido) y 16,7% cada uno de lituano, letón y estonio (FineWeb-2, subconjuntos lit_Latn, lvs_Latn y ekk_Latn). Los documentos se cortaron en piezas de como máximo 1024 tokens, se barajaron globalmente y no se repitieron. Se dieron 10.700 pasos de optimizador (una pasada, ≈49,7B tokens) con lote global de ≈4,6M tokens, en 11 h 50 min sobre 8 GPUs. El objetivo fue 15% de masking con esquema 80/10/10 y pérdida MLM + 50 × RTD, con temperatura del generador decayendo de 2,0 a 1,5 en los primeros 3.500 pasos según el calendario de ModernELECTRA. Se usó StableAdamW con LR pico 2e-4, schedule WSD (500 pasos de warm-up, decaimiento 1−√ hasta 0,02 × pico en los últimos 2.710 pasos) y weight decay 0,1, en bf16 con pesos maestros fp32.

## Capacidades

- Extracción de embeddings de frase y documento mediante mean pooling sobre tokens no especiales.
- Clasificación de texto (fine-tuning) con buen rendimiento en CoLA.
- Similitud semántica zero-shot (STS-B) con calidad razonable.
- Masked language modelling (fill-mask) heredado del generador.
- Detección de tokens reemplazados (RTD) en los cuatro idiomas, con ROC-AUC de 0,964 / 0,965 / 0,960 / 0,880 para LT / LV / ET / EN.
- Soporte multilingüe para lituano, letón, estonio e inglés.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus bálticos: generar embeddings de documentos y consultas con mean pooling para un índice vectorial; el modelo cubre lituano, letón y estonio en un único encoder de 140M.
- Clasificación de textos en producción: fine-tuning de una cabeza lineal sobre el encoder para detección de spam, moderación o categorización de noticias en los idiomas bálticos, con bajo coste de inferencia.
- Deduplicación y clustering de documentos: usar la similitud coseno entre embeddings para agrupar contenido redundante en pipelines de curación de datos.
- Reranking ligero en sistemas RAG: puntuar pares consulta-documento con la representación del encoder para reordenar resultados de un retriever inicial.
- Análisis de sentimiento y opinión en reseñas: fine-tuning sobre el encoder para clasificación multi-clase en lituano, letón y estonio.
- Etiquetado de secuencias (NER, POS): el encoder sirve de base para cabezas token-level, aunque el autor aún no ha publicado resultados en estas tareas.
- Filtrado de calidad de corpus: usar la cabeza RTD o la perplejidad MLM para descartar texto ruidoso en la construcción de datasets bálticos.

## Benchmarks y rendimiento

| Metrica | mmBERT-small | MLM | ELECTRA | merge |
|---|---|---|---|---|
| MLM accuracy, lituano held-out (FineWeb-2 test) | 71,1% | 82,6% | – | – |
| MLM accuracy, letón held-out (FineWeb-2 test) | 73,4% | 84,2% | – | – |
| MLM accuracy, estonio held-out (FineWeb-2 test) | 68,1% | 80,8% | – | – |
| MLM accuracy, inglés held-out (FineWeb-Edu) | 61,6% | 66,9% | – | – |
| CoLA MCC, media de 4 semillas (mejor de LR 2e-5 / 3e-5) | 59,48 | 62,38 | 65,98 | 65,61 |
| CoLA MCC, mejor run individual | 60,61 | 63,67 | 68,10 | 67,20 |
| STS-B zero-shot (Spearman coseno, mean pooling) | 50,51 | 49,29 | 32,18 | 46,61 |
| RTD ROC-AUC, held-out LT / LV / ET / EN | – | – | 0,964 / 0,965 / 0,960 / 0,880 | – |

CoLA se evaluó con lote 32, 10 épocas, warmup 0,06, mean pooling sobre tokens no especiales y cabeza lineal, sobre 4 semillas. Las evaluaciones held-out de MLM y RTD usaron 500 documentos × 256 tokens por idioma con 15% de masking y máscaras idénticas para todos los modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 0,3 GB de pesos, más activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: sí, en todas las tarjetas modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers, Text Embeddings Inference (TEI), vLLM (soporte de embeddings), ONNX Runtime y llama.cpp no aplica (no es un modelo generativo GGUF).
- Latencia y throughput: no disponible en la información proporcionada; por tamaño, se espera un throughput alto en GPU con bf16 o fp16, y aceptable en CPU con cuantización int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mmBERT-small-baltic-merge | 140M | no disponible | lt, lv, et, en | MIT | Fusión MLM + ELECTRA; mejor equilibrio clasificación/embeddings |
| denkry/mmBERT-small-baltic-electra | 140M | no disponible | lt, lv, et, en | MIT | Mejor CoLA (65,98), peor STS-B (32,18) |
| denkry/mmBERT-small-baltic-mlm | 140M | no disponible | lt, lv, et, en | MIT | Mejor MLM held-out, peor clasificación |
| jhu-clsp/mmBERT-small | 140M | no disponible | multilingüe | no disponible | Modelo base sin adaptación báltica; peor en MLM báltico |

## Limitaciones y advertencias

- Entrenamiento de una sola pasada; los hiperparámetros de preentrenamiento no se barrieron.
- La evaluación downstream se limita a CoLA en inglés, STS-B zero-shot y MLM/RTD held-out en los cuatro idiomas; faltan tareas bálticas (clasificación, NER, POS, parsing, retrieval) y GLUE/XTREME/MTEB.
- Entrenado sobre texto web (FineWeb-Edu, FineWeb-2), por lo que puede reflejar los sesgos de esas fuentes.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero los embeddings pueden producir similitudes engañosas en dominios alejados del corpus de entrenamiento.
- La longitud de contexto efectiva no está documentada; el entrenamiento usó fragmentos de hasta 1024 tokens.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene citar el trabajo original.
- El modelo es de representación: no genera texto ni soporta instrucciones, por lo que no debe usarse como LLM.

## Enlaces

- Hugging Face: https://huggingface.co/denkry/mmBERT-small-baltic-merge
- Modelo ELECTRA base: https://huggingface.co/denkry/mmBERT-small-baltic-electra
- Modelo MLM base: https://huggingface.co/denkry/mmBERT-small-baltic-mlm
- Modelo original mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper ModernELECTRA: https://arxiv.org/abs/2611.31495
- Paper mmBERT: https://arxiv.org/abs/2509.06888
