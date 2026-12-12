# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE es un paquete de runtime cuantizado de producción para el modelo multimodal DeepSeek-V4.1-Flash-1017, publicado por local-inference-lab. No se trata de un modelo nuevo entrenado desde cero, sino de una compresión agresiva a 2,350 bits por peso (bpw) mediante la técnica Hybrid TrellisMX (2,389 bpw contando las escalas CSF en línea sin pérdida), aplicada con destilación consciente de cuantización de rango completo (QAD-v5) sobre el checkpoint original de DeepSeek.

La relevancia de este paquete reside en que preserva íntegramente los 384 expertos enrutados por capa (sin poda de expertos) y la torre de visión multimodal completa, comprimiendo todo en un único núcleo `gb202` de 370,51 GiB con pesos canónicos compartidos (LCM=2) que evitan duplicación entre los despliegues TP=1 y TP=2. Está pensado para servirse con Flare, el runtime de inferencia nativo en Rust de NVIDIA, y es incompatible con Transformers, vLLM, SGLang y llama.cpp.

El paquete ofrece tres despliegues verificados: TP=2 residente en 2 GPUs SM120 de 96 GB, TP=2 con offload agrupado y TP=1 con offload en tres niveles sobre una sola GPU de 96 GB. La licencia es MIT y el repositorio ocupa 411,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (DeepSeek-V4.1-Flash-1017) con 384 expertos enrutados por capa; runtime Flare en Rust |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 384 expertos enrutados por capa) |
| Longitud de contexto | hasta 128K tokens en pruebas de servicio (32K y 128K verificados); KV cache de hasta 22,28M tokens en modo pooled |
| Tipos de cuantizacion | Hybrid TrellisMX 2,350 bpw (2,389 bpw con escalas CSF); formatos E2M1, E4M3, MXFP8, NVFP4, FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (núcleo de runtime Flare `gb202`); no compatible con GGUF ni con formatos de vLLM/SGLang/llama.cpp |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer multimodal de tipo mezcla de expertos con 384 expertos enrutados por capa y torre de visión integrada, orientado a tareas image-text-to-text. Sobre él se aplica una compresión Hybrid TrellisMX a 2,350 bpw con destilación consciente de cuantización QAD-v5 de rango completo, que conserva todos los expertos y la visión completa sin poda. Los pesos se empaquetan en un único núcleo `gb202` de 370,51 GiB con pesos canónicos compartidos (LCM=2), de modo que los despliegues TP=1 y TP=2 reutilizan los mismos pesos sin duplicación.

El runtime Flare es nativo en Rust (sin Python ni compilación en tiempo de ejecución) e incorpora decodificación especulativa MTP con verificación adaptativa, fijaciones de micro-fusión SM120 para decodificación y PDL, empaquetado plano de VRAM en tiempo de exportación, muestreo paralelo de vocabulario y un predictor de expertos V3 aprendido para el offload en tres niveles. La reconstrucción `gb202` corrige un interbloqueo multi-GPU en `flashinfer#381` (colisión de desplazamiento de época Lamport entre `OneshotLaunch` y `ClusterMhcAllReducePostYNorm` sobre el búfer Lamport compartido de 2 ranuras), lo que elimina bloqueos en la reproducción de grafos CUDA bajo servicio sostenido con C=16.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text.
- Procesamiento de imágenes y visión integrada de rango completo (verificado con 144/144 imágenes en pruebas de soak).
- Mezcla de expertos con 384 expertos enrutados por capa, sin poda.
- Decodificación especulativa MTP con verificación adaptativa (`--mtp-draft-tokens 7`, presupuesto de verificación configurable).
- Servicio concurrente de alta capacidad: hasta C=16 con throughput agregado sostenido.
- Soporte de caché de prefijo (`--prefix-cache-memory`) y caché KV configurable en memoria o agrupada.
- Almacenamiento de tabla de embeddings en disco o RAM (Engram).
- Offload en tres niveles dirigido por GPU con doble búfer Cold Wave para prefill.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking o audio: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia multimodal de alta concurrencia en producción: con TP=2 residente sobre 2 GPUs SM120 de 96 GB, el paquete sostiene 1.105–1.180 tok/s agregados a C=16 tanto a 32K como a 128K de contexto, adecuado para plataformas de chat con imágenes y texto.
- Procesamiento de documentos e imágenes a gran escala: la torre de visión completa y la caché KV de 7,03M tokens (1.664 instantáneas) permiten atender lotes de imágenes con contexto largo sin recargar el modelo.
- Despliegue en una sola GPU de 96 GB: el modo `gb202-tp1-pool` con offload en tres niveles permite servir el modelo en una única GPU SM120 con 4,9 GiB de KV (5,91M tokens) a `--pool-vram 64G`, útil para entornos con una sola GPU de gama alta.
- Capacidad KV ultragrande con offload agrupado: `gb202-tp2-pool` con `--pool-vram 60G` ofrece 37,0 GiB de KV (22,28M tokens), apropiado para sesiones de contexto muy largo o agentes con memoria extensa.
- Prefill rápido de prompts largos: los 32.609–32.700 tok/s de prefill en frío en TP=2 reducen la latencia inicial en aplicaciones de resumen o análisis de documentos extensos.
- Servicio multi-tenant con caché de prefijo: `--prefix-cache-memory 32G` y muestreo paralelo de vocabulario permiten reutilizar prefijos comunes entre usuarios, reduciendo coste de prefill en asistentes con system prompts compartidos.
- Investigación en cuantización extrema: el paquete sirve como referencia reproducible de QAD-v5 a 2,35 bpw con métricas de divergencia KL publicadas, útil para estudiar el impacto de la compresión en modelos MoE multimodales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD FP64 B200 (128 × 8.192) | 0,106979 |
| Top-1 accuracy | 90,34% |
| Prefill en frío TP=2 (32K) | 32.700 tok/s |
| Prefill en frío TP=2 (128K) | 32.609 tok/s |
| Decodificación TP=2 C=1 | 277–279 tok/s |
| Decodificación TP=2 C=4 | 588–590 tok/s |
| Decodificación TP=2 C=8 | 787–790 tok/s |
| Decodificación TP=2 C=16 | 1.105–1.180 tok/s |
| Prefill TP=2 pooled (`--pool-vram 60G`) | 19.442 tok/s |
| Decodificación TP=2 pooled C=16 | 527,5 tok/s |
| Prefill TP=1 pooled (`--pool-vram 64G`) | 10.630 tok/s |
| Decodificación TP=1 C=1 | 120,0 tok/s |
| Prefill TP=1 pooled (`--pool-vram 68900M`) | 10.754 tok/s |
| Decodificación TP=1 C=16 | 129,7 tok/s |
| Soak multi-servidor | 7.285 s, 57 ejecuciones, 0 fallos, 0 bloqueos |
| Precisión en soak | estonia 100,0% (11/11), lavd 100,0% (12/12), vision 100,0% (144/144), hotel 98,5% |

