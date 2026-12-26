# asf0/Qwen3.8-27B-GSQ-W4A16

## Resumen
`asf0/Qwen3.8-27B-GSQ-W4A16` es una cuantizacion de precision mixta del modelo multimodal `Qwen/Qwen3.8-27B` de Alibaba Qwen Team, publicada por el usuario asf0 el 23 de diciembre de 2026. Emplea el formato estandar `compressed-tensors` (`pack-quantized`, simetrico `uint4b8` + `uint8b128`) para que el modelo funcione sin kernels personalizados en vLLM upstream sobre NVIDIA (Marlin), AMD ROCm y GPUs de memoria unificada.

La propuesta central es reducir el modelo BF16 de 52 GB a un repositorio de 22.3 GB y a 19.32 GiB de VRAM solo-texto en vLLM, de modo que quepa en una unica GPU de 24 GB conservando intactos en BF16 la vision, el modulo MTP y pesos GDN `in_proj_a`/`in_proj_b`. El autor reporta una KLD un 39,6% inferior y un 43,4% menos en la cola p95 frente a AMD Quark AWQ INT4, junto a 96,8% en GSM8K emparejado (`n=250`).

Su relevancia actual reside en que permite desplegar un modelo de 27B con contexto extremadamente largo (se documenta `--max-model-len 262144`) y capacidades de imagen, tool calling y razonamiento en hardware de consumo o de memoria unificada, con licencia Apache 2.0 y sin modificar el runtime de inferencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el model card menciona 64 capas con Gated DeltaNet (`in_proj_qkvz`/`out_proj`, `in_proj_a`/`in_proj_b`) y full-attention (`qkv_proj`/`o_proj`), ademas de MLP `gate_up_proj`/`down_proj`, modulo `mtp` y torre `visual`/`vision` |
| Parametros totales | 27B segun la denominacion del modelo base (`Qwen/Qwen3.8-27B`); no se indica desglose detallado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262144 tokens en el ejemplo de despliegue (`--max-model-len 262144`); pruebas documentadas con prefill de 5251 tokens y de 5521 tokens con imagen |
| Tipos de cuantizacion | W4A16-g32 mayoritario y W8A16-g128 en el 15% de presupuesto extra (66 proyecciones fusionadas); BF16 sin tocar en `visual`/`vision`, `mtp`, `embed_tokens`, `lm_head` e `in_proj_a`/`in_proj_b` |
| Idiomas soportados | No disponible formalmente; el calibrado incluye WikiText-103, codigo Python, GSM8K y Wikipedia en frances y espanol |
| Licencia | Apache 2.0 (heredada del modelo base de Alibaba Qwen Team) |
| Formato de pesos | `safetensors` con `compressed-tensors` (`pack-quantized`); pensado para vLLM |
| Tamano del repositorio | 22.3 GB |
| VRAM en vLLM (solo texto) | 19.32 GiB |
| Descargas / likes | 77 descargas, 0 likes (datos del repositorio) |

## Arquitectura y entrenamiento
El modelo base combina capas de Gated DeltaNet con capas de atencion completa en una pila de 64 capas, e incorpora una torre visual y un modulo MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion se aplico en tres etapas sobre las proyecciones lineales densas de texto:

- Etapa 1, GSQ por bloques: cada lineal densa de las 64 capas (`in_proj_qkvz`/`out_proj`, `qkv_proj`/`o_proj`, `gate_up_proj`/`down_proj`) se calibra 150 pasos con Gradient-Steered Quantization diferenciable por straight-through, en configuracion `W4A16-g32`, con `lr=0.03`, sobre 64 secuencias de 1024 tokens en multiples dominios (WikiText-103, codigo Python, GSM8K, Wikipedia en frances y espanol).
- Etapa 2, RCO guiado por sensibilidad: se promociona al 15% superior del presupuesto extra, que corresponde a 66 proyecciones lineales fusionadas, hasta `W8A16-g128`.
- Etapa 3, ajuste de escalas y RMSNorm con KL-QAD: con las rejillas enteras congeladas, se ajustan 160 pasos todas las escalas por grupo y los pesos RMSNorm contra logprobs top-64 de un profesor BF16 en cache, sobre 256 secuencias de 1024 tokens, restaurando la instantanea con menor KL de validacion.

Los pesos `visual`/`vision`, `mtp`, `embed_tokens`, `lm_head` y `in_proj_a`/`in_proj_b` se mantienen en BF16. No se documentan detalles de dataset pretraining, RLHF ni DPO del modelo base en la informacion disponible.

## Capacidades
- Generacion de texto conversacional multimodal (`pipeline: image-text-to-text`).
- Comprension de imagenes, con verificacion de inferencia en imagenes simples y en prompt largo de imagen de 5521 tokens.
- Tool calling / function calling con parser `qwen3_coder` y flag `--enable-auto-tool-choice`.
- Razonamiento con modo thinking controlable: el parser `qwen3` y el parametro de thinking se verifican en el model card (`thinking off` en las evaluaciones).
- Decodificacion especulativa con `incoai/Qwen3.8-27B-DFlash2` (`SPEC_TOKENS=7`), reportando 4,62 tokens por paso.
- Contexto largo documentado hasta 262144 tokens en vLLM y prefill de 5251 tokens en pruebas end-to-end.
- Multilingue parcial en el calibrado, pero no hay lista oficial de idiomas soportados.
- Capacidades de codigo y matematicas evidenciadas por las muestras de calibracion (Python, GSM8K) y por puntuacion GSM8K emparejada.

## Casos de uso
- Despliegue en GPU de 24 GB: una unica RTX 4090 o L4 puede cargar los pesos en vLLM con 19.32 GiB de VRAM en modo solo-texto, permitiendo servir un modelo de 27B sin infraestructura de multiples GPUs.
- Asistente multimodal de documentos: al conservar la torre visual en BF16 y admitir prefill de mas de 5000 tokens con imagen, el modelo puede transcribir y razonar sobre capturas, diagramas o paginas escaneadas en una misma peticion junto con texto largo.
- Agente con tool calling: la combinacion de `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder` permite usarlo en flujos de agentes que invocan APIs externas en multiples pasos, con contexto de hasta 262144 tokens.
- Atencion al cliente multi-turno: sesiones largas con ventana de 262144 tokens permiten mantener historial extenso y ficheros adjuntos sin resumir; la decodificacion especulativa con DFlash2 reduce el coste por token generado.
- Razonamiento con thinking: el parser `qwen3` separa las etiquetas think de la respuesta final, util para pipelines que requieren distinguir traza de razonamiento y salida visible.
- Inferencia en memoria unificada (AMD Strix Halo): el recetario documentado (vLLM sobre `ghcr.io/asf0/strix-vllm`, backend Triton attention, KV en `int8_per_token_head` y VPU XDNA2 para prefill) ofrece 12,23 tok/s en decodificacion plana y hasta 121,2 tok/s con concurrencia 4 y DFlash2.
- Evaluacion reproducible de cuantizaciones: el model card publica comparativas con BF16, FP8 y Quark AWQ INT4 con KLD, top-1 y GSM8K emparejado, lo que sirve como referencia metodologica para validar otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento
Evaluados en vLLM V1 sobre WikiText-2 de validacion con `depth=2048`, BOS incluido, GSM8K emparejado en modo greedy (`n=250`) y thinking desactivado.

| Checkpoint | Disco | VRAM (vLLM stock) | BOS-KLD @ 2k | p95 KLD | Top-1 vs BF16 | PPL vs BF16 (3,802) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Qwen3.8-27B` (BF16 ref) | 52 GB | 51,5 GiB | 0,000 | 0,000 | 100,0% | 3,802 | no disponible |
| `Qwen3.8-27B-FP8` | 29 GB | 28,2 GiB | 0,00455 | 0,0126 | 97,76% | 3,810 (+0,22%) | 237/250 (94,8%) |
| AMD Quark `AWQ-INT4` | 19 GB | 17,5 GiB | 0,04563 | 0,1609 | 92,06% | 3,906 (+2,74%) | 241/250 (96,4%) |
| `GSQ-W4A16` | 21 GB | 19,32 GiB | 0,02758 (-39,6%) | 0,0911 (-43,4%) | 93,77% (+1,71 pts) | 3,757 (-1,19%) | 242/250 (96,8%) |

Otros datos reportados:
- Alineacion con `incoai/Qwen3.8-27B-DFlash2` con `SPEC_TOKENS=7`: 4,62 tok/step, con tasas de aceptacion `[84,9%, 69,8%, 57,2%, 48,4%, 39,5%, 33,0%, 29,1%]`.
- Strix Halo (Radeon 8060S), modo plano a `depth=2048`: 12,23 tok/s de decodificacion (2,79x el BF16 de 4,39 tok/s) y 618,0 tok/s de prefill (+110% frente a vLLM stock de 294,5 tok/s; por encima de FP8 con 600 y Quark AWQ con 603).
- Strix Halo con DFlash2 (`SPEC_TOKENS=7`, KV `int8`, `w4rescore`): 42,3 tok/s con concurrencia 1 y 121,2 tok/s con concurrencia 4.
- Comparativa de significacion en GSM8K: solo FP8 acierta 1 caso exclusivo y solo GSQ 6 (`p=0,125`); frente a AWQ, solo AWQ 3 y solo GSQ 4 (`p=1,000`).

## Requisitos de hardware
- VRAM estimada en vLLM solo-texto: 19.32 GiB con los pesos cuantizados; el repositorio ocupa 22.3 GB en disco.
- En memoria unificada con `GPU_UTIL=0.80` el modelo documenta 27,46 GiB de pesos (vision + DFlash2 + `w4rescore`) y 62,14 GiB de KV en `int8` (1,76M tokens, 6,72x a 262k).
- Cabe en una GPU de consumo de 24 GB (RTX 4090, RTX 3090, L4 dentro del rango profesional de 24 GB) en modo texto con vLLM stock; la torre visual y el MTP se mantienen en BF16 y anaden consumo.
- GPU de referencia en las pruebas: AMD Strix Halo (Radeon 8060S con memoria unificada y NPU XDNA2).
- Backends de despliegue: vLLM upstream (NVIDIA Marlin, AMD ROCm, GPUs de memoria unificada), sin kernels propios; la variante Strix Halo usa `ghcr.io/asf0/strix-vllm`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Throughput documentado: 12,23 tok/s planos y 121,2 tok/s con concurrencia 4 y DFlash2 en Strix Halo; 618,0 tok/s de prefill plano. Latencia no se publica de forma desagregada.
- Flags recomendados: `--max-model-len 262144`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3` y, para especulacion, `--speculative-config '{"method": "dflash", "model": "incoai/Qwen3.8-27B-DFlash2", "num_speculative_tokens": 7}'`.
- En Strix Halo se documentan ademas `--attention-backend=TRITON_ATTN`, `--mm-encoder-attn-backend=TRITON_ATTN`, `--kv-cache-dtype=int8_per_token_head`, `REPLAYSSM=1`, `STRIX_LM_HEAD_W8=w4rescore` y `STRIX_DRAFT_HEAD_W4=128`; el prefill por NPU XDNA2 se activa en 47 capas GDN con prompts de 4096 tokens o mas (4,87 GiB fijados).

## Comparativa con modelos similares
| Modelo | Tamano en disco | VRAM vLLM | BOS-KLD @ 2k | Top-1 vs BF16 | GSM8K emparejado | Licencia | Formato |
|---|---:|---:|---:|---:|---:|---|---|
| `asf0/Qwen3.8-27B-GSQ-W4A16` | 21 GB (22,3 GB de repo) | 19,32 GiB | 0,02758 | 93,77% | 242/250 (96,8%) | Apache 2.0 | `compressed-tensors` W4A16/W8A16 |
| `Qwen3.8-27B-FP8` | 29 GB | 28,2 GiB | 0,00455 | 97,76% | 237/250 (94,8%) | Apache 2.0 (base) | no disponible |
| AMD Quark `AWQ-INT4` | 19 GB | 17,5 GiB | 0,04563 | 92,06% | 241/250 (96,4%) | Apache 2.0 (base) | AWQ INT4 |
| `Qwen3.8-27B` (BF16 ref) | 52 GB | 51,5 GiB | 0,000 | 100,0% | no disponible | Apache 2.0 | safetensors BF16 |

## Limitaciones y advertencias
- La cuantizacion en 4 bits introduce degradacion medible: pese a mejorar a Quark AWQ INT4, pierde 6,23 puntos de coincidencia top-1 frente a BF16 y tiene una KLD de 0,02758, aunque la PPL reportada (3,757) queda por debajo de la referencia BF16 (3,802) en la medicion concreta publicada.
- La cuantizacion solo es compatible con `compressed-tensors` en vLLM upstream; no se documentan exportaciones GGUF, AWQ ni GPTQ, por lo que no hay ruta probada en llama.cpp, Ollama o TGI.
- El model card del cuantizador no documenta dataset de entrenamiento del modelo base, sesgos conocidos, limites de idioma ni politica de seguridad; esa informacion debe consultarse en el repositorio de `Qwen/Qwen3.8-27B`.
- Los benchmarks son una evaluacion parcial a `depth=2048` sobre WikiText-2, GSM8K emparejado y verificaciones funcionales; no cubren MMLU, HumanEval ni tareas de vision cuantificadas.
- La torre visual, el MTP y el `lm_head` permanecen en BF16, de modo que el ahorro de memoria es menor en cargas con imagen y el calculo de VRAM para multimodal es superior a los 19,32 GiB del modo texto.
- Las cifras de throughput para Strix Halo dependen de una imagen de contenedor propia y de flags especificos (Triton attention, KV int8, VPU); no son extrapolables a vLLM stock en NVIDIA o AMD ROCm.
- El calibrado incluye frances y espanol, pero no hay declaracion formal de idiomas soportados ni evaluacion multilingue publicada.
- Sin datos de likes y con 77 descargas, el modelo carece de validacion comunitaria amplia; conviene validar en las cargas propias antes de produccion.
- Apache 2.0 permite uso comercial y modificaciones derivadas, pero el aviso y atribucion a Alibaba Qwen Team deben conservarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/asf0/Qwen3.8-27B-GSQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de decodificacion especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Imagen de vLLM para Strix Halo: https://github.com/asf0/libstrix y `ghcr.io/asf0/strix-vllm:latest`
