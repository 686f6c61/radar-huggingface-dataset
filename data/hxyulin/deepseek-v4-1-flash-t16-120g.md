# hxyulin/DeepSeek-V4.1-Flash-T16-120G

## Resumen

DeepSeek-V4.1-Flash-T16-120G es una cuantizacion data-free del modelo DeepSeek-V4.1-Flash-1017 (748.000 millones de parametros totales, 40 capas, 384 expertos enrutados por capa con top-6), publicada por el usuario hxyulin. El checkpoint ocupa 120,77 GiB repartidos en 46 shards e incluye un drafter MTP integrado de 3,11 GiB. La cuantizacion se ha realizado con las herramientas Laminar y Siphon Engine del mismo autor, y emplea un esquema Trellis T16 de 10 bits en espacio rotado por Hadamard que decodifica a int8 exacto en hardware.

El objetivo declarado es habilitar la inferencia de un modelo MoE de 748B en un solo GPU de consumo (RTX 5090 de 32 GB combinada con 128 GB de DDR5), en Apple Silicon con memoria unificada y en servidores de una sola GPU de 96-141 GB. La cuantizacion alcanza 1,704 bpw en los expertos MoE con una perdida de perplejidad de +0,2001 frente a la referencia NVFP4 de 301 GiB, y mantiene un 88,85% de Top-1 en la evaluacion OOD de 512 tokens.

