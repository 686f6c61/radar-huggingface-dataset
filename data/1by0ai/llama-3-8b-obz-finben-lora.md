# 1by0ai/Llama-3-8B-OBZ-FinBen-LoRA

## Resumen

obz-ai es un adaptador LoRA de rango 16 sobre el modelo base Meta-Llama-3-8B, desarrollado por el Centre of Applied AI Excellence de OneByZero (OBZ) y publicado por el usuario 1by0ai en Hugging Face. Está especializado en tres tareas de análisis de sentimiento financiero del benchmark FinBen: FPB (Financial PhraseBank), FiQA-SA y clasificación de titulares sobre el mercado del oro (Headlines). El adaptador entrena únicamente 41,9 millones de parámetros, el 0,52 % de los 8.030 millones del modelo base, y se entrenó en una sola GPU NVIDIA L40S de 48 GB.

El modelo resuelve la clasificación de sentimiento en textos financieros en inglés, una tarea donde los modelos generalistas rinden de forma mediocre: Llama 3 8B sin ajuste obtiene un F1 ponderado de 0,52 en FPB, mientras que este adaptador alcanza 0,877. Según los datos declarados por el autor, supera a GPT-4, Gemini Pro y Llama 2 70B en las tres tareas evaluadas, con 8,75 veces menos parámetros que Llama 2 70B.

Es relevante porque demuestra que un ajuste LoRA de bajo coste (1,73 dólares por ejecución en AWS on-demand, 55,8 minutos por ejecución) puede igualar o superar a modelos mucho mayores en tareas financieras verticales, y porque publica de forma transparente la metodología de evaluación, los splits y la eliminación de fugas entre entrenamiento y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B) con adaptador LoRA de rango 16 |
| Parametros totales | 8,03B en el modelo base; 41,9M entrenables en el adaptador (0,52 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima usada en entrenamiento; el modelo base soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en precisión de entrenamiento; el modelo base admite bfloat16, float16 y cuantizaciones estándar de llama.cpp/vLLM) |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | Adaptador PEFT/LoRA (librería peft); fusionable a safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre Meta-Llama-3-8B, en su versión base (no Instruct). La arquitectura subyacente es un transformer decoder-only con atención causal estándar; el adaptador se entrena con pérdida de entropía cruzada calculada únicamente sobre los tokens de la respuesta, con una longitud máxima de 512 tokens (prompt más respuesta). El entrenamiento duró 2 épocas y 1.222 pasos, con 3 semillas, en una NVIDIA L40S de 48 GB con un pico de memoria de 19,2 GB. Los hiperparámetros de LoRA (alpha, dropout, módulos objetivo y tasa de aprendizaje) no están publicados en la model card.

Los datos provienen de los splits oficiales de FinBen para FPB (3.100 train / 776 val / 970 test), FiQA-SA (750 / 188 / 235) y Headlines (71.892 / 10.269 / 20.547). Se eliminaron 509 filas de entrenamiento cuyo prompt era idéntico a uno de validación o test para evitar fugas. El conjunto por época quedó balanceado en 39.082 filas: FPB repetido 2 veces, FiQA-SA 4 veces y Headlines limitado a 30.000 filas aleatorias. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre respuestas de una palabra.

## Capacidades

- Clasificación de sentimiento financiero en tres clases (positive, negative, neutral) para frases de noticias financieras (FPB) y publicaciones y titulares financieros (FiQA-SA).
- Clasificación binaria (Yes / No) de titulares relacionados con el mercado del oro (Headlines).
- Generación de texto autoregresiva heredada del modelo base Llama 3 8B, aunque el ajuste está orientado a respuestas de una palabra.
- Razonamiento y conocimiento general limitados al modelo base; el adaptador no añade capacidades conversacionales.
- No soporta tool calling ni function calling de forma nativa (el modelo base no es Instruct y el adaptador no se entrenó para ello).
- No soporta modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingües: solo inglés; el ajuste se realizó exclusivamente sobre datos en inglés.
- No dispone de visión ni audio.

## Casos de uso

- Análisis de sentimiento de noticias financieras en tiempo real: el modelo clasifica frases extraídas de artículos en positive, negative o neutral con un F1 ponderado de 0,877 en FPB, adecuado para pipelines de monitorización de medios que procesan titulares y párrafos en inglés.
- Clasificación de publicaciones en foros y redes financieras: con un F1 de 0,875 en FiQA-SA, puede alimentar sistemas de alerta temprana sobre cambios de sentimiento en comunidades de inversores.
- Filtrado de titulares sobre materias primas: la tarea Headlines (AvgF1 de 0,979) permite construir clasificadores binarios de titulares relacionados con el oro para boletines o sistemas de seguimiento de mercado.
- Señales para modelos cuantitativos: el sentimiento clasificado puede agregarse por ventana temporal y usarse como feature en estrategias de trading o en modelos de riesgo.
- Enriquecimiento de bases de datos documentales: etiquetado masivo de corpus financieros históricos en inglés para construir índices de sentimiento consultables.
- Evaluación comparativa de modelos financieros: sirve como referencia reproducible en experimentos de FinBen gracias a la publicación de splits, prompts y código de métricas.
- Moderación y triaje de comunicados: clasificación rápida de comunicados de empresa para priorizar revisión humana según el tono detectado.

