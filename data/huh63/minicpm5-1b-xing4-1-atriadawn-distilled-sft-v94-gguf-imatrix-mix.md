# hUh63/MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v94-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v94 (GGUF, imatrix-mix) es una reedición cuantizada en formato GGUF de un ajuste fino de comportamiento sobre el modelo base XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, que a su vez deriva de openbmb/MiniCPM5-1B. Lo publica el usuario hUh63 en Hugging Face bajo licencia Apache 2.0, con fecha de creación 25 de diciembre de 2026.

El propósito declarado del ajuste v94 es reparar una regresión concreta de la generación anterior: los problemas verbales aritméticos de varios pasos (estilo GSM8K) se respondían con un único número final, descartando la cadena de razonamiento intermedia. El autor reentrena la cadena de pasos con una receta mixta (soluciones CoT completas, respuestas compactas de una línea con ecuación y un conjunto de retención para seguimiento de formato, corrección factual y chat neutro). El modelo es un transformer denso de 1.080.632.832 parámetros (aproximadamente 1,08 mil millones), orientado a generación de texto en chino e inglés.

La relevancia inmediata es de tipo práctico: se distribuyen pesos cuantizados con matriz de importancia (imatrix) y mezcla dinámica por tensor, con el archivo Q5_K_M-imatrix-mix de 0,85 GB marcado como recomendado y verificado sobre una batería pública de 765 ítems. El repositorio ocupa 5,9 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de MiniCPM5-1B; detalles de atención y FFN no disponibles en la informacion proporcionada) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como longitud maxima declarada; las evaluaciones y la calibracion usan ventanas de 2048 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M con mezcla por tensor, Q4_K_M con mezcla por tensor |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); plantilla de chat en Jinja (chat_template_nothink.jinja) |

## Arquitectura y entrenamiento

El modelo subyacente es MiniCPM5-1B, un transformer denso de 1,08 mil millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones de atencion, tipo de atencion ni funcion de activacion, por lo que esos datos figuran como no disponibles. El ajuste v94 es SFT sobre el checkpoint XiaoDev antes citado, con el objetivo especifico de recuperar la cadena de pasos en problemas aritmeticos de varios pasos. La receta de datos combina soluciones CoT completas, respuestas compactas de una linea con la ecuacion y un conjunto de retencion que cubre seguimiento de formato, correccion de hechos y conversacion neutra. No se menciona en la informacion disponible el uso de RLHF, DPO ni recompensas por reglas.

La contribucion tecnica mas documentada es el pipeline de cuantizacion. Todos los ficheros cuantizados parten del mismo GGUF F16, usando una unica matriz de importancia y sobrescrituras de tipo por tensor (mezcla dinamica): los tensores sensibles se mantienen a mayor precision que el nivel nominal. La matriz se construyo con 12 segmentos de corpus, 14 ventanas y 2048 tokens de contexto, es decir, 344 064 tokens de calibracion, con `llama-imatrix --process-output --parse-special` para incluir la capa de salida y los tokens especiales. Se aplico ponderacion por tensor de ffn_down x1,25 y attn_output x1,2. Una matriz el doble de grande (18 segmentos, 336 ventanas, 688 000 tokens) produjo peor perplejidad con la misma mezcla y fue descartada. En la construccion del Q5_K_M recomendado, las matrices de embedding, attn_q, attn_k, attn_v, ffn_down, attn_output y la capa de salida se elevaron a q6_K; en la variante Q4_K_M de bajo bit, ademas, ffn_up y ffn_gate se subieron a q5_K.

## Capacidades

- Generacion de texto conversacional en chino e ingles con plantilla de chat sin modo "thinking" (chat_template_nothink.jinja), empleada en todas las evaluaciones del autor.
- Razonamiento aritmetico de varios pasos con cadena de razonamiento explicita en problemas verbales estilo GSM8K, tras la reparacion del ajuste v94.
- Aritmetica de un solo paso y respuesta directa con ecuacion compacta de una linea.
- Seguimiento de formato, correccion de hechos y conversacion neutra, reforzados mediante el conjunto de retencion del SFT.
- Comprension lectora y conocimiento general evaluados en MMLU, C-Eval, ARC-Challenge, HellaSwag, PIQA, OBQA y TruthfulQA.
- Capacidades de tool calling, function calling, uso de agentes, vision, audio, decodificacion especulativa o atencion lineal: no disponibles o no documentadas en la informacion proporcionada.
- Multilingues adicionales fuera de chino e ingles: no disponibles.