Es relevante porque demuestra que un MoE de casi 750B puede servirse en hardware de consumo con decodificacion especulativa integrada (DSpark MTP) y una cache KV NVFP4 de 2,33 KiB por token, que permite ventanas de 1M de tokens en 2,33 GiB de VRAM. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados por capa, top-6) |
| Parametros totales | 748B (modelo base DeepSeek-V4.1-Flash-1017) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens segun la model card (cache KV NVFP4 de 2,33 KiB/token) |
| Tipos de cuantizacion | Trellis T16 10-bit (1,704 bpw en expertos MoE), int8 para lm-head, NVFP4 para cache KV, T16-K3 para el drafter MTP |
| Idiomas soportados | no disponible (la evaluacion incluye chino e ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (46 shards, 129,7 GB en repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados por capa y top-6 activos, con 748B de parametros totales. La cuantizacion de hxyulin aplica un esquema Trellis T16 de 10 bits (S = 10, 1.024 estados, multiplicador canonico MUL = 0x9597) en espacio rotado por Hadamard H_256, con una escala f16 por cada 256 pesos (group_shift = 8). La decodificacion se hace en tiempo real a int8 con signo mediante multiplicacion de 16 bits y promedio de bytes por hardware: `__vavgu4` + `__dp4a` en CUDA, `vpavgb` + `vpdpbusd` en x86 AVX-512 VNNI, `vrhaddq_u8` + `vdotq_s32` en ARM NEON y LUT half4 en Apple Metal. No se usa LUT en disco (0 B).

La cuantizacion es 100% data-free, sin calibracion: el autor afirma que supera a metodos calibrados como Hessian/LDLQ y post-SwiGLU scale-distilled en texto OOD estrictamente disjunto. Se aplica una correccion analitica de ganancia de salida que preserva la varianza, con coste 0,00 bpw, que reescala cada proyeccion cuantizada por g = sqrt(||W||_F^2 / <Q, W>), restaurando la varianza de salida por capa y reduciendo el delta PPL de 40 capas en un 74,7% frente al redondeo bruto. El drafter MTP integrado DSpark T16-K3 ocupa 3,11 GiB y se usa para decodificacion especulativa adaptativa. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en dominios de codigo, matematicas, prosa, JSON y chino, segun la evaluacion de 6 dominios.
- Razonamiento y resolucion de problemas: la suite de 12 tareas multi-dominio (matematicas, logica/CRT, codigo Python y Rust ejecutable, JSON estricto, QA en chino y ciencias de la computacion) pasa 12/12.
- Generacion de codigo ejecutable en Python y Rust.
- Tool calling y extraccion en JSON estricto (verificado en la suite de 12 tareas).
- Decodificacion especulativa integrada mediante drafter DSpark MTP, con tasas de aceptacion del 76% al 97% segun carga.
- Capacidades multilingues: la evaluacion incluye chino e ingles; no se especifica la lista completa de idiomas.
- Cache KV NVFP4 que permite contexto de 128K en 0,29 GiB y 1M en 2,33 GiB de VRAM.
- No se mencionan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Servicio de un MoE de 748B en un PC de consumo: con una RTX 5090 de 32 GB y 128 GB de DDR5, el modelo se sirve en modo hibrido con cache LRU de expertos en GPU (17,72 GiB con drafter) y expertos en DDR5 via mmap zero-copy; la carga en frio es de ~4,2 s. Es adecuado cuando no hay presupuesto para H200 o A100 de 80 GB.
- Generacion de codigo en produccion: el modelo genera codigo Rust y Python ejecutable y soporta tool calling; con decodificacion especulativa DSpark alcanza 41,5 tok/s en codigo y 54,4 tok/s en tareas de refactorizacion sobre RTX 5090 + DDR5, lo que permite integrarlo en pipelines de asistencia de codigo.
- Extraccion estructurada y generacion de JSON: con 50,0 tok/s en JSON estructurado (OpenAPI 3.1) y 94% de aceptacion especulativa, es adecuado para pipelines de extraccion de datos y generacion de esquemas.
- Atencion al cliente automatizada con contexto largo: la cache KV NVFP4 de 2,33 KiB/token permite conversaciones multi-turno de hasta 1M de tokens en 2,33 GiB de VRAM, util para historiales extensos.
- Despliegue en Apple Silicon: en un Mac con 128 GiB de memoria unificada (M5 Max, 508,7 GB/s) el modelo corre en Metal 4 con el tier t16-102g-mac (104,41 GiB, 1,448 bpw), pensado para Macs de 128 GiB sin ajustes de sysctl.
- Servidores de una GPU de 96-141 GB: en RTX PRO 6000 o H200 se usa el tier t16-92g-pro (94,92 GiB, 1,298 bpw) con Engram en NVMe, para entornos donde se prioriza calidad sobre velocidad.
- Razonamiento cientifico: en GPQA Diamond (25 preguntas de ciencias de nivel doctorado, max 1.536 tokens por pregunta) obtiene 8/10 (80%) en las preguntas que completan la derivacion dentro del presupuesto.

## Benchmarks y rendimiento

Evaluacion end-to-end de 40 capas contra la referencia NVFP4 (301,0 GiB) en corpus OOD disjuntos, 512 tokens:

| Variante | Disco total (GiB) | MoE bpw | PPL OOD 512 tok | Delta PPL | KL media | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 referencia | 301,00 | 4,500 | 2,7990 | +0,0000 | 0,0000 | 100,00% | 100,00% |
| t16-225gib-asym | 220,60 | 3,160 | 2,9246 | +0,1256 | 0,0503 | 94,5% | 99,8% |
| t16-167g-knapsack | 166,80 | 2,340 | 2,8602 | +0,0612 | 0,0980 | 91,4% | 99,2% |
| t16-137g-knapsack | 137,00 | 1,900 | 3,0548 | +0,2558 | 0,1242 | 91,4% | 99,4% |
| t16-120g (este repo) | 120,77 | 1,704 | 2,9991 | +0,2001 | 0,1628 | 88,85% | 98,24% |
| t16-102g-mac | 104,41 | 1,448 | 3,2567 | +0,4577 | 0,2429 | 86,1% | 96,7% |
| t16-92g-pro | 94,92 | 1,298 | 3,4203 | +0,6213 | 0,3424 | 85,3% | 96,7% |

Evaluacion de 2.048 tokens en 6 dominios (codigo, matematicas, sistemas, prosa, JSON, chino):

| Modelo | Disco total (GiB) | PPL | Delta PPL | KL media | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 referencia | 301,00 | 27,8310 | +0,0000 | 0,0000 | 100,00% | 100,00% |
| T16-120G empaquetado | 120,77 | 31,5225 | +3,6916 | 0,2267 | 74,74% | 97,17% |

Rendimiento en vivo con Siphon Engine sobre 1x RTX 5090 (32 GB) + Ryzen 9 9950X3D (128 GB DDR5):

| Carga | Prefill (tok/s) | Sin spec | DSpark adaptativo | DSpark+lookup |
|---|---:|---:|---:|---:|
| Prosa | 68,0 | 32,3-33,6 tok/s | 31,7 tok/s (76% acc) | 32,7 tok/s |
| Codigo (Rust) | 66,3 | 30,9-32,5 tok/s | 41,5 tok/s (91% acc) | 39,2 tok/s |
| JSON estructurado | 63,4 | 35,7 tok/s | 50,0 tok/s (4,38 tok/rnd, 94% acc) | 45,7 tok/s |
| Refactorizacion | 85,0-93,1 | 39,7 tok/s | 54,4 tok/s (4,54 tok/rnd, 97% acc) | 50,4-51,9 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 120,77 GiB en disco; en la configuracion RTX 5090 (32 GB) + DDR5, el cache de expertos en GPU usa 17,72 GiB con el drafter DSpark integrado (42-69 de 384 slots por capa) y 20,82 GiB sin drafter (49-81 slots por capa).
- GPU recomendadas: RTX 5090 de 32 GB (modo hibrido con DDR5), RTX PRO 6000 de 96 GB y H200 de 141 GB (tiers t16-92g-pro y superiores).
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con 128 GB de DDR5, y en Apple Silicon de 128 GiB de memoria unificada (M5 Max, M3-M5 Ultra).
- Opciones de despliegue: Siphon Engine (motor propio del autor, con cache LRU hibrida VRAM-DDR5, CUDA Graphs, atencion NVFP4 split-KV de 4 warps y DSpark adaptativo); el checkpoint esta en safetensors y la libreria indicada es trellis. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frio de ~4,2 s (107,84 GiB de expertos T16 en mmap zero-copy en page cache de DDR5); throughput de 30,9 a 35,7 tok/s sin especulacion y de 31,7 a 54,4 tok/s con DSpark, segun carga; prefill de 63,4 a 93,1 tok/s.
- Cache KV: NVFP4 nativo de 2,33 KiB/token en las 40 capas; 128K de contexto ocupan 0,29 GiB y 1M ocupa 2,33 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PPL OOD 512 tok) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-T16-120G (este) | 748B MoE, 1,704 bpw | hasta 1M (cache NVFP4) | 2,9991 (+0,2001 vs NVFP4) | MIT | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash NVFP4 (referencia) | 748B MoE, 4,500 bpw | no disponible | 2,7990 (referencia) | no disponible | checkpoint de 301 GiB |
| t16-137g-knapsack (mismo autor) | 748B MoE, 1,900 bpw | no disponible | 3,0548 (+0,2558) | MIT | tier de calidad para 32G+128G |
| t16-102g-mac (mismo autor) | 748B MoE, 1,448 bpw | no disponible | 3,2567 (+0,4577) | MIT | para Mac de 128 GiB |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,704 bpw introduce una perdida medible: +0,2001 de PPL en 512 tokens y +3,6916 en 2.048 tokens, con Top-1 del 74,74% en la evaluacion de 6 dominios a 2.048 tokens. No es equivalente al modelo base en fidelidad.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado el 22 de diciembre de 2026; no hay validacion independiente de la comunidad.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El motor de despliegue recomendado (Siphon Engine) y la libreria (Laminar) son herramientas del mismo autor del checkpoint; no se documenta compatibilidad con vLLM, llama.cpp u otros runners.
- En GPQA Diamond solo completa 11 de 25 preguntas dentro del presupuesto de 1.536 tokens por pregunta; el 80% corresponde a las 10 preguntas que completan la derivacion.
- No se especifican los idiomas soportados ni sesgos conocidos del modelo base en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1017 y no se detallan en la informacion disponible las condiciones de la licencia del base model.
- El rendimiento en RTX 5090 depende de 128 GB de DDR5 y del page cache del sistema; el throughput de 30-54 tok/s es especifico de esa configuracion.
- No se documentan capacidades de vision, audio ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/hxyulin/DeepSeek-V4.1-Flash-T16-120G
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017 (referenciado en la model card, sin URL directa en la informacion disponible)
- Laminar: https://github.com/hxyulin/laminar
- Siphon Engine: https://github.com/hxyulin/siphon-engine
