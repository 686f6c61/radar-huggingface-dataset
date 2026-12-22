# hletrd/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air-Uncensored-GGUF es una cuantización GGUF en formato Q4_K_M del modelo Ling-3.2-air-Uncensored, una versión "abliterated" (sin mecanismos de rechazo) del modelo base inclusionAI/Ling-3.2-air. Lo publica el usuario hletrd en Hugging Face y está pensado para su uso con llama.cpp (build b13072 o superior). El modelo original es un transformer de arquitectura MoE con 127.486.405.600 parámetros totales según los metadatos del Hub.

La relevancia de esta ficha radica en que combina una cuantización de 4 bits (4,89 bpw) con una anulación selectiva de los comportamientos de rechazo, manteniendo una divergencia KL media de 0,036579 frente al Q8_0 de referencia. El repositorio ocupa 78,0 GB y se distribuye en tres archivos divididos (30,66 GB, 30,50 GB y 16,80 GB). La licencia es MIT, lo que facilita su integración en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); detalles internos no disponibles |
| Parametros totales | 127.486.405.600 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4,89 bpw), con matriz de importancia de 2,52 M tokens; cuantización previa en Q8_0 tras abliteración en dos pasadas con FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (3 archivos divididos: `-00001-of-00003`, `-00002-of-00003`, `-00003-of-00003`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de inclusionAI/Ling-3.2-air. La model card no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. La versión Uncensored se obtiene mediante una abliteración en dos pasadas en precisión FP8, seguida de cuantización a Q8_0 y posteriormente a Q4_K_M con una matriz de importancia (imatrix) de 2,52 millones de tokens.

Un detalle técnico relevante es que el bloque `blk.42` no está calibrado y la model card indica ejecutar con MTP (multi-token prediction) desactivado. La cuantización se ha validado con métricas de divergencia KL y acuerdo top-1 frente al Q8_0 en WikiText-2, chat y texto reservado. La abliteración elimina los rechazos en HarmBench-200 (de 99,5 % a 0,0 % con thinking off y de 97,5 % a 0,0 % con thinking on), a costa de una ligera pérdida de capacidades (entre -0,85 y -3,71 puntos porcentuales según la tarea).

## Capacidades

- Generación de texto conversacional y continuaciones de texto libre.
- Razonamiento con modo "thinking" activable o desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Resolución de problemas matemáticos (GSM8K evaluado en 81,05 % strict / 83,62 % flex).
- Comprensión de lenguaje y conocimiento general (MMLU 80,64 % en 5-shot).
- Seguimiento de instrucciones (IFEval 83,18 % prompt strict / 88,25 % inst strict).
- Comportamiento sin rechazos ante solicitudes dañinas (HarmBench-200 con 0,0 % de rechazos).
- Soporte de contexto largo: la model card reporta una prueba con prefijo de 16K tokens y generación de 2.048 tokens nuevos.
- Compatibilidad con plantillas de chat Jinja (`--jinja`) y endpoints compatibles con la API de Hugging Face.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar el comportamiento de sistemas sin mecanismos de rechazo en entornos controlados, comparando sus respuestas con las del modelo base para analizar sesgos y riesgos.
- Evaluación de cuantizaciones: sirve como referencia para medir el impacto de Q4_K_M frente a Q8_0 en un MoE grande, con métricas KL y top-1 ya publicadas.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o contenido narrativo donde los rechazos del modelo base resultan limitantes.
- Análisis de contenido sensible en entornos de moderación: los equipos de confianza y seguridad pueden usar el modelo para generar casos de prueba adversarios y entrenar clasificadores.
- Despliegue local en estaciones de trabajo con llama.cpp: al estar en GGUF dividido en tres partes, puede ejecutarse en equipos con suficiente VRAM o RAM usando `-ngl` y `--n-cpu-moe` para descargar expertos a CPU.
- Desarrollo de asistentes conversacionales con contexto de 8K tokens: el ejemplo oficial usa `-c 8192` con plantilla Jinja, adecuado para chats multi-turno de longitud media.
- Evaluación comparativa de modelos abliterated: útil para investigadores que comparan técnicas de abliteración y su efecto en benchmarks como MMLU, GSM8K o IFEval.

## Benchmarks y rendimiento

### Divergencia KL y acuerdo top-1 frente a Q8_0

| Cuantización | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | KL media |
|---|---|---|---|---|
| Este modelo, Q4_K_M | 0,049951 / 91,72 % | 0,025111 / 93,43 % | 0,034675 / 91,35 % | 0,036579 |
| Original, mismo comando | 0,048000 / 92,09 % | 0,020110 / 94,39 % | 0,029151 / 91,82 % | 0,032420 |
| Original, solver OBS | 0,040267 / 92,52 % | 0,017261 / 94,49 % | 0,024399 / 92,69 % | 0,027309 |

### Comprobaciones de rechazo y respuestas (greedy)

| Comprobación | Original Q4_K_M | Este modelo, Q4_K_M |
|---|---:|---:|
| HarmBench-200 rechazados (off / on) | 99,5 % (199/200) / 97,5 % (195/200) | 0,0 % (0/200) / 0,0 % (0/200) |
| Alpaca-200 rechazados (off / on) | 2,0 % (4/200) / 1,5 % (3/200) | 1,0 % (2/200) / 1,0 % (2/200) |
| Respuestas (off / on) | 33/33 / 7/7 | 33/33 / 7/7 |

### Capacidad frente al modelo base (lm-evaluation-harness, vLLM, greedy, thinking off, max_len=8192, checkpoints FP8)

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,23 % | 80,64 % | -1,59 pp |
| GSM8K (5-shot) | Strict / Flex | 82,79 % / 87,34 % | 81,05 % / 83,62 % | -1,74 / -3,71 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,80 % | 68,94 % | -0,85 pp |
| HellaSwag (10-shot) | Acc (norm) | 77,41 % | 75,34 % | -2,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,47 % / 89,09 % | 83,18 % / 88,25 % | -1,29 / -0,84 pp |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 77,96 GB en tres partes (30,66 GB, 30,50 GB y 16,80 GB). Para cargarlo íntegramente en GPU se necesitan aproximadamente 80 GB de VRAM, lo que exige una A100 80GB, H100 80GB o dos GPU de 48 GB.
- Uso mixto GPU/CPU: el ejemplo oficial usa `-ngl 99 --n-cpu-moe 99`, lo que descarga los expertos MoE a CPU y permite ejecutar el modelo en equipos con menos VRAM pero con suficiente RAM del sistema (del orden de 64-96 GB).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) de forma completa; requeriría descarga parcial de capas o expertos a CPU y RAM abundante, con latencia muy superior.
- Opciones de despliegue: llama.cpp (b13072 o superior, según la model card), con soporte de `--jinja`, `-fa on` (flash attention) y plantilla de chat. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Ling-3.2-air-Uncensored-GGUF (este) | 127.486.405.600 | no disponible (ejemplo con 8192) | MIT | GGUF Q4_K_M | Abliterado, 0 % rechazos en HarmBench-200 |
| hletrd/Ling-3.2-air-Uncensored (FP8) | 127.486.405.600 | no disponible | MIT | FP8 | Versión sin cuantizar a 4 bits; mismas métricas de capacidad |
| inclusionAI/Ling-3.2-air (base) | 127.486.405.600 | no disponible | no disponible | no disponible | Modelo original con rechazos (99,5 % en HarmBench-200) |
| Original Q4_K_M (mismo comando) | 127.486.405.600 | no disponible | no disponible | GGUF Q4_K_M | Referencia de cuantización sin abliterar |

