# LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario LibertAIDAI. Se trata de una conversión de formato (transcodificación) de los pesos de expertos enrutados de MXFP4 a NVFP4, no de una recurantización calibrada, con el objetivo de reducir el tamaño del repositorio de 475,24 GiB a 399,51 GiB manteniendo los códigos de 4 bits bit-exactos.

El modelo base es un MoE multimodal (image-text-to-text) de DeepSeek con 40 capas de expertos enrutados (384 expertos por capa, proyecciones w1/w2/w3), tablas Engram en las capas 1 y 14, expertos MTP/DSpark en 3 capas y una torre de visión en BF16. El checkpoint replica el layout de tensores y el esquema de `config.json` del checkpoint NVFP4 oficial de NVIDIA, lo que facilita su carga en vLLM.

Su relevancia radica en que permite desplegar el modelo en GPUs NVIDIA Blackwell con núcleos FP4 consumiendo menos memoria, aunque con la advertencia de que las escalas de activación son el centinela W4A16 (`input_scale = 1.0`) al no existir todavía una calibración oficial de 1214.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con tablas Engram y expertos MTP/DSpark |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 + escala E4M3 + escala global FP32) en expertos enrutados; MXFP4 en tablas Engram y expertos MTP/DSpark; FP8 E4M3 en atención, expertos compartidos y proyecciones Engram; BF16 en embeddings, cabeza de salida, torre de visión, router y alineador; F32 en normas y parámetros mHC |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 399,51 GiB / 428.966.398.040 bytes), librería vllm |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con 40 capas de expertos enrutados (384 expertos por capa, proyecciones w1/w2/w3), expertos compartidos, tablas Engram en las capas 1 y 14, expertos MTP/DSpark en 3 capas (128 expertos por capa) y una torre de visión con alineador en BF16. El checkpoint cuantizado no aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

La innovación técnica del checkpoint es la transcodificación sin pérdida de los expertos enrutados de MXFP4 a NVFP4: los bloques de 16 elementos de NVFP4 son un refinamiento estricto de los bloques de 32 de MXFP4, y toda escala E8M0 potencia de dos es representable exactamente como E4M3 multiplicado por una escala global potencia de dos. Los códigos E2M1 no se tocan, y la verificación reportada muestra 0 discrepancias sobre 27,18 × 10⁹ elementos en los shards 4 y 20, con `max|Δ| = 0`. Las tablas Engram se almacenan en MXFP4 con pérdida (cosine 0,9934 frente a la fuente FP8). El resto de tensores es byte-idéntico al upstream. Las escalas de activación de las 46.080 proyecciones de expertos enrutados son el centinela W4A16 `input_scale = 1.0` en FP32, porque no existe calibración ModelOpt de 1214; en Blackwell debe usarse `--moe-backend marlin` y no forzar núcleos W4A4 (`flashinfer_cutlass` / `flashinfer_trtllm`).

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento multimodal de imagen y texto (torre de visión y alineador incluidos en el checkpoint).
- Razonamiento y matemáticas: no disponible en la información proporcionada (no se detallan capacidades específicas del modelo base).
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales: arquitectura MoE con expertos enrutados y compartidos, tablas Engram y expertos MTP/DSpark para decodificación especulativa; no se mencionan modos de pensamiento ni audio.

## Casos de uso

- Despliegue multimodal en GPUs Blackwell: el checkpoint está diseñado para cargarse en vLLM con núcleos FP4 en NVIDIA Blackwell, reduciendo el espacio de pesos a 399,51 GiB frente a 475,24 GiB del upstream, lo que permite servir el modelo con menos memoria por réplica.
- Integración en pipelines de inferencia con vLLM: al compartir layout de tensores, nombres, dtypes, formas y esquema de `config.json` con el checkpoint NVFP4 de NVIDIA, puede sustituirse en configuraciones existentes de vLLM sin cambiar el código de carga.
- Servicio de chat multimodal image-text-to-text: el pipeline declarado permite atender conversaciones que combinan imágenes y texto, con la torre de visión en BF16 sin cuantizar.
- Evaluación comparativa de formatos de cuantización: sirve como referencia para medir el impacto de NVFP4 frente a MXFP4 y FP8 en el mismo modelo base, dado que los pesos de expertos son bit-exactos y las diferencias observadas provienen solo de las tablas Engram y de las escalas de activación.
- Investigación en decodificación especulativa: incluye los expertos MTP/DSpark (3 capas × 128 × 3) byte-idénticos al upstream, útiles para experimentos de speculative decoding.
- Prototipado en entornos con restricciones de memoria: la reducción de ~75,7 GiB en el repositorio facilita el despliegue en nodos con presupuesto de VRAM ajustado, siempre que se use el backend `marlin` en Blackwell.
- Base para una futura revisión W4A4: el checkpoint expone explícitamente las escalas de activación como centinela W4A16, lo que permite preparar la migración a W4A4 cuando existan escalas calibradas de 1214.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta verificaciones de integridad numérica: 0 discrepancias sobre 27,18 × 10⁹ elementos en los shards 4 y 20 (`max|Δ| = 0`), 1.698.693.120 / 1.698.693.120 escalas de bloque dentro de la ventana exacta de potencias de dos de E4M3, y cosine 0,9934 de las tablas Engram MXFP4 frente a la fuente FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 399,51 GiB en safetensors, por lo que la carga completa de pesos requiere al menos ese espacio más overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA Blackwell para aprovechar los núcleos FP4; el checkpoint está pensado para vLLM con `--moe-backend marlin`.
- Cabe en consumer GPU: no disponible; el tamaño de pesos (399,51 GiB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: vLLM (librería declarada); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-NVFP4 (este) | no disponible | no disponible | NVFP4 en expertos enrutados, MXFP4 en Engram | MIT | 399,51 GiB, 48 shards, escalas de activación W4A16 (`input_scale = 1.0`) |
| nvidia/DeepSeek-V4.1-Flash-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Mismo layout y esquema de config; referencia de formato |
| LibertAIDAI/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Usa escalas de calibración V4.1 de NVIDIA (W4A4) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MXFP4 / FP8 / BF16 | no disponible | Upstream; 475,24 GiB |

## Limitaciones y advertencias

- Las escalas de activación son el centinela W4A16 (`input_scale = 1.0`) en las 46.080 proyecciones de expertos enrutados; no es una calibración real. No forzar núcleos W4A4 (`flashinfer_cutlass` / `flashinfer_trtllm`) porque cuantizarían activaciones contra un valor no calibrado.
- En Blackwell debe usarse `--moe-backend marlin`; otro backend puede producir resultados incorrectos.
- Las tablas Engram en MXFP4 son lossy (cosine 0,9934 frente a la fuente FP8), a diferencia de los expertos enrutados que son bit-exactos.
- No hay calibración ModelOpt de 1214 disponible; reutilizar las escalas de 1017/V4.1 sería un cambio no medido y no se hace en esta revisión.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos; parámetros totales, activos y longitud de contexto no están disponibles.
- Idiomas soportados no disponibles; sesgos conocidos y riesgo de alucinación no documentados en la información proporcionada.
- Licencia MIT declarada en el checkpoint; las restricciones del modelo base no están detalladas en la información disponible.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta; es un checkpoint recién publicado (creado y actualizado el 14 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
- Checkpoint 1017 NVFP4 del mismo autor: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1017-NVFP4
