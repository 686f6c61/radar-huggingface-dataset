# classla/xlm-r-rogsent-si

## Resumen

`xlm-r-rogsent-si` es un modelo de clasificación de sentimiento para esloveno, desarrollado por el grupo CLASSLA (Jožef Stefan Institute), especializado en diálogo conversacional y, más concretamente, en texto procedente de transcripción automática de voz (ASR). Se construye mediante ajuste fino del modelo base `classla/xlm-r-parlasent`, un XLM-RoBERTa Large entrenado originalmente sobre oraciones parlamentarias escritas, que aquí se adapta al dominio del habla espontánea usando el corpus ROG-Dialog v2.

El modelo resuelve un problema concreto: el análisis de sentimiento en conversaciones habladas en esloveno, donde el texto de entrada suele ser ruidoso (errores de ASR, puntuación ausente, turnos de habla). En lugar de una clasificación discreta, produce una regresión escalar sobre la escala ordinal ParlaSent de 0 a 5, que en evaluación se redondea y se colapsa a tres clases (negativo, neutro, positivo) para calcular macro F1.

Arquitectura transformer encoder (XLM-RoBERTa) con 559,9 millones de parámetros y una cabeza de regresión escalar. Es un modelo pequeño y desplegable en CPU, relevante para pipelines de análisis de opinión en medios audiovisuales, transcripciones parlamentarias y moderación de contenido en esloveno, un idioma con pocos recursos donde los modelos multilingües genéricos rinden de forma limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa Large) con cabeza de regresión escalar |
| Parametros totales | 559.891.457 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (XLM-RoBERTa); entrenamiento con max_length=128 |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantización vía herramientas externas) |
| Idiomas soportados | Esloveno (sl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `classla/xlm-r-parlasent`, un XLM-RoBERTa Large ajustado previamente para sentimiento parlamentario en esloveno sobre la escala ordinal 0–5 de ParlaSent. Sobre esa base se añade una cabeza de regresión escalar y se ajusta con el corpus ROG-Dialog v2 (aproximadamente 13.000 filas de diálogo hablado esloveno con transcripción gold), usando la receta `epochs=4 · lr=8e-6 · max_length=128`. La salida es un valor continuo en [0, 5] que en inferencia se redondea y se recorta a enteros, y luego se colapsa a tres clases para el cálculo de macro F1.

El autor documenta varias rondas de experimentación: una primera con barrido de hiperparámetros comparando XLM-R Large con las líneas base de ParlaSent, una segunda para seleccionar la receta sobre rejillas gold/ASR, y una tercera con ablación de ventana de contexto mediante marcadores de hablante y objetivo, que resultó negativa. Una repetición posterior con turnos separados por token `</s>` y ventanas de 10, 20 y 30 también fue negativa, cerrando la línea de investigación sobre contexto. El ajuste publicado entrena únicamente con ROG-Dialog gold; las variantes ASR y las mezclas gold+ASR se probaron y no superaron la receta gold-only en el ancla ROG-asr-full (mejor celda ASR-train = 0,460; mejor mezcla = 0,445; gold-only = 0,467). ParlaSent y ParlaSpeech-SI se reservan como fuentes de evaluación held-out.

## Capacidades

- Regresión de sentimiento ordinal en esloveno sobre escala 0–5 (0 = predominantemente negativo, 5 = predominantemente positivo).
- Clasificación colapsada a tres clases (negativo, neutro, positivo) tras redondeo y recorte.
- Diseñado específicamente para texto conversacional y transcripciones ASR, tolerando ruido de reconocimiento de voz.
- Procesamiento de oraciones y turnos cortos (entrenado con max_length=128).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multimodales (sin visión ni audio; solo texto).
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Análisis de sentimiento en transcripciones de reuniones y debates: el modelo procesa turnos de habla procedentes de ASR y devuelve una puntuación de sentimiento por intervención, adecuado porque fue entrenado sobre ROG-Dialog gold y evaluado sobre la variante ASR del mismo corpus.
- Monitorización de opinión en medios audiovisuales eslovenos: integrado tras un pipeline de reconocimiento de voz, permite agregar la polaridad de las intervenciones a lo largo de un programa y detectar segmentos negativos o positivos.
- Análisis de debates parlamentarios hablados: complementa a `xlm-r-parlasent` (orientado a texto escrito) cubriendo la variante oral; la evaluación sobre ParlaSpeech-SI matched alcanza macro F1 de 0,690, el mejor resultado entre los conjuntos de evaluación.
- Moderación de contenido en plataformas de audio en esloveno: clasificación rápida de fragmentos transcritos para priorizar revisión humana de intervenciones con polaridad negativa.
- Investigación en lingüística computacional del esloveno: modelo de referencia para estudiar sentimiento en diálogo frente a texto escrito, con métricas documentadas por conjunto y por semilla.
- Enriquecimiento de datasets conversacionales: etiquetado automático de sentimiento a escala sobre corpus de diálogo esloveno para tareas posteriores (resumen, detección de toxicidad, análisis de dinámica de grupo).
- Despliegue en CPU o GPU modesta: con 560 M de parámetros, cabe en entornos sin GPU dedicada, lo que facilita su uso en servicios de análisis de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor (checkpoint semilla 42; media ± σ sobre 5 semillas). Métrica principal: macro F1_3 (colapso a 3 clases desde la escala ordinal redondeada de 6 niveles).

| Conjunto de evaluación | n | F1_3 media ± σ (n=5) | F1_3 (s42) | MAE (s42) |
|---|---:|---:|---:|---:|
| ROG-gold-full | 2233 | 0,453 ± 0,037 | 0,487 | 0,810 |
| ROG-gold-2s | 434 | 0,547 ± 0,072 | 0,591 | 0,773 |
| ROG-asr-full | 2233 | 0,437 ± 0,024 | 0,467 | 0,833 |
| ParlaSent-test | 366 | 0,543 ± 0,061 | 0,538 | 0,987 |
| ParlaSpeech-matched | 295 | 0,700 ± 0,060 | 0,690 | 0,515 |

Correlación de Spearman ρ (escala ordinal 0–5, más informativa que F1_3):

| Conjunto de evaluación | n | ρ media ± σ (n=5) | ρ (s42) |
|---|---:|---:|---:|
| ROG-gold-full | 2233 | 0,251 ± 0,005 | 0,255 |
| ROG-gold-2s | 434 | 0,416 (s42) | 0,416 |
| ROG-asr-full | 2233 | no disponible | 0,222 |

Los valores de ρ para ROG-gold-2s y ROG-asr-full se han extraído del model-index; la media ± σ solo está publicada para ROG-gold-full en la información disponible. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 2,2 GB de pesos; en fp16, alrededor de 1,1 GB. Con overhead de activaciones y batch pequeño, cabe holgadamente en 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB (RTX 3050, RTX 4060, T4, L4). Para alto throughput, A100 o H100 con batching grande.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más; también funciona en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (Pipeline de text-classification), Text Embeddings Inference (el modelo declara `text-embeddings-inference` y `endpoints_compatible`), ONNX Runtime, y servidores de inferencia compatibles con la API de Hugging Face. No se documenta soporte GGUF/llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (560 M de parámetros) se espera un throughput alto en GPU y aceptable en CPU con batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `classla/xlm-r-rogsent-si` | 559,9 M | 512 tokens | Diálogo hablado esloveno (ASR) | CC BY-SA 4.0 | Hugging Face |
| `classla/xlm-r-parlasent` | ~560 M | 512 tokens | Parlamentario escrito esloveno | no disponible en la información | Hugging Face |
| XLM-RoBERTa Large genérico | 559,9 M | 512 tokens | Multilingüe general | MIT (según el modelo original) | Hugging Face |

El modelo base `xlm-r-parlasent` es la alternativa natural para texto parlamentario escrito; el autor recomienda usarlo directamente para escritura formal no conversacional. Frente a un XLM-R Large genérico, este ajuste aporta especialización en esloveno conversacional y en ruido de ASR, a costa de perder cobertura multilingüe. No se dispone de comparaciones cuantitativas con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo esloveno: no debe aplicarse a otros idiomas, ya que el ajuste está especializado y el rendimiento fuera de dominio no está documentado.
- No recomendado para escritura formal no conversacional; para ese caso el autor indica usar `classla/xlm-r-parlasent` directamente.
- No apto para análisis de sentimiento basado en aspectos (aspect-based sentiment) de grano fino.
- Rendimiento modesto en el conjunto completo: macro F1_3 de 0,487 en ROG-gold-full y 0,467 en ROG-asr-full, con ρ de 0,255 y 0,222 respectivamente; la varianza entre semillas es apreciable (σ hasta 0,072 en ROG-gold-2s).
- El ruido de ASR degrada el rendimiento de forma clara: la caída de F1_3 entre gold-full y asr-full (0,487 → 0,467) y de ρ (0,255 → 0,222) debe tenerse en cuenta en producción.
- Las ablaciones de contexto con marcadores de hablante y con turnos separados por token `</s>` resultaron negativas; el modelo no aprovecha ventanas de contexto ampliadas en la configuración probada.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de calibración deficiente en la escala ordinal, especialmente en casos neutros.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir bajo la misma licencia las obras derivadas; revisar implicaciones antes de integrarlo en productos propietarios.
- Solo 22 descargas y 0 likes en el momento de la consulta: modelo de nicho con poca validación externa por la comunidad.
- No se documentan sesgos específicos en la información disponible; al entrenarse sobre diálogo parlamentario y hablado, puede heredar sesgos de esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/classla/xlm-r-rogsent-si
- Modelo base: https://huggingface.co/classla/xlm-r-parlasent
- Corpus ROG-Dialog v2 (CLARIN.SI): https://www.clarin.si/repository/xmlui/handle/11356/1948
- Dataset ParlaSent: https://huggingface.co/datasets/classla/parlasent
- Dataset ParlaSpeech-SI: https://huggingface.co/datasets/classla/parlaspeech-SI
- Artículo de referencia (arXiv:2309.09783): https://arxiv.org/abs/2309.09783
