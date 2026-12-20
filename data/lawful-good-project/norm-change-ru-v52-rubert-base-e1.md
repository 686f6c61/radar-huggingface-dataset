# lawful-good-project/norm-change-ru-v52-rubert-base-e1

## Resumen

Norm Change RU v5.2 — ruBERT-base E1 es un modelo de clasificación de texto en ruso desarrollado por lawful-good-project, obtenido mediante fine-tuning del encoder `ai-forever/ruBert-base` (12 capas, 178 millones de parámetros) sobre el dataset `lawful-good-project/norm-change-ru-full`. Su tarea es predecir si una norma o artículo legal ruso experimentará un cambio normativo en un horizonte de 12 meses, devolviendo un único logit cuya sigmoide se interpreta como puntuación de probabilidad de cambio.

El modelo es el resultado del experimento preregistrado E1, en el que se comprobó la hipótesis de que un ruBERT-base de 12 capas superaría a la línea base v4 basada en RuBERT-tiny2 en un holdout natural. Los tres gates preregistrados se superaron (calibración, test y ensemble), con una mejora moderada pero consistente en AP medio (de 0,18455 a 0,19445) y en el ensemble de tres vías (de 0,2389 a 0,24365). Se publica explícitamente como modelo de investigación, no como modelo de producción ni como asesoramiento jurídico.

Su relevancia radica en que aborda una tarea de análisis predictivo legal en ruso con protocolo de selección estricto (selección de época únicamente sobre calibración natural, test evaluado una sola vez) y con métricas de calibración reportadas (Brier, ECE), lo que lo hace útil como referencia metodológica en NLP jurídico más allá de su rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, 12 capas), fine-tuning de `ai-forever/ruBert-base` |
| Parametros totales | 178.308.097 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | ruso (ru) |
| Licencia | research-use-norm-change-ru-v52-e1 (licencia `other` definida por el autor; modelo base Apache-2.0) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `ai-forever/ruBert-base` (revisión `05f37a2ca9e333fd18f30cd0c96c68d274793c69`), un encoder BERT de 12 capas y 178 millones de parámetros preentrenado para ruso por el equipo de ai-forever (Zmitrovich et al., arXiv:2309.10931). Sobre esa base se añade una cabeza de clasificación para sequence classification con salida de un único logit, entrenada con pérdida BCE ponderada (pesos recortados a [0, 20] y normalizados a media 1) para la tarea binaria de predicción de cambio normativo.

El entrenamiento se realizó sobre `train_roles_v4` con 651.658 filas, con splits de calibración (225.343 regionales / 161.527 federales) y test (210.194 regionales / 161.540 federales) disjuntos a nivel de documento. Hiperparámetros: max_len 192, batch efectivo 64 (32 × grad_accum 2), 2 épocas, lr 2e-5, weight decay 0,01, warmup 6 %, optimizador AdamW con decaimiento lineal y gradient clipping 1.0, precisión AMP fp16, semilla 42, entrenado en una Kaggle Tesla T4 durante 17.045 segundos (4 h 44 min). La época se seleccionó exclusivamente por AP ponderado medio en calibración natural (época 2: 0,1866 frente a 0,1830 de la época 1), y el test se evaluó una sola vez tras restaurar la época 2. No se documenta RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación binaria de texto jurídico en ruso: recibe una norma o artículo y devuelve un logit cuya sigmoide indica la probabilidad de cambio normativo en 12 meses.
- Procesamiento de entradas de hasta 192 tokens, adecuado para artículos y fragmentos normativos.
- Modelo calibrado: el autor reporta Brier 0,0966 y ECE(10) 0,0065 en regional, y Brier 0,0576 y ECE(10) 0,0068 en federal para el modelo individual.
- Integración con el ecosistema transformers (`AutoTokenizer`, `AutoModelForSequenceClassification`) y con text-embeddings-inference / endpoints compatibles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido: es un clasificador de secuencia puro.
- Multilingüe: no; únicamente ruso.
- Agregación a nivel de documento para instantáneas con múltiples normas debe realizarse externamente (el modelo puntúa norma a norma).

## Casos de uso

- Priorización de revisión jurídica: ordenar artículos o normas por probabilidad de cambio en los próximos 12 meses para que los equipos legales centren su monitorización en los candidatos con mayor puntuación, usando la salida sigmoide como ranking.
- Señal auxiliar en sistemas de alerta normativa: integrar el logit como característica en un pipeline de seguimiento legislativo junto con reglas y fuentes externas, aprovechando que el modelo está calibrado (ECE inferior a 0,01).
- Componente de un ensemble tabular: el autor lo combina con HGB v4 y TF-IDF v4 en un ensemble de tres vías (`hgb+tfidf+rubert`) que alcanza AP medio 0,24365, por lo que puede reutilizarse como rama neuronal en arquitecturas similares.
- Investigación en NLP jurídico: servir como referencia reproducible (con `train.py`, `experiment_design.json` y métricas en el repositorio) para experimentos de predicción de cambio normativo con protocolo preregistrado.
- Filtrado previo en corpus legales: descartar o marcar documentos con baja probabilidad de cambio antes de un análisis más costoso (por ejemplo, revisión humana o modelos generativos), reduciendo el volumen a examinar.
- Evaluación de calibración en producción experimental: al reportar Brier y ECE, es adecuado para estudiar técnicas de calibración y umbralización en tareas jurídicas antes de escalar a un sistema real.
- Análisis comparativo regional frente a federal: el modelo reporta métricas separadas para ambos segmentos, lo que permite usarlo en estudios que comparen dinámica normativa regional y federal en Rusia.

