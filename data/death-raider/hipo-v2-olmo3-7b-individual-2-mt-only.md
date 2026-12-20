# Death-Raider/HiPO-v2-Olmo3-7B-individual-2-Mt-only

## Resumen

HiPO-v2-Olmo3-7B-individual-2-Mt-only es un checkpoint de investigación publicado por el usuario Death-Raider dentro de una serie de diez modelos entrenados para HiPO (Hierarchical Preference Optimization), un método de optimización de preferencias por segmentos aplicado sobre `allenai/Olmo-3-7B-Instruct-SFT`. El modelo no es un asistente de propósito general: es una ejecución individual de DPO (β = 0,2) en la que toda la señal de preferencia se concentra exclusivamente en el segmento Mt (método o razonamiento) de respuestas matemáticas, con pesos de pérdida Rq/Mt/Ra/full de 0,0/1,0/0,0/0,0.

La relevancia es metodológica más que de producto: sirve para aislar el efecto de optimizar únicamente la cadena de razonamiento frente a optimizar la pregunta reformulada, la respuesta final o la respuesta completa, y para documentar resultados negativos de forma transparente. El modelo base tiene 7.298.011.136 parámetros, ventana de contexto no disponible en la información proporcionada, licencia Apache 2.0 y soporte únicamente en inglés.

