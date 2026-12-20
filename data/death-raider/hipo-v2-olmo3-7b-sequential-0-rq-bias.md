# Death-Raider/HiPO-v2-Olmo3-7B-sequential-0-Rq-bias

## Resumen

HiPO-v2-Olmo3-7B-sequential-0-Rq-bias es un checkpoint de investigación publicado por el usuario Death-Raider dentro de una serie de diez modelos entrenados para HiPO (Hierarchical Preference Optimization), un método de optimización de preferencias por segmentos descrito en el paper arXiv 2604.20140. El modelo parte de allenai/Olmo-3-7B-Instruct-SFT y aplica una etapa de DPO con sesgo hacia el segmento Rq (pregunta reformulada), con pesos de pérdida 0.6/0.15/0.15/0.1 sobre los segmentos Rq, Mt, Ra y la respuesta completa.

Se trata de un modelo de 7.298.011.136 parámetros (aproximadamente 7,3 mil millones) orientado a generación de texto y razonamiento matemático en inglés, con licencia Apache 2.0. No es un asistente de propósito general: el propio autor lo describe como un checkpoint de investigación cuyos resultados, incluidos los negativos, se reportan tal cual se midieron. Su relevancia es metodológica, como evidencia empírica sobre si el entrenamiento por preferencias segmentado en formato Rq/Mt/Ra mejora o degrada el razonamiento matemático respecto al modelo base.

El modelo presenta un resultado notable: rinde por debajo de su modelo base en la evaluación principal (41,7 frente a 48,9 de media en cinco benchmarks de matemáticas con prompt few-shot) y sufre colapso de formato, escribiendo la estructura Rq/Mt/Ra en el 0 % de las respuestas. Es, por tanto, un caso de estudio sobre los límites del DPO segmentado más que una herramienta lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3), no disponible el detalle exacto de capas y dimensiones |
| Parámetros totales | 7.298.011.136 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el repo ocupa 14,6 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de allenai/Olmo-3-7B-Instruct-SFT, que actúa además como referencia congelada para las pérdidas de preferencia. El entrenamiento consiste en una etapa de DPO con β = 0,2 aplicado por segmento (Rq, Mt, Ra) y a la respuesta completa, combinando las pérdidas con pesos de etapa. En este checkpoint concreto los pesos son 0.6 para Rq, 0.15 para Mt, 0.15 para Ra y 0.1 para la respuesta completa, con una tasa de aprendizaje de 1e-05.

Los datos son 1.995 pares de preferencia (más 399 en held-out) de preguntas de matemáticas. Cada respuesta se divide en tres segmentos: Rq (pregunta reformulada), Mt (método o razonamiento) y Ra (respuesta), con una versión elegida y otra rechazada de cada uno. Una auditoría posterior estima que entre el 10 % y el 15 % de las filas emparejan una consulta con la respuesta de una pregunta distinta. Las etiquetas de segmento (Rq:, Mt:, Ra:) no intervienen en ninguna pérdida. El entrenamiento usó batch 4, hasta 5 épocas por etapa, plantilla de chat, y se conservó la época con menor pérdida en held-out; en este caso se ejecutaron 4 épocas y se conservó la 3 (pérdidas held-out por época: 0,246, 0,177, 0,169 y 0,170). La pérdida held-out por segmento en la época conservada fue Rq 0,173, Mt 0,198, Ra 0,143 y full 0,136.

La serie completa consta de 1 modelo SFT, 4 ejecuciones de preferencia de objetivo único desde el modelo base (DPO de respuesta completa, solo Rq, solo Mt, solo Ra) y 5 etapas secuenciales de HiPO (Rq-bias, Mt-bias, Ra-bias, full-bias y balanced), donde cada etapa parte del checkpoint conservado de la anterior. Este checkpoint es la etapa Rq-bias, la primera de las secuenciales.

## Capacidades

- Generación de texto en inglés con plantilla de chat.
- Razonamiento matemático de nivel escolar y de competición (GSM8K, MATH-500, Gaokao-2023-EN, MinervaMath, AIME-24).
- Resolución de problemas aritméticos multi-paso con razonamiento en prosa.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso estructurado: no disponible como capacidad entrenada; el formato Rq/Mt/Ra no se mantiene en la práctica.
- Capacidades multilingües: solo inglés.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación sobre optimización de preferencias: el modelo sirve como punto de comparación en estudios sobre DPO segmentado, permitiendo medir el efecto de sesgar la pérdida hacia el segmento Rq frente a Mt, Ra o la respuesta completa.
- Reproducción de experimentos de la serie HiPO: al estar documentados los pesos de pérdida, la tasa de aprendizaje y las épocas, se puede replicar la etapa Rq-bias sobre allenai/Olmo-3-7B-Instruct-SFT y verificar las cifras reportadas.
- Análisis de colapso de formato: es un caso práctico para estudiar por qué un modelo entrenado con datos etiquetados Rq/Mt/Ra deja de emitir esas etiquetas cuando estas no reciben pérdida, y para diseñar regularizadores de formato.
- Auditoría de calidad de datasets de preferencias: el hallazgo de que un 10-15 % de las filas emparejan pregunta y respuesta de preguntas distintas lo convierte en un ejemplo útil para ilustrar la necesidad de controles de alineación en pares de preferencia.
- Evaluación de robustez en matemáticas: con 430 preguntas de cinco benchmarks y tres formatos de prompt (few-shot, zero-shot e instrucción de formato), sirve como banco de pruebas para medir sensibilidad al prompt en modelos de 7B.
- Línea base negativa en ablaciones: al rendir por debajo de su modelo base (41,7 frente a 48,9 de media con few-shot), resulta adecuado como control en experimentos que comparen métodos de preferencia.
- Estudio de la relación entre pérdida held-out y rendimiento downstream: las pérdidas por segmento y por época están publicadas, lo que permite correlacionarlas con la precisión en benchmarks.

