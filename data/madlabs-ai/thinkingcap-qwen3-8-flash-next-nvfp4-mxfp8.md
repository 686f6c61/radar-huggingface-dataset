# madlabs-ai/ThinkingCap-Qwen3.8-Flash-Next-NVFP4-MXFP8

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-NVFP4-MXFP8 es una redistribucion cuantizada de ThinkingCap-Qwen3.8-Flash-Next, un ajuste fino de Qwen3.8-Flash-Next desarrollado por bottlecap.ai. La build la publica madlabs-ai para servir el modelo completo en una unica GPU Blackwell de 96 GB (RTX PRO 6000, SM120), combinando expertos en NVFP4 procedentes del checkpoint de NVIDIA y proyecciones densas en MXFP8 cuantizadas por el propio autor.

El modelo es multimodal (image-text-to-text) y de arquitectura MoE con 48 capas de expertos enrutados, atencion lineal (GDN), atencion QSA, una tabla PLE de n-gramas de 320M filas y una cabeza MTP para decodificacion especulativa. El repositorio ocupa 3,0 GB porque la tabla PLE de 51 GB se sirve por streaming desde NVMe, no porque el modelo sea pequeno.

Su relevancia es practica: demuestra que una cuantizacion mixta NVFP4/MXFP8 puede mantener la calidad del BF16 (GSM8K identico, MMLU-Pro incluso superior) reduciendo el peso en VRAM de 78,7 GiB a 75,9 GiB y habilitando una cache KV de aproximadamente 964K tokens en una sola tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal (GDN), atencion QSA, tabla PLE de n-gramas y cabeza MTP; 48 capas MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; 524.288 con YaRN x2 |
| Tipos de cuantizacion | NVFP4 (W4A4, ModelOpt) en expertos enrutados; MXFP8 (E4M3 con escala E8M0 cada 32 en K) en proyecciones densas; FP8 en tabla PLE; BF16 en routers, lm_head, embeddings, vision, cabeza MTP y mezclas de hiperconexion |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0; pesos NVFP4 bajo NVIDIA Open Model License |
| Formato de pesos | safetensors (config ModelOpt MIXED_PRECISION), servible con vLLM |

## Arquitectura y entrenamiento

La base es Qwen3.8-Flash-Next, un transformer MoE con 48 capas de expertos enrutados, atencion lineal GDN y atencion QSA, al que ThinkingCap aplica un ajuste fino que modifica exactamente 372 tensores BF16 (proyecciones `in_proj_*`/`out_proj` de atencion lineal, `q/k/v/o` de self-attention y `gate/up/down` del shared expert). El resto de pesos (expertos enrutados, router, cabeza MTP, tabla PLE, embeddings, lm_head y vision) son identicos a los de Qwen.

La build de madlabs-ai se construye en dos pasos: primero trasplanta los 372 tensores de ThinkingCap sobre el checkpoint NVFP4 de NVIDIA (cuyas proyecciones densas estan en BF16) junto con la cabeza MTP BF16 de Qwen; despues cuantiza offline las 300 proyecciones densas a MXFP8 usando el cuantizador de vLLM para que el redondeo coincida con sus kernels, con un error relativo RMS de 2,66% por tensor (maximo 2,68%). Los shards con otros tensores se copian byte a byte. El resultado es un checkpoint ModelOpt `MIXED_PRECISION` que vLLM carga con las capas listadas en `quantized_layers` cuantizadas y el resto sin tocar. La decodificacion especulativa usa la cabeza MTP con 3 tokens de borrador y una tasa de aceptacion de aproximadamente 2,5 a 3,2.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (parser `qwen3`), incluyendo razonamiento de varios pasos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de vision en BF16.
- Tool calling y function calling mediante el parser `qwen3_coder` y `--enable-auto-tool-choice`.
- Generacion de codigo y matematicas, con soporte de agentes y pipelines multi-paso.
- Contexto largo: hasta 524.288 tokens con YaRN x2, verificado con needle-in-haystack (25/25 codigos entre 30K y 477K tokens).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Streaming de la tabla PLE desde disco (`disk_offload`) y tier de KV en disco NIXL en el fork de Mad Labs.

## Casos de uso

