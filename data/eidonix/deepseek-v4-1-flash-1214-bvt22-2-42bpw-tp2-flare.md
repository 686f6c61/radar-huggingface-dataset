# eidonix/DeepSeek-V4.1-Flash-1214-BVT22-2.42bpw-TP2-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-BVT22-2.42bpw-TP2-FLARE es una cuantizacion extrema de precision mixta (2,42 bits por peso) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `eidonix` como research preview para evaluacion comunitaria. El modelo base es un transformer MoE multimodal (pipeline `image-text-to-text`) con atencion a vision y decodificacion especulativa MTP, del que no se dispone de ficha tecnica detallada en la informacion proporcionada.

La relevancia de esta publicacion radica en que demuestra la viabilidad de servir un MoE de gran escala en dos GPU Blackwell de 96 GB (RTX PRO 6000) con pesos en VRAM al 100 %, sin offload de capas MoE y con un pool de KV cache permanente en VRAM de 19,12 millones de tokens. Emplea kernels propios `sm_120a` (BVT v2.7, 398/398 sin spill), una optimizacion de capa MoE denominada DS41-LAYER-MEGA y decodificacion especulativa adaptativa MTP-7.

El repositorio ocupa 767,9 GB en disco (364,0 GiB en la revision `gb202`), con licencia MIT y 61 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto), con MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se indica el numero de expertos activos) |
| Longitud de contexto | 19.120.896 tokens de pool KV permanente en VRAM (74.691 paginas de 256 tokens en DCP2); longitud de contexto nominal del modelo base: no disponible |
| Tipos de cuantizacion | Routed MoE a 2,42 bpw en precision mixta BVT (PTQ puro zero-QAD); spine no-MoE en BF16 sin perdida; embeddings Engram en RAM de host; cabeza Markov en fp8; cabeza draft en nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos propios BVT (no safetensors ni GGUF estandar); runtime Flare (`ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con soporte de vision y prediccion multi-token (MTP). Sobre el, la publicacion aplica una cuantizacion post-entrenamiento (PTQ) pura zero-QAD que comprime unicamente los pesos de las capas MoE enrutadas a 2,42 bits por peso, manteniendo el resto de la red (spine) en BF16 sin perdida y delegando las tablas de embeddings Engram a la RAM del host (188,8 GiB requeridos, 197,3 GiB de RSS observado).

La innovacion tecnica principal es el stack BVT v2.7 junto con DS41-LAYER-MEGA, que fusiona operaciones en las 40 capas MoE enrutadas y reduce entre un 46 % y un 50 % los nodos de grafo CUDA. El despliegue usa paralelismo de tensor 2 (TP2) y paralelismo de contexto de decodificacion 2 (DCP2) sobre dos GPU Blackwell `sm_120`. La decodificacion especulativa adaptativa MTP-7 usa un presupuesto de verificacion de 64 tokens y un grafo de presupuesto 48, con grafos MTP-0 incluidos para desactivar la especulacion. No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con hasta 19,12 millones de tokens de contexto KV en VRAM.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con vision nativa.
- Razonamiento y generacion de codigo: la model card reporta una fidelidad Top-1 del 99,48 % en Python frente a FP8 nativo en el conjunto OOD15.
- Decodificacion especulativa adaptativa MTP-7 con presupuesto de verificacion configurable (hasta 64 tokens) y modo MTP-0 sin especulacion.
- Servicio de API compatible con OpenAI en `/v1`, con concurrencia maxima configurable (`--max-concurrency 16`).
- Politica de scheduler `balanced` y opciones de exportacion `prefill_chunk=8192`, `packed_prefill` y `vocab_parallel_sampling`.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de fidelidad de cuantizacion extrema: investigadores que quieran medir la degradacion de un MoE grande a 2,42 bpw frente a FP8 nativo, usando las metricas KL y Top-1 reportadas (0,0358 KL y 91,63 % Top-1 en EidoCat full256) como referencia.
- Servicio de inferencia multimodal de largo contexto en dos GPU: despliegue de un asistente con vision y 19,12 millones de tokens de KV cache en VRAM para tareas de analisis de documentos extensos o repositorios completos sin paginacion a host.
- Generacion de codigo asistida: el modo de chat de codigo alcanza 238,2 tok/s con concurrencia 1 y el modelo mantiene un 99,48 % de Top-1 en Python, adecuado para autocompletado y generacion en entornos de desarrollo con GPU Blackwell.
- Procesamiento por lotes de alta concurrencia: con `--max-concurrency 16` el modelo escala a 473,6 tok/s en decodificacion, util para pipelines de resumen, clasificacion o extraccion sobre grandes volumenes de texto e imagen.
- Investigacion en decodificacion especulativa: el stack MTP-7 adaptativo y los grafos MTP-0 permiten comparar politicas de verificacion y presupuestos de tokens especulativos en un modelo MoE real.
- Benchmarking de kernels `sm_120a`: el repositorio sirve como banco de pruebas para medir kernels BVT v2.7 sin spill y la fusion DS41-LAYER-MEGA en hardware Blackwell de 300 W.
- Despliegue on-premise con requisitos de memoria controlados: al mantener los pesos MoE 100 % en VRAM y las tablas Engram en RAM de host, se evita el offload de capas y se reduce la latencia de prefill a 0,386 s para 8K tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si reporta metricas de fidelidad frente a FP8 nativo y de rendimiento de servicio:

| Metrica | Valor |
|---|---|
| Fidelidad EidoCat full256 | 0,0358 KL, 91,63 % Top-1 |
| Fidelidad ctrl32 | 0,0357 KL, 92,97 % Top-1 |
| Fidelidad LIL OOD15 | 0,0470 KL, 90,83 % Top-1 (Python 99,48 %) |
| Gate B | 100 % PASS |
| Prefill 8K / 16K / 32K / 128K | 21.181 / 21.720 / 21.916 / 21.672 tok/s (TTFT 0,386 / 0,754 / 1,487 / 6,048 s) |
| Decode estandar C=1 | 179,6 tok/s (180,6 tok/s con adaptativo desactivado) |
| Decode codigo C=1 | 238,2 tok/s (chat) / 236,3 tok/s (raw) |
| Decode C=4 / 8 / 16 | 303,2 / 373,7 (379,6 sin adaptativo) / 473,6 tok/s |
| Latencia B=1 W=1 | 7,36 ms (135,9 pasos/s) |

Todas las cifras se midieron en 2x NVIDIA RTX PRO 6000 Blackwell Max-Q de 300 W con PCIe4 P2P y el contenedor `flare:0.7.5-lil-dcp`.

## Requisitos de hardware

- VRAM: 86,14 GiB por rango en estatico y 86,38 GiB por GPU cargado, con 0 offload de MoE; el pool KV usa 16,0 GiB totales (7,98 GiB por GPU).
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell de 96 GB (`gb202` / `sm_120`, Server o Max-Q Workstation), con P2P PCIe nativo recomendado. No cabe en GPU de consumo.
- RAM de host: minimo 256 GiB recomendados; 188,8 GiB obligatorios para las tablas de embeddings Engram y 197,3 GiB de RSS observado.
- Almacenamiento: aproximadamente 370 GiB en NVMe local (364,0 GiB en disco en la revision `gb202`, 99 archivos).
- Software: driver NVIDIA 595+ con CUDA 13.2; runtime Flare `>= 0.7.5` con soporte DCP=2 (imagen recomendada `ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp`).
- Despliegue: Flare CLI con TP2 y DCP2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 21.181 a 21.916 tok/s entre 8K y 32K; decodificacion de 179,6 a 473,6 tok/s segun concurrencia; arranque de 368,5 s con `--verify-weights`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-BVT22-2.42bpw-TP2-FLARE | no disponible (MoE) | 19,12 M tokens de KV en VRAM | 179,6-473,6 tok/s decode; 91,63 % Top-1 vs FP8 | MIT | Hugging Face, runtime Flare |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| BVT v2.6 (version anterior del mismo autor) | no disponible | 18,47 M tokens de KV | 33-54 % inferior en throughput | MIT | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una research preview para evaluacion comunitaria; no hay garantia de estabilidad ni de soporte para produccion.
- La cuantizacion a 2,42 bpw introduce degradacion medible: 0,0358 KL y 91,63 % de Top-1 frente a FP8 nativo, lo que implica aproximadamente un 8 % de discrepancias en la prediccion del siguiente token.
- Requiere hardware muy especifico (2x RTX PRO 6000 Blackwell de 96 GB, driver 595+, CUDA 13.2) y 256 GiB de RAM de host; no es desplegable en GPU de consumo ni en configuraciones de una sola GPU.
- Depende de un runtime propietario (Flare) y de kernels `sm_120a` propios; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- El repositorio ocupa 767,9 GB y el arranque con verificacion de pesos tarda 368,5 s, lo que complica el despliegue en entornos efimeros.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas generales no es verificable con datos publicos.
- Las cifras de rendimiento se midieron en GPU Max-Q de 300 W; en GPU Server de 600 W los valores pueden variar.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base tiene condiciones propias no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-BVT22-2.42bpw-TP2-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Imagen de runtime Flare: ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp
