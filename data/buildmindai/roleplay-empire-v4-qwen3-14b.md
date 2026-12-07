# BuildmindAI/Roleplay-Empire-v4-Qwen3-14B

## Resumen

Roleplay-Empire-v4-Qwen3-14B es un adaptador LoRA de tipo PEFT para generación de texto conversacional, especializado en roleplay interactivo y escritura creativa. Lo desarrolla BuildmindAI y se publica bajo licencia Apache 2.0. Se construye sobre el modelo base mlabonne/Qwen3-14B-abliterated, una variante "abliterated" (con los rechazos mitigados) del Qwen3-14B original de Alibaba. Es el primer checkpoint de la serie Roleplay Empire que abandona la familia Gemma 4 y adopta Qwen3-14B como base de SFT, y sirve como punto de partida del posterior v4.2 con DPO.

El modelo resuelve un nicho concreto: la generación de respuestas de rol por turnos ("1-beat-rp"), donde el sistema describe escena y personajes no jugadores y el usuario controla al protagonista. Está entrenado y evaluado principalmente en chino, con soporte declarado de inglés. La relevancia actual radica en que forma parte de una serie con evaluación propia (DRPB v1, Donald Roleplay Benchmark) y en que su adaptador es ligero (repo de 0,5 GB) y desplegable tanto con Transformers + PEFT como mediante GGUF en llama.cpp o LM Studio.

Arquitectura transformer densa de 14 mil millones de parámetros heredada de Qwen3-14B, con el adaptador LoRA entrenado sobre la variante abliterated. No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) con adaptador LoRA (PEFT) |
| Parametros totales | 14 mil millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | GGUF disponible (se referencia q5_k_m); otras cuantizaciones no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre mlabonne/Qwen3-14B-abliterated, que a su vez deriva de Qwen/Qwen3-14B, un transformer denso de 14 mil millones de parámetros. La model card indica que se trata del primer baseline de SFT de la serie sobre Qwen3-14B y el punto de partida del checkpoint v4.2, que añade una fase de DPO. El repositorio incluye `training_args.json` y `trainer_log_history.json` con parámetros e métricas de entrenamiento depurados, aunque los valores concretos no se detallan en la información disponible.

Como innovación operativa destacable, el modelo se distribuye con pesos fusionados en GGUF además del adaptador PEFT, lo que permite ejecutarlo en llama.cpp o LM Studio sin necesidad de cargar el adaptador por separado. La serie emplea modo no-thinking de Qwen3: se recomienda pasar `enable_thinking=False` a la plantilla de chat o anteponer las etiquetas think vacías en el turno del asistente. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF.

## Capacidades

- Generación de texto conversacional orientada a roleplay por turnos ("1-beat-rp"): avanza un nodo argumental por respuesta.
- Escritura creativa: descripción de escenas, voz de personajes no jugadores y prosa con subtexto.
- Coherencia multi-turno con separación de roles entre narrador/sistema y jugador.
- Capacidades multilingües limitadas a chino e inglés según los metadatos.
- Modo no-thinking de Qwen3 (razonamiento desactivado por defecto).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Motores de rol narrativo por turnos: el modelo recibe en el mensaje de sistema la identidad del jugador, los personajes no jugadores, la escena y las restricciones narrativas, y responde a cada acción del jugador avanzando un nodo de trama, tal como prescribe la model card.
- Ficción interactiva y novelas visuales: integrado en un backend de generación, produce descripciones de escena y diálogos de personajes manteniendo la voz de cada uno, adecuado por su entrenamiento específico en voz de personaje y subtexto.
- Prototipado de videojuegos narrativos: el adaptador ligero (0,5 GB) permite iterar sobre el comportamiento del motor de rol sin reentrenar el modelo base completo.
- Asistentes de escritura creativa en chino: dado su enfoque principal en chino, sirve para talleres de escritura, generación de borradores de diálogo y exploración de tramas en ese idioma.
- Despliegue local en estación de trabajo: mediante el GGUF q5_k_m en llama.cpp o LM Studio, permite ejecutar sesiones de rol privadas sin conexión a servicios en la nube.
- Evaluación comparativa de modelos de rol: al formar parte de la serie con benchmark propio (DRPB v1), se puede usar como referencia para comparar checkpoints de la misma familia en tareas de voz, prosa, tensión y agencia del jugador.

## Benchmarks y rendimiento