Comparación con la línea base de 2,25 bpw TP=2: KLD 0,1264 frente a 0,106979, es decir, una reducción del 15,4% en divergencia KL.

## Requisitos de hardware

- TP=2 residente: 2 GPUs SM120 de 96 GB (por ejemplo, GB202/B200) y 70–150 GiB de RAM de host con tabla de embeddings en disco, o al menos 320 GiB de RAM de host con tabla de embeddings en RAM.
- TP=2 con offload agrupado: 2 GPUs de 96 GB con `--pool-vram`; requiere `--security-opt seccomp=unconfined` en Docker por el backend `io_uring`.
- TP=1 con offload en tres niveles: 1 GPU SM120 de 96 GB con `--pool-vram 64G` o `--pool-vram 68900M`.
- VRAM del núcleo: 370,51 GiB de pesos canónicos compartidos; en TP=2 residente caben íntegramente en 2×96 GB con 11,8 GiB de KV en GPU.
- GPU de consumo: no disponible; el paquete requiere GPUs SM120 de 96 GB y no está soportado en RTX 4090 ni similares.
- Despliegue: exclusivamente mediante la imagen `ghcr.io/local-inference-lab/flare:release` v0.7.4 (runtime Flare en Rust). No compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks; el prefill en frío alcanza 32.700 tok/s y la decodificación agregada a C=16 llega a 1.180 tok/s en TP=2 residente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-TrellisMX 2,35 bpw (este) | no disponible (384 expertos/capa) | hasta 128K en servicio; KV de 22,28M tokens en pooled | KLD 0,106979; 1.105–1.180 tok/s C=16 | MIT | Hugging Face, runtime Flare |
| DeepSeek-V4.1-Flash-1017 TrellisMX 3,00 bpw | no disponible | no disponible | no disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 MXFP4 TP=4 / TP=3 | no disponible | no disponible | no disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 2,25 bpw TP=2 (línea base) | no disponible | no disponible | KLD 0,1264 | MIT | Hugging Face |

Los datos de los modelos comparables provienen únicamente de las referencias del soak multi-servidor y de la comparación de KLD de la model card; no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- Formato propietario: solo carga con el runtime Flare `ghcr.io/local-inference-lab/flare:release` v0.7.4; Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.
- Cuantización extrema a 2,35 bpw: aunque la KLD es baja (0,106979), existe degradación respecto al modelo original; el Top-1 de 90,34% implica que aproximadamente 1 de cada 10 tokens difiere del modelo de referencia.
- Requisitos de hardware muy restrictivos: GPUs SM120 de 96 GB; no cabe en GPUs de consumo.
- Los despliegues con `--pool-vram` requieren `--security-opt seccomp=unconfined` en Docker por el backend `io_uring`.
- El repositorio publica solo el núcleo de runtime firmado en la revisión `gb202`; no se incluyen los checkpoints cuantizados en bruto ni los scripts de cuantización.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017 y de la imagen de runtime Flare.
- El tamaño del repositorio (411,2 GB) implica requisitos de almacenamiento y ancho de banda de descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE
- Revisión `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pull request de corrección de interbloqueo: https://github.com/local-inference-lab/flashinfer/pull/381
- Imagen de runtime Flare: ghcr.io/local-inference-lab/flare:release (v0.7.4)