## Casos de uso

- Tutoria de matematicas de primaria y secundaria: el modelo expone la cadena de pasos en problemas verbales de varios pasos (28/50 en GSM8K con presupuesto de 192 tokens), lo que permite mostrar el desarrollo al alumno en lugar de solo la respuesta final.
- Asistentes conversacionales en chino o ingles sobre hardware modesto: el archivo Q5_K_M-imatrix-mix ocupa 0,85 GB y se ejecuta con llama.cpp en CPU o en GPU de consumo, lo que habilita despliegues locales en portatiles y mini-PC.
- Clasificacion y extraccion ligera de texto: con cerca de 1,08 mil millones de parametros y contexto de trabajo de 2048 tokens, es adecuado para etiquetado de resenas, extraccion de campos en facturas o tickets cortos y otras tareas de baja latencia.
- Generacion asistida de documentacion tecnica bilingue: el modelo fue calibrado con texto tecnico y pares zh/en, lo que favorece la redaccion de borradores y la traduccion tecnica de parrafos cortos.
- Filtro o preprocesador en pipelines de datos: sirve como modelo de primera pasada para deduplicar, reformatear o corregir entradas antes de enviarlas a un modelo mayor, reduciendo coste de inferencia.
- Evaluacion educativa automatizada: puede generar soluciones paso a paso para bancos de ejercicios y comparar el resultado con la respuesta de referencia mediante la ecuacion final de una linea incluida en la receta.
- Entorno de pruebas de cuantizacion: el repositorio incluye la matriz de importancia y los comandos exactos de `llama-quantize`, lo que lo convierte en una referencia reproducible para investigadores que comparan mezclas por tensor.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. La bateria publica consta de 765 items (MMLU 200, C-Eval 127, ARC-Challenge 100, HellaSwag 100, TruthfulQA 50, GSM8K 50, PIQA 50 y OBQA 50), con decodificacion greedy y el archivo Q5_K_M. WinoGrande (50) se excluye porque ambos modelos puntuan cerca de cero.

| Benchmark | base Q5_K_M | v94 Q5_K_M | Delta |
|---|---|---|---|
| MMLU | 71/200 | 77/200 | +6 |
| C-Eval | 54/127 | 54/127 | 0 |
| ARC-Challenge | 31/100 | 34/100 | +3 |
| HellaSwag | 21/100 | 22/100 | +1 |
| TruthfulQA | 23/50 | 24/50 | +1 |
| GSM8K | 28/50 | 28/50 | 0 |
| PIQA | 24/50 | 24/50 | 0 |
| OBQA | 19/50 | 18/50 | -1 |
| Total | 272/765 (0,356; IC 0,322-0,390) | 283/765 (0,370; IC 0,336-0,405) | +11 |

Prueba pareada de McNemar sobre los mismos items: 14 items resueltos solo por el base y 25 solo por v94, p = 0,11.

Perplejidad (protocolo limpio: 10 dominios, ventanas de 2048 tokens sin empalme entre dominios; referencia F16 = 5,148):

| Archivo | PPL |
|---|---|
| Q8_0 | 5,157 |
| Q6_K | 5,161 |
| Q5_K_M (mezcla) | 5,189 |
| Modelo base, mismo nivel Q5 | 5,188 |

GSM8K por nivel de cuantizacion (50 items, presupuesto de 192 tokens, greedy):

| Nivel | base | v94 | Delta |
|---|---|---|---|
| F16 | no disponible | 28/50 (0,560) | no disponible |
| Q8_0 | 27/50 (0,540) | 26/50 (0,520) | -1 |
| Q6_K | 28/50 (0,560) | 25/50 (0,500) | -3 |
| Q5_K_M | 28/50 (0,560) | 28/50 (0,560) | 0 |

