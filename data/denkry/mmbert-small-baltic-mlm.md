# denkry/mmBERT-small-baltic-mlm

## Resumen

mmBERT-small-baltic-mlm es un encoder multilingüe de tipo ModernBERT afinado mediante preentrenamiento continuado de modelado de lenguaje enmascarado (MLM) sobre 50.000 millones de tokens de lituano, letón, estonio e inglés. Lo desarrolla Denys Krysanov (Universidad Tecnológica de Kaunas) como parte de su proyecto de fin de máster, y parte del modelo base `jhu-clsp/mmBERT-small` de la Universidad Johns Hopkins.

El modelo resuelve el déficit de recursos de los idiomas bálticos en encoders modernos: frente al modelo base, mejora la precisión de predicción de tokens enmascarados en texto reservado de 71,1% a 82,6% en lituano, de 73,4% a 84,2% en letón y de 68,1% a 80,8% en estonio, además de subir en inglés de 61,6% a 66,9%. Es relevante porque demuestra que un ajuste de preentrenamiento continuado controlado sobre un encoder pequeño (239 millones de parámetros) puede recuperar competitividad en idiomas de bajos recursos sin reentrenar desde cero.

Forma parte de una familia de tres modelos (MLM, ELECTRA y merge) entrenados en una única pasada con los mismos lotes, lo que permite comparaciones controladas entre objetivos de entrenamiento. Su licencia MIT y su tamaño compacto lo hacen adecuado para despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención lineal, tipo mmBERT) |
| Parametros totales | 239.201.536 (239 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de fragmento usada en entrenamiento; el modelo base mmBERT-small soporta contextos mayores, no confirmado en esta ficha) |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras variantes (GGUF, int8, etc.) |
| Idiomas soportados | lituano (lt), letón (lv), estonio (et), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Es un encoder transformer de tipo ModernBERT derivado de `jhu-clsp/mmBERT-small`: 22 capas, dimensión oculta 384 y vocabulario Gemma-2 de 256.000 tokens. Se entrenó con preentrenamiento continuado de MLM sobre 50.000 millones de tokens, compuestos al 50% por inglés (FineWeb-Edu `sample/100BT`, usado como repetición contra el olvido catastrófico) y al 16,7% cada uno por lituano, letón y estonio (FineWeb-2, subconjuntos `lit_Latn`, `lvs_Latn`, `ekk_Latn`). Los documentos se cortaron en fragmentos de como máximo 1024 tokens, se barajaron globalmente y no se repitieron.

El entrenamiento constó de 10.700 pasos del optimizador (una pasada, aproximadamente 49,7B tokens), con un lote global de unos 4,6 millones de tokens, durante 11 horas y 50 minutos en 8 GPU. Se usó enmascaramiento del 15% (esquema 80/10/10) y una pérdida combinada de MLM más 50 veces la pérdida de detección de tokens reemplazados (RTD), con reemplazos muestreados del generador a temperatura decreciente de 2,0 a 1,5 durante los primeros 3.500 pasos, siguiendo el calendario de ModernELECTRA. El optimizador fue StableAdamW con LR pico de 2e-4, calendario WSD (500 pasos de calentamiento, decaimiento 1−√ hasta 0,02 del pico en los últimos 2.710 pasos) y weight decay de 0,1. Se entrenó en bf16 con pesos maestros en fp32; los pesos publicados están en bf16, lo que altera la precisión MLM en lituano en solo 0,02 puntos (82,56% → 82,54%).

La innovación metodológica es que generador y discriminador se entrenaron simultáneamente sobre exactamente los mismos lotes, de modo que este modelo (el generador) equivale a una pasada de MLM continuado sobre los mismos datos, máscaras y pasos, permitiendo una comparación controlada entre MLM y ELECTRA.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) en lituano, letón, estonio e inglés.
- Extracción de representaciones de encoder sin cabeza MLM mediante `AutoModel`, apta para ajuste fino.
- Clasificación de secuencias tras ajuste fino (validado en CoLA en inglés).
- Generación de embeddings de frase con mean pooling (evaluado en STS-B zero-shot).
- Soporte de atención acelerada: `flash_attention_2` o `sdpa` en GPU.
- Capacidad multilingüe limitada a los cuatro idiomas entrenados; no se documentan capacidades de tool calling, agentes, visión ni audio (no aplica a un encoder MLM).

## Casos de uso

