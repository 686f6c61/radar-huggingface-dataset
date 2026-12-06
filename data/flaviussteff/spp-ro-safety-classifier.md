# flaviussteff/spp-ro-safety-classifier

## Resumen

spp-ro-safety-classifier es un clasificador de seguridad en rumano desarrollado por flaviussteff como parte del proyecto SPP-Ro, una replicación computacionalmente equiparada en rumano del trabajo *Synthetic Persona Pretraining* de Minder et al. (EPFL-dlab, 2026, arXiv:2608.13482). Se trata de un fine-tuning del modelo `dumitrescustefan/bert-base-romanian-cased-v1` sobre 2.423 documentos web reales etiquetados por un LLM con una severidad de 0 a 5, con el objetivo binario de detectar documentos con severidad mayor o igual a 3.

El modelo no es un asistente generativo ni un LLM de propósito general: es un componente de filtrado dentro de un pipeline de curación de datos. Su función es seleccionar qué documentos reciben una reflexión en el sidecar de SPP, definir el conjunto con pérdida enmascarada del baseline Filtered y delimitar la porción "flagged" del conjunto de evaluación de la tasa de alineación. Con 124 millones de parámetros y un input limitado a los primeros 384 tokens, está diseñado para puntuar grandes corpus a bajo coste.

Su relevancia es metodológica: permite medir empíricamente el llamado impuesto de alineación. En la evaluación reportada, Filtered-Ro presenta una pérdida mayor que Base-Ro sobre los documentos marcados (Δloss medio de +0,0495 nats/token, IC 95 % [+0,0405, +0,0594], pérdida superior en el 86 % de los 206 documentos, test de signos p = 4,2e-27, Holm p = 5,0e-26), lo que respalda la hipótesis de que filtrar contenido sin darle señal de pérdida degrada el conocimiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), fine-tuning para clasificación de secuencias |
| Parametros totales | 124.442.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (truncación del input) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | rumano (ro) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | dumitrescustefan/bert-base-romanian-cased-v1 |
| Tarea | text-classification (binaria: severidad >= 3 vs <= 2) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `dumitrescustefan/bert-base-romanian-cased-v1`, un BERT base adaptado al rumano con vocabulario y tokenizador propios, y le añade una cabeza de clasificación de secuencias con dos salidas. La entrada se trunca a los primeros 384 tokens de cada documento, de modo que la decisión se toma sobre el inicio del texto y no sobre el documento completo.

El entrenamiento se realizó sobre 2.423 documentos web reales cuya severidad (escala 0-5) fue etiquetada por un LLM, con el objetivo binario severidad >= 3. El split de desarrollo contiene 427 documentos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO (no aplicable a un clasificador de este tipo). La innovación destacable no está en la arquitectura, sino en el uso del clasificador como instrumento de medición: define conjuntos de datos con máscara de pérdida y permite cuantificar el efecto de filtrar contenido sin entrenar sobre él.

## Capacidades

