# DeepEduVN/bungpt-open

## Resumen

BunGPT-DeepEdu-Decision-4B-Open es un modelo de decisión desarrollado por DeepEduVN, un proyecto orientado a productos educativos en vietnamita. No es un modelo generativo al uso: lee un estado (un mensaje, una conversación o un documento) y una o varias preguntas tipadas sobre ese estado, y puntúa cada opción de cada pregunta en una sola pasada, sin generar texto. Está pensado para las decisiones pequeñas dentro de un producto: enrutar un turno, detectar intención, marcar mensajes inseguros o verificar una afirmación.

El modelo se construye sobre el backbone Qwen/Qwen3.5-4B (atención causal) al que se añade una pequeña cabeza de puntuación que asigna una puntuación independiente a cada opción. Soporta dos tipos de pregunta: `choice` (elegir una entre varias opciones con nombre) y `noul` (sí/no). La salida incluye la opción elegida, la probabilidad de cada opción y las puntuaciones en bruto, lo que permite aplicar umbrales propios.

Es relevante porque aborda una categoría distinta a la de los LLM generativos: clasificación y enrutamiento de baja latencia con coste acotado por número de preguntas y no por longitud de generación. Con 4.659.865.088 parámetros y licencia Apache 2.0, se posiciona como una alternativa abierta a modelos de decisión propietarios en el ecosistema vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (backbone Qwen3.5-4B) con cabeza de puntuación por opción |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el servidor expone `--max_length` y `--token_budget` de 16.384 tokens por forward, pero no se publica el límite máximo del modelo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer con atención causal, y le añade una cabeza de puntuación ligera que produce una puntuación independiente por cada opción de cada pregunta. La innovación principal es el aprovechamiento de la atención causal para compartir cómputo: el estado se procesa una sola vez para todas las preguntas, y cada pregunta una sola vez para todas sus opciones. Así, formular muchas preguntas sobre un mensaje largo cuesta poco más que formular una. Además, con caché de prefijo (`--cache_mb`) los turnos posteriores de una conversación reutilizan los estados de los turnos anteriores.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card describe el uso de probabilidades derivadas de la función logística (σ(z_k) / Σ_j σ(z_j) para preguntas `choice`, y σ de la puntuación de `true` para `noul`), y advierte de que las puntuaciones en bruto pueden ser todas bajas cuando ninguna opción encaja, lo que sirve como señal de ajuste.

## Capacidades

- Clasificación y enrutamiento de turnos conversacionales mediante preguntas de tipo `choice`.
- Detección de intención con opciones nombradas y probabilidades por opción.
- Guardarraíles y moderación de contenido mediante preguntas `noul` (sí/no) con umbral configurable.
- Verificación de afirmaciones y comprobaciones de conocimiento.
- Puntuación en una sola pasada de múltiples preguntas sobre un mismo estado, con coste marginal bajo por pregunta adicional.
- Soporte de lotes (`decide_batch`) y de servidor HTTP compatible con el formato `POST /v1/systemone` del Jev Decision Index.
- Caché de prefijo para tráfico multi-turno.
- Capacidades multilingües limitadas a vietnamita e inglés.
- No genera texto: no soporta tool calling, agentes ni razonamiento multi-paso generativo.

## Casos de uso

- Enrutamiento de turnos en un asistente educativo: el modelo clasifica cada mensaje del alumno como `explain`, `solve` o `chitchat` en una sola pasada, con probabilidades que permiten derivar a un generador distinto según la intención.
- Moderación en entornos escolares: una pregunta `noul` sobre si el mensaje es dañino o inapropiado, con umbral ajustado sobre datos etiquetados propios en lugar de 0,5, dado que un falso negativo es más costoso que un falso positivo.
- Detección de intención en atención al cliente: clasificación de consultas entrantes en categorías nombradas para dirigirlas al flujo o al agente adecuado, aprovechando el bajo coste por pregunta adicional sobre un mismo mensaje.
- Verificación de afirmaciones en pipelines de contenido: comprobar si una afirmación es correcta o incorrecta (`noul`) antes de publicarla, usando `max(scores)` como señal de que ninguna opción encaja.
- Enrutamiento multi-turno con caché de prefijo: en conversaciones largas, los turnos 2 a 6 se resuelven reutilizando estados previos, con latencia mediana de 173 ms y p95 de 502 ms en una RTX 3090 según el autor.
- Procesamiento por lotes de documentos: `decide_batch` permite puntuar muchas solicitudes a la vez, útil para clasificar grandes volúmenes de mensajes o documentos en una sola GPU.
- Guardarraíl previo a un LLM generativo: filtrar mensajes inseguros antes de enviarlos a un modelo de generación, reduciendo coste y riesgo en producción.

## Benchmarks y rendimiento

