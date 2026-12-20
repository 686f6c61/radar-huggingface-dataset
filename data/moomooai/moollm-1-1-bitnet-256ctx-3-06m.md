# moomooai/moollm-1.1-bitnet-256ctx-3.06m

## Resumen

MooLLM-1.1-bitnet-256ctx-3.06M es un modelo de lenguaje causal muy pequeno (3.063.104 parametros) desarrollado por moomooai, entrenado desde cero sobre un corpus local derivado de Common Pile en formato parquet, con un tokenizador BPE a nivel de byte entrenado por el propio autor. Forma parte de la serie MooLLM-1.1, que agrupa variantes con arquitecturas distintas (mamba2, gpt2, llama2 y bitnet), y sigue una nomenclatura autoexplicativa que indica version, arquitectura, longitud de contexto y numero de parametros.

Su interes tecnico radica en que implementa una arquitectura BitNet b1.58 decoder-only con cuantizacion ternaria de pesos mediante straight-through estimator (STE) y cuantizacion INT8 por token en las activaciones, todo ello entrenado en apenas 1,21 horas sobre hardware consumer con Burn y Vulkan. Con 256 tokens de contexto y un vocabulario de 8192 tokens, el modelo esta pensado como banco de pruebas reproducible para investigar entrenamiento de bajo coste, cuantizacion ternaria y exportacion a GGUF/llama.cpp, no como un asistente de proposito general.

