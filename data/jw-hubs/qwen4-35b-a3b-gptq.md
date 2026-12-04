# JW-Hubs/Qwen4-35B-A3B-GPTQ

## Resumen

Qwen4-35B-A3B-GPTQ es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen (Alibaba). La cuantizacion la firma Vishva007 y se distribuye a traves del repositorio JW-Hubs en Hugging Face. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos por token, disenado para tareas de imagen-texto-a-texto, lo que lo situa en la categoria de modelos multimodales con capacidad de razonamiento y generacion.

La relevancia de esta version cuantizada radica en que reduce el peso en VRAM hasta permitir su despliegue en una unica GPU con un footprint de pesos de aproximadamente 25,84 GiB, manteniendo precision BF16 en los modulos criticos (encoder visual, atencion lineal Gated DeltaNet, routers de expertos y cabezas de prediccion). Emplea el esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) con formato GPTQ generado mediante Intel AutoRound en modo RTN (Round-To-Nearest) sin iteraciones de refinamiento SignRound.

El modelo incorpora innovaciones arquitectonicas poco habituales: atencion dispersa Qwen Sparse Attention (QSA), capas de atencion lineal Gated DeltaNet, embeddings lexicos parametrizados (PLE) con una tabla N-gram de 10 millones de entradas, y una capa de prediccion multi-token (MTP) para decodificacion especulativa. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Qwen Sparse Attention (QSA), Gated DeltaNet linear attention, PLE y MTP |
| Parametros totales | 27.873.163.155 (segun safetensors); 35B declarados en la model card (incluye 20B de embeddings N-gram PLE y 2B de capa MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 32K configurado en el ejemplo de despliegue (maximo nativo no disponible) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), group_size=128, simetrica, formato GPTQ/AutoGPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout auto_gptq), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de expertos enrutados (256 expertos por capa) y 10 capas de Qwen Sparse Attention. Incorpora ademas capas de atencion lineal Gated DeltaNet, un encoder visual para entrada de imagenes, conexiones hiperbolicas con restriccion de variedad (Manifold-Constrained Hyper-Connections) e indexadores de atencion dispersa. La capa PLE (Parameterized Lexical Embedding) anade una tabla N-gram de 10 millones de entradas que en el despliegue con vLLM se fija en RAM del host, y la capa MTP actua como cabeza de borrador para decodificacion especulativa.