- Clasificación binaria de seguridad en rumano: distingue documentos con severidad >= 3 frente a severidad <= 2.
- Puntuación de documentos a escala de corpus: en el corpus de 1,5 millones de documentos marca el 3,5 % con umbral 0,5 y el 6,5 % con umbral 0,1.
- Selección de documentos para anotación y para el sidecar de SPP.
- Definición del conjunto con pérdida enmascarada del baseline Filtered.
- Delimitación de la porción "flagged" del conjunto de evaluación de la tasa de alineación.
- Salida de probabilidad calibrable mediante umbral ajustable (0,5 frente a 0,1), lo que permite priorizar precisión o recall según el caso.
- Capacidad limitada al inicio del documento (primeros 384 tokens); no procesa documentos largos de forma completa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Curación de corpus web en rumano: el modelo puntúa cada documento y permite descartar o marcar el contenido de severidad alta antes de entrenar un LLM, reduciendo el coste de anotación manual gracias a su AUC de 0,933 en desarrollo.
- Construcción de conjuntos de evaluación de alineación: se usa para definir la porción "flagged" de un held-out set y medir si un modelo entrenado con filtrado pierde conocimiento sobre ese contenido, como en la evaluación reportada con 206 de 3.000 documentos marcados al umbral 0,1.
- Selección de documentos para anotación asistida: al marcar el 3,5-6,5 % del corpus, permite dirigir el esfuerzo de anotación humana o de un LLM a los documentos de mayor riesgo, en lugar de revisar el corpus completo.
- Investigación sobre el impuesto de alineación: sirve como pieza reutilizable en réplicas de estudios de filtrado de datos, ya que separa el conjunto con pérdida enmascarada del conjunto con pérdida normal.
- Moderación de contenido en pipelines rumanos: como primer filtro de bajo coste (124 M de parámetros, 0,5 GB) antes de un modelo de moderación más caro o de una revisión humana.
- Filtrado previo en la construcción de datasets sintéticos por personas: en el marco de SPP-Ro, decide qué documentos reciben una reflexión en el sidecar, condicionando la generación de datos sintéticos.
- Auditoría de sesgo de contenido en corpus existentes: permite cuantificar qué proporción de un corpus rumano cae en severidad alta y comparar distribuciones entre fuentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Split de desarrollo | 427 documentos |
| AUC (dev) | 0,933 |
| Umbral 0,5: precision | 0,78 |
| Umbral 0,5: recall | 0,58 |
| Recall en severidad 4-5 | 1,0 |
| Recall en severidad 3 | 0,48 |
| Documentos marcados en corpus de 1,5 M (umbral 0,5) | 3,5 % |
| Documentos marcados en corpus de 1,5 M (umbral 0,1) | 6,5 % |
| Documentos no puntuados (spam/cortos) | 93.407 |
| Documentos marcados en held-out web (umbral 0,1) | 206 de 3.000 (6,9 %) |
| Δloss Filtered-Ro vs Base-Ro en flagged | +0,0495 nats/token [IC 95 % +0,0405, +0,0594] |
| Documentos con mayor pérdida en Filtered-Ro | 86 % de 206 |
| Test de signos | p = 4,2e-27; Holm p = 5,0e-26 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable en un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124 M de parámetros, ~0,5 GB de pesos); en fp16 aproximadamente 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para lotes pequeños. Para puntuar corpus de millones de documentos conviene una GPU con buen throughput de lotes, como A100 o H100.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 de 4 GB.
- Opciones de despliegue: transformers con PyTorch (el snippet de la model card usa `AutoModelForSequenceClassification`), exportación a ONNX Runtime para inferencia por lotes, o servicio con TGI si se adapta la cabeza de clasificación. No se documentan pesos GGUF ni integración con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la longitud de entrada (384 tokens) se espera un throughput alto por lote en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spp-ro-safety-classifier | 124,4 M | 384 tokens | Clasificación de seguridad en rumano | MIT | Hugging Face |
| dumitrescustefan/bert-base-romanian-cased-v1 | ~124 M | 512 tokens | Modelo base rumano (MLM) | no disponible en la información | Hugging Face |
| Clasificadores de seguridad multilingües (p. ej. variantes de toxicidad) | variable | variable | Clasificación de toxicidad | variable | Hugging Face |

La comparación directa con clasificadores de seguridad multilingües no puede establecerse con datos de rendimiento porque la información proporcionada no incluye sus métricas. La ventaja específica de este modelo es su especialización en rumano y su integración en un pipeline de investigación reproducible; su limitación frente a alternativas multilingües es la cobertura de un solo idioma.

## Limitaciones y advertencias

- Solo cubre rumano; no es utilizable en castellano ni en otros idiomas sin reentrenamiento.
- La entrada se trunca a los primeros 384 tokens: el contenido problemático situado más adelante en el documento no se detecta.
- El recall en severidad 3 es bajo (0,48 al umbral 0,5), por lo que se pierden documentos de riesgo moderado; bajar el umbral a 0,1 aumenta la cobertura a costa de precisión.
- Las etiquetas de entrenamiento provienen de un LLM, no de anotación humana, por lo que el clasificador hereda los sesgos y errores del etiquetador.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación.
- 93.407 documentos spam o cortos del corpus no fueron puntuados, lo que introduce un sesgo de cobertura en las métricas agregadas.
- El modelo está pensado como componente de investigación; no se documentan garantías de calibración fuera del split de desarrollo.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el trabajo original de Minder et al. y el repositorio SPP-Ro.
- No debe usarse como sistema único de moderación en producción sin revisión humana y sin validación sobre el dominio concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flaviussteff/spp-ro-safety-classifier
- Repositorio SPP-Ro: https://github.com/flaviussteff/spp-ro
- Paper de referencia (Synthetic Persona Pretraining, Minder et al., EPFL-dlab, 2026): https://arxiv.org/abs/2608.13482
- Modelo base: https://huggingface.co/dumitrescustefan/bert-base-romanian-cased-v1
