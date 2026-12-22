# arianraje/kafka-mitosis-450m-trunk-100b

## Resumen

`arianraje/kafka-mitosis-450m-trunk-100b` es un checkpoint intermedio de preentrenamiento publicado por el usuario arianraje dentro del proyecto Kafka Mitosis, una linea de investigacion centrada en el modelado desagregado y el entrenamiento de modelos de lenguaje con planificacion de tasa de aprendizaje WSD (warmup-stable-decay). El modelo, denominado Mitosis-450M, es una reduccion a escala lineal exacta (1/2) de Qwen3-4B: 18 capas, dimension de modelo 1280, dimension de feed-forward 4864 y head_dim 128.

El checkpoint corresponde al tramo "trunk" del run `mitosis-450m-trunk-0B-to-100B`, es decir, el estado del modelo tras 100.000 millones de tokens de preentrenamiento, antes de la fase de decaimiento de learning rate (que comienza en 90.000 millones de tokens). Cuenta con 517.177.088 parametros totales (62.914.560 de embedding y 454.262.528 no-embedding) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia es principalmente de investigacion: documenta una arquitectura con atencion desagregada por fase (prefill y decode con configuraciones de cabezas distintas) y un adaptador de cache, orientada a estudiar el escalado y la eficiencia en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B a escala 1/2), con atencion desagregada por fase (Stock 16Q/4KV, Prefill 8Q/8KV, Decode 32Q/2KV), CacheAdapter 8→2, Peri-LN + shared QK-Norm, RoPE θ=500k |
| Parametros totales | 517.177.088 (embedding: 62.914.560; no-embedding: 454.262.528) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (RoPE con θ=500k; longitud maxima no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Mitosis-450M es un transformer decoder-only de 18 capas con dimension 1280, dimension de feed-forward 4864 y head_dim 128, construido como una reduccion a escala lineal exacta (1/2) de Qwen3-4B. La innovacion principal es la atencion desagregada por fase: el modelo usa configuraciones distintas de cabezas query/key-value segun el regimen de inferencia (16Q/4KV en modo stock, 8Q/8KV en prefill y 32Q/2KV en decode), junto con un CacheAdapter que reduce de 8 a 2 las cabezas KV en cache. Incorpora Peri-LN, QK-Norm compartida, RoPE con θ=500k y un vocabulario compartido de SmolLM2 de 49.152 tokens con embeddings atados.

El entrenamiento se realizo en modo "trunk" con 100.000 millones de tokens totales, batch global de 1.048.576 tokens por paso, learning rate pico de 0,002 y planificacion WSD con inicio de decaimiento en 90.000 millones de tokens y lr minimo 0,0. El parametro `s_eff` registrado es 2693,08. No se dispone de informacion sobre la composicion del dataset de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modelo de lenguaje de 517 millones de parametros.
- Capacidad de razonamiento y generacion de codigo limitada por el tamano y por tratarse de un checkpoint de preentrenamiento intermedio (sin ajuste instruccional documentado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales: atencion desagregada por fase con CacheAdapter para reducir el coste de cache KV en decode; RoPE de base 500k que sugiere soporte de contextos largos, aunque la longitud efectiva no esta documentada.

## Casos de uso

- Investigacion sobre atencion desagregada: el checkpoint permite reproducir y analizar el comportamiento de configuraciones de cabezas distintas en prefill (8Q/8KV) y decode (32Q/2KV) frente a la configuracion stock (16Q/4KV), evaluando el impacto del CacheAdapter 8→2 en memoria y latencia.
- Estudio de planificacion WSD: al ser un checkpoint "trunk" en 100B tokens con decaimiento programado a partir de 90B, sirve para analizar la dinamica de entrenamiento y comparar estados intermedios antes y despues del decaimiento.
- Experimentos de escalado: al ser una reduccion exacta 1/2 de Qwen3-4B, es util como punto de referencia para estudios de scaling laws y comparaciones controladas de arquitectura.
- Fine-tuning academico: con 517M de parametros y licencia Apache 2.0, es viable ajustarlo en una unica GPU consumer para tareas especificas de investigacion (clasificacion, generacion de dominio, etc.).
- Evaluacion de eficiencia de cache KV: el CacheAdapter 8→2 permite medir el ahorro de memoria en decode en entornos con VRAM limitada.
- Base para destilacion o continuacion de preentrenamiento: el checkpoint puede servir como inicializacion para runs adicionales de preentrenamiento o destilacion desde modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,0-1,1 GB para los pesos (517M parametros) mas el coste de la cache KV, que depende de la longitud de contexto y de la configuracion de cabezas por fase.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,5-0,6 GB; en 4 bits, alrededor de 0,3 GB (estimaciones teoricas, no verificadas).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en bf16 con contextos moderados; A100/H100 no son necesarias para inferencia, aunque pueden usarse para evaluacion a gran escala.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: no se documentan en la model card; al tratarse de safetensors de un transformer estandar con atencion desagregada personalizada, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta garantizada y requeriria implementacion especifica de la arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arianraje/kafka-mitosis-450m-trunk-100b | 517M | No disponible | Apache 2.0 | Hugging Face | Checkpoint de preentrenamiento intermedio con atencion desagregada |
| Qwen3-4B | ~4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base del que deriva a escala 1/2 |
| SmolLM2 (variantes 360M/1.7B) | 360M / 1.7B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Referencia de tamano similar; vocabulario compartido de 49.152 tokens |

Los datos de contexto, rendimiento y licencia de los modelos comparables no estan disponibles en la informacion proporcionada y deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento intermedio ("trunk") sin ajuste instruccional documentado; no debe esperarse un comportamiento de asistente ni de chat alineado.
- Riesgo de alucinacion elevado por el tamano reducido (517M) y por la ausencia de fases de RLHF/DPO documentadas.
- No hay informacion sobre sesgos, composicion del dataset ni idiomas soportados; el rendimiento multilingue es incierto.
- La arquitectura de atencion desagregada (Stock/Prefill/Decode con distintas configuraciones de cabezas y CacheAdapter) no es estandar, por lo que el soporte en frameworks de inferencia populares (vLLM, llama.cpp, TGI) no esta documentado y puede requerir implementacion propia.
- La longitud de contexto efectiva no esta especificada; aunque RoPE usa θ=500k, no hay datos de evaluacion a contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ha sido validado para produccion y carece de garantias de calidad.
- El repositorio ocupa 38,3 GB, lo que sugiere la presencia de multiples checkpoints o artefactos adicionales no detallados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-mitosis-450m-trunk-100b
- Run de Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Mitosis/runs/mitosis-450m-trunk-0B-to-100B