- Clasificación de textos en idiomas bálticos: tras ajuste fino con una cabeza lineal, el encoder sirve para categorizar noticias, reseñas o documentos en lituano, letón y estonio, aprovechando la mejora del 11-13% en precisión MLM frente al modelo base.
- Búsqueda semántica y recuperación de información: sus embeddings con mean pooling (Spearman 49,29 en STS-B zero-shot) permiten construir índices vectoriales para corpus bálticos donde los modelos multilingües genéricos rinden peor.
- Etiquetado de secuencias (NER, POS): el encoder puede ajustarse para tareas token a token en los tres idiomas bálticos, aunque el autor aún no ha publicado resultados en estas tareas.
- Filtrado y deduplicación de corpus: la cabeza MLM permite puntuar la fluidez de texto báltico para limpiar datasets web antes de entrenar modelos mayores.
- Detección de texto corrupto o anomalías: el modelo predice con alta precisión tokens enmascarados, lo que sirve para identificar fragmentos incoherentes en pipelines de control de calidad de datos.
- Base para investigación comparativa MLM vs ELECTRA: al compartir lotes con los otros dos modelos de la familia, permite aislar el efecto del objetivo de entrenamiento en experimentos controlados.
- Prototipado rápido en CPU: con 239 M de parámetros y pesos bf16, cabe en memoria modesta y permite despliegues de bajo coste en entornos sin GPU.

## Benchmarks y rendimiento

| Metrica | mmBERT-small | MLM (este modelo) | ELECTRA | merge |
|---|---|---|---|---|
| Precision MLM, lituano reservado (FineWeb-2 test) | 71,1% | **82,6%** | – | – |
| Precision MLM, leton reservado (FineWeb-2 test) | 73,4% | **84,2%** | – | – |
| Precision MLM, estonio reservado (FineWeb-2 test) | 68,1% | **80,8%** | – | – |
| Precision MLM, ingles reservado (FineWeb-Edu) | 61,6% | **66,9%** | – | – |
| CoLA MCC, media de 4 semillas (mejor de LR 2e-5 / 3e-5) | 59,48 | 62,38 | **65,98** | 65,61 |
| CoLA MCC, mejor ejecucion individual | 60,61 | 63,67 | **68,10** | 67,20 |
| STS-B zero-shot (Spearman coseno, mean pooling) | **50,51** | 49,29 | 32,18 | 46,61 |
| RTD ROC-AUC, reservado LT / LV / ET / EN | – | – | 0,964 / 0,965 / 0,960 / 0,880 | – |

La evaluación MLM y RTD usó 500 documentos de 256 tokens por idioma con 15% de enmascaramiento y máscaras idénticas para todos los modelos. CoLA se evaluó con lote 32, 10 épocas, warmup 0,06, mean pooling sobre tokens no especiales y cabeza lineal, con 4 semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en bf16 (239 M parámetros ≈ 0,48 GB de pesos más activaciones), y del orden de 0,5-1 GB adicionales para el pipeline de fill-mask.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 solo aportan ventaja en lotes grandes.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia de baja latencia con lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `fill-mask` o `AutoModel`), con soporte de `flash_attention_2` o `sdpa` para acelerar en GPU. No se documentan pesos GGUF ni integración específica con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision MLM LT / LV / ET | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmBERT-small-baltic-mlm | 239 M | 1024 (entrenamiento) | 82,6% / 84,2% / 80,8% | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140 M (según model card) | no disponible | 71,1% / 73,4% / 68,1% | no disponible en esta ficha | Hugging Face |
| denkry/mmBERT-small-baltic-electra | 239 M | 1024 (entrenamiento) | no evaluado en MLM | MIT | Hugging Face |
| denkry/mmBERT-small-baltic-merge | 239 M | 1024 (entrenamiento) | no evaluado en MLM | MIT | Hugging Face |

Nota: la model card indica 140 M de parámetros para el modelo base, mientras que el recuento real de safetensors de este modelo es de 239 M; la discrepancia no se explica en la información disponible.

## Limitaciones y advertencias

- Entrenamiento con una sola ejecución; los hiperparámetros de preentrenamiento no se exploraron mediante búsqueda sistemática.
- La evaluación downstream se limita a CoLA en inglés, STS-B zero-shot y MLM/RTD reservados en los cuatro idiomas; las tareas bálticas (clasificación, NER, POS, parsing, recuperación) y GLUE/XTREME/MTEB están pendientes según el autor.
- Entrenado sobre texto web (FineWeb-Edu, FineWeb-2), por lo que puede reflejar los sesgos de esas fuentes.
- Riesgo de alucinación no aplica en el sentido generativo (es un encoder MLM), pero las predicciones de tokens pueden ser incorrectas en dominios especializados o texto ruidoso.
- Cobertura lingüística restringida a lt, lv, et y en; no se debe esperar buen rendimiento en otros idiomas.
- Licencia MIT, que permite uso comercial sin restricciones adicionales documentadas.
- Solo se publican pesos en bf16; no hay variantes cuantizadas oficiales para despliegue en CPU o entornos con memoria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denkry/mmBERT-small-baltic-mlm
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo ELECTRA de la familia: https://huggingface.co/denkry/mmBERT-small-baltic-electra
- Modelo merge de la familia: https://huggingface.co/denkry/mmBERT-small-baltic-merge
- Paper de mmBERT: https://arxiv.org/abs/2509.06888
- Paper de ModernELECTRA: https://arxiv.org/abs/2611.31495
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
