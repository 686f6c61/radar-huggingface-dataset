# JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10

## Resumen

DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10 es un paquete de inferencia firmado y empaquetado por JMNI-Labs que combina el modelo base DeepSeek-V4.1-Flash-1214 (de DeepSeek) con un sidecar de direccionamiento de activaciones (WARMIND-1214-Steering-Sidecar) y lo exporta como núcleo de ejecución TP=4 para cuatro nodos NVIDIA DGX Spark / GB10 (SM121, 128 GB de memoria unificada) sobre RoCEv2 dual-rail ConnectX-7. No es un modelo entrenado desde cero: es una cuantización y un runtime especializado que permite servir dos modos desde el mismo núcleo firmado, el modelo base sin modificaciones y una versión con steering aplicado.

El objetivo es ofrecer una ruta de despliegue reproducible y firmada (Ed25519 por JMNI-Labs) para DeepSeek-V4.1-Flash en hardware GB10, con cuantización MXFP4-CSF, cabezal NVFP4 para el draft, FP8 para el cabezal Markov y MLA en BF16. La build del 20 de diciembre de 2026 añade MTP-7 (decodificación especulativa con hasta 7 tokens de draft y capacidad de 256), prefill asimétrico RoCEv2, prefetch TMA a L2 y optimizaciones específicas para SM121.

Su relevancia actual radica en que demuestra un patrón de empaquetado de modelos para clústeres pequeños de DGX Spark con memoria unificada, con perfiles de caché KV de hasta 26,25 millones de tokens y un consumo fijo de 73,9 GiB de GPU por rango, lo que permite planificar capacidad en entornos de producción con hardware relativamente asequible frente a nodos H100 o B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLA (Multi-head Latent Attention) y MoE (Mixture of Experts); el paquete incluye MTP (Multi-Token Prediction) para especulación y un sidecar de steering |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y el autor advierte de no inferir tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4-CSF (expertos), NVFP4 (cabezal draft), FP8 (cabezal Markov), BF16 (MLA); etiquetas del repo: 8-bit, fp8 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para el runtime Flare/Hyperflare; tamaño del repo 836,3 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con atención latente (MLA) y capas MoE, al que se añade un sidecar de steering (WARMIND-1214-Steering-Sidecar, 668,1 KiB, SHA-256 eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f) que permite aplicar una escala de steering por petición HTTP entre 0,0 (modelo base intacto, con deriva de logprobs top-3 de 0,000000 según el autor) y 1,0 (modo WARMIND completo). El paquete no incluye información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esos datos corresponden a la model card de deepseek-ai/DeepSeek-V4.1-Flash-1214, no disponible en la información proporcionada.

La innovación técnica del paquete es el runtime: exportación TP=4 con sharding por filas en prefill y atención, packed prefill, muestreo con vocabulario paralelo, decodificación especulativa adaptativa DSpark con MTP-7 (anchuras 1..8, capacidad 256, presupuesto de grafo 80), prefill asimétrico RoCEv2 (half-attention / single-MoE), prefetch TMA a L2 durante el poll-RTT de RoCE y MLA, fusión de mHC post-Y RMSNorm con Sinkhorn oculto, flags persistentes de split-K por llamada y prefill inline W4A8-MX CSF M128 para SM121. Requiere flare v0.7.7 o superior (Execution ABI 6, RoCE Proxy ABI 15) y se apoya en hyperflare-inference 651d2b7, hyperflare-recipes 833a3a5, flashinfer 99b0b71d, torch 2.14.1+cu132 y triton 3.8.0.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Decodificación especulativa con MTP-7 (hasta 7 tokens de draft por paso, capacidad total de 256 tokens especulativos).
- Atención con contexto de 1.048.576 tokens.
- Soporte de dos modos de comportamiento por petición mediante `core_parameters.steering_scale` (0.0 base, 1.0 steered), con aislamiento de caché de prefijo por parámetros.
- Concurrencia de hasta 32 peticiones simultáneas con tamaño de chunk de prefill de 8192 tokens.
- Caché KV híbrida con tablas Engram en RAM o en disco: 5,65M tokens KV en modo híbrido de baja latencia o 26,25M tokens en modo disco de alta capacidad, sin swap.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada (no se declaran en la model card).

## Casos de uso