## Benchmarks y rendimiento

Datos del test natural v5 (design-weighted, evaluación one-shot):

| Modelo | AP regional | ROC regional | AP federal | ROC federal |
|---|---:|---:|---:|---:|
| tiny2 v4 baseline | 0,2687 | 0,7141 | 0,1004 | 0,6368 |
| E1 ruBERT-base | 0,2820 | 0,7156 | 0,1069 | 0,6579 |
| Delta (E1 − baseline) | +0,0133 | +0,0015 | +0,0065 | +0,0211 |

AP medio en test: 0,18455 (baseline) → 0,19445 (E1), delta +0,00990.

Métricas adicionales de E1: regional weighted P@10 % 0,3330, R@10 % 0,2791, Brier 0,0966, ECE(10) 0,0065; federal P@10 % 0,1259, R@10 % 0,2014, Brier 0,0576, ECE(10) 0,0068.

Ensemble de tres vías tras refit en calibración (`hgb+tfidf+rubert`):

| Métrica | v4 previo | Ensemble E1 | Delta |
|---|---:|---:|---:|
| AP regional | 0,3440 | 0,3534 | +0,0094 |
| AP federal | 0,1338 | 0,1339 | +0,0001 |
| AP medio | 0,2389 | 0,24365 | +0,0047 |
| ROC regional | 0,7853 | 0,7884 | +0,0031 |
| ROC federal | 0,7146 | 0,7189 | +0,0043 |

Gates preregistrados: G1 calibración (AP ponderado medio ≥ 0,1823) → 0,1866, superado; G2 test (AP medio > 0,18455 y ambos segmentos por encima de la línea base) → 0,19445, superado; G3 ensemble (AP medio > 0,2389) → 0,24365, superado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 para los pesos (tamaño del repositorio 0,7 GB); en fp16 alrededor de 0,36 GB, más overhead de activaciones para secuencias de hasta 192 tokens, lo que sitúa el consumo práctico por debajo de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó en una Kaggle Tesla T4, y la inferencia es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños, dado el tamaño del modelo.
- Opciones de despliegue: transformers (referencia del autor), text-embeddings-inference (etiqueta `text-embeddings-inference` presente en el Hub), endpoints compatibles; también es convertible a ONNX o cuantizable con herramientas estándar, aunque el autor no documenta estos flujos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo reporta el tiempo de entrenamiento (17.045 s en T4), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Norm Change RU v5.2 ruBERT-base E1 | 178 M | 192 tokens | Clasificación de cambio normativo (ru) | research-use-norm-change-ru-v52-e1 | Hugging Face |
| tiny2 v4 baseline (RuBERT-tiny2) | no disponible | no disponible | Clasificación de cambio normativo (ru) | no disponible | Referenciado en la model card |
| `ai-forever/ruBert-base` | 178 M | 512 tokens (estándar BERT) | Encoder preentrenado ruso (base) | Apache-2.0 | Hugging Face |

El baseline tiny2 v4 obtiene AP regional 0,2687 y federal 0,1004 en test, frente a 0,2820 y 0,1069 del modelo E1, con un tamaño de modelo presumiblemente muy inferior (RuBERT-tiny2). El modelo base `ai-forever/ruBert-base` no es directamente comparable en tarea, pero comparte arquitectura y tamaño y es la referencia de preentrenamiento. No se dispone de datos de otros clasificadores jurídicos rusos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación (research/P0): no es una evaluación con anotación humana gold ni asesoramiento jurídico, y no está pensado para producción.
- El test natural es un holdout natural equilibrado, no gold; la completitud de eventos (246.989 positivos desconocidos) no está cerrada, lo que puede sesgar las métricas.
- Licencia y derechos sobre los datos originales no han completado revisión legal; el modelo se publica como research-use y su licencia (`research-use-norm-change-ru-v52-e1`) restringe el uso comercial. El modelo base es Apache-2.0, pero la licencia derivada es distinta.
- Las cabezas contextuales, de documento y multitarea no forman parte de E1; no se realizó comparación con el ensemble contextual completo.
- Un solo seed y sin intervalos de confianza por cluster-bootstrap para E1 (test preregistrado único); la mejora es pequeña y requiere validación externa.
- El dataset core v5.2 es un case-control con tope, no de prevalencia natural, por lo que las probabilidades absolutas pueden no reflejar prevalencias reales.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos/negativos en la clasificación; la calibración reportada es sobre los splits del autor y puede degradarse en dominios distintos.
- Limitación de idioma: solo ruso; entradas en otros idiomas no están soportadas.
- Limitación de contexto: 192 tokens, insuficiente para documentos legales completos; requiere truncado o agregación por norma.

## Enlaces

- Hugging Face: https://huggingface.co/lawful-good-project/norm-change-ru-v52-rubert-base-e1
- Dataset: https://huggingface.co/datasets/lawful-good-project/norm-change-ru-full
- Modelo base: https://huggingface.co/ai-forever/ruBert-base
- Paper del modelo base (Zmitrovich et al.): https://arxiv.org/abs/2309.10931
- Kaggle kernel del experimento: `apollinariat/norm-change-ru-v52-rubert-base-e1`
- Dataset de entrenamiento en Kaggle: `apollinariat/norm-change-ru-v52-neural-v4`
- Dataset del modelo base en Kaggle: `apollinariat/ai-forever-rubert-base`
