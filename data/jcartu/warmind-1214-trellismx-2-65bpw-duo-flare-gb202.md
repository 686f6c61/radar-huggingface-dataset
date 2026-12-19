# jcartu/WARMIND-1214-TrellisMX-2.65bpw-DUO-FLARE-gb202

## Resumen

WARMIND-1214 TrellisMX 2.65 bpw DUO (v2.1) es un paquete de despliegue publicado por el usuario jcartu sobre el modelo base DeepSeek-V4.1-Flash-1214, en su variante cuantizada a 2,65 bits por peso (v7 QAD) creada por local-inference-lab. No es un modelo entrenado desde cero: es un empaquetado firmado con Ed25519 que reúne cuatro perfiles de despliegue (`2x` y `1x` GPU Blackwell SM120 de 96 GB) en una única descarga de 387,2 GiB, evitando duplicar pesos entre perfiles.

La propuesta técnica central es conseguir que el conjunto completo de pesos a 2,65 bpw quepa al 100 % en VRAM de `2x 96 GB` sin offload a host (margen de 75-80 MiB por GPU al arranque), mediante hibernación de capas expertas durante la compilación de kernels y pooling de KV cache con DCP=2, que amplía la capacidad de contexto en GPU de 1,50M a 2,59M tokens. Requiere Flare v0.7.7 o superior (NVIDIA/hyperflare-inference) y está orientado a inferencia local de gran escala en hardware Blackwell.

El modelo hereda la naturaleza multimodal y de arquitectura MoE del DeepSeek-V4.1-Flash-1214 subyacente, e incorpora mecanismos de steering (escala configurable por parámetro de núcleo) y decodificación especulativa MTP con verificación adaptativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (heredada de DeepSeek-V4.1-Flash-1214); kernels específicos para Blackwell SM120 |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 2,59M tokens en GPU con `gb202-tp2-dcp2`; 1,50M en `gb202-tp2`; 2,78M en `gb202-tp2-pool`; 7,43M en `gb202-tp1-pool` (capacidad de KV cache residente) |
| Tipos de cuantizacion | TrellisMX 2,65 bpw v7 QAD (8-bit según tags); existe variante hermana a 2,35 bpw y un core MXFP4-CSF sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `flare`; descarga unificada de 387,2 GiB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un modelo multimodal de arquitectura Mixture-of-Experts. Sobre él, local-inference-lab aplicó una cuantización TrellisMX a 2,65 bits por peso en su revisión v7 con QAD (quantization-aware distillation), y jcartu empaquetó el resultado en cuatro perfiles de despliegue que comparten los mismos shards de pesos dentro de un único repositorio.