Los resultados publicados por el autor muestran que este checkpoint rinde por debajo de su modelo base en la evaluación principal (43,8 de media frente a 48,9), con una diferencia estadísticamente significativa en el prompt few-shot (+23/-51, p = 0,00152). Es, por tanto, un artefacto de estudio de ablación, no un modelo recomendado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3, según el modelo base `allenai/Olmo-3-7B-Instruct-SFT`; detalles internos no disponibles) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (no es MoE; dato no disponible en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión completa; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`; tamaño del repo 14,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/Olmo-3-7B-Instruct-SFT`, que actúa a la vez como punto de inicio y como modelo de referencia congelado para la pérdida de preferencia. El entrenamiento se realizó sobre 1.995 pares de preferencia de preguntas matemáticas (399 adicionales reservados para validación). Cada respuesta se divide en tres segmentos: Rq (pregunta reformulada), Mt (método y razonamiento) y Ra (respuesta final), con una versión elegida y una rechazada para cada uno. Una auditoría posterior estima que entre el 10 % y el 15 % de las filas emparejan una consulta con la respuesta de otra pregunta distinta, lo que introduce ruido en la señal de preferencia.

La pérdida es DPO con β = 0,2 aplicada por segmento y a la respuesta completa, ponderada por etapa. En este checkpoint concreto los pesos son 0,0 para Rq, 1,0 para Mt, 0,0 para Ra y 0,0 para la respuesta completa, de modo que solo el razonamiento recibe gradiente. Las etiquetas de segmento (`Rq:`, `Mt:`, `Ra:`) no intervienen en ningún término de la pérdida. El entrenamiento usó batch de 4, hasta 5 épocas por etapa, plantilla de chat y tasa de aprendizaje de 1e-06; se ejecutaron 3 épocas y se conservó la época 2, con pérdidas de validación por época de 0,104, 0,096 y 0,100. En la época conservada, la pérdida de validación por segmento fue Rq 0,713, Mt 0,096, Ra 0,604 y respuesta completa 0,122.

## Capacidades

- Generación de texto en inglés con plantilla de chat, heredada de OLMo 3 Instruct SFT.
- Razonamiento matemático paso a paso, con formato estructurado Rq/Mt/Ra cuando se solicita explícitamente en el prompt (96,5 % de las respuestas en la evaluación few-shot).
- Resolución de problemas aritméticos y de matemáticas de competición (GSM8K, MATH-500, Gaokao-2023-EN, MinervaMath, AIME-24 en el conjunto de evaluación del autor).
- Reformulación de la pregunta original como paso previo al razonamiento, aunque en este checkpoint ese segmento no fue optimizado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del modelo.
- Modo de pensamiento explícito con etiquetas think: no mencionado en la model card.
- Visión y audio: no disponibles.

## Casos de uso

- Estudio de ablación de DPO por segmentos: el checkpoint permite comparar el efecto de optimizar solo el razonamiento (Mt) frente a optimizar Rq, Ra o la respuesta completa, manteniendo constante el modelo base y los datos. Es su uso principal y el que declara el autor.
- Investigación sobre formato de salida estructurado: con un prompt que pida Rq/Mt/Ra, el modelo produce el formato en el 96,5 % de los casos, lo que lo hace útil para analizar cómo la optimización de preferencias afecta al cumplimiento de formatos impuestos por instrucción.
- Análisis de degradación por sobreoptimización: al comparar sus 43,8 puntos de media few-shot frente a los 48,9 del base, sirve como caso documentado de cómo una señal de preferencia estrecha (solo Mt, con datos parcialmente ruidosos) puede reducir el rendimiento global.
- Generación de trazas de razonamiento para conjuntos de datos sintéticos: las cadenas Mt producidas pueden usarse como material de partida para auditar o filtrar razonamientos matemáticos, siempre con verificación posterior mediante `math_verify` o comprobación numérica.
- Reproducción de experimentos de la serie HiPO: el autor publica el código en `Death-Raider/MetaCognition`, por lo que el checkpoint sirve para replicar la configuración (lr 1e-06, batch 4, 3 épocas, β = 0,2) y validar los resultados reportados.
- Evaluación comparativa de robustez de prompts: los tres regímenes de evaluación del autor (few-shot con ejemplos resueltos, zero-shot y prompt de formato Rq/Mt/Ra) muestran una dispersión de 41,7 a 51,2 puntos de media, lo que lo convierte en un banco de pruebas para medir sensibilidad al formato del prompt en modelos de 7B.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines con tool calling: la model card lo declara explícitamente un checkpoint de investigación y no un asistente de propósito general.

## Benchmarks y rendimiento

Conjunto de evaluación: 430 preguntas (primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, más las 30 de AIME-24). Decodificación greedy, 1.024 tokens nuevos, plantilla de chat, una sola semilla. La precisión se calcula con un re-evaluador (`math_verify` más comprobación numérica de la respuesta final).

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| Few-shot con ejemplos resueltos (evaluación principal) | 87,0 | 59,0 | 40,0 | 23,0 | 10,0 | 43,8 | 35,6 |
| Zero-shot (solo la pregunta) | 75,0 | 76,0 | 56,0 | 39,0 | 10,0 | 51,2 | 47,4 |
| Instrucción pidiendo formato Rq/Mt/Ra | 76,0 | 63,0 | 38,0 | 28,0 | 3,3 | 41,7 | 34,1 |

Comparación emparejada contra `allenai/Olmo-3-7B-Instruct-SFT` en las mismas 430 preguntas (aciertos de este modelo que el base falla / fallos de este modelo que el base acierta, test de signos):

| Prompt | Aciertos / fallos frente al base | p |
|---|---|---|
| Few-shot con ejemplos resueltos | +23 / -51 | 0,00152 |
| Zero-shot | +12 / -15 | 0,701 |
| Instrucción de formato Rq/Mt/Ra | +29 / -50 | 0,0238 |

Forma de las respuestas con el prompt few-shot: uso del formato Rq/Mt/Ra en el 96,5 % de las respuestas, longitud mediana de 572 caracteres, 0,0 % de respuestas cortadas por el límite de tokens (estimación) y 0,2 % de bucles de repetición.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ~14,6 GB de pesos en bf16/fp16): en torno a 15-16 GB solo para pesos, más memoria para caché KV y activaciones; no disponible una cifra oficial del autor.
- GPU recomendadas para precisión completa: A100 40 GB, H100 80 GB o L40S 48 GB para servir con margen; una RTX 4090 de 24 GB puede cargar los pesos en bf16 pero con poco margen para contexto largo.
- Cabe en GPU de consumo con cuantización: no se publican variantes GGUF ni cuantizadas en el repo; habría que generarlas localmente (por ejemplo, con llama.cpp o GPTQ/AWQ) a partir de los safetensors.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., torch_dtype="auto", device_map="auto")`, tal como indica la model card; el tag `endpoints_compatible` sugiere compatibilidad con la infraestructura de endpoints de Hugging Face. No se documentan recetas para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en la evaluación del autor (few-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-individual-2-Mt-only (este modelo) | 7,298B | No disponible | 43,8 | Apache 2.0 | Hugging Face, 8 descargas, 0 likes |
| allenai/Olmo-3-7B-Instruct-SFT (modelo base) | ~7B (no disponible el dato exacto) | No disponible | 48,9 | No disponible en la información proporcionada | Hugging Face (referenciado como base) |
| Otros checkpoints de la serie HiPO (Rq-only, Ra-only, full-response, 5 etapas secuenciales) | ~7B | No disponible | No disponible (el autor indica que las diferencias de pocos puntos no son significativas) | Apache 2.0 (serie) | Hugging Face, bajo el mismo autor |

No se dispone de datos de benchmarks de terceros ni de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base: 43,8 de media few-shot frente a 48,9 del base, con significación estadística en la evaluación principal (+23/-51, p = 0,00152) y en el prompt de formato (+29/-50, p = 0,0238). El propio autor lo señala como problema conocido.
- Ruido en los datos de entrenamiento: entre el 10 % y el 15 % de los pares de preferencia emparejan una consulta con la respuesta de otra pregunta distinta, lo que puede introducir sesgos en la señal de preferencia.
- Optimización estrecha: solo el segmento Mt recibe gradiente (pesos 0,0/1,0/0,0/0,0), por lo que los segmentos Rq y Ra no están optimizados y su calidad depende íntegramente del modelo base.
- Evaluación limitada: una sola semilla, 100 preguntas por benchmark (30 en AIME-24), sin búsqueda de tasa de aprendizaje. El autor advierte que las diferencias de pocos puntos entre modelos de la serie no son significativas.
- Riesgo de alucinación en matemáticas: la media exact-match es de 35,6 con few-shot y 34,1 con el prompt de formato, es decir, una fracción sustancial de respuestas no coincide exactamente con la respuesta de referencia; el re-evaluador usa `math_verify` más comprobación numérica.
- Bucles de repetición: 0,2 % de respuestas atascadas en bucles de repetición en la evaluación few-shot.
- Idioma: solo inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Contexto: longitud de contexto no disponible; no debe asumirse una ventana amplia sin verificarla en la configuración del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigación y el autor lo declara explícitamente no apto como asistente de propósito general.
- Sin soporte documentado de tool calling, agentes, visión ni audio; no debe integrarse en pipelines que dependan de estas capacidades.
- Metadatos de fecha: el registro del Hub indica creación el 2026-12-20 y el artículo referenciado es arXiv 2604.20140; estos identificadores deben verificarse en el origen antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-individual-2-Mt-only
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- Artículo HiPO (Hierarchical Preference Optimization): https://arxiv.org/abs/2604.20140
- Código del proyecto MetaCognition: https://github.com/Death-Raider/MetaCognition
