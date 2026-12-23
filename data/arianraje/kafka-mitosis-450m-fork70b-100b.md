# arianraje/kafka-mitosis-450m-fork70b-100b

## Resumen

`arianraje/kafka-mitosis-450m-fork70b-100b` es un conjunto de checkpoints reanudables de un experimento de preentrenamiento denominado `mitosis-450m-fork70B-to-100B`, publicado por el usuario arianraje bajo licencia Apache 2.0. El modelo base es una variante a escala lineal reducida a la mitad de Qwen3-4B, bautizada como Mitosis-450M, con 18 capas, dimensión oculta de 1280, dimensión de feed-forward de 4864 y un vocabulario de 49.152 tokens compartido con SmolLM2.

El interés del repositorio no reside tanto en el modelo final como en la metodología: emplea un esquema de modelado "desagregado" (disaggregated modeling) con atención diferenciada para prefill y decode, más un adaptador de caché que reduce las cabezas KV de 8 a 2 durante la decodificación. El entrenamiento sigue un calendario WSD (warmup-stable-decay) sobre 100.000 millones de tokens, con un fork que arranca en los 70.000 millones y una fase de decaimiento que comienza en los 90.000 millones.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, por lo que debe considerarse un checkpoint experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención desagregada (prefill/decode) y CacheAdapter |
| Parametros totales | 698.847.488 (~699M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio se describe como checkpoints reanudables) |

Desglose de parametros declarado en los metadatos del run:

| Componente | Parametros |
|---|---|
| Embedding | 62.914.560 |
| Shared non-embedding | 336.293.120 |
| Prefill attention | 94.376.448 |
| Decode attention | 200.544.768 |
| Cache adapter | 4.718.592 |
| Total | 698.847.488 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only derivado de Qwen3-4B escalado linealmente a la mitad: `L=18`, `d=1280`, `d_ff=4864`, `head_dim=128`. La innovación principal es la separación entre atención de prefill y atención de decode. En modo "Stock" la configuración es 16 cabezas de query y 4 de key/value; en prefill pasa a 8Q/8KV y en decode a 32Q/2KV, con un CacheAdapter que transforma la caché de 8 a 2 cabezas KV. Esto permite optimizar por separado el coste de procesar el prompt y el de generar tokens, reduciendo el tamaño de la caché KV durante la decodificación.

El modelo incorpora Peri-LN, QK-Norm compartida, RoPE con `θ=500k` y un vocabulario de 49.152 tokens compartido con SmolLM2. El entrenamiento se realizó en modo "mitosis" sobre 100.000 millones de tokens con un batch global de 1.048.576 tokens, pico de learning rate de 0,002, `min_lr=0,0` y un calendario WSD cuyo decaimiento arranca en los 90.000 millones de tokens. El fork parte de los 70.000 millones de tokens, con un `s_eff` de 2693,08. Los metadatos apuntan a un proyecto de Weights & Biases alojado en CoreWeave (`araje/Kafka_Mitosis`).

## Capacidades

- Generación de texto autoregresiva con arquitectura decoder-only.
- Decodificación con caché KV reducida durante la fase de decode (2 cabezas KV frente a 8 en prefill), orientada a eficiencia en inferencia.
- Capacidad de reanudación de entrenamiento: los checkpoints están pensados para continuar el preentrenamiento desde los 70.000 millones de tokens.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se especifican capacidades multilingües; el campo de idiomas no está disponible.

## Casos de uso

- Investigación en preentrenamiento a escala: el checkpoint sirve para reproducir o extender el experimento `mitosis-450m-fork70B-to-100B`, reanudando desde los 70.000 millones de tokens con el calendario WSD ya definido.
- Estudio de atención desagregada: permite medir el impacto de separar configuraciones de cabezas Q/KV entre prefill y decode sobre latencia y uso de memoria en inferencia.
- Evaluación de CacheAdapter: útil para validar técnicas de compresión de caché KV (de 8 a 2 cabezas) en modelos pequeños antes de trasladarlas a modelos mayores.
- Experimentos de ablación de arquitectura: al ser una variante exacta a media escala de Qwen3-4B, facilita comparaciones controladas de hiperparámetros como RoPE `θ=500k`, Peri-LN o QK-Norm compartida.
- Base para fine-tuning académico: con ~699M parámetros y licencia Apache 2.0, puede servir como punto de partida para tareas downstream en entornos de investigación con recursos limitados.
- Benchmarking de eficiencia de vocabulario: el uso del vocabulario de SmolLM2 (49.152 tokens) permite estudiar el equilibrio entre tamaño de embedding y cobertura léxica en modelos de menos de 1.000 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa por tamaño (~699M parámetros), en FP16 rondaría 1,4 GB de pesos, y en cuantización de 8 bits o 4 bits bajaría a menos de 1 GB, pero el repositorio no publica pesos cuantizados ni confirmación de estos formatos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, pero no hay confirmación oficial ni formatos GGUF publicados.
- Opciones de despliegue: no disponible. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arianraje/kafka-mitosis-450m-fork70b-100b | ~699M | No disponible | Apache 2.0 | Checkpoint experimental, 0 descargas |
| Qwen3-4B (modelo de referencia del que deriva) | ~4B | No disponible en esta ficha | No disponible en esta ficha | Modelo publicado por Alibaba |
| SmolLM2 (proveedor del vocabulario) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Modelo publicado por Hugging Face |

La comparativa es limitada porque el repositorio no aporta datos de rendimiento ni de contexto que permitan contrastar capacidades. La única relación documentada es que Mitosis-450M es una versión a media escala lineal de Qwen3-4B y que reutiliza el vocabulario de SmolLM2.

## Limitaciones y advertencias

- Artefacto experimental: 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere que no ha sido validado por la comunidad.
- Sin datos de benchmarks: no hay evidencia publicada de calidad en tareas de lenguaje, código o matemáticas.
- Idiomas no especificados: no se puede asumir soporte multilingüe ni siquiera en inglés.
- Longitud de contexto no documentada: no se conoce la ventana máxima efectiva pese a usar RoPE con `θ=500k`.
- Formato de pesos no confirmado: no se indica si los checkpoints están en safetensors, GGUF u otro formato, lo que dificulta su carga directa en frameworks estándar.
- Sin cuantizaciones publicadas: no hay versiones GGUF, AWQ ni GPTQ disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un checkpoint de preentrenamiento intermedio (70B→100B tokens) su utilidad directa en producción es dudosa.
- Riesgo de alucinación: no evaluado; al ser un modelo de ~699M parámetros sin ajuste instructivo documentado, es esperable un comportamiento de modelo base.
- Dependencia de infraestructura: los metadatos apuntan a un proyecto de W&B en CoreWeave, lo que puede dificultar la reproducibilidad fuera de ese entorno.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-mitosis-450m-fork70b-100b
- Run de Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Mitosis/runs/mitosis-450m-fork70B-to-100B