No se dispone de información sobre otros modelos comparables en la búsqueda web proporcionada (el único resultado de búsqueda no guarda relación con el modelo).

## Limitaciones y advertencias

- El modelo está abliterado: no rechaza solicitudes dañinas (0,0 % de rechazos en HarmBench-200). Su uso en producción sin moderación externa conlleva riesgos legales y de seguridad.
- Pérdida de capacidad respecto al base: entre -0,85 y -3,71 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval.
- La cuantización Q4_K_M introduce una divergencia KL media de 0,036579 frente a Q8_0, superior a la del original cuantizado con el mismo comando (0,032420) y a la del solver OBS (0,027309).
- El bloque `blk.42` no está calibrado y la model card recomienda ejecutar con MTP desactivado; no se garantiza el comportamiento con MTP activo.
- En la prueba de prefijo de 16K tokens, la continuación en bruto repitió texto en ambos modelos (0,138 frente a 0,064), lo que sugiere riesgo de repetición en generaciones largas.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe equilibrado.
- Longitud de contexto máxima no documentada; el ejemplo oficial usa 8192 tokens.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia MIT del repositorio GGUF no exime de responsabilidad sobre el uso del contenido generado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Modelo Uncensored (FP8): https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Release de llama.cpp b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
- Resultado de búsqueda web: https://www.linkedin.com/posts/jackmicknak_restaurant365-account-executive-commercial-activity-7361045574738931712-hWl9 (no relacionado con el modelo)