## Benchmarks y rendimiento

Evaluación sobre 430 preguntas: las primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, más las 30 de AIME-24. Decodificación greedy, 1.024 tokens nuevos, plantilla de chat, una semilla. La precisión usa un re-grader (math_verify más comprobación numérica de la respuesta final).

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| Few-shot con ejemplos resueltos (evaluación principal) | 75,0 | 66,0 | 44,0 | 20,0 | 3,3 | 41,7 | 27,7 |
| Zero-shot (solo pregunta) | 70,0 | 73,0 | 55,0 | 38,0 | 3,3 | 47,9 | 44,1 |
| Instrucción pidiendo formato Rq/Mt/Ra | 78,0 | 64,0 | 41,0 | 19,0 | 6,7 | 41,7 | 34,3 |

Comparación emparejada contra allenai/Olmo-3-7B-Instruct-SFT en las mismas 430 preguntas (aciertos de este modelo que el base falla / viceversa, test de signos):

| Prompt | Aciertos / fallos frente al base | p |
|---|---|---|
| Few-shot con ejemplos resueltos | +35 / -69 | 0,00111 |
| Zero-shot | +24 / -39 | 0,0769 |
| Instrucción de formato Rq/Mt/Ra | +44 / -67 | 0,0363 |

Forma de la respuesta con el prompt few-shot:

| Métrica | Valor |
|---|---|
| Usa el formato Rq/Mt/Ra | 0,0 % de las respuestas |
| Longitud mediana de respuesta | 936 caracteres |
| Corte por límite de tokens (estimado) | 2,6 % |
| Bucle de repetición | 0,5 % |
| Juez Claude Sonnet (rúbrica de 11 métricas, correcto = Final Answer Correctness >= 5) | 47,5 % correcto, media de rúbrica 6,63 / 10 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14,6 GB de pesos, por lo que se necesitan alrededor de 16 GB de VRAM como mínimo (el repo ocupa 14,6 GB en safetensors).
- En cuantización de 8 bits, alrededor de 8 GB de VRAM; en 4 bits, alrededor de 4-5 GB, más overhead de contexto. Los tipos de cuantización concretos no están documentados en la información disponible.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en tarjetas de 8 GB o menos con cuantización de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti 16 GB).
- Opciones de despliegue: transformers (documentado en la model card), y por formato safetensors es compatible con vLLM y TGI; llama.cpp y Ollama requieren conversión previa a GGUF, no documentada en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-sequential-0-Rq-bias | 7,3B | no disponible | 41,7 media (few-shot); 47,9 (zero-shot) | Apache 2.0 | Hugging Face, 14 descargas |
| allenai/Olmo-3-7B-Instruct-SFT (modelo base) | 7B | no disponible | 48,9 media (few-shot); 47,9 en zero-shot del modelo derivado | no disponible en la información | Hugging Face |
| Otros modelos de la serie HiPO (Mt-bias, Ra-bias, full-bias, balanced) | 7,3B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face (serie de 10 modelos) |

El modelo base rinde por encima de este checkpoint en la evaluación principal (48,9 frente a 41,7), con una diferencia estadísticamente significativa a favor del base (p = 0,00111 en el test de signos). En zero-shot la diferencia no es significativa (p = 0,0769). No hay datos publicados en la información disponible para comparar con otros modelos de 7B de matemáticas ajenos a la serie.

## Limitaciones y advertencias

- Rinde por debajo de su modelo base en la evaluación principal: 41,7 frente a 48,9 de media con few-shot, con diferencia significativa (p = 0,00111).
- Colapso de formato: escribe la estructura Rq/Mt/Ra en el 0 % de las respuestas few-shot y responde en prosa plana incluso cuando se le pide el formato, porque las etiquetas de segmento no reciben pérdida durante el entrenamiento.
- Calidad de datos: se estima que entre el 10 % y el 15 % de las filas de preferencia emparejan una consulta con la respuesta de una pregunta distinta.
- Evaluación limitada: una sola semilla, 100 preguntas por benchmark (30 en AIME-24) y sin búsqueda de tasa de aprendizaje; las diferencias de pocos puntos entre modelos de la serie no son significativas.
- Sesgo de idioma: solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; el 47,5 % de corrección según el juez Claude Sonnet en la evaluación few-shot indica una tasa de error sustancial en razonamiento matemático.
- Problemas de generación: 2,6 % de respuestas cortadas por el límite de tokens y 0,5 % de bucles de repetición.
- Licencia Apache 2.0: permite uso comercial, pero el autor lo declara explícitamente un checkpoint de investigación, no un asistente de propósito general.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.
- Uso en producción desaconsejado por el propio autor dado el rendimiento inferior al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-0-Rq-bias
- Paper HiPO (arXiv 2604.20140): https://arxiv.org/abs/2604.20140
- Código MetaCognition: https://github.com/Death-Raider/MetaCognition
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
