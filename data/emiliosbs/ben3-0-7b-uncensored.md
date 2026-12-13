# Emiliosbs/Ben3.0-7B-Uncensored

## Resumen
Ben3.0-7B-Uncensored es un modelo de lenguaje conversacional de 7.615.616.512 parámetros (7,6B) publicado por Emiliosbs (LoqAI) bajo licencia Apache-2.0. Se trata de un fine-tune del checkpoint base Qwen/Qwen2.5-7B (no de las variantes Instruct ni Coder), distribuido en pesos fp16 completos y orientado a generación de texto e instrucciones en inglés. Es la tercera entrega de la serie Ben y sirve como base sobre la que se entrenó posteriormente Ben 3.1 Pro Think.

El modelo emplea la arquitectura Qwen2 (`Qwen2ForCausalLM`), con 28 capas, dimensión oculta de 3584, 28 cabezas de atención y 4 cabezas KV (GQA), y un vocabulario de 152.064 tokens. La configuración admite hasta 32.768 posiciones de contexto, aunque la longitud de secuencia empleada durante el entrenamiento no está documentada en el repositorio. El formato de prompt es ChatML.

Su relevancia práctica es doble: por un lado, es un modelo de 7,6B que cabe en una sola GPU (unos 16 GB de VRAM en fp16) o incluso en un portátil con una cuantización de 4 bits; por otro, al ser un fine-tune sobre el checkpoint base de Qwen2.5, constituye un punto de partida razonable para ajustes adicionales. La información pública es escasa: no hay benchmarks, no se documenta el dataset y la única señal de calidad disponible es una pérdida de evaluación de 0,8347.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (`Qwen2ForCausalLM`), 28 capas, hidden size 3584, 28 cabezas de atención, 4 cabezas KV (GQA) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32.768 posiciones según configuración; longitud de entrenamiento no disponible |
| Tipos de cuantizacion | Pesos fp16 publicados; build GGUF Q4_K_M disponible en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~15,2 GB en fp16); GGUF Q4_K_M en repo alternativo |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso de la familia Qwen2, con atención de consultas agrupadas (28 cabezas de consulta y 4 de clave/valor), 28 capas y un vocabulario de 152.064 tokens. El checkpoint parte de Qwen/Qwen2.5-7B, el modelo base de Alibaba, según indica el autor; el repositorio no registra el campo de modelo base de forma fiable (la metadata apuntaba erróneamente al propio repositorio), por lo que la procedencia debe tratarse como declarada y no verificada.

El entrenamiento se documenta en `ben_training_log.json`, con dos ejecuciones a tasa de aprendizaje 5e-5. La primera (23 de agosto de 2026, semilla 8282, 9,6 horas, 78.047 muestras) terminó con pérdida de entrenamiento de 0,9484 y sin pérdida de evaluación registrada. La segunda (26 de agosto de 2026, enfoque en razonamiento, 9,5 horas) terminó con pérdida de entrenamiento de 0,7554 y pérdida de evaluación de 0,8347, y está marcada como recuperada; los pesos publicados corresponden a esta segunda ejecución. No se registran el dataset, el hardware, el tamaño de batch, las épocas ni ninguna evaluación más allá de la pérdida de evaluación. No consta RLHF, DPO ni ajuste de seguridad alguno.

## Capacidades
- Generación de texto conversacional multi-turno en inglés con formato ChatML.
- Seguimiento de instrucciones, explicaciones, redacción y borradores.
- Respuesta a preguntas de código y explicaciones técnicas básicas.
- Razonamiento de varios pasos limitado (la segunda ejecución se orientó a razonamiento, pero el autor remite a Ben 3.1 Pro Think para esa capacidad).
- Personalización mediante mensaje de sistema; sin él, la plantilla de chat inserta el prompt por defecto de Qwen.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso
- Asistente conversacional autoalojado: con 7,6B de parámetros y ~16 GB en fp16, se puede desplegar en una sola GPU para gestionar diálogos multi-turno con contexto de hasta 32.768 tokens, útil en entornos donde los datos no deben salir de la infraestructura propia.
- Generación de borradores y documentación técnica: redacción de explicaciones, resúmenes y textos de referencia en inglés aprovechando su fine-tune sobre instrucciones.
- Prototipado y experimentación: al ser un fine-tune sobre el checkpoint base de Qwen2.5-7B, es un punto de partida adecuado para probar pipelines de ajuste (LoRA, QLoRA) antes de pasar a modelos mayores.
- Inferencia en portátil o estación de trabajo: la build GGUF Q4_K_M permite ejecutarlo con llama.cpp u Ollama en hardware de consumo, para tareas de asistencia local sin conexión.
- Ayuda a la programación en entornos controlados: responder dudas de código y explicar fragmentos, siempre con revisión humana dado que no hay evaluación publicada de HumanEval ni similares.
- Base para variantes especializadas: al ser la base de Ben 3.1 Pro Think, sirve como referencia para reproducir o extender el linaje de la serie Ben con datos propios.
- Generación de contenido sin filtros de rechazo: el nombre del modelo indica ausencia de ajuste de seguridad, lo que puede interesar en investigación sobre comportamiento de modelos, asumiendo la responsabilidad legal y ética del operador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas registradas son las pérdidas del log de entrenamiento:

| Ejecucion | Fecha | Enfoque | Horas | Perdida entrenamiento | Perdida evaluacion | Muestras |
|---|---|---|---|---|---|---|
| 1 | 2026-08-23 | No especificado | 9,6 | 0,9484 | No registrada | 78.047 |
| 2 | 2026-08-26 | Razonamiento | 9,5 | 0,7554 | 0,8347 | No registrado |

No hay comparación con MMLU, HumanEval, GSM8K ni ningún otro conjunto de evaluación.

## Requisitos de hardware
- VRAM en fp16: aproximadamente 16 GB para los pesos, más overhead de activaciones y caché KV (que crece con la longitud de contexto).
- VRAM en 4 bits (GGUF Q4_K_M): en torno a 4,5-5 GB para los pesos, viable en GPUs de consumo con 8 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 en adelante para cuantización 4 bits.
- Cabe en GPU de consumo: sí, especialmente con la build Q4_K_M publicada.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM, TGI (la model card incluye `text-generation-inference` y `endpoints_compatible`), llama.cpp y Ollama para GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Evaluacion publicada | Notas |
|---|---|---|---|---|---|
| Ben3.0-7B-Uncensored | 7,6B | 32.768 | Apache-2.0 | No | Fine-tune sobre Qwen2.5-7B base; solo pérdida de evaluación 0,8347 |
| Qwen2.5-7B (base) | 7,6B | 32.768 (hasta 131.072 en variantes) | Apache-2.0 | Sí (amplia batería del autor) | Modelo original de Alibaba; referencia de partida |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 (hasta 131.072) | Apache-2.0 | Sí | Variante ajustada para instrucciones con evaluación publicada |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache-2.0 | Parcial (por el autor) | Alternativa de tamaño similar con soporte de function calling |

La comparación directa de rendimiento no es posible: Ben3.0 no publica benchmarks, mientras que Qwen2.5-7B-Instruct y Mistral-7B-Instruct sí ofrecen resultados del autor. En términos de contexto y licencia, los cuatro son equivalentes en la práctica.

## Limitaciones y advertencias
- Ausencia total de evaluación publicada: no hay benchmarks ni comparación lado a lado; la única señal es una pérdida de evaluación de 0,8347.
- No se registra ajuste de seguridad: no hay evaluación de rechazos ni filtrado de contenido documentado. El nombre indica "uncensored" y la salida es responsabilidad de quien lo ejecuta.
- Errores propios de modelos pequeños: hechos incorrectos con alta confianza, aritmética multi-paso débil y deriva en conversaciones largas.
- El razonamiento no es su foco; el autor remite a Ben 3.1 Pro Think para esa capacidad.
- Solo inglés: no hay soporte multilingüe declarado.
- Procedencia del modelo base declarada pero no verificada; la metadata del repositorio era inconsistente.
- Dataset, hardware y configuración de entrenamiento no documentados, lo que impide reproducir el ajuste.
- No apto para uso médico, legal, financiero ni crítico para la seguridad.
- Licencia Apache-2.0 permite uso comercial, pero sin garantías del autor ni evaluación que respalde el rendimiento en producción.
- Sin mensaje de sistema, la plantilla inserta el prompt por defecto de Qwen ("You are Qwen, created by Alibaba Cloud..."), lo que puede confundir la identidad del asistente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Emiliosbs/Ben3.0-7B-Uncensored
- Build GGUF Q4_K_M: https://huggingface.co/Emiliosbs/Ben3.0-7B-Uncensored-Q4_K_M-GGUF
- Modelo base declarado: https://huggingface.co/Qwen/Qwen2.5-7B