## Benchmarks y rendimiento

Datos declarados por el autor (media de 3 semillas en el split de test; el resto de filas provienen de la Tabla 3 del paper de FinBen, sin ajuste fino):

| Modelo | Tamaño | FPB F1 | FiQA-SA F1 | Headlines AvgF1 |
|---|---|---|---|---|
| obz-ai (Llama 3 8B + LoRA r16) | 8B | 0,877 | 0,875 | 0,979 |
| Llama 3 8B, ajuste completo (referencia del autor) | 8B | 0,873 | 0,865 | 0,980 |
| FinMA 7B (entrenado en estos datasets) | 7B | 0,88 | 0,79 | 0,97 |
| GPT-4 | n/a | 0,78 | 0,80 | 0,86 |
| Gemini Pro | n/a | 0,77 | 0,81 | 0,78 |
| Llama 2 70B | 70B | 0,73 | 0,83 | 0,63 |
| Llama 3 8B sin ajuste | 8B | 0,52 | 0,70 | 0,60 |

La comparación más directa es con FinMA 7B: obz-ai lidera en FiQA-SA (0,875 frente a 0,79) y Headlines (0,979 frente a 0,97) y queda 0,003 por debajo en FPB. Frente a Llama 3 8B sin ajuste, la mejora es de +0,357 en FPB, +0,175 en FiQA-SA y +0,379 en Headlines.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 requiere aproximadamente 16 GB de pesos más overhead de activaciones y KV cache; el adaptador LoRA añade unos 84 MB (41,9M parámetros en bfloat16). Con cuantización de 4 bits el modelo base baja a unos 5-6 GB.
- GPU recomendadas: NVIDIA L40S 48 GB (usada en entrenamiento, pico de 19,2 GB), A100 40/80 GB, H100, o GPUs consumer de 24 GB como RTX 4090 para inferencia en bfloat16.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantización de 4 bits del modelo base.
- Opciones de despliegue: transformers + peft (flujo de la model card), vLLM tras fusionar el adaptador con `merge_and_unload()`, y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF. TGI no está documentado para este adaptador.
- Latencia y throughput: no disponibles. La evaluación se realizó con decodificación greedy en vLLM, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FPB F1 | FiQA-SA F1 | Headlines AvgF1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| obz-ai (LoRA sobre Llama 3 8B) | 8B (41,9M entrenables) | 512 tokens en entrenamiento (8.192 del base) | 0,877 | 0,875 | 0,979 | llama3 | Hugging Face (adaptador PEFT) |
| FinMA 7B | 7B | No disponible | 0,88 | 0,79 | 0,97 | No disponible | Hugging Face |
| Llama 3 8B sin ajuste | 8B | 8.192 tokens | 0,52 | 0,70 | 0,60 | llama3 | Hugging Face (gated) |
| Llama 2 70B | 70B | 4.096 tokens | 0,73 | 0,83 | 0,63 | llama2 | Hugging Face (gated) |

obz-ai ofrece el mejor equilibrio entre tamaño y rendimiento en las tres tareas: iguala o supera a FinMA 7B con un adaptador de 41,9M parámetros y supera a modelos de 70B y a GPT-4 en los datos declarados. La contrapartida es un contexto de entrenamiento corto (512 tokens) y soporte exclusivo de inglés.

## Limitaciones y advertencias

- Sesgos conocidos: los datasets de FinBen tienen distribuciones de clases desbalanceadas (FPB: 59 % neutral, 29 % positive, 12 % negative; Headlines: 68 % no, 32 % yes), lo que puede sesgar las predicciones hacia las clases mayoritarias.
- Riesgo de alucinación: el modelo base Llama 3 8B puede generar texto libre; fuera del formato de prompt esperado, las respuestas no son fiables para clasificación.
- Limitaciones de contexto: el ajuste se realizó con 512 tokens máximo; textos más largos deben truncarse o dividirse, y el modelo no fue entrenado para manejar entradas extensas.
- Limitaciones de idioma: solo inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: la licencia llama3 impone condiciones de uso comercial (política de uso aceptable de Llama 3 y umbral de 700 millones de usuarios mensuales para licencia comercial separada). El modelo base meta-llama/Meta-Llama-3-8B está gated y requiere aceptar su licencia.
- Caveats para producción: los resultados no están verificados (`verified: false` en el model-index) y proceden del propio autor; el adaptador está entrenado sobre el modelo base, no Instruct, por lo que no sigue instrucciones conversacionales generales. No se publican hiperparámetros completos de LoRA (alpha, dropout, módulos objetivo, tasa de aprendizaje). El prompt debe seguir exactamente el formato de la model card (instrucción, `Text: ...`, `Answer:`) para obtener el rendimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1by0ai/Llama-3-8B-OBZ-FinBen-LoRA
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Paper de FinBen: https://arxiv.org/abs/2402.12659
