# arianraje/kafka-205m-mitosis-fork70b-100b

## Resumen

`arianraje/kafka-205m-mitosis-fork70b-100b` es un checkpoint intermedio de un experimento de preentrenamiento denominado `mitosis-205m-fork70B-to-100B`, publicado por el usuario arianraje bajo el marco que el autor llama "kafka-mitosis" y "disaggregated-modeling". El checkpoint corresponde al tramo de entrenamiento entre 70.000 millones y 100.000 millones de tokens de un modelo que el autor describe como `Mitosis-450M`, una version a escala lineal reducida a la mitad de Qwen3-4B, con 18 capas, dimension oculta de 1280, dimension de feed-forward de 4864 y `head_dim` de 128.

La relevancia de este repositorio es metodologica mas que de producto: documenta una tecnica de atencion desagregada por fase de inferencia (prefill, decode y un adaptador de cache) sobre un vocabulario compartido y congelado de SmolLM2 de 49.152 tokens, junto con un esquema de planificacion de tasa de aprendizaje WSD (warmup-stable-decay) con inicio de decaimiento a los 90.000 millones de tokens. El conteo de parametros declarado en los metadatos es de 352.377.856 parametros totales, no 205 millones, lo que sugiere que la nomenclatura del run no coincide con el recuento real del checkpoint.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 23 de diciembre de 2026 y no dispone de model card completa ni de resultados de evaluacion. Debe tratarse como un artefacto de investigacion reproducible, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion desagregada por fase (prefill, decode, cache adapter), Peri-LN y shared QK-Norm, RoPE con theta 500k |
| Parametros totales | 352.377.856 (segun `param_counts.total` del bloque de metadatos del run) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Desglose de parametros declarado por el autor:

| Componente | Parametros |
|---|---|
| Embedding | 50.331.648 |
| Shared non-embedding | 141.607.936 |
| Prefill attention | 50.334.720 |
| Decode attention | 106.957.824 |
| Cache adapter | 3.145.728 |
| Total | 352.377.856 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con una configuracion derivada de Qwen3-4B reducida a la mitad de escala lineal: `L=18` capas, `d=1280`, `d_ff=4864`, `head_dim=128`, RoPE con `theta=500k` y vocabulario de SmolLM2 de 49.152 tokens con embeddings atados. La innovacion principal es la desagregacion de la atencion en tres modulos con presupuestos de cabezas distintos segun la fase: atencion de prefill con 8 cabezas de consulta y 8 de clave-valor, atencion de decode con 32 cabezas de consulta y 2 de clave-valor, y un CacheAdapter que proyecta de 8 a 2 cabezas. La configuracion "Stock" de referencia usa 16 cabezas de consulta y 4 de clave-valor. Ademas incorpora Peri-LN y QK-Norm compartida.

El entrenamiento corresponde a un tramo de continuacion ("fork") desde 70.000 millones hasta 100.000 millones de tokens, con un total planificado de 100.000 millones, `global_batch_tokens` de 1.048.576, `peak_lr` de 0,002, `min_lr` de 0,0 y un esquema WSD cuyo decaimiento comienza a los 90.000 millones de tokens. El campo `s_eff` vale 2693,08, aunque la model card no explica su definicion. No se documenta la composicion del dataset de entrenamiento, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El proyecto de seguimiento es `araje/Kafka_Mitosis` en Weights & Biases, alojado en un espejo de CoreWeave.

## Capacidades

- Generacion de texto autoregresiva como capacidad base de un modelo de lenguaje preentrenado.
- Razonamiento y conocimiento general: no hay evaluacion publicada que permita confirmarlo.
- Generacion de codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el vocabulario de SmolLM2 esta orientado mayoritariamente a ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Perfil de inferencia con rutas separadas de prefill y decode, pensado para optimizar la latencia de decodificacion mediante el CacheAdapter.

## Casos de uso

- Investigacion sobre atencion desagregada: el checkpoint permite reproducir y analizar la separacion entre atencion de prefill, atencion de decode y adaptador de cache, comparando su comportamiento frente a la configuracion "Stock" de 16Q/4KV.
- Experimentos de planificacion de tasa de aprendizaje WSD: al ser un checkpoint intermedio entre 70.000 y 100.000 millones de tokens, sirve para estudiar el efecto del decaimiento iniciado a los 90.000 millones sobre la perdida y la calidad del modelo.
- Estudio de escalado lineal: al derivar de Qwen3-4B con la mitad de escala lineal, es util para validar leyes de escalado en regimenes de 350 millones de parametros.
- Pruebas de eficiencia de cache KV: el CacheAdapter de 8 a 2 cabezas permite medir el ahorro de memoria y el impacto en latencia en despliegues de decodificacion larga.
- Benchmarking de vocabularios atados: el uso del vocabulario de SmolLM2 con embeddings atados facilita comparaciones controladas frente a otros modelos pequenos con el mismo tokenizador.
- Base para ajuste fino posterior: con licencia Apache 2.0 y pesos en safetensors, puede servir como punto de partida para experimentos de fine-tuning en tareas concretas, siempre que se valide antes su calidad real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 352 millones de parametros, en fp32 el peso ocupa aproximadamente 1,4 GB; en fp16 o bf16, unos 0,7 GB; en int8, unos 0,35 GB. La memoria adicional para cache KV depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en fp16; no se requiere hardware de centro de datos.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en GPUs integradas con memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: al publicarse solo en safetensors y sin model card de inferencia, no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI; seria necesario convertir los pesos y verificar la compatibilidad de la arquitectura desagregada con el runtime elegido.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-mitosis-fork70b-100b` | 352.377.856 | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion con atencion desagregada |
| Qwen3-4B | 4.000 millones (aproximado) | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo del que deriva la configuracion a media escala |
| SmolLM2 (familia) | 135M a 1.7B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Comparte vocabulario de 49.152 tokens con este checkpoint |

La comparativa es estructural: no hay datos de rendimiento del checkpoint que permitan contrastar calidad frente a Qwen3-4B o SmolLM2.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento, no un modelo ajustado por instrucciones; no cabe esperar comportamiento conversacional ni seguimiento de instrucciones fiable.
- El recuento real de parametros (352 millones) no coincide con la nomenclatura del run (205m), lo que exige precaucion al interpretar la documentacion del autor.
- No hay evaluaciones publicadas, ni de calidad, ni de sesgos, ni de alucinacion.
- No se documenta la composicion del dataset de entrenamiento, por lo que se desconocen sesgos heredados y posibles problemas de contaminacion.
- La longitud de contexto no esta especificada, lo que impide planificar despliegues con ventanas largas.
- Los idiomas soportados no estan documentados; el vocabulario de SmolLM2 sugiere un sesgo hacia el ingles.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones hace desaconsejable su uso en produccion sin validacion previa.
- La arquitectura desagregada con modulos de prefill, decode y cache adapter puede no ser compatible con runtimes estandar, lo que anade coste de integracion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de mantenimiento ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-mitosis-fork70b-100b
- Run de Weights & Biases (espejo CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Mitosis/runs/mitosis-205m-fork70b-100B