- Razonamiento matematico de alta dificultad: con thinking en modo medium alcanza 90,0% en AIME 2026 (2x30), adecuado para tutoria o verificacion de problemas.
- Agentes de codigo en produccion: el soporte de tool calling con `qwen3_coder` permite integrarlo en pipelines de CI/CD y asistentes de refactorizacion.
- Analisis de documentos largos con imagen: la ventana de 524K tokens con YaRN permite procesar informes completos, contratos o expedientes con figuras en una sola pasada.
- Atencion al cliente automatizada: la cache KV de aproximadamente 964K tokens en una sola GPU permite conversaciones multi-turno muy largas sin truncar historial.
- Despliegue en infraestructura de una sola tarjeta: encaja en una RTX PRO 6000 de 96 GB, reduciendo coste frente a clusters multi-GPU.
- Evaluacion comparativa de cuantizacion: util como referencia para medir la perdida de calidad de NVFP4/MXFP8 frente a BF16 en tareas de razonamiento.
- Recuperacion aumentada con contexto masivo: el streaming de la tabla PLE desde NVMe permite mantener el checkpoint en disco local sin cargarlo entero en memoria.

## Benchmarks y rendimiento

Resultados publicados por el autor con vLLM en una RTX PRO 6000, thinking desactivado salvo indicacion:

| Metrica | BF16 (proyecciones) | Esta build |
|---|---|---|
| Pesos en VRAM | 78,7 GiB | 75,9 GiB |
| Cache KV (FP8, estado GDN BF16) | no disponible | ~964K tokens |
| GSM8K (200) | 97,5% | 97,5% (mismo conjunto acierto/error) |
| MMLU-Pro (200) | 83,5% | 84,5–85,0% |
| AIME 2026, 2x30, thinking medium | no disponible | 90,0% |
| NLL con teacher forcing, 120 documentos | 1,2763 | 1,2866 (+0,8%) |

Rendimiento de servicio: prefill de 14–17K tok/s en el fork de Mad Labs (12–13K en vLLM upstream) y decodificacion mono-stream con MTP de aproximadamente 165 tok/s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 75,9 GiB de pesos en una GPU de 96 GB; la tabla PLE de 51 GB se sirve desde NVMe con `disk_offload`.
- GPU recomendada: RTX PRO 6000 Blackwell (SM120, 96 GB), unica configuracion probada por el autor.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en A100 de 80 GB sin recortes severos de contexto o precision.
- Despliegue: vLLM (fork Mad-Labs-HQ/vllm, rama `madlabs/main`, o vLLM main como ModelOpt `MIXED_PRECISION`); llama.cpp, Ollama y TGI no estan indicados en la informacion disponible.
- Almacenamiento: checkpoint en NVMe local por el streaming de la tabla PLE.
- Latencia y throughput: prefill 14–17K tok/s, decode ~165 tok/s mono-stream con MTP de 3 tokens de borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-NVFP4-MXFP8 | no disponible | 262K (524K con YaRN) | NVFP4 + MXFP8 + BF16 mixto | Qwen Community 1.0 + NVIDIA Open Model | Hugging Face, vLLM |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next | no disponible | no disponible | BF16 | Qwen Community 1.0 | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | NVFP4 (expertos) + BF16 densas | NVIDIA Open Model | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | BF16 | Qwen Community 1.0 | Hugging Face |

Los datos de parametros y contexto de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es una redistribucion cuantizada: hereda el error de cuantizacion, medido en +0,8% de NLL con teacher forcing.
- Solo probado en una RTX PRO 6000 Blackwell; el soporte en otras GPU o en vLLM upstream puede requerir ajustes.
- Requiere NVMe local para el streaming de la tabla PLE; sin el, el checkpoint no cabe en memoria.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente a modelos de razonamiento, no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Licencia compuesta: Qwen Community License 1.0 para el modelo base y ThinkingCap, NVIDIA Open Model License para los pesos NVFP4; revisar ambas antes de uso comercial.
- NVIDIA, Qwen y bottlecap.ai no respaldan esta build.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/madlabs-ai/ThinkingCap-Qwen3.8-Flash-Next-NVFP4-MXFP8
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de vLLM de Mad Labs: https://github.com/Mad-Labs-HQ/vllm
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
