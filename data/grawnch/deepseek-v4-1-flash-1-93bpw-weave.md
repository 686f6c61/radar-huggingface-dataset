# Grawnch/DeepSeek-V4.1-Flash-1.93bpw-Weave

## Resumen

DeepSeek-V4.1-Flash-1.93bpw-Weave es una cuantizacion extrema del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Grawnch bajo el formato propietario Weave WV-v7.0. El modelo base es un Mixture-of-Experts (MoE) de 763,11B parametros con vision tower de 32 capas y pipeline image-text-to-text. La cuantizacion reduce el backbone neuronal de 297,8 GiB a 130,96 GiB (factor 3,63x) mediante QTIP de 1,9344 bits por peso en los expertos enrutados, manteniendo una columna vertebral sin perdida en MXFP8 y FP32 para atencion, routers, normas y compresores.

La propuesta tecnica es habilitar la inferencia de un modelo MoE de casi 800B en configuraciones de consumo: 24-32 GB de VRAM mas 128 GB de RAM del sistema, con los expertos enrutados en VRAM/DDR5 y un Engram de 97,28 GiB servido asincronicamente desde NVMe sin paginacion de expertos a SSD. El runtime Weave (wv_runtime >= v1.5.28) ofrece kernels SASS para sm_75 a sm_120a, con soporte especifico para Blackwell (sm_120a) y offload QTIP en CPU AVX-512/AVX2.

Es relevante ahora porque demuestra que es viable servir modelos frontera de escala casi trillonaria en hardware de consumo (RTX 5090 + 128 GB DDR5) con 40,4 tok/s de decodificacion, a costa de una perdida medible de calidad (KLD medio de 0,12890 frente al profesor nativo, con un 89,58% de coincidencia top-1 en 10 dominios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (DeepSeek V4.1) con atencion CSA2, 40 capas, 384 expertos enrutados por capa, vision tower de 32 capas y aligner 3x3 |
| Parametros totales | 763,11B (modelo base); 1,32B en embeddings y LM head; 543,58B en expertos enrutados; 0,49B en vision tower |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QTIP 1,9344 bpw (expertos enrutados), MXFP8 [32,32] sin perdida (spine), Q8_0 (embed), SWZ8_G32 GPTQ (head y vision), amax_lut4_g32_fp8sc (Engram), QTIP 2B0 (drafter MTP) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Weave WV-v7.0, libreria custom) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un MoE multimodal con 40 capas y 384 expertos enrutados por capa, atencion CSA2, expertos compartidos y routers de doble modalidad (bias y bias_vl). Incluye un vision tower de 32 capas con un aligner 3x3, y un drafter MTP DSpark de 3 capas y 14,23B parametros para decodificacion especulativa. La cuantizacion Weave WV-v7.0 aplica QTIP con 0 B de SMEM y SWAR IRWIN_4x3 L=14 a los expertos enrutados, con un suelo de 1B75 y sin pesos por debajo de 1B50, y un rango de dispersion de 0,50 bits. Las capas criticas reciben mas bits: L20 a 3,01 bpw, L0-L5 y L14 a 2,26-2,30 bpw, y L36-L39 a 2,02-2,03 bpw.

El pulido Stage 3A emplea QtipRowScaleSTE con EAQuant lambda=0,05 y desbloquea FP32 en mHC, normas y routers sobre una ventana deslizante de 4 capas. El spine de 40 capas (atencion CSA2, expertos compartidos y componentes FP32) se mantiene 100% sin perdida en MXFP8 [32,32]. El Engram L1 + L14 (768M x 256, 196,61B parametros) se cuantiza a amax_lut4_g32_fp8sc con 136 B por fila, logrando coseno 0,99636 y PSNR de 21,35 dB en L1 y 21,34 dB en L14. El vision tower usa SWZ8_G32 con coseno VQA de 0,999153.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con vision tower de 32 capas y aligner 3x3.
- Razonamiento y generacion de codigo en multiples lenguajes (evaluado en code_heldout, cpp_code, rust_code, ts_sql_code).
- Soporte de tool calling y JSON estructurado (dominio json_toolcall evaluado con 94,62% de coincidencia top-1).
- Razonamiento matematico (dominio math_heldout con 93,26% de coincidencia top-1).
- Capacidades multilingues (dominios multilang_prose, wt2_test y zh_prose).
- Decodificacion especulativa opcional mediante drafter MTP DSpark de 3 capas (14,23B parametros, 3,84 GiB).
- Modo de pensamiento y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: el modelo acepta imagen y texto, y con 130,96 GiB de backbone puede residir en 24-32 GB de VRAM mas 128 GB de DDR5, permitiendo VQA y descripcion de imagenes sin depender de la nube.
- Generacion de codigo en produccion con tool calling: el dominio json_toolcall alcanza 94,62% de coincidencia top-1 frente al profesor nativo, adecuado para integrar el modelo en pipelines que requieran salida JSON estructurada y llamadas a funciones.
- Razonamiento matematico asistido en entornos de investigacion: con 93,26% de coincidencia top-1 en math_heldout, sirve para validacion de derivaciones y generacion de pasos intermedios en cuadernos tecnicos.
- Atencion al cliente multilingue: los dominios multilang_prose (84,50%) y zh_prose (79,81%) muestran degradacion controlada, suficiente para conversaciones multi-turno en varios idiomas con contexto gestionado por el runtime.
- Servidores de inferencia en Blackwell: con 2x96 GB de VRAM se alcanzan 85,7 tok/s en 40 capas totalmente en GPU, util para servir cargas interactivas con latencia de 11,66 ms/token.
- Prototipado de agentes con decodificacion especulativa: el drafter MTP DSpark de 3,84 GiB acelera la generacion en escenarios de razonamiento multi-paso donde la latencia por token es critica.
- Evaluacion comparativa de cuantizaciones: el modelo incluye 10 dominios de evaluacion ciega y OOD contra el profesor nativo, util para investigadores que estudien el impacto de QTIP a 1,93 bpw en modelos MoE de gran escala.

## Benchmarks y rendimiento

Resultados medidos contra logits del profesor nativo MXFP4/MXFP8 (sin solapamiento de 12-gramas con calibracion):

| Dominio | PPL profesor | PPL Stage 3A | KLD Stage 3A (dPPL%) | Top-1 Match |
|---|---:|---:|---:|---:|
| code_heldout | 1,4514 | 1,4630 | 0,03487 (+0,80%) | 97,00% |
| ts_sql_code | 1,3433 | 1,3580 | 0,04402 (+1,09%) | 96,90% |
| json_toolcall | 1,6679 | 1,7038 | 0,05060 (+2,15%) | 94,62% |
| cpp_code | 1,4578 | 1,5083 | 0,06723 (+3,46%) | 95,46% |
| rust_code | 1,9603 | 2,0228 | 0,07254 (+3,19%) | 93,84% |
| math_heldout | 1,4938 | 1,5926 | 0,10716 (+6,61%) | 93,26% |
| c4_val | 9,4653 | 10,2418 | 0,11987 (+8,20%) | 83,03% |
| multilang_prose | 3,8017 | 4,3672 | 0,18893 (+14,88%) | 84,50% |
| wt2_test | 2,5187 | 2,9452 | 0,19885 (+16,93%) | 86,94% |
| zh_prose | 3,2062 | 4,2463 | 0,40491 (+32,44%) | 79,81% |
| Media 4 dominios core | — | — | 0,11519 (-17,2% vs Phase 2) | 90,07% |
| Media 6 dominios OOD | — | — | 0,13804 (-12,5% vs Phase 2) | 89,25% |
| Media global 10 dominios | — | — | 0,12890 (-14,3% vs Phase 2) | 89,58% |

Rendimiento medido en Blackwell (RTX PRO 6000, sm_120a):

| Modo de despliegue | Latencia (B=1) | Throughput decode |
|---|---:|---:|
| 1L MoE (6x QTIP) + Shared MXFP8 GPU | 0,138 ms | no disponible |
| Engram Unpack fmt=5 (24 heads x 136 B) | 6,24 us | no disponible |
| 40L All-VRAM (2x96 GB Blackwell) | 11,66 ms/tok | 85,7 tok/s |
| 40L Hybrid (RTX 5090 32 GB + 128 GB DDR5 + NVMe Engram) | 24,75 ms/tok | 40,4 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 24-32 GB en modo hibrido (RTX 5090 32 GB + 128 GB DDR5 + NVMe Engram); 192 GB (2x96 GB) para 40 capas completamente en GPU.
- GPU recomendadas: Blackwell sm_120a (RTX PRO 6000, RTX 5090); el runtime soporta SASS para sm_75 a sm_120a.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con 128 GB de RAM del sistema y Engram en NVMe.
- Opciones de despliegue: runtime Weave universal (wv_runtime >= v1.5.28) mediante `wv-serve`, con offload QTIP en CPU AVX-512/AVX2 y Engram NVMe asincrono. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 11,66 ms/tok y 85,7 tok/s en 2x96 GB Blackwell; 24,75 ms/tok y 40,4 tok/s en modo hibrido RTX 5090 + DDR5 + NVMe. El unpack de Engram tarda 6,24 us por prefetch, oculto tras la capa anterior (6,5 KB/tok).
- Almacenamiento: el backbone neuronal completo ocupa 130,96 GiB; el Engram ocupa 97,28 GiB en NVMe; el drafter MTP opcional ocupa 3,84 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1.93bpw-Weave | 763,11B (MoE) | no disponible | 89,58% top-1 medio (10 dominios) | MIT | Hugging Face (Grawnch) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (profesor nativo) | 763,11B (MoE) | no disponible | Referencia (PPL nativo) | no disponible | Hugging Face (deepseek-ai) |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KLD medio de 0,12890 frente al profesor nativo, con caida especialmente marcada en zh_prose (+32,44% de dPPL y 79,81% de coincidencia top-1) y en wt2_test (+16,93%).
- El formato Weave WV-v7.0 requiere el runtime propietario wv_runtime >= v1.5.28; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- La cuantizacion QTIP a 1,9344 bpw en expertos enrutados puede degradar tareas de razonamiento profundo y generacion creativa no cubiertas por los 10 dominios evaluados.
- El Engram reside en NVMe y se sirve de forma asincrona; el rendimiento depende del ancho de banda y la latencia del SSD, y el modo hibrido consume 128 GB de RAM del sistema.
- La licencia MIT del modelo cuantizado no garantiza que el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 tenga la misma licencia; verificar los terminos del modelo base antes de uso comercial.
- No se dispone de informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto del modelo base en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente del runtime ni de los resultados reportados.
- El recuento de parametros no esta verificado por Hugging Face; el tamano del repo (456,6 GB) incluye pesos en multiples formatos y no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/DeepSeek-V4.1-Flash-1.93bpw-Weave
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Binarios del runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