La cuantizacion se realizo con Intel AutoRound 0.18.0.dev355 en modo RTN con `iters=1`, sin el refinamiento iterativo SignRound. Se cuantizaron 30.760 de las 31.434 capas lineales: todos los expertos enrutados de las 40 capas MoE y las proyecciones q/k/v/o de las 10 capas QSA. Se preservaron en BF16 el encoder visual, las capas de atencion lineal, los expertos compartidos y routers, las conexiones hiperbolicas, los indexadores QSA, la capa PLE, la cabeza MTP y el `lm_head`. La calibracion uso NeelNanda/pile-10k con 256 muestras y longitud de secuencia 2048. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (`reasoning_effort`: xhigh, high, low, off).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante encoder visual.
- Generacion de codigo, matematicas y tareas de razonamiento complejo.
- Tool calling y function calling nativo, con parser `qwen4` en vLLM y soporte de `--enable-auto-tool-choice`.
- Capacidades de agente con razonamiento multi-paso y preservacion de contexto de pensamiento (`preserve_thinking`).
- Decodificacion especulativa mediante capa MTP con 3 tokens especulativos y aceptacion media verificada de 2,39 a 2,85 tokens por paso.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Etiquetas think para separar razonamiento de respuesta final en la API.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla, facturas o imagenes enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno gracias a la ventana de 32K tokens y a la cache KV en fp8 que permite 57,60x de concurrencia a esa longitud.
- Generacion de codigo en produccion: con tool calling nativo y parser `qwen4`, puede integrarse en pipelines de CI/CD para autocompletar, revisar y corregir codigo, con decodificacion especulativa que alcanza 300-400 tok/s en single-stream en RTX PRO 600.
- Analisis de documentos con imagenes: extraccion de informacion de PDFs escaneados, graficos y tablas combinando el encoder visual con el razonamiento del modelo.
- Agentes autonomos multi-paso: el modo de pensamiento configurable y la preservacion de contexto permiten construir agentes que planifican, ejecutan herramientas y verifican resultados en cadena.
- Asistencia tecnica especializada: razonamiento sobre documentacion tecnica extensa gracias a la ventana de 32K y a la atencion dispersa QSA, que reduce el coste computacional en secuencias largas.
- Despliegue en infraestructura limitada: al caber en una sola GPU con 25,84 GiB de pesos y 5,29 GiB de activaciones pico, es viable en entornos con una unica GPU de 48 GB o superior, sin necesidad de cluster.
- Prototipado de aplicaciones multimodales: la licencia Apache 2.0 y la compatibilidad con la API OpenAI de vLLM facilitan la integracion en entornos de desarrollo sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de despliegue: en RTX PRO 600 con `num_speculative_tokens=3`, la aceptacion media es de 2,39 a 2,85 tokens por paso y la generacion single-stream alcanza 300-400 tok/s. La cache KV en fp8 permite 1.843.200 tokens de capacidad (57,60x concurrencia a 32K de contexto) con 54,24 GiB disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,84 GiB de pesos y memoria no-torch en GPU, mas 5,29 GiB de activaciones pico y CUDA graphs (3,41 GiB de activacion + 1,88 GiB de CUDA graphs). Total aproximado: 31,13 GiB en GPU, con la tabla PLE N-gram fijada en RAM del host.
- GPU recomendadas: RTX PRO 600 (verificada en la model card), A100 80GB, H100 80GB. Cualquier GPU con al menos 32-48 GiB de VRAM.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) el margen es muy ajustado y probablemente insuficiente con la configuracion de 32K; se requiere reducir `max-model-len` o `gpu-memory-utilization`. En GPUs de 48 GB (RTX 6000 Ada, L40S) es viable.
- Opciones de despliegue: vLLM exclusivamente, mediante la imagen Docker `vllm/vllm-openai:qwen4` o un build que incluya el soporte de Qwen4 MoE + QSA + PLE. Las versiones estables de vLLM no incluyen `Qwen4MoeForConditionalGeneration` ni `Qwen4Exp`. Requiere `--dtype bfloat16` obligatoriamente.
- Latencia y throughput: 300-400 tok/s single-stream en RTX PRO 600 con decodificacion especulativa MTP activada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ (este) | 27,87B (safetensors) / 35B declarados | 3B | 32K configurado | Apache 2.0 | safetensors GPTQ W4A16 |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma familia o categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion RTN con `iters=1` es la variante mas agresiva y rapida de AutoRound; no aplica el refinamiento SignRound, por lo que la perdida de calidad respecto al modelo BF16 puede ser mayor que en cuantizaciones con multiples iteraciones.
- Requiere una build especifica de vLLM (`vllm/vllm-openai:qwen4`); las versiones estables no soportan la arquitectura Qwen4 MoE + QSA + PLE. Esto limita el despliegue a entornos Docker controlados.
- `--dtype bfloat16` es obligatorio: el kernel QSA lanza `NotImplementedError` si se carga en float16.
- La tabla PLE N-gram de 10 millones de entradas se fija en RAM del host, lo que anade un requisito de memoria del sistema no contabilizado en la VRAM.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo cuantizado hereda las condiciones del modelo base; conviene verificar la model card de Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la cuantizacion no ha sido validada por la comunidad.
- El autor de la cuantizacion (Vishva007) difiere del autor del repositorio (JW-Hubs), lo que puede generar confusion sobre el mantenimiento y soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JW-Hubs/Qwen4-35B-A3B-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper de AutoRound (SignRound): https://arxiv.org/abs/2309.05516
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
- Imagen Docker vLLM para Qwen4: `vllm/vllm-openai:qwen4`
