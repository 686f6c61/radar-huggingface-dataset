# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-0.25ep es un modelo de recompensa (reward model) de tipo Bradley-Terry obtenido por ajuste fino supervisado del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B, que a su vez deriva de Llama 3.1 8B. Lo publica el usuario gyouk en Hugging Face y esta especializado en el subconjunto `medical` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup. Su proposito es puntuar respuestas generadas por modelos de lenguaje para tareas de alineamiento (RLHF, RLAIF, best-of-N, filtrado de datos), con enfasis en contenido de dominio medico.

El checkpoint publicado corresponde a un estado intermedio del entrenamiento: la iteracion 255, equivalente a 0,25 epocas de un plan de una sola epoca. No es, por tanto, un modelo final convergido, sino un punto de control parcial que el autor distribuye con fines de evaluacion o continuacion del entrenamiento. Esto es relevante para quien lo descargue: el rendimiento esperado debe medirse contra el modelo base y no asumirse superior por defecto.

Arquitectura transformer decoder-only de 7.504.928.768 parametros (aproximadamente 7,5 mil millones), configurada como clasificador de secuencias con una cabeza escalar de puntuacion. El entrenamiento emplea truncamiento por la derecha hasta 16.384 tokens, lo que permite puntuar pares de conversaciones largas. El modelo se distribuye en safetensors con pesos en FP32 completo, lo que explica el tamano del repositorio de 30 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar para reward modeling Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Entrenado con `max_length=16384` (truncamiento por la derecha); contexto nativo de Llama 3.1: 131.072 tokens (no verificado para este checkpoint) |
| Tipos de cuantizacion | Pesos publicados en FP32; no se documentan variantes GGUF, AWQ ni GPTQ. Inferencia recomendada en BF16 para el backbone y FP32 para la cabeza |
| Idiomas soportados | no disponible (el modelo base Llama 3.1 soporta multiples idiomas, pero la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`torch.float32`, incluida `score.weight`) |
| Pipeline | text-classification (`num_labels=1`) |
| Dataset de ajuste | ChuGyouk/RubricHub-RM-Distill-v2-dedup (subconjunto `medical`) |
| Checkpoint | step 255, epoca 0,2502 de 1 epoca planificada |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Skywork-Reward-V2-Llama-3.1-8B, un reward model discriminativo construido sobre Llama 3.1 8B. La cabeza de recompensa es una capa lineal que produce un unico escalar por secuencia, y el objetivo de entrenamiento es la perdida Bradley-Terry sobre pares preferidos/rechazados. El ajuste se realiza sobre el subconjunto `medical` del dataset RubricHub-RM-Distill-v2-dedup, orientado a destilar criterios de evaluacion por rubricas en el dominio sanitario.

La configuracion de entrenamiento documentada es: PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, tasa de aprendizaje 5e-7 con schedule coseno y `warmup=0.05`, `weight_decay=1e-3` y una sola epoca. La computacion se hace en BF16 en el backbone con pesos maestros en FP32, y la cabeza `score` junto con la perdida Bradley-Terry se mantienen estrictamente en FP32 para evitar perdida de precision en la senal de recompensa. Los pesos guardados estan en FP32 completo.

El checkpoint publicado corresponde a la iteracion 255, es decir, 0,25 epocas. No se documentan innovaciones adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido; la unica particularidad tecnica reseñable es la separacion de precision entre backbone (BF16) y cabeza de puntuacion (FP32) durante la evaluacion.

## Capacidades

- Puntuacion de respuestas: asigna un escalar de recompensa a una secuencia de texto o conversacion, util para ranking y seleccion.
- Comparacion de pares: al ser un modelo Bradley-Terry, la diferencia de puntuaciones entre dos respuestas estima la preferencia relativa.
- Evaluacion en dominio medico: ajustado sobre el subconjunto `medical` de RubricHub, orientado a juzgar calidad de respuestas sanitarias segun rubricas.
- Contexto largo: entrenado con secuencias de hasta 16.384 tokens, adecuado para pares de conversaciones multi-turno extensas.
- Integracion con transformers: se carga como `AutoModelForSequenceClassification` con `num_labels=1`.
- Compatibilidad con text-embeddings-inference y endpoints: etiquetado por el autor como compatible con endpoints.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo discriminativo de una sola salida escalar.
- Capacidades multilingues: no documentadas para este checkpoint.