- Atención al cliente automatizada multi-turno: el contexto de 1.048.576 tokens y hasta 32 peticiones concurrentes permiten mantener historiales largos y varios clientes simultáneos en un clúster de 4× DGX Spark, con la caché KV híbrida (5,65M tokens) evitando recomputar prefijos.
- Procesamiento de documentos extensos con imagen y texto: al ser un pipeline image-text-to-text con contexto de 1M, se puede usar para analizar informes, contratos o manuales técnicos con figuras y tablas, manteniendo el documento completo en contexto sin troceado.
- Generación de código asistida en IDE o pipelines internos: el modelo base DeepSeek-V4.1-Flash está orientado a tareas de código y razonamiento; el despliegue TP=4 con prefill empaquetado reduce el TTFT en prompts largos de repositorio.
- Búsqueda y recuperación aumentada (RAG) de alta capacidad: el perfil High-KV Disk con 26,25M tokens KV y caché de filas de 8 GiB permite retener muchos documentos indexados en caché de prefijo, útil en asistentes de conocimiento corporativo.
- Evaluación de comportamiento con steering: el modo WARMIND (steering_scale=1.0) permite comparar por petición el modelo base frente a la versión dirigida, útil para investigación de alineamiento y control de estilo sin reentrenar.
- Servicio de inferencia on-premise en hardware GB10: el paquete firmado y el consumo fijo de 73,9 GiB por rango permiten planificar capacidad en cuatro DGX Spark con arranque en caché caliente de 26–30 s, adecuado para entornos con requisitos de soberanía de datos.
- Prototipado de agentes con razonamiento de varios pasos: la decodificación especulativa MTP-7 y la concurrencia de 32 permiten servir varios agentes en paralelo con latencias de prefill bajas (0,69 s para 8K tokens).

## Benchmarks y rendimiento

Datos publicados por el autor para 4× GB10 TP=4, RoCEv2 dual-rail CX7, reloj limitado a 0–2350 MHz (bin 2333 MHz) y 0 B de swap, en prefill en frío con prosa en inglés y aguja fría de 256K sobre perfil híbrido de 25 GiB:

| Contexto | Tokens de prompt | TTFT | tok/s cliente | Notas |
|---|---:|---:|---:|---|
| 8K | 7.990 | 0,69 s | 11.632 | Prosa en frío (cached_tokens=1) |
| 32K | 31.974 | 2,46 s | 13.020 | Prosa en frío (cached_tokens=1) |
| 64K | 63.953 | 4,75 s | 13.464 | Prosa en frío (cached_tokens=1) |
| 128K | 127.914 | 9,48 s | 13.493 | Prosa en frío (cached_tokens=1) |
| 256K (aguja) | 251.481 | 19,00 s | no disponible | Dato truncado en la model card |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este paquete ni para el modelo base.

## Requisitos de hardware

- Hardware objetivo: 4× NVIDIA GB10 (SM121, DGX Spark o ASUS Ascent GX10), 128 GB de memoria unificada por nodo, interconexión RoCEv2 dual-rail ConnectX-7.
- Huella fija de GPU: 73,9 GiB por rango, con 557,3 MiB de host mapeado, 140 grafos y 4.929 kernels en 3.373 módulos.
- Memoria de host: se recomienda `--memory-limit=-6GiB` para dejar 5,7–6,6 GiB de margen al sistema operativo por Spark.
- Caché KV: 5,65M tokens (4,8 GiB) en modo híbrido de baja latencia; 26,25M tokens (21,9 GiB) en modo disco de alta capacidad, en ambos casos con 0 B de swap.
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el paquete está dimensionado para 4 nodos GB10 con memoria unificada y TP=4.
- Despliegue: runtime Flare/Hyperflare (flare v0.7.7 o superior), con soporte de packed prefill, sharding por filas, vocabulario paralelo y MTP adaptativo. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Arranque en caché caliente: 26–30 s en los cuatro nodos.
- Throughput de prefill: 11.632–13.493 tok/s del cliente según contexto; TTFT de 0,69 s a 8K y 19,00 s a 256K. No se publica throughput de decodificación.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni contexto, ni rendimiento de alternativas). La comparación con otros despliegues de DeepSeek-V4.1-Flash o de modelos de tamaño similar queda como no disponible.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; el propio autor advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- El paquete no declara idiomas soportados; el comportamiento multilingüe depende del modelo base y no está documentado aquí.
- No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), por lo que no hay evidencia en esta ficha sobre su rendimiento en tareas estándar.
- La licencia MIT del paquete cubre el empaquetado, pero el uso comercial del modelo base DeepSeek-V4.1-Flash-1214 debe verificarse contra la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1214, no incluida en la información proporcionada.
- El modo steered (steering_scale=1.0) modifica el comportamiento respecto al modelo base; el autor declara deriva de logprobs top-3 de 0,000000 en modo 0.0, pero no documenta efectos cualitativos del modo 1.0.
- Requiere hardware y software muy específicos (4× GB10 SM121, RoCEv2 CX7, flare v0.7.7+, ABI de ejecución 6 y ABI de proxy RoCE 15); no es portable a otros backends sin trabajo adicional.
- El tamaño del repositorio (836,3 GB) y la dependencia de tablas Engram en RAM o disco implican requisitos de almacenamiento y memoria de host significativos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Runtime Hyperflare / Flare: https://github.com/NVIDIA/hyperflare-inference
