# dengfuping/nanochat-1.4b-d24

## Resumen

nanochat-1.4b-d24 es un modelo de lenguaje de tipo GPT entrenado desde cero por el usuario dengfuping como parte de un estudio reproducible basado en el proyecto nanochat de Andrej Karpathy. Con 1.384.122.122 parametros totales (679M no pertenecientes a embeddings), es un checkpoint de investigacion de tamano pequeno disenado para ser entrenado y evaluado de forma completamente reproducible en hardware asequible.

El modelo se entrena sobre 8.757.706.752 tokens del dataset ClimbMix-400B (version shuffle), lo que supone unas 360 veces menos datos que GPT-2, pero alcanza una puntuacion CORE de 0.2586, ligeramente por encima de GPT-2 (0.2565) con un numero de parametros comparable (1.38B frente a 1.56B). Se trata de un modelo base: continua texto, no sigue instrucciones ni mantiene conversaciones.

Es relevante ahora porque demuestra que es posible superar a GPT-2 en el benchmark CORE con un presupuesto de entrenamiento muy reducido (4,18e19 FLOPs, 48,6 horas en 2x NVIDIA L20), lo que lo convierte en una referencia util para estudiar la eficiencia de entrenamiento y la arquitectura de transformers pequenos con innovaciones como embeddings de valor, smear, backout y ventanas deslizantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT con sliding-window attention, RoPE, relu^2 MLP y sin biases |
| Parametros totales | 1.384.122.122 (1.38B; 679M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; escalares por capa en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, 2.77 GB), con implementacion standalone en `model.py` (solo torch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con 12 cabezas de atencion y 12 cabezas KV (atencion multi-head completa), dimension de embedding 1536 y dimension de cabeza 128. Usa un vocabulario BPE propio de 32768 tokens, codificacion posicional RoPE con base 100000 y MLP con activacion relu^2 sin biases. La atencion sigue un patron de ventana deslizante `SSSL` (768/768/768/2048, repetido por capas, con la ultima capa atendiendo al contexto completo), lo que reduce el coste computacional en capas intermedias.

Incorpora varias modificaciones respecto a un GPT-2 clasico, todas implementadas en `model.py`: embeddings no atados (wte y lm_head separados), escalares residuales por capa (`resid_lambdas`, `x0_lambdas`) que escalan el flujo residual y mezclan de nuevo el embedding inicial, mecanismo "smear" que introduce el embedding del token anterior de forma controlada por compuerta para aportar informacion de bigramas, "backout" que resta el residual de la capa 12 antes de la proyeccion final para eliminar caracteristicas de bajo nivel del calculo de logits, embeddings de valor estilo ResFormer en capas alternas, normalizacion QK con escala q/k de 1.2x y softcap de logits de 15.

El entrenamiento se realizo desde cero sobre 8.757.706.752 tokens de ClimbMix-400B, con 4,18e19 FLOPs y 48,6 horas de reloj en 2x NVIDIA L20 (46 GB, bf16), finalizando en el paso 8352. No se menciona RLHF ni DPO; es un modelo puramente preentrenado. Los pesos fueron verificados para reproducir logits identicos al checkpoint maestro en fp32 en las pruebas de release.

## Capacidades

- Generacion de texto por continuacion: el modelo completa prefijos de texto de forma coherente a nivel local, sin seguir instrucciones.
- Modelo base preentrenado: no esta ajustado para instrucciones ni para seguridad, por lo que no debe usarse como asistente.
- Razonamiento y codigo: no se reportan capacidades especificas de razonamiento, matematicas o generacion de codigo mas alla de la continuacion de texto generica.
- Tool calling / function calling: no soportado (modelo base sin ajuste).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al ingles; otros idiomas son debiles segun la model card.
- Capacidades especiales: no dispone de modo thinking, vision ni audio.
- Evaluacion de bits-per-byte: incluye `token_bytes.pt` para calcular bits-per-byte sobre el vocabulario.

## Casos de uso

- Investigacion sobre eficiencia de entrenamiento: sirve como checkpoint reproducible para estudiar la relacion entre tokens de entrenamiento, FLOPs y calidad (bits-per-byte 0.6974, CORE 0.2586) en modelos de ~1.4B parametros.
- Reproduccion de experimentos de nanochat: al incluir `model.py`, `generate.py` y el tokenizador en JSON/pickle, permite replicar el pipeline de entrenamiento e inferencia en hardware modesto (2x L20).
- Generacion de texto de continuacion en ingles: util para tareas de completado de texto, generacion de articulos o prompts creativos donde no se requiera seguir instrucciones.
- Estudio de arquitecturas alternativas: las modificaciones (smear, backout, embeddings de valor, ventanas deslizantes) permiten analizar el impacto de cada componente en el rendimiento final.
- Evaluacion de tokenizadores BPE personalizados: el vocabulario de 32768 tokens y las tablas en `tokenizer_config.json` permiten comparar con otros tokenizadores en tareas de compresion y bits-per-byte.
- Docencia y formacion: modelo pequeno y ligero (2.77 GB en bf16) adecuado para cursos sobre transformers, entrenamiento desde cero y evaluacion con benchmarks como CORE.
- Base para fine-tuning experimental: al ser un modelo base con licencia MIT, puede servir como punto de partida para ajustes supervisados en dominios especificos en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Parametros | 1.384.122.122 (1.38B; 679M sin embeddings) |
| Validation bits-per-byte (ClimbMix held-out) | 0.6974 |
| CORE score (centrado, GPT-2 = 0.2565) | 0.2586 |
| Tokens de entrenamiento | 8.757.706.752 |
| Computo de entrenamiento | 4,18e19 FLOPs |
| Tiempo de entrenamiento | 48,6 h en 2x NVIDIA L20 (46 GB, bf16) |
| Checkpoint final | paso 8352 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 2.77 GB, por lo que la inferencia cabe en GPUs consumer con 8 GB o mas; en fp32 serian aproximadamente 5.5 GB.
- GPU recomendadas: NVIDIA L20 (usada en entrenamiento), A100, H100 para mayor throughput; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc.).
- Opciones de despliegue: la model card proporciona `generate.py` (CLI) y una implementacion standalone en `model.py` que solo requiere torch, safetensors y tiktoken. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CORE score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-1.4b-d24 | 1.38B | 2048 | 0.2586 | MIT | Hugging Face |
| GPT-2 (referencia) | 1.56B | 1024 | 0.2565 | MIT | Hugging Face / OpenAI |
| Otros checkpoints nanochat | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a GPT-2, que es la referencia citada en la model card. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base: no esta ajustado para instrucciones ni para seguridad; tratar toda salida como continuacion de texto en bruto y no desplegarlo como asistente.
- Datos de entrenamiento en ingles (ClimbMix), por lo que el rendimiento en otros idiomas es debil.
- 8.76B tokens esta muy por debajo del optimo Chinchilla para 1.38B parametros (~28B tokens); un entrenamiento adicional probablemente mejoraria las metricas.
- Contexto de 2048 tokens, y solo la capa final atiende al contexto completo; las capas intermedias usan ventanas deslizantes de 768 tokens.
- Riesgo de alucinacion: al ser un modelo base pequeno, puede generar texto plausible pero incorrecto; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse con texto web en ingles es probable que herede sesgos de ese corpus.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no obstante, la ausencia de ajuste de seguridad desaconseja su uso en produccion orientada a usuarios finales.
- Requiere anteponer `<|bos|>` a cada prompt; omitirlo degrada mediblemente la salida.
- No se han publicado datos de cuantizacion ni de integracion con frameworks de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dengfuping/nanochat-1.4b-d24
- Dataset ClimbMix-400B (shuffle): https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Proyecto nanochat de Andrej Karpathy: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada (la model card incluye `model.py` y `generate.py` en el propio repositorio de Hugging Face)