Las innovaciones técnicas documentadas son de infraestructura de inferencia más que de entrenamiento: hibernación VMM de capas dormidas durante el autotuning de kernels (paginando temporalmente la mitad de las capas expertas fuera de VRAM y restaurando las 40 capas antes de la captura de grafo), pooling de KV cache con DCP=2 implementado por AzallazA, kernels de steering inline para MoE en SM120 sin sobrecoste de decodificación, y empaquetado multi-despliegue unificado con `LCM=2` que reduce la descarga de ~1.502 GiB (cuatro cores separados) a 387,2 GiB. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214 (capacidades concretas no detalladas en la información disponible).
- Multimodalidad, según los tags del repositorio (`multimodal`).
- Decodificación especulativa MTP con verificación adaptativa (`--mtp-draft-tokens 7`, presupuesto máximo de verificación de 32 tokens, alpha 1.0).
- Steering configurable a nivel de servidor mediante `--core-parameter steering_scale=1.0`, que permite fijar WARMIND como comportamiento por defecto sin proxy sidecar; con valor 0.0 se obtiene el modelo QAD original sin modificar.
- Soporte de concurrencia configurable: C=4 en perfiles zero-offload, C=32 en `gb202-tp2-pool` y C=16 en `gb202-tp1-pool`.
- Prefijo caching (`--prefix-cache-memory 16G`) y almacenamiento en disco de la tabla de embeddings con caché de 32G.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Programación interactiva en equipo pequeño: el perfil `gb202-tp2` con C=4 y chunks de prefill de 512 está pensado para streaming único rápido y sesiones interactivas de código, con pesos 100 % en HBM y sin latencia de offload.
- Agentes paralelos en enjambre: `gb202-tp2-pool` admite C=32 con chunks de prefill de 8192 y 2,78M de KV cache, adecuado para orquestaciones multi-agente que lanzan muchas peticiones concurrentes sobre `2x 96 GB`.
- Procesamiento de documentos largos: `gb202-tp2-dcp2` ofrece 2,59M tokens de contexto residente en GPU manteniendo velocidad zero-offload, útil para análisis de repositorios completos o corpus extensos en una sola pasada.
- Estación de trabajo con una sola GPU: `gb202-tp1-pool` permite ejecutar el modelo en un único acelerador de 96 GB con 64G en VRAM y 120G en RAM del sistema, con hasta 7,43M de KV cache, para equipos con 128 GB a 384+ GB de RAM.
- Servicio de inferencia local con comportamiento por defecto personalizado: gracias a `--core-parameter steering_scale=1.0`, se puede desplegar WARMIND como servidor OpenAI-compatible en `127.0.0.1:8000` sin sidecar proxy, aplicando el steering a todos los clientes.
- Evaluación comparativa de cuantizaciones: el mismo repositorio permite alternar entre el modelo QAD original (steering 0.0) y la variante WARMIND (steering 1.0) sin cambiar de pesos, útil para medir el efecto del steering en tareas concretas.
- Investigación sobre cuantización extrema: la variante a 2,65 bpw con QAD y su hermana a 2,35 bpw sirven para estudiar el compromiso entre densidad de memoria y calidad en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: los perfiles zero-offload (`gb202-tp2` y `gb202-tp2-dcp2`) requieren `2x 96 GB` con los pesos al 100 % en HBM y un margen de 75-80 MiB libres por GPU al arranque. `gb202-tp2-pool` usa 76G en VRAM y 24G en RAM por pool; `gb202-tp1-pool` usa 64G en VRAM y 120G en RAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120, 96 GB). El repositorio está etiquetado para `gb202`, `sm120` y `blackwell`.
- GPU de consumo: no cabe en GPUs consumer; el requisito mínimo documentado es una única GPU de 96 GB con 128 GB o más de RAM del sistema.
- Despliegue: Flare v0.7.7+ (NVIDIA/hyperflare-inference). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles.
- Ajuste recomendado: `CUDA_DEVICE_MAX_CONNECTIONS=32` en sistemas de 2 GPU SM120.
- Nota sobre GPU 0 con pantalla: si GPU 0 gestiona un compositor Xorg o Wayland (~250-500 MiB), Flare recorta la KV residente en `gb202-tp2`; se recomienda `gb202-tp2-dcp2` o `gb202-tp2-pool` en ese caso.
- Latencia y throughput: no disponibles; la model card solo indica que los kernels de steering SM120 no añaden sobrecoste a la decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND-1214 TrellisMX 2,65 bpw DUO v2.1 | no disponible | hasta 7,43M KV (según perfil) | MIT | Hugging Face, requiere Flare v0.7.7+ |
| jcartu/WARMIND-1214-TrellisMX-2,35bpw-DUO-FLARE-gb202 | no disponible | KV residente mayor sin DCP | MIT (según colección) | Hugging Face, misma colección WARMIND |
| jcartu/WARMIND-1214-DUO-FLARE-gb202 (MXFP4-CSF sin pérdida) | no disponible | no disponible | MIT (según colección) | Hugging Face, requiere `3x` o `4x` GPU de 96 GB |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE | no disponible | no disponible | no disponible | Hugging Face, pesos QAD base sin empaquetado WARMIND |

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en GPUs Blackwell SM120 de 96 GB; no hay soporte documentado para arquitecturas anteriores ni para GPUs consumer.
- Dependencia de software: requiere Flare v0.7.7 o superior; el ecosistema habitual (vLLM, llama.cpp, Ollama) no está soportado según la información disponible.
- El recuento de parámetros del repositorio no está verificado, por lo que no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- La cuantización a 2,65 bpw con QAD implica pérdida de precisión frente a los pesos originales; no se han publicado benchmarks que cuantifiquen esa degradación.
- La versión v2.1 limita la concurrencia a C=4 y los chunks de prefill a 512/256 en los perfiles zero-offload; la restauración de C=16 y prefill de 2048 queda anunciada para una futura v2.2.
- El margen de VRAM en los perfiles zero-offload es muy ajustado (75-80 MiB por GPU); cualquier proceso adicional en las GPU o un compositor de escritorio en GPU 0 reduce la KV cache disponible.
- El perfil `gb202-tp1-pool` depende de 120G de RAM del sistema y de paginación entre VRAM y RAM, con la penalización de latencia que ello conlleva.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base y los pesos QAD de terceros pueden tener condiciones adicionales no detalladas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-TrellisMX-2.65bpw-DUO-FLARE-gb202
- Pesos QAD base: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 2,35 bpw: https://huggingface.co/jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202
- Core MXFP4-CSF sin pérdida: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Motor de inferencia Flare: https://github.com/NVIDIA/hyperflare-inference