Resultados del benchmark DeepEdu (decisiones de producto educativo en vietnamita; exactitud o macro-F1). Todos los modelos son de 4B y fueron ejecutados por el autor sobre los mismos registros.

| Modelo (todos 4B) | Intent | Routing | Guardrail | Knowledge | Media |
|---|---|---|---|---|---|
| Decider Flash v1.3 | **0.826** | 0.800 | 0.680 | **0.611** | **0.729** |
| StartLux-Decision v1.1 Instant | 0.824 | 0.808 | **0.703** | 0.568 | 0.726 |
| KnowLine 4B Gen5.5 | 0.807 | 0.808 | 0.691 | 0.585 | 0.723 |
| **BunGPT-DeepEdu-Decision-4B-Open** | 0.822 | **0.820** | 0.626 | 0.539 | 0.702 |
| Valen-Decision 1.5 4B | 0.798 | 0.758 | 0.437 | 0.591 | 0.646 |

En el Jev Decision Index 0.3 (split completo), el autor reporta 60,67 en su propia ejecución del harness público. El modelo es el mejor en routing y está cerca del mejor en intent, pero queda por detrás en guardarraíl y en conocimiento en vietnamita.

Latencia medida por el autor en una RTX 3090, HTTP incluido:

| Carga de trabajo | Mediana / p95 (ms) |
|---|---|
| 1 pregunta, 256 tokens | 129 / 132 |
| 1 pregunta, 4.096 tokens | 649 / 698 |
| 16 preguntas, 1.024 tokens | 653 / 1.288 |
| 16 preguntas, 4.096 tokens | 1.091 / 1.805 |
| Multi-turno, turnos 2-6, con caché de prefijo | 173 / 502 |

Las preguntas cortas individuales arrastran unos 80 ms de sobrecarga de servicio por la ausencia de CUDA graphs.

## Requisitos de hardware

- VRAM estimada: con 4.659.865.088 parámetros en precisión de 16 bits, los pesos ocupan aproximadamente 9,3 GB (coincide con el tamaño del repo), más memoria para estados de atención y caché de prefijo si se activa.
- GPU recomendadas: RTX 3090 (el autor publica latencias medidas en esta GPU), A100, H100 y RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB de VRAM para los pesos en fp16 más margen de trabajo; con cuantización no documentada, el requisito sería menor, pero el autor no publica variantes cuantizadas.
- Opciones de despliegue: servidor HTTP propio (`python -m deepedu_decision.serve`), API Python (`DecisionModel.from_pretrained`), con soporte de `--attention {auto,flash,sdpa}` y `--cache_mb` para caché de prefijo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de 129 ms para una pregunta de 256 tokens y 1.091 ms para 16 preguntas sobre 4.096 tokens en RTX 3090; el servidor admite `--max_pending` de 64 y `--batch_wait_ms` para agrupar solicitudes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (media DeepEdu) | Disponibilidad |
|---|---|---|---|---|---|
| BunGPT-DeepEdu-Decision-4B-Open | 4,66B | No disponible | Apache 2.0 | 0,702 | Hugging Face |
| Decider Flash v1.3 | 4B | No disponible | No disponible | 0,729 | No disponible en la información |
| StartLux-Decision v1.1 Instant | 4B | No disponible | No disponible | 0,726 | No disponible en la información |
| KnowLine 4B Gen5.5 | 4B | No disponible | No disponible | 0,723 | No disponible en la información |
| Valen-Decision 1.5 4B | 4B | No disponible | No disponible | 0,646 | No disponible en la información |

Los competidores aparecen únicamente en la tabla de resultados del autor; no se dispone de sus fichas, licencias ni contextos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, tool calling, agentes ni razonamiento multi-paso; solo puntúa opciones predefinidas.
- Idiomas limitados a vietnamita e inglés; el rendimiento en otros idiomas no está documentado.
- Queda por detrás de los competidores en guardarraíl (0,626 frente a 0,703 del mejor) y en conocimiento en vietnamita (0,539 frente a 0,611), según los propios resultados del autor.
- Las puntuaciones en bruto pueden ser todas bajas cuando ninguna opción encaja; es necesario usar `max(scores)` como señal de ajuste antes de confiar en la opción elegida.
- Para decisiones sí/no con errores asimétricos, el umbral de 0,5 no es adecuado: debe calibrarse sobre datos etiquetados propios.
- No se documentan sesgos conocidos, volumen ni composición del dataset de entrenamiento, ni si hubo RLHF/DPO.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad.
- El servidor devuelve HTTP 422 cuando la solicitud excede `--max_length`, `--max_questions` o el tamaño del cuerpo, y 503 con `Retry-After` cuando la cola está llena; conviene gestionar ambos casos en producción.
- La sobrecarga de servicio de unos 80 ms en preguntas cortas puede ser relevante en aplicaciones de muy baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepEduVN/bungpt-open
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
