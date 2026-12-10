# Grawnch/Hy4-Flash-2.50bpw-Weave

## Resumen

Hy4-Flash-2.50bpw-Weave es una cuantizacion de precision extrema (2,50 bits por peso) del modelo multimodal tencent/Hy4-flash, publicada por el usuario Grawnch bajo el runtime propietario Weave Universal Runtime. El modelo base es un transformer MoE multimodal de 283B parametros totales, compuesto por 156B parametros no-Engram multimodales, 127B en un componente Engram, un drafter especulativo DFly2 de 0,85B y un codificador visual SigLIP2 ViT. La cuantizacion reduce el peso en disco a 118,66 GB y permite ejecucion en una sola GPU de 96 GB o, con offload de los sidecars Engram a memoria host, en una GPU de consumo de 32 GB como la RTX 5090.

El paquete esta disenado especificamente para GPUs Blackwell con arquitectura SM120 (sm_120a), empaquetado como SASS-only y servido mediante el runtime qfn_sm120_unified v22.6.0, que expone una API compatible con OpenAI y Open-WebUI. Incluye decodificacion especulativa calibrada con paridad greedy exacta (96/96) y muestreo estocastico sin perdida (0,0 KLD), lo que lo hace relevante para despliegues de inferencia de gran modelo en hardware de gama alta con requisitos estrictos de latencia y fidelidad respecto al BF16 original.

La relevancia actual radica en que demuestra que un MoE multimodal de 283B puede servirse con calidad cercana al BF16 (KLD de 0,40875 en 2K y 0,724 en 8K) en una unica GPU Blackwell, algo impensable con pesos completos. No obstante, la licencia tencent-hy-license y las limitaciones de hardware restringen su uso a entornos con GPUs SM120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con componente Engram, drafter especulativo DFly2 y ViT SigLIP2 |
| Parametros totales | 283B (156B no-Engram multimodales + 127B Engram + 0,85B DFly2 + SigLIP2 ViT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el runtime admite --max-seq 8192; se midieron prefill hasta 32.768 tokens) |
| Tipos de cuantizacion | WV-v6.6 a 2,50 bpw en backbone y 2,425 bpw en MoE enrutado; SASS-only para SM120 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | Formato propietario Weave WV-v6.6, empaquetado con runtime qfn_sm120_unified v22.6.0 |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer MoE multimodal que combina un backbone de 156B parametros con un componente Engram de 127B, un codificador visual SigLIP2 ViT y un drafter especulativo DFly2 de 0,85B. La cuantizacion Weave WV-v6.6 aplica 2,50 bpw al backbone y 2,425 bpw a la parte MoE enrutada, con un esquema de sidecars Engram almacenados en disco y mapeados en memoria host (64,68 GB) para no consumir VRAM. El runtime emplea atencion MLA con Tensor Cores y optimizaciones de streaming SSE.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la decodificacion especulativa DFly2 calibrada, que comparte la cache KV MLA dispersa del modelo objetivo (0,00 GB de KV adicional para el drafter) y logra paridad greedy exacta de 96/96 tokens con rechazo estocastico sin perdida (0,0 KLD) y un tau medio de 2,714 a 512 tokens y 5,222 a 21,6K tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el ViT SigLIP2.
- Razonamiento matematico y generacion de codigo, con velocidad especulativa medida superior en math (82,36 tok/s) y json (77,81 tok/s) que en prosa (57,29 tok/s).
- Salida estructurada con JSON Schema validado por FSM en GPU (4/4 casos: financial_summary, k8s_autoscale, compiler_diag, db_migration).
- Recuperacion exacta en contexto largo: 3/3 en prueba multi-needle de 21.606 tokens.
- Decodificacion especulativa con paridad greedy exacta y muestreo estocastico sin perdida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de 283B en una unica GPU Blackwell de 96 GB: el paquete ocupa 53,98 GB en GPU y permite servir el modelo completo sin sharding, adecuado para equipos con RTX PRO 6000.
- Inferencia en GPU de consumo RTX 5090 de 32 GB: gracias al offload de los sidecars Engram a memoria host (64,68 GB via mmap), el modelo puede ejecutarse en hardware de gama consumer con un presupuesto de VRAM de 12 GB configurable.
- Generacion de codigo en produccion: la velocidad especulativa de 59,12 tok/s en codigo y la validez de JSON Schema FSM lo hacen util para pipelines que requieren salidas estructuradas y baja latencia.
- Razonamiento matematico asistido: con 82,36 tok/s en decodificacion especulativa para math, es adecuado para tareas de resolucion de problemas donde el throughput importa.
- Analisis de documentos largos con imagenes: la ventana de 21,6K tokens con recall exacto 3/3 y el soporte image-text-to-text permiten procesar informes con tablas y figuras.
- Servicio compatible con OpenAI y Open-WebUI: el runtime expone una API que permite integrar el modelo en interfaces de chat existentes sin adaptadores adicionales.
- Validacion de esquemas en sistemas de agentes: la FSM en GPU garantiza JSON valido para integraciones con herramientas y APIs (casos k8s_autoscale y db_migration medidos).