Resultados publicados en la model card dentro del benchmark propio DRPB v1 (Donald Roleplay Benchmark). La capa 1 mide criterios de reglas sobre un conjunto congelado; la capa 2 puntúa voz de personaje, prosa y subtexto, tensión argumental y agencia del jugador sobre 18 casos anonimizados con dos jueces. El resultado combinado pondera ambas capas al 50 %.

| Modelo | Capa 1 /100 | Fallos | Caracteres medios | tok/s | Capa 2 /100 | Combinado |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 93,65 | 0 | 537,7 | 22,91 | 71,42 | 82,53 |
| v4.2-dpo | 84,96 | 0 | 409,3 | 21,31 | 42,67 | 63,81 |
| v4 (este modelo) | 86,60 | 1 | 416,7 | 15,78 | no disponible | no disponible |
| v3 | 87,15 | 0 | 593,1 | 12,05 | 39,67 | 63,41 |

Desglose de la capa 2 por dimensiones (sobre 25, media de dos jueces):

| Modelo | GPT-6.2-sol /100 (Top-1) | Gemini Neon /100 (Top-1) | Voz | Prosa | Tensión | Agencia |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 67,11 (13/18) | 75,72 (17/18) | 19,00 | 19,44 | 18,61 | 14,36 |
| v4.2-dpo | 44,00 (3/18) | 41,33 (0/18) | 12,83 | 11,78 | 11,22 | 6,83 |
| v3 | 40,89 (2/18) | 38,44 (1/18) | 10,14 | 11,06 | 9,50 | 8,97 |

La concordancia Top-1 entre los dos jueces fue de 14/18 (77,8 %). Para el modelo v4 solo se publican resultados de capa 1; la capa 2 no está disponible. El throughput depende del hardware y el runtime empleados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador PEFT ocupa 0,5 GB; requiere cargar además el modelo base Qwen3-14B abliterated.
- VRAM estimada para el modelo base: aproximadamente 28 GB en fp16, unos 14-16 GB en cuantización de 8 bits y unos 9-11 GB en cuantizaciones de 4-5 bits (estimación orientativa según el tamaño de 14B; no confirmada en la información disponible).
- GPU recomendadas: A100 o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o cuantizaciones de 8 bits; RTX 3090/4080 y similares con 12-16 GB para GGUF de 4-5 bits.
- Cabe en GPU de consumo mediante el GGUF q5_k_m referenciado en la model card.
- Despliegue: llama.cpp (llama-server con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`), LM Studio, y Transformers + PEFT + Accelerate.
- Throughput medido en el benchmark propio: 15,78 tok/s para v4 (frente a 22,91 tok/s de v5), dependiente del hardware y runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark DRPB v1 (combinado) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Roleplay-Empire-v4-Qwen3-14B (este) | 14B (LoRA) | no disponible | no disponible (capa 1: 86,60) | Apache 2.0 | Hugging Face |
| Roleplay-Empire-v5-Qwen3-14B | 14B | no disponible | 82,53 | Apache 2.0 | Hugging Face |
| Roleplay-Empire-v4.2-Qwen3-14B-DPO | 14B | no disponible | 63,81 | Apache 2.0 | Hugging Face |
| Roleplay-Empire-v3-Gemma4-E4B | no disponible | no disponible | 63,41 | no disponible | Hugging Face |

La comparación se limita a la propia familia porque no se dispone de datos de benchmark de modelos de rol comparables de otros autores en la información proporcionada. El modelo base Qwen3-14B y su variante abliterated son la referencia arquitectónica directa.

## Limitaciones y advertencias

- Entrenado principalmente en chino; el rendimiento en castellano no está evaluado ni declarado.
- Al derivar de una variante "abliterated", se han mitigado los rechazos del modelo original, lo que aumenta el riesgo de generar contenido inapropiado sin las salvaguardas habituales.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- En el benchmark propio registra un fallo en la capa 1 (una prueba no superada), a diferencia de v5 y v3.
- La longitud de contexto no se especifica en la información disponible; conviene verificar la del modelo base antes de usarlo en conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base y de la variante abliterated.
- La model card mezcla referencias a Gemma 4 y a bitsandbytes en la sección de instalación, probablemente heredadas de versiones anteriores de la serie; conviene revisar la compatibilidad real del runtime.
- El modo de razonamiento debe desactivarse explícitamente (`enable_thinking=False`); de lo contrario, el comportamiento puede desviarse del entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Modelo base (abliterated): https://huggingface.co/mlabonne/Qwen3-14B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3-14B
- Checkpoint v5: https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B
- Checkpoint v4.2 (DPO): https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Checkpoint v3: https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Checkpoint v2: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Checkpoint v1: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