En Q5_K_M, la comparacion pareada de GSM8K da 4 contra 4 discordantes con p = 1. El Q6_K obtiene el mejor resultado compuesto en las pruebas del autor, aunque pierde 3 items de GSM8K frente al base.

## Requisitos de hardware

- VRAM estimada: F16 2,17 GB; Q8_0 1,15 GB; Q6_K 0,89 GB; Q5_K_M-imatrix-mix 0,85 GB; Q4_K_M-imatrix-mix 0,85 GB. A esos pesos hay que anadir la cache KV, que crece con la longitud de contexto; no se publican cifras concretas de VRAM total ni de contexto maximo.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por tamano de pesos, el modelo cabe en cualquier GPU de consumo con 4 GB o mas de VRAM; las opciones de datacenter (A100, H100) son innecesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, practicamente en todas las tarjetas modernas (GTX 1650 de 4 GB en adelante, RTX 3060/4060, RTX 4090), tanto en Q5_K_M como en Q6_K, con margen para cache KV en contextos moderados.
- Opciones de despliegue: llama.cpp como destino principal (todos los archivos estan en GGUF); endpoints compatibles segun los tags del Hub (`endpoints_compatible`). No se menciona soporte verificado en vLLM, TGI ni Ollama en la informacion disponible, aunque los GGUF suelen ser compatibles con las dos ultimas.
- Latencia y throughput: no disponibles. Las evaluaciones usan decodificacion greedy con un presupuesto de 192 tokens en GSM8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU / GSM8K (referencia del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-Xing4.1-AtriaDawn-SFT-v94 (este) | 1,08 mil millones | ~2048 tokens en evaluacion (maximo no disponible) | 77/200; 28/50 | Apache 2.0 | GGUF en Hugging Face |
| Base sin ajuste v94 (checkpoint XiaoDev) | 1,08 mil millones | ~2048 tokens en evaluacion | 71/200; 28/50 | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-1B | ~1 mil millones (no disponible el dato exacto) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de resultados de comparativas externas (por ejemplo, frente a Qwen2.5-1.5B o SmolLM2-1.7B) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: TruthfulQA se queda en 24/50, lo que indica que el modelo emite respuestas plausibles pero no fundamentadas con frecuencia; no debe usarse como fuente factual sin verificacion.
- Rendimiento bajo en tareas de sentido comun y comprension: HellaSwag 22/100, PIQA 24/50 y OBQA 18/50 muestran un desempeno cerca del azar en varios de esos conjuntos.
- C-Eval y GSM8K no mejoran frente al base (54/127 y 28/50), por lo que la mejora del ajuste v94 se concentra en MMLU, ARC-Challenge y, marginalmente, HellaSwag y TruthfulQA; la ganancia global de 11 items sobre 765 (p = 0,11) no es estadisticamente concluyente con los datos publicados.
- Idiomas: solo chino e ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Contexto: la calibracion y las evaluaciones usan ventanas de 2048 tokens; no se documenta la longitud maxima soportada ni el comportamiento mas alla de ese limite.
- Cuantizacion: Q6_K rinde mejor en perplejidad y en la prueba compuesta, pero pierde 3 items de GSM8K frente al base; Q4_K_M-imatrix-mix ocupa lo mismo que Q5_K_M (0,85 GB) porque se subieron ffn_up y ffn_gate a q5_K, asi que no ofrece ahorro de espacio.
- WinoGrande no discrimina a esta escala (puntuaciones cercanas a cero en ambos modelos), por lo que no sirve como criterio de seleccion.
- Metadatos del Hub: el repo tiene 0 descargas y 0 likes, y una nomenclatura de modelos en el nombre base (Opus4.7, DeepSeekV4.1, SenseNova6.8) que no debe interpretarse como destilacion de esos modelos; no hay documentacion que respalde dicha relacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene conservar el aviso de licencia y verificar la licencia del checkpoint base en caso de redistribucion.
- En produccion: revisar la plantilla de chat sin modo thinking (chat_template_nothink.jinja) antes de desplegar, y fijar el archivo exacto de cuantizacion para evitar diferencias de comportamiento entre niveles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hUh63/MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v94-GGUF-imatrix-mix
- Modelo base del ajuste: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