## Casos de uso

- Filtrado de datos de entrenamiento medico: puntuar pares de respuestas generadas por un LLM sobre preguntas clinicas y conservar las de mayor recompensa para construir datasets de ajuste supervisado o preferencias.
- Best-of-N en asistentes sanitarios: generar varias respuestas candidatas a una consulta medica y seleccionar la de mayor puntuacion antes de mostrarla al usuario.
- RLHF y RLAIF en dominio clinico: usar el modelo como funcion de recompensa en un bucle de optimizacion de politicas, aprovechando su especializacion en rubricas medicas.
- Evaluacion automatica de calidad: sustituir o complementar revisiones humanas en la comparacion de versiones de un modelo de lenguaje aplicado a salud, midiendo si una actualizacion mejora la puntuacion media.
- Deteccion de respuestas de baja calidad: establecer un umbral de recompensa por debajo del cual se descarte o marque una respuesta para revision humana, reduciendo el riesgo de contenido sanitario deficiente.
- Ranking en sistemas de recuperacion aumentada: puntuar fragmentos o respuestas generadas a partir de documentacion clinica para ordenar candidatos antes de la sintesis final.
- Investigacion sobre reward models: servir como punto de partida para continuar el entrenamiento (el checkpoint esta a 0,25 epocas) o para estudiar el efecto de la especializacion por dominio frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion, comparaciones con el modelo base ni resultados en conjuntos como RewardBench, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM en FP32 (formato publicado): aproximadamente 30 GB solo para pesos, mas activaciones y cache KV; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM en BF16 (backbone convertido, cabeza en FP32): aproximadamente 15-16 GB para pesos, mas overhead; cabe en RTX 4090 (24 GB), L40S (48 GB) y A100.
- Cuantizacion a 8 bits: alrededor de 8 GB de pesos; viable en RTX 4080/4090 y GPUs de 12-16 GB, aunque no se documentan variantes cuantizadas oficiales.
- Cuantizacion a 4 bits: alrededor de 4-5 GB; posible en GPUs consumer de 8 GB, con impacto no medido en la calidad de la puntuacion.
- Despliegue: transformers con `flash_attention_2` (recomendado en la model card), text-embeddings-inference y endpoints compatibles. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Con contexto de 16.384 tokens la atencion domina el coste; se recomienda FlashAttention 2 para reducir memoria y tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrenamiento | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-0.25ep (este) | 7,5 B | 16.384 tokens | Medica (subconjunto RubricHub) | no disponible | Hugging Face, 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 7,5 B | no disponible en esta ficha | Generalista | no disponible | Hugging Face (modelo base) |
| Modelos de recompensa de la familia Llama 3.1 8B de otros autores | ~7,5 B | variable | Generalista o por dominio | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no se han publicado metricas de este checkpoint ni del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a 0,25 epocas de entrenamiento, no a un modelo final; su calidad puede ser inferior a la de un ajuste completo.
- Especializacion estrecha: el ajuste se limita al subconjunto `medical`; su comportamiento fuera de ese dominio no esta documentado y podria degradarse respecto al modelo base.
- Licencia no declarada: no se especifican condiciones de uso comercial; es imprescindible contactar con el autor o consultar la licencia del modelo base Skywork antes de usarlo en produccion.
- Riesgo de sesgo y alucinacion: como reward model aprende preferencias de los datos de anotacion; puede reproducir sesgos de esos datos y puntuar alto respuestas plausibles pero incorrectas, especialmente en contenido medico donde los errores tienen consecuencias.
- No es un modelo generativo: no debe usarse para producir respuestas, solo para puntuarlas.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingueismo del modelo base.
- Requisitos de memoria elevados en FP32: el formato publicado (30 GB) complica el despliegue en GPUs consumer sin conversion previa a BF16.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base ni frente a alternativas.
- Metadatos incompletos: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de ajuste: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup
- Perfil del autor: https://huggingface.co/gyouk