## Benchmarks y rendimiento

Calidad frente a BF16 de referencia (mediciones del autor):

| Split | Tokens | PPL BF16 | PPL WV-v6.6 | KLD | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| Blind-Val 2K overall | 16376 | 13,3976 | 10,3273 | 0,40875 | 84,593% | 95,976% |
| 2K WikiText-2 prosa | 4094 | 29,2078 | 19,4025 | 0,47994 | 81,143% | 95,896% |
| 2K codigo held-out | 4094 | 42,3502 | 29,4143 | 0,87631 | 74,963% | 90,303% |
| 2K self-gen math/code | 8188 | 5,1036 | 4,4644 | 0,13938 | 91,133% | 98,852% |
| Blind-Val 8K overall | 16382 | 34,8908 | 22,2144 | 0,724 | 75,058% | 93,505% |

Throughput medido en RTX PRO 6000 (sm_120a) con runtime v1.5.2:

| Metrica | Contexto / batch | Resultado |
|---|---|---|
| Paridad greedy | B=1 | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decode plano M=1 | B=1 | 50,05 tok/s |
| Decode especulativo | B=1 | code 59,12; math 82,36; json 77,81; prose 57,29 tok/s |
| Decode batched | B=4 / 8 / 16 (2K ctx) | 121,7 / 168,7 / 224,5 tok/s |
| Prefill S=512 | 512 tokens | 1943,8 tok/s (263,41 ms) |
| Prefill S=2048 | 2048 tokens | 2388,1 tok/s (857,58 ms) |
| Prefill S=8192 | 8192 tokens | 2064,0 tok/s (3969,00 ms) |
| Prefill S=32768 | 32768 tokens | 1665,9 tok/s (19670,32 ms) |
| Multi-needle 21606 tokens | — | 3/3 recall, prefill 34,58 s, decode 53,64 tok/s, peak VRAM 60,871 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en GPU: 53,98 GB (50,27 GiB) incluyendo DFly2 y ViT; los sidecars Engram (64,68 GB) residen en memoria host via mmap sin consumir VRAM.
- Disco: 118,66 GB totales.
- GPU recomendadas: RTX PRO 6000 (96 GB, sm_120a) para ejecucion completa; RTX 5090 (32 GB) con offload-cold y presupuesto de VRAM reducido.
- Solo compatible con GPUs Blackwell SM120 (sm_120a); el paquete es SASS-only, sin fallback a otras arquitecturas.
- Despliegue: runtime Weave Universal Runtime v1.5.11+ mediante `python -m wv_runtime.serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; pico de VRAM medido de 60,871 GiB en prueba de 21,6K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-2.50bpw-Weave | 283B (MoE) | no disponible (runtime 8192; medido hasta 32K) | tencent-hy-license | Hugging Face, runtime Weave |
| tencent/Hy4-flash (BF16) | 283B (MoE) | no disponible | tencent-hy-license | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU Blackwell SM120 (sm_120a); el paquete es SASS-only y no funciona en arquitecturas anteriores como Ampere o Hopper sin recompilacion.
- Depende de un runtime propietario (Weave Universal Runtime) y de un formato de pesos no estandar, lo que limita la portabilidad frente a safetensors o GGUF.
- La licencia tencent-hy-license puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- La cuantizacion a 2,50 bpw introduce degradacion medible: KLD de 0,87631 en codigo 2K y Top-1 de 74,963%, inferior a la prosa y a math/code autogenerado.
- El rendimiento en 8K cae respecto a 2K (Top-1 de 75,058% frente a 84,593%), lo que sugiere perdida de fidelidad en contextos largos.
- Los sidecars Engram requieren 64,68 GB de memoria host; en sistemas con RAM insuficiente el modelo no podra cargarse.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), solo metricas de perplejidad y KLD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-2.50bpw-Weave
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
