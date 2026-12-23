# goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX

## Resumen

Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX es una cuantización de precisión mixta del modelo Qwen/Qwen3-Coder-Next, publicada por el usuario goodmai. Se trata de un modelo de arquitectura `qwen3_next` de tipo Mixture of Experts (MoE) de clase 80B, con 48 capas, 512 expertos enrutados con top-10 y 1 experto compartido, orientado a generación de texto y código.

La particularidad de esta versión es el esquema de cuantización PV-MACaQ, que aplica una rotación Walsh-Hadamard por bloques de 64, un `pre_scale` basado en la desviación estándar, barrido de clipping, pulido V-step de ±1 y reajuste por mínimos cuadrados del `pre_scale`. Los expertos enrutados se cuantizan a 3 bits, mientras que las capas densas, GDN y el experto compartido se mantienen a 4 bits, y los embeddings y `lm_head` a 6 bits afines.

El resultado es un footprint de 33,17 GB (4,17 bits por peso) con una SQNR media de 19,54 dB, frente a los 18,21 dB de una cuantización afín RTN ingenua. Está empaquetado en formato MLX/safetensors para Apple Silicon y se ejecuta con el runtime Basalt, que permite streaming de expertos desde SSD con caché en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_next`), 48 capas, 512 expertos enrutados top-10 + 1 experto compartido, 36 capas GDN recurrentes |
| Parametros totales | Clase 80B (recuento exacto no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit PV-MACaQ (expertos enrutados), 4-bit PV-MACaQ (densas/GDN/experto compartido), 6-bit affine (embeddings y `lm_head`); media de 4,17 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (49 shards, 35.617.891.608 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-Coder-Next, un MoE de 48 capas con 512 expertos enrutados (top-10) más un experto compartido, e incluye 36 capas GDN (Gated DeltaNet) recurrentes que el autor verifica como estables (0 estados no finitos o saturados). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación de esta ficha reside en la cuantización PV-MACaQ: rotación Walsh-Hadamard por bloques de 64 para reducir valores atípicos, `pre_scale = std^0.5`, barrido de clipping, pulido V-step de ±1 y reajuste por mínimos cuadrados del `pre_scale`. Los expertos enrutados usan `group_size=64`, `hadamard_block=64` y `per_expert_pre_scale=true`. La mejora más notable se da en `switch_mlp.down_proj` de los expertos enrutados, que pasa de 12,72 dB con RTN a 17,66 dB con PV-MACaQ.

## Capacidades

- Generación de texto y código, con pipeline `text-generation` y modo conversacional.
- Soporte de tool calling: el autor reporta pruebas superadas de llamadas forzadas y automáticas (2,15 s).
- Razonamiento multi-paso y uso como agente, con soporte del runtime Basalt para API local compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles.
- Determinismo greedy verificado (239/239 coincidencias entre caché de 6 GB y 3 GB).

## Casos de uso

- Asistente de código en local para Apple Silicon: el modelo se ejecuta con Basalt sobre MLX aprovechando el streaming de expertos desde SSD, lo que permite usar un MoE de clase 80B en un M4 Pro de 24 GB de RAM unificada.
- Generación de código en pipelines de desarrollo: al exponer una API local compatible con OpenAI y Anthropic, puede integrarse como backend de herramientas de autocompletado, revisión o generación de tests sin salida a la nube.
- Agentes con tool calling: el soporte de MCP y de llamadas a funciones permite construir agentes que invocan herramientas locales (shell, ficheros, APIs) con el modelo como planificador.
- Prototipado de aplicaciones conversacionales: el modo conversacional y la API REST local facilitan iterar sobre prompts y flujos multi-turno en un entorno controlado.
- Evaluación de técnicas de cuantización: la ficha publica métricas de SQNR y de rendimiento con distintas políticas de caché (SIEVE, route prior, PSR, lookahead), lo que la convierte en referencia para estudiar cuantización de MoE en hardware de consumo.
- Investigación sobre streaming de expertos: los datos de SSD leído, misses de caché, hits en RAM y swapouts sirven para analizar el equilibrio entre memoria y latencia en inferencia de MoE con memoria limitada.
- Despliegue offline en estaciones de trabajo Mac: al no requerir GPU dedicada ni conexión, es adecuado para entornos con requisitos de privacidad donde el código no puede salir del equipo.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Pro de 24 GB con Basalt `1e00732` (build de release) y flags de streaming de expertos (`--expert-cache-gb 6 --expert-eviction-policy sieve --expert-route-prior 1.0 --expert-route-margin 0.5 --expert-psr --expert-prefetch-depth 2 --expert-ram-tier-gb 2.0`):

| Modo | SLO Decode | Última req. tok/s | TTFT p50 | ITL p50 | Lectura SSD | Fallos de caché | Hits en RAM | Swapouts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Streaming base (caché 6 GB) | 11,44 tok/s | 14,24 tok/s | 6,790 s | 83,5 ms | 97,62 GB | 172.174 | 0 | 250.124 |
| SIEVE + Route Prior + PSR + Lookahead(2) + RAM tier 2 GB | 14,74 tok/s | 19,93 tok/s | 5,467 s | 69,0 ms | 60,94 GB | 105.651 | 9.445 | 179.240 |

Calidad de cuantización: SQNR media de 19,54 dB frente a 18,21 dB de la cuantización afín RTN ingenua; `switch_mlp.down_proj` de expertos enrutados pasa de 12,72 dB a 17,66 dB.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Footprint en disco de los pesos: 33,17 GB (49 shards safetensors).
- VRAM/RAM unificada: no es posible inferir un requisito mínimo exacto a partir de los datos; el autor demuestra ejecución con caché de expertos de 6 GB más un tier de RAM de 2 GB sobre un equipo de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (el runtime Basalt está orientado a MLX y Swift 6.4); no hay datos de ejecución en GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el formato MLX está pensado para Apple Silicon.
- Opciones de despliegue: Basalt (`basalt serve --model ... --rest`), con soporte de API local OpenAI, Anthropic y MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT p50 de 5,467 s e ITL p50 de 69,0 ms en la configuración optimizada; 14,74 tok/s de decode sostenido y 19,93 tok/s en la última petición sobre M4 Pro de 24 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX (esta ficha) | Clase 80B MoE, 4,17 bpw | No disponible | SQNR 19,54 dB; 14,74 tok/s en M4 Pro 24 GB | Apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-Coder-Next (base) | Clase 80B MoE | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |
| Cuantización afín RTN ingenua del mismo base | Clase 80B MoE | No disponible | SQNR 18,21 dB | Apache-2.0 | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización a 3 bits en los expertos enrutados introduce pérdida de calidad medible (SQNR media de 19,54 dB), aunque superior a la de RTN.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no hay soporte documentado para CUDA ni para runtimes estándar como vLLM o llama.cpp.
- El despliegue depende de streaming de expertos desde SSD, con cientos de miles de swapouts y fallos de caché en las mediciones, lo que implica latencia sensible al almacenamiento y a la política de caché.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto máxima.
- Riesgo de alucinación: no evaluado en la información disponible.
- La licencia Apache-2.0 del modelo base se mantiene, pero el autor advierte de que cada repositorio de modelos lleva su propia licencia de pesos; conviene verificar antes de uso comercial.
- El modelo está pensado para generación de texto y código; no hay evidencia de capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
