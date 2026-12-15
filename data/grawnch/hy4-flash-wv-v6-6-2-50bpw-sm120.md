# Grawnch/Hy4-Flash-WV-v6.6-2.50bpw-SM120

## Resumen

Hy4-Flash-WV-v6.6-2.50bpw-SM120 es una cuantizacion de 2,50 bits por peso (bpw) del modelo multimodal tencent/Hy4-flash, publicada por el usuario Grawnch bajo el runtime propietario Weave (WV-v6.6). El modelo base es una arquitectura MoE multimodal de 283.000 millones de parametros totales, compuesta por un backbone MoE de 156.000 millones de parametros no-Engram, un modulo Engram de 127.000 millones, un drafter especulativo DFly2 de 0,85.000 millones y un codificador visual SigLIP2 ViT.

La cuantizacion reduce el peso en GPU a 53,98 GB (50,27 GiB), con los sidecars Engram de 64,68 GB en memoria host via mmap, lo que permite ejecutar el modelo completo en una unica GPU de 96 GB o, con offload, en una RTX 5090 de 32 GB. El paquete es SASS-only para Blackwell SM120 (sm_120) e incluye un servidor OpenAI y Open-WebUI (`qfn_sm120_unified` v22.6.0) con decodificacion especulativa calibrada.

Es relevante porque demuestra que un MoE multimodal de casi 300.000 millones de parametros puede servirse en hardware consumer de gama alta con perdida de calidad medida y cuantificada frente a BF16, algo poco comun en cuantizaciones sub-3 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone transformer MoE + Engram + DFly2 drafter + SigLIP2 ViT) |
| Parametros totales | 283.000 millones (156.000 M no-Engram + 127.000 M Engram + 0,85 M DFly2 + ViT SigLIP2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se evalua hasta 32.768 tokens en prefill) |
| Tipos de cuantizacion | WV-v6.6 a 2,50 bpw (backbone) / 2,425 bpw (MoE enrutado); solo SASS SM120 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" del modelo base) |
| Formato de pesos | pesos propietarios Weave (runtime `wv_runtime` v1.5.24), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un MoE multimodal con un backbone de 156.000 millones de parametros no-Engram, un modulo Engram de 127.000 millones (almacenado como sidecars en host via mmap), un drafter especulativo DFly2 de 0,85.000 millones y un codificador visual SigLIP2 ViT. La cuantizacion WV-v6.6 aplica 2,50 bpw al backbone y 2,425 bpw a las capas MoE enrutadas, con compilacion SASS-only para SM120 (Blackwell).

La innovacion tecnica principal es la decodificacion especulativa con DFly2, que comparte la cache KV MLA dispersa del modelo objetivo (0,00 GB de KV extra para el drafter) y mantiene paridad exacta greedy de 96/96 tokens con muestreo estocastico sin perdida (0,0 KLD). El runtime v22.6.0 incluye prefill MLA con Tensor Cores y optimizaciones de streaming SSE. No se dispone de datos de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante SigLIP2 ViT.
- Razonamiento y generacion de codigo y matematicas (evaluado con conjuntos de codigo y self-gen math/code).
- Decodificacion especulativa con DFly2 (aceleracion de 57-82 tok/s en B=1 segun dominio).
- Salida estructurada con JSON Schema FSM en GPU (validez 4/4 en pruebas).
- Recuperacion exacta en contexto largo (multi-needle 3/3 a 21.606 tokens).
- Servidor compatible con OpenAI API y Open-WebUI via `qfn_sm120_unified`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con recuperacion exacta en contextos de mas de 21.000 tokens, adecuado para historiales largos de cliente y politicas extensas.
- Generacion de codigo en produccion: soporta salida estructurada con JSON Schema FSM (validez 4/4) y decodificacion especulativa a 59,12 tok/s en codigo, integrable en pipelines de CI/CD para generacion de diagnosticos y migraciones.
- Analisis de documentos con imagen: el pipeline image-text-to-text con SigLIP2 ViT permite extraer informacion de capturas, diagramas y documentos escaneados junto con texto.
- Servidores de inferencia de bajo coste: con 53,98 GB en GPU y 64,68 GB en host via mmap, puede desplegarse en una unica RTX PRO 6000 de 96 GB o en RTX 5090 de 32 GB con offload, reduciendo coste frente a clusters multi-GPU.
- Razonamiento matematico asistido: con 82,36 tok/s en decodificacion especulativa para matematicas y PPL de 4,4644 en self-gen math/code, es adecuado para tutoria y resolucion paso a paso.
- Extraccion de datos estructurados: la validez 100% en JSON Schema FSM permite generar resumenes financieros, configuraciones de k8s y diagnosticos de compilador con formato garantizado.
- Procesamiento de contexto largo: prefill de 32.768 tokens a 1.665,9 tok/s y recall exacto 3/3 a 21.606 tokens lo hacen viable para analisis de contratos o codigos extensos.

## Benchmarks y rendimiento

