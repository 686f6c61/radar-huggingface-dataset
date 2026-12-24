# jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202

## Resumen
WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 es un checkpoint derivado de Qwen3.8-Flash-Next (base Qwen, familia Qwen3.8) exportado por jcartu para el runtime Flare sobre GPU NVIDIA RTX PRO 6000 Blackwell (gb202, sm_120). No es un modelo entrenado desde cero, sino una cuantización/derivación en 8 bits del checkpoint Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD de Local Inference Lab, empaquetada como "core" multi-despliegue con soporte de tensor parallel 1/2/4.

Su rasgo diferencial es el mecanismo DUO de steering por request: un sidecar de 990.928 bytes (warmind-qwen38-v1.2-steering.safetensors) embebido en el initial-state permite alternar entre el modelo sin steering (0.0) y el estado completamente ajustado WARMIND (1.0) en cada petición HTTP mediante core_parameters, sin reiniciar Flare ni duplicar el modelo en disco. Es un modelo abliterado y sin censura, orientado a inferencia local multimodal (pipeline image-text-to-text).

El repositorio ocupa 379,4 GB, lo que refleja la combinación de pesos en precisión de producción y derivaciones TP2/TP4; los parámetros reales no están verificados y no deben inferirse del tamaño del repo. La licencia es lil-license-1.0 con obligaciones de atribución a Local Inference Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna exacta no disponible |
| Parametros totales | no disponible (recuento de parámetros sin verificar según el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits; etiquetas NVFP4/MXFP8-CSF en el checkpoint base, más cuantización de KV lossless (GKV1) en runtime |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (basada en Local Inference Lab License v1.0) |
| Formato de pesos | safetensors (formato de core Flare; sidecar de steering en safetensors) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3.8-Flash-Next y añade infraestructura de inferencia específica de Flare: kernel Triton fusionado para el steering (sustituye la ruta PyTorch FP32 no fusionada), prefilling SM120 con DMA row-sharded solapado, kernels Triton fusionados para PLE, combine_norm y hyperconnection down-proj/gate, y compresión lossless de KV en GPU mediante el codec GKV1 (kv_codec_gpu.cubin) aplicado en la frontera VRAM <-> DRAM del prefix-cache.

La ruta de steering aplica el sidecar embebido con passthrough bit-exacto en 0.0 (verificado con torch.equal en los tests), sin colectivos TP adicionales. Soporta despliegue en TP1, TP2 y TP4: la rama @gb202/@main almacena los pesos canónicos TP1 más derivaciones (34.187.932 B, 294 recetas) y excepciones para TP2/TP4, que se materializan en caché durante la descarga.

No se documentan en la información disponible los datos de entrenamiento originales (volumen de tokens, composición del dataset, ni si hubo RLHF/DPO), ya que corresponden al modelo base Qwen3.8-Flash-Next y no al derivado.

## Capacidades
- Generación de texto y razonamiento multimodal (image-text-to-text) heredada de Qwen3.8-Flash-Next.
- Steering por request: alternancia entre comportamiento sin ajustar (0.0) y WARMIND completo (1.0) mediante core_parameters sin reinicio.
- Modo abliterado/uncensored: el ajuste elimina el comportamiento de rechazo típico del modelo base.
- Servido concurrente: hasta 16 peticiones simultáneas en TP1/TP2 y 32 en TP4.
- Compresión lossless de KV en GPU para reducir huella de memoria sin pérdida de calidad.
- Sampling acelerado con PreparedSampling (FlashInfer, single-launch) y PreparedLogprobs.
- Soporte de prefix-cache con evicción dual-turnover sticky.
- Capacidad de tool calling y agentes: no documentada específicamente en la información disponible.

## Casos de uso
- Servir dos modelos en uno: usar 0.0 para consultas sensibles a políticas y 1.0 para consultas creativas o sin filtros, cambiando por petición sin mantener dos copias en disco ni reiniciar el servidor.
- Inferencia multimodal local en RTX PRO 6000 Blackwell: procesar imágenes junto con texto en un entorno de aula o laboratorio con GPU de estación de trabajo.
- Evaluación de steering: permitir a investigadores comparar con precisión el mismo modelo con y sin steering sobre un mismo prompt, aprovechando el passthrough bit-exacto en 0.0.
- Despliegue multi-GPU en TP2/TP4: escalar concurrencia a 32 peticiones para aplicaciones de atención al cliente o generación de contenido en un servidor con 4 GPU sm_120.
- Pipeline de generación con prefix-cache compartido: reutilizar prefijos de conversación entre peticiones con el codec GKV1 lossless en la frontera VRAM/DRAM.
- Investigación sobre abliteración: reproducir y auditar los efectos del ajuste WARMIND sobre el comportamiento del modelo base en tareas de generación abierta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- GPU específica requerida: NVIDIA RTX PRO 6000 Blackwell (gb202, sm_120). No hay evidencia de soporte en otras arquitecturas (Ampere, Hopper).
- VRAM: no disponible como cifra cerrada; el repo ocupa 379,4 GB y el checkpoint base es de 8 bits, por lo que el despliegue en TP1 depende del tamaño real de pesos no verificado en la información.
- Configuraciones oficiales: 1x SM120 (TP1), 2x SM120 (TP2) y 4x SM120 (TP4).
- No cabe en GPU consumer convencionales; requiere GPU Blackwell de estación de trabajo.
- Despliegue exclusivamente mediante Flare (https://github.com/NVIDIA/hyperflare-inference) con recetas hyperflare-recipes; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor documenta smoke tests SM120 pero sin métricas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 | no disponible | no disponible | lil-license-1.0 | sm_120 (RTX PRO 6000) | HF, Flare |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | diverso | HF |
| local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD | no disponible | no disponible | Local Inference Lab License v1.0 | GPU con soporte NVFP4 | HF |
| jcartu/WARMIND-1017-DUO-FLARE-gb202 | no disponible | no disponible | no disponible | sm_120 | HF |

## Limitaciones y advertencias
- Patente, licencia: lil-license-1.0 obliga a mantener la atribución a Local Inference Lab y a referenciar la licencia de Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD; verificar términos de uso comercial antes de producir.
- El modelo está abliterado y sin censura: el resultado puede incluir contenido ofensivo, sesgado o no seguro; no apto para aplicaciones cara al público sin filtros externos.
- Dependencia dura de sm_120 (Blackwell): no se garantiza ejecución en otras GPU; el soporte de TP2/TP4 no se verificó en vivo en la rama combinada @gb202.
- Alias roto: el identificador por defecto es ahora Qwen3.8-Flash-Next; los clientes antiguos deben actualizar la configuración.
- Alucinación: riesgo habitual en modelos generativos, no cuantificado en la información disponible.
- Recuento de parámetros sin verificar: el autor advierte explícitamente de no inferir tamaño ni VRAM del recuento.
- Idiomas y longitud de contexto no documentados; no usar como referencia para aplicaciones multilingües o de contexto largo sin validación previa.
- Compatibilidad con herramientas de terceros (vLLM, TGI) no disponible; requiere el stack Flare/Hyperflare.

## Enlaces
- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base cuantizado: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- GitHub autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Colección SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Steering Sidecar: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- WARMIND 1017 DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Discord LiL: https://discord.gg/localinferencelab
- Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