La relevancia actual es limitada en terminos de capacidad, pero alta como referencia educativa: demuestra un pipeline completo de entrenamiento, evaluacion y despliegue de un LM ternario extremadamente pequeno, con todos los artefactos publicados (checkpoint de Transformers, GGUF F32, tokenizador y curva de perdida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 decoder-only transformer (BitNetForCausalLM), clonada del backbone de Llama 2 |
| Parametros totales | 3.063.104 (3,06 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de entrenamiento; el GGUF declara el limite real entrenado) |
| Tipos de cuantizacion | Pesos ternarios (-1, 0, 1) con escala gamma = mean(\|w\|) en todas las proyecciones del bloque transformer; activaciones INT8 por token; embeddings sin cuantizar; GGUF exportado en F32 |
| Idiomas soportados | Ingles (segun metadatos; las muestras incluyen caracteres de otros alfabetos de forma residual) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers) y GGUF F32 (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con hidden_size 128, FFN intermedio de 352 con SwiGLU (proyecciones gate/up/down), 2 cabezas de atencion y 2 cabezas KV, head_dim 64 y RoPE con theta 10000. Los embeddings de entrada y salida estan atados (tied) y no se cuantizan. Todas las proyecciones del bloque transformer (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) usan capas BitLinear sin sesgo con cuantizacion ternaria QAT mediante STE y cuantizacion INT8 por token en activaciones. Ademas incorpora dos RMSNorm extra de BitNet (attn_sub_norm antes de o_proj y ffn_sub_norm antes de down_proj) y normalizacion RMSNorm con epsilon 1e-5.

El entrenamiento se realizo desde cero sobre 61.262.080 tokens unicos (64.000 documentos) procedentes de un corpus local Common Pile en parquet, con un tokenizador BPE a nivel de byte de 8192 tokens entrenado por el autor. Se ejecutaron 14.956 pasos de optimizador con batch 16 y contexto 256 (61.259.776 tokens procesados, 20 tokens por parametro, 0,9999 epocas), usando AdamW con warmup lineal y decaimiento coseno, gradient clipping y Burn sobre Vulkan. La perdida final registrada fue 2,1545 (minima registrada 0,9267) y el entrenamiento completo duro 1,2129 horas (01:12:46) a 14.030 tokens/s. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva token a token en ingles, con calidad muy limitada por el tamano (3,06 M de parametros) y el contexto de 256 tokens.
- Modelado de lenguaje base: continuacion de prefijos cortos, sin modo instruct ni seguimiento de instrucciones.
- Exportacion a Transformers (safetensors) y a llama.cpp mediante GGUF F32, con metadatos de contexto entrenado para evitar inferencia fuera de distribucion.
- Inferencia local en CPU/GPU consumer con huella de memoria minima.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue practicamente nula: el entrenamiento y el tokenizador estan orientados a ingles y las muestras revelan fragmentos en otros alfabetos de forma residual.

## Casos de uso

- Docencia y experimentacion en cuantizacion ternaria: sirve para reproducir de principio a fin un pipeline BitNet b1.58 (QAT con STE, escalas gamma, activaciones INT8) en un equipo domestico, comparando la curva de perdida con variantes gpt2, llama2 o mamba2 de la misma serie.
- Validacion de toolchains de despliegue: al publicarse en safetensors y GGUF, permite probar la conversion, carga y ejecucion en llama.cpp, Ollama o vLLM en entornos de CI sin coste de GPU.
- Pruebas de tokenizadores BPE a nivel de byte: el tokenizer.json y el vocabulario de 8192 tokens permiten evaluar decisiones de tokenizacion en corpus pequenos antes de escalar a modelos mayores.
- Benchmarking de motores de inferencia: con 3,06 M de parametros y contexto 256, es util para medir latencias, throughput y consumo de memoria de motores (llama.cpp, Transformers) en hardware muy limitado o embebido.
- Generacion de texto de relleno en demos y prototipos: continuaciones cortas en ingles para probar interfaces, pipelines de streaming o integraciones de API sin depender de modelos grandes.
- Estudio de limites de escala: permite analizar empiricamente que ocurre con 20 tokens por parametro y 0,9999 epocas, y sirve como linea base para experimentos de scaling laws en regimen extremadamente pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados son de entrenamiento: perdida final 2,1545, perdida minima registrada 0,9267, throughput de sesion de 14.030 tokens/s y tiempo total de 1,2129 horas. Las muestras cualitativas de la model card muestran continuaciones incoherentes o fragmentarias, coherentes con el tamano del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F32 (3,06 M de parametros, unos 12 MB de pesos mas embeddings y buffers); en cuantizaciones ternarias o de 4 bits el peso efectivo baja a pocos MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en GTX 1060, RTX 3060, RTX 4090, A100 o H100, y en la practica la CPU es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en Raspberry Pi o dispositivos embebidos.
- Opciones de despliegue: Transformers (safetensors), llama.cpp (GGUF F32), Ollama y vLLM mediante importacion del checkpoint; el autor menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles para inferencia; solo se conoce el throughput de entrenamiento de 14.030 tokens/s en Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MooLLM-1.1-bitnet-256ctx-3.06M | 3,06 M | 256 | BitNet b1.58 decoder-only | MIT | Hugging Face (safetensors + GGUF) |
| MooLLM-1.1 gpt2 / llama2 / mamba2 (misma serie) | no disponible | 256 (ampliable a 4k-8k en futuras variantes) | GPT-2, Llama 2 y Mamba2 | MIT | Hugging Face (serie MooLLM-1.1) |
| TinyStories-style LMs (p. ej. modelos de ~1-10 M) | ~1-10 M | 256-512 | Transformer decoder-only | variable | Hugging Face |
| SmolLM2-135M | 135 M | 8192 | Transformer decoder-only | Apache 2.0 | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible porque el modelo no publica benchmarks. Frente a TinyStories o SmolLM2, MooLLM-1.1-bitnet destaca por su licencia MIT, su arquitectura ternaria y su tamano extremadamente reducido, pero carece de datos de evaluacion que permitan comparar calidad.

## Limitaciones y advertencias

- Calidad muy baja: con 3,06 M de parametros y 20 tokens por parametro, las generaciones son incoherentes, repetitivas o fragmentarias, como muestran las propias muestras del autor.
- Contexto muy corto (256 tokens) y entrenado con ese limite; superarlo produce inferencia fuera de distribucion, aunque el GGUF declara el limite real para evitarlo.
- Riesgo alto de alucinacion y de texto sin sentido; no es apto para tareas factuales ni para produccion orientada a usuario final.
- Sesgos desconocidos: no se documenta composicion del corpus Common Pile utilizado ni analisis de sesgos; el entrenamiento en ingles limita el uso multilingue.
- Licencia MIT: permite uso comercial, pero no hay garantias ni soporte; el modelo se distribuye tal cual.
- No dispone de ajuste por instrucciones, tool calling ni mecanismos de seguridad; cualquier despliegue requeriria filtros externos.
- El repo indica 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado del repo es 0.0 GB, por lo que la disponibilidad de artefactos debe verificarse directamente en el Hub.
- Entrenado con Burn/Vulkan y exportado a GGUF F32: no se documentan variantes cuantizadas a 4 bits ni pruebas de compatibilidad con todos los motores.

## Enlaces

- Hugging Face: https://huggingface.co/moomooai/moollm-1.1-bitnet-256ctx-3.06m
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
