# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-medical-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-medical-0.75ep es un modelo de recompensa (reward model) de tipo Bradley-Terry obtenido por ajuste fino supervisado del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B, que a su vez deriva de la arquitectura Llama 3.1 de 8B. Lo publica el usuario gyouk en Hugging Face como un experimento de destilacion de rubricas sobre el subconjunto `medical` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. No es un modelo generativo de proposito general, sino un clasificador de secuencias con una cabeza escalar (`num_labels=1`) que asigna una puntuacion de calidad a una respuesta dada una instruccion.

El modelo resuelve el problema de puntuar preferencias y calidad de respuestas en dominios clinicos y medicos, lo que resulta util para construir pipelines de RLHF/DPO, filtrado de datos sinteticos o evaluacion automatica de asistentes sanitarios. Su relevancia actual radica en que aplica la receta de reward models de Skywork (basada en Llama 3.1 y entrenamiento Bradley-Terry) a un dataset de rubricas destiladas, con contexto de hasta 16.384 tokens, lo que permite evaluar respuestas largas con multiples criterios.

El checkpoint publicado corresponde al paso 606, equivalente a 0,75 epocas sobre el subconjunto medico (epoch 0,7520). El repositorio ocupa 30 GB porque los pesos se guardan en FP32 completo, incluyendo la cabeza `score.weight`. La model card no declara licencia ni idiomas soportados, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar (`num_labels=1`), reward model Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncacion por la derecha) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; compatible con BF16 en backbone) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, `torch.float32`, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork-Reward-V2-Llama-3.1-8B, un reward model denso construido sobre el transformer decoder-only de Llama 3.1 con 8.030 millones de parametros, al que se anade una cabeza lineal que produce una puntuacion escalar. El ajuste fino se realizo sobre el subconjunto `medical` de ChuGyouk/RubricHub-RM-Distill-v1-dedup, un dataset de rubricas destiladas orientado a evaluacion de respuestas medicas. El objetivo de entrenamiento es Bradley-Terry discriminativo, es decir, el modelo aprende a ordenar pares de respuestas segun su calidad en lugar de generar texto.

El setup de entrenamiento declarado en la model card incluye PyTorch FSDP2, `max_length=16384` con truncacion por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05` y una sola epoca. La innovacion tecnica destacable es la mezcla de precisiones: computo del backbone en BF16, pesos maestros en FP32 y cabeza `score` junto con la perdida Bradley-Terry estrictamente en FP32, lo que evita perdida de senal en la puntuacion final. Los pesos guardados estan en FP32 completo, de ahi el tamano de 30 GB del repositorio.

## Capacidades

- Puntuacion de calidad de respuestas: dado un par instruccion-respuesta, devuelve un escalar que refleja la preferencia aprendida.
- Ranking de pares: permite ordenar multiples candidatos de respuesta para una misma instruccion, util en RLHF y DPO.
- Evaluacion con rubricas: entrenado sobre rubricas destiladas, puede reflejar criterios multiples de calidad en el dominio medico.
- Contexto largo: soporta secuencias de hasta 16.384 tokens, adecuado para respuestas extensas o prompts con documentacion clinica.
- Clasificacion de texto via `AutoModelForSequenceClassification` con `num_labels=1`.
- No genera texto: es un modelo discriminativo, no un LLM de chat.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa.
- Capacidades multilingues: no declaradas; la model card no especifica idiomas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Filtrado de datos sinteticos medicos: puntuar pares instruccion-respuesta generados por un LLM y descartar los que caen por debajo de un umbral, usando la cabeza escalar como filtro de calidad antes de reentrenar.
- RLHF y DPO en asistentes clinicos: emplear el modelo como reward model en pipelines de optimizacion de politicas, aprovechando su entrenamiento especifico sobre rubricas medicas.
- Evaluacion automatica de respuestas de un chatbot sanitario: comparar la salida del sistema con respuestas de referencia y obtener una puntuacion de preferencia para monitorizar regresiones en produccion.
- Seleccion best-of-N en generacion medica: generar varias respuestas con un LLM y elegir la de mayor puntuacion del reward model, mejorando la calidad sin cambiar el generador.
- Anotacion asistida de datasets de preferencias: preordenar pares de respuestas para que revisores humanos solo validen los empates o casos dudosos, reduciendo coste de anotacion.
- Investigacion en reward models: servir como punto de partida para estudiar el efecto de la destilacion de rubricas y del ajuste fino por subconjunto (medico frente a otros dominios) sobre el rendimiento del reward model base.
- Auditoria de seguridad clinica: usar la puntuacion como senal auxiliar para detectar respuestas potencialmente inseguras o de baja calidad antes de mostrarlas al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos, mas activaciones y cache KV; en la practica requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada en BF16 (backbone en BF16 con cabeza FP32, como recomienda la model card): alrededor de 15-16 GB de pesos, mas overhead; cabe en A100 40 GB, L40S 48 GB y RTX 4090 24 GB con margen ajustado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB, viable en RTX 4090, RTX 3090 y GPUs consumer de 12 GB o mas, aunque la cuantizacion no esta documentada por el autor.
- GPU recomendadas: A100 80 GB o H100 para inferencia en FP32 sin cuantizar; A100 40 GB o L40S para BF16; RTX 4090 para BF16 con lotes pequenos.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con backbone BF16 y secuencias moderadas; en GPUs de 12-16 GB solo con cuantizacion.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `flash_attention_2`; text-embeddings-inference figura en los tags; vLLM, llama.cpp y Ollama no estan soportados de forma nativa para este tipo de cabeza de clasificacion.
- Latencia y throughput: no disponibles. A modo orientativo, un modelo de 8B en BF16 sobre A100 ofrece decenas de puntuaciones por segundo con lotes pequenos, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-medical-0.75ep | 7,5B | 16.384 | Reward model Bradley-Terry | no disponible | Hugging Face |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 8,0B | no disponible en la informacion | Reward model Bradley-Terry | no disponible | Hugging Face |
| Reward models de la familia Llama-3.1-8B (p. ej. ArmoRM-Llama3-8B) | ~8B | variable | Reward model multiobjetivo | variable | Hugging Face |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo: no genera respuestas, solo puntua pares instruccion-respuesta; no debe usarse como chatbot.
- Entrenado exclusivamente sobre el subconjunto `medical`: su comportamiento fuera del dominio clinico puede degradarse y no esta caracterizado.
- Solo 0,75 epocas de entrenamiento: el checkpoint puede estar infraajustado respecto al reward model base; no hay evaluacion publicada que lo confirme.
- Licencia no declarada: no hay garantia explicita de uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Idiomas no declarados: se desconoce el soporte real fuera del ingles, idioma dominante en los datasets de reward models de Skywork.
- Riesgo de alucinacion: aunque no genera texto, puede asignar puntuaciones altas a respuestas factualmente incorrectas si el dataset de rubricas no cubre esos casos.
- Sesgos inheridos del modelo base Llama 3.1 y del dataset de rubricas destiladas, no auditados en esta ficha.
- Pesos en FP32 (30 GB): el despliegue sin conversion a BF16 es costoso en VRAM y ancho de banda.
- Sin descargas ni likes: no hay evidencia de uso en la comunidad ni validacion externa del checkpoint.
- No soportado de forma nativa por vLLM, llama.cpp u Ollama; requiere `transformers` o text-embeddings-inference.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-medical-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
- Repositorio de Skywork-Reward-V2: https://github.com/SkyworkAI/Skywork-Reward-V2