Calidad frente a BF16 de tencent/Hy4-flash (Gate 1):

| Split | Tokens | BF16 PPL | WV-v6.6 PPL (Delta) | KLD | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| Blind-Val 2K Overall | 16.376 | 13,3976 | 10,3273 (-3,0702) | 0,40875 | 84,593% | 95,976% |
| 2K WikiText-2 Prose | 4.094 | 29,2078 | 19,4025 (-9,8053) | 0,47994 | 81,143% | 95,896% |
| 2K Held-Out Code | 4.094 | 42,3502 | 29,4143 (-12,9359) | 0,87631 | 74,963% | 90,303% |
| 2K Self-Gen Math/Code | 8.188 | 5,1036 | 4,4644 (-0,6391) | 0,13938 | 91,133% | 98,852% |
| Blind-Val 8K Overall | 16.382 | 34,8908 | 22,2144 (-12,6764) | 0,724 | 75,058% | 93,505% |

Rendimiento en RTX PRO 6000 (96 GB, sm_120a), runtime v1.5.2:

| Metrica | Contexto / Batch | Medido |
|---|---|---|
| Paridad greedy (DFly2 + SAM) | B=1 | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decode plano M=1 | B=1 | 50,05 tok/s |
| Decode especulativo | B=1 | codigo 59,12, matematicas 82,36, json 77,81, prosa 57,29 tok/s |
| Decode batched | B=4 / 8 / 16 (2K ctx) | 121,7 / 168,7 / 224,5 tok/s |
| Prefill S=512 | 512 tokens | 1.943,8 tok/s (263,41 ms) |
| Prefill S=2048 | 2.048 tokens | 2.388,1 tok/s (857,58 ms) |
| Prefill S=8192 | 8.192 tokens | 2.064,0 tok/s (3.969,00 ms) |
| Prefill S=32768 | 32.768 tokens | 1.665,9 tok/s (19.670,32 ms) |
| Decode especulativo B=1/4/8/16/32 | 512 tokens | 40,51 / 126,6 / 174,57 / 211,17 / 246,92 tok/s |

Verificacion adicional: multi-needle 21.606 tokens con recall 3/3 (100%), prefill 34,5814 s, decode 53,64 tok/s, mean tau 5,222, VRAM pico 60,871 GiB; validez JSON Schema FSM 4/4 (100%).

## Requisitos de hardware

- VRAM en GPU: 53,98 GB (50,27 GiB) para pesos en GPU (backbone + DFly2 + ViT); 64,68 GB (60,24 GiB) adicionales en host via mmap para Engram; total en disco 118,66 GB.
- GPU recomendadas: RTX PRO 6000 de 96 GB (sm_120a) para ejecucion completa en una GPU; RTX 5090 de 32 GB con offload de capas frias (`--offload-cold --vram-budget-gb 12.0`).
- Solo SASS SM120 (Blackwell): no funciona en arquitecturas anteriores sin recompilacion.
- Despliegue: runtime propietario Weave (`wv_runtime` v1.5.24) via `wv-serve`, con servidor OpenAI y Open-WebUI integrado (`qfn_sm120_unified` v22.6.0); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- VRAM pico medida en pruebas: 60,871 GiB.
- Latencia: prefill de 512 tokens en 263,41 ms; 32.768 tokens en 19.670,32 ms; decode B=1 de 50,05 tok/s (plano) a 82,36 tok/s (especulativo en matematicas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-WV-v6.6-2.50bpw-SM120 | 283.000 M (156.000 M no-Engram) | no disponible (evaluado a 32K) | 2,50 bpw Weave | tencent-hy-license | HF, runtime Weave |
| tencent/Hy4-flash (BF16) | 283.000 M | no disponible | BF16 | tencent-hy-license | HF |
| WV-v6.5.1 (release anterior) | 283.000 M | no disponible | 2,50 bpw Weave | tencent-hy-license | HF |
| WV-v6.4 (release anterior) | 283.000 M | no disponible | 2,50 bpw Weave | tencent-hy-license | HF |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en GPU Blackwell SM120 (sm_120); el binario es SASS-only y no es portable a otras arquitecturas.
- Depende del runtime propietario Weave (`wv_runtime`), no compatible con ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI.
- Licencia tencent-hy-license con restricciones comerciales no detalladas en la informacion disponible; revisar el archivo LICENSE antes de uso en produccion.
- Perdida de calidad frente a BF16 cuantificada: KLD de 0,40875 en 2K y 0,724 en 8K, con Top-1 de 84,593% y 75,058% respectivamente; el dominio de codigo es el mas afectado (KLD 0,87631).
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- El modulo Engram requiere 64,68 GB de memoria host via mmap, lo que exige RAM suficiente en el servidor.
- Longitud de contexto maxima no especificada en la model card; las evaluaciones llegan a 32.768 tokens en prefill.
- El modelo base es un finetune de tencent/Hy4-flash; los sesgos y limitaciones del modelo original se heredan.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-WV-v6.6-2.50bpw-SM120
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
