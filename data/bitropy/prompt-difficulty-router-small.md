# Bitropy/prompt-difficulty-router-small

## Resumen

Bitropy/prompt-difficulty-router-small es un modelo de clasificacion de texto disenado para enrutar prompts entre un LLM barato y uno potente. Desarrollado por Bitropy, se basa en una arquitectura ModernBERT de 6 capas (familia mmBERT-small) afinada a partir de Horizon-Labs/multilingual-prompt-task-complexity-small. Devuelve una unica puntuacion calibrada en el intervalo [0, 1] que representa la probabilidad de que un prompt sea lo bastante dificil como para requerir un modelo fuerte.

Con aproximadamente 90 millones de parametros (la mayoria en la tabla de embeddings; las 6 capas contienen unos 11,5 millones), el modelo lee una ventana de 128 tokens compuesta por los primeros 63 y los ultimos 63 tokens del prompt, de modo que una instruccion situada despues de un pegado largo sigue siendo visible. Su latencia mediana en un solo hilo de CPU (Apple M2) es de unos 3 ms para prompts cortos y unos 8 ms para prompts que llenan la ventana.

Es relevante porque permite implementar enrutamiento de prompts en produccion con un coste computacional minimo: el usuario elige el umbral y el modelo solo puntua. Su licencia Apache 2.0 y su soporte multilingue lo hacen adecuado para pipelines de atencion al cliente, agentes y sistemas de gestion de costes de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small), 6 capas, clasificacion de secuencia con una salida |
| Parametros totales | 89.765.377 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 128 tokens (primeros 63 + ultimos 63) |
| Tipos de cuantizacion | fp16 en pesos; se recomienda cargar en fp32 para velocidad en CPU |
| Idiomas soportados | Multilingue (evaluado en ingles, chino, ruso, aleman, frances, coreano, espanol, arabe y polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ModernBERT de 6 capas con una unica cabeza de clasificacion. Se entrena en cuatro fases: primero se generan etiquetas con Qwen3.8-27B (INT4, vLLM) sobre unos 203.000 prompts procedentes de WildChat-1M (filas no toxicas) y LMSYS Arena-55k, deduplicados con MinHash; la etiqueta es el valor esperado de la puntuacion 0-9 del juez dividido entre 9. Un segundo run independiente del mismo juez sobre 2.000 prompts muestra una concordancia de r = 0,97.

A continuacion se entrena un teacher de 22 capas (fine-tune completo de Horizon-Labs/multilingual-prompt-task-complexity-small) con BCE sobre etiquetas suaves y ventanas head+tail de 63 + 63 tokens. El student (este modelo) conserva las capas 0, 4, 8, 13, 17 y 21 del teacher y se destila sobre sus salidas. El vocabulario se recorta de 256.000 a 203.000 tokens cerrado sobre merges BPE, con fallback a piezas menores o bytes en lugar de token desconocido. Finalmente se aplica calibracion isotonica ajustada sobre un split de 20.000 ejemplos reservados.

## Capacidades

- Clasificacion de prompts en una puntuacion calibrada [0, 1] de dificultad o trivialidad.
- Enrutamiento de prompts entre modelos baratos y modelos fuertes mediante umbral configurable por el usuario.
- Lectura head+tail de 128 tokens: captura instrucciones situadas al final de prompts largos.
- Multilingue: rendimiento evaluado en nueve idiomas con AUC entre 0,861 y 0,984.
- Calibracion isotonica incluida (ECE de 0,017 en el conjunto de test).
- Inferencia muy rapida en CPU (3-8 ms por prompt en un hilo de M2).
- Compatible con `transformers`, `pipeline("text-classification")` y `text-embeddings-inference`.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un clasificador de texto.

## Casos de uso

- Enrutamiento de costes en produccion: el modelo puntua cada prompt entrante y, segun el umbral elegido, lo envia a un modelo pequeno o a uno grande, reduciendo el gasto en inferencia sin degradar la calidad en consultas complejas.
- Atencion al cliente automatizada: clasifica consultas de usuarios en tiempo real (3-8 ms en CPU) para decidir si requieren un modelo avanzado o pueden resolverse con uno ligero, manteniendo latencia baja en conversaciones multi-turno.
- Clasificacion previa en pipelines de agentes: antes de invocar un agente con razonamiento multi-paso, el router decide si la tarea justifica el coste de un modelo con thinking mode.
- Filtrado de prompts triviales en sistemas de generacion de codigo: detecta peticiones sencillas (por ejemplo, preguntas factuales) que no necesitan un modelo de codigo grande.
- Procesamiento de prompts largos con instruccion al final: gracias a la ventana head+tail, sigue detectando la dificultad de una instruccion colocada despues de 200-850 tokens de contexto, algo que un modelo de solo cabeza no captura.
- Moderacion de costes en plataformas multilingues: su evaluacion en nueve idiomas permite enrutar prompts en espanol, chino, ruso, aleman, frances, coreano, arabe y polaco con AUC superior a 0,86.
- Clasificacion por lotes en CPU: al no requerir GPU, puede desplegarse en servidores sin acelerador para puntuar grandes volumenes de prompts antes de decidir el modelo destino.

## Benchmarks y rendimiento

Conjunto de test: 3.000 prompts de Arena reservados, nunca vistos en entrenamiento, con etiquetas del mismo juez de 27B. Positivo significa etiqueta >= 0,5 (22% de los prompts). Latencia mediana en un hilo de CPU (M2), extremo a extremo.

| Modelo | AUC | Spearman | Prompt corto | Prompt largo |
|---|---|---|---|---|
| Este modelo | 0,892 | 0,79 | ~3 ms | ~8 ms (head+tail 128 tok) |
| Teacher de 22 capas | 0,909 | no disponible | 10 ms | 29 ms |
| Horizon-Labs complexity-small, cabeza `complexity` | 0,850 | 0,71 | 11 ms | 30 ms (128 tok) |
| Tamarillo prompt-complexity-router-small | 0,709 | 0,40 | 12 ms | 138 ms (512 tok) |
| Tamarillo prompt-complexity-router-tiny-en | 0,708 | 0,40 | 4 ms | 56 ms (512 tok) |

Calibracion: ECE de 0,017 en el conjunto de test.

AUC por idioma (23.000 prompts reservados, deteccion con langdetect):

| Idioma | n | Este modelo | Horizon complexity | Tamarillo small |
|---|---|---|---|---|
| Ingles | 14.840 | 0,900 | 0,827 | 0,706 |
| Chino | 2.124 | 0,925 | 0,879 | 0,704 |
| Ruso | 1.659 | 0,886 | 0,851 | 0,652 |
| Aleman | 604 | 0,984 | 0,770 | 0,662 |
| Frances | 576 | 0,920 | 0,838 | 0,724 |
| Coreano | 506 | 0,900 | 0,856 | 0,721 |
| Espanol | 442 | 0,940 | 0,809 | 0,747 |
| Arabe | 290 | 0,926 | 0,857 | 0,775 |
| Polaco | 86 | 0,861 | 0,849 | 0,773 |

AUC por longitud de prompt (tokens):

| Longitud (tokens) | n | Este modelo | Head-only (primeros 128) | Horizon |
|---|---|---|---|---|
| Hasta 126 | 18.534 | 0,909 | 0,910 | 0,876 |
| 127-256 | 1.126 | 0,889 | 0,873 | 0,838 |
| 257-512 | 1.167 | 0,893 | 0,861 | 0,748 |
| Mas de 512 | 2.325 | 0,873 | 0,889 | 0,633 |

En prompts con una pregunta situada tras 200-850 tokens de contexto, la diferencia de puntuacion entre preguntas dificiles y triviales es de 0,29 para este modelo y de 0,00 para un modelo que solo lee los primeros 128 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,2 GB en fp16 (tamano del repo) y aproximadamente 0,36 GB en fp32; cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencias de 3-8 ms por prompt en un hilo de M2. En GPU, cualquier tarjeta consumer (RTX 3060 o superior) o aceleradores de datacenter (A100, H100) son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluida una RTX 4090 o incluso GPUs integradas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `pipeline("text-classification", function_to_apply="sigmoid")`, y `text-embeddings-inference` (tag `text-embeddings-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput estimados: mediana de ~3 ms para prompts cortos y ~8 ms para prompts que llenan la ventana en un hilo de CPU de Apple M2; el throughput escala linealmente con el numero de hilos o con el uso de GPU.
- Nota de despliegue: cargar los pesos en fp32 para velocidad en CPU; construir siempre la ventana head+tail (primeros 63 + ultimos 63 tokens) para reproducir el comportamiento calibrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitropy/prompt-difficulty-router-small | ~90M | 128 tokens (head+tail) | 0,892 | Apache 2.0 | Hugging Face |
| Horizon-Labs/multilingual-prompt-task-complexity-small | 22 capas (tamano no disponible) | 128 tokens | 0,850 | no disponible | Hugging Face |
| Tamarillo prompt-complexity-router-small | no disponible | 512 tokens | 0,709 | no disponible | Hugging Face |
| Tamarillo prompt-complexity-router-tiny-en | no disponible | 512 tokens | 0,708 | no disponible | Hugging Face |

Nota: la comparativa favorece a este modelo porque las etiquetas de test proceden del mismo juez con el que se entreno (y las de Horizon tambien provienen de un Qwen 27B). Tamarillo se entreno con un objetivo distinto (tasas de victoria de Arena), por lo que sus cifras mas bajas no implican peor rendimiento en su propia tarea.

## Limitaciones y advertencias

- El objetivo de entrenamiento es la opinion de un juez (Qwen3.8-27B con una rubrica), no la calidad medida de las respuestas; "dificil" significa que el juez cree que se necesita un modelo fuerte. La concordancia con valoraciones humanas no se ha medido todavia.
- La comparativa de benchmarks favorece a este modelo por compartir juez con el conjunto de test; los numeros no son directamente comparables con modelos entrenados sobre otros objetivos.
- La ventana de 128 tokens con recorte head+tail puede perder informacion relevante en el centro de prompts muy largos; el AUC baja a 0,873 en prompts de mas de 512 tokens.
- El modelo solo puntua; no enruta. El umbral debe fijarlo el usuario y no hay recomendacion automatica de umbral.
- El vocabulario recortado a 203.000 tokens puede degradar ligeramente el rendimiento en textos con tokens fuera del vocabulario, aunque el fallback a bytes evita tokens desconocidos.
- El modelo no es un generador: no responde preguntas ni ejecuta tareas, solo clasifica.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- No se han publicado datos sobre sesgos ni sobre el comportamiento con prompts toxicos (las filas toxicas de WildChat se excluyeron del entrenamiento).
- La evaluacion por idioma tiene tamanos de muestra pequenos en algunos casos (polaco con n=86, arabe con n=290), por lo que las cifras por idioma tienen mayor incertidumbre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bitropy/prompt-difficulty-router-small
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-small
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset LMSYS Arena-55k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-55k
