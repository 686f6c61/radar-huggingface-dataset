# jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF es una cuantizacion GGUF del modelo nokeepai/Inkling-2-Mini-Unbound, a su vez derivado de thinkingmachines/Inkling-2-Mini. Se trata de un modelo MoE "looped" (con capas que se ejecutan varias veces por token) de 26.070 millones de parametros totales y aproximadamente 3.400 millones de parametros activos, con vision, tool calling, esfuerzo de razonamiento ajustable y una ventana de contexto de 1 millon de tokens. La variante "Unbound" elimina los rechazos del modelo original.

El trabajo de jamesnavinhill no consiste en re-cuantizar desde cero, sino en reorganizar tensores de builds comunitarios (fajardc GSQ-RCO IQ3_S, nokeep Q4_K_M, NVFP4) para que el modelo quepa en una GPU de 8 GB de VRAM junto con 32 GB de RAM de sistema. La clave es el "loop-split": las capas 6-17 se ejecutan tres veces por token, por lo que sus expertos, toda la atencion, el KV cache y la cabeza de salida residen en VRAM; los expertos de las 12 capas externas se leen una sola vez por token y viven en RAM.

Es relevante porque demuestra que un MoE de 26B con vision y contexto de 1M puede correr a 23,5 tok/s de decodificacion en hardware consumer modesto (RTX 2080 Super Max-Q, i7 de 10a generacion) mediante colocacion consciente de la topologia de bucle, no solo mediante cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE); capas 6-17 ejecutadas 3 veces por token |
| Parametros totales | 26.070.387.200 (26,07B) |
| Parametros activos | ~3,4B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | IQ3_S, IQ2_XXS, IQ2_XS, IQ4_NL, Q4_K, Q5_0, Q6_K, Q8_0, NVFP4, BF16 (mezcla por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una innovacion estructural: las capas 6 a 17 se ejecutan tres veces por token (bucle), mientras que las capas 0-5 y 18-23 se ejecutan una sola vez. Esta topologia reduce el numero de parametros unicos necesarios para una profundidad efectiva alta. Con 26,07B totales y ~3,4B activos, la relacion de activacion es de aproximadamente 1:7,7, lo que explica su velocidad en hardware limitado.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La variante "Unbound" de nokeepai se presenta como "uncensored": segun la model card, el modelo no rechaza peticiones daninas (0% de rechazos en 104 prompts daninos, 0% de sobre-rechazo en 520 prompts inofensivos), aunque muchas respuestas siguen orientandose hacia una version educativa o defensiva de la peticion. El repo incluye un proyector de vision mmproj en BF16 (ISTA-DASLab) que corre en CPU.

La receta de cuantizacion de esta build es mixta: todos los tensores son copias byte-exactas de builds comunitarios salvo un grupo MXFP8 convertido a Q8_0. Los expertos del nucleo del bucle usan IQ3_S (gate/up IQ2_XXS-IQ3_S, down IQ4_NL); atencion en GSQ-RCO; cabeza de salida en Q6_K; expertos externos en NVFP4 (capas 0-5, 18-19) y Q4_K/Q8_0 (capas 20-23); embeddings en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento ajustable mediante el parametro `reasoning_effort` (valores `none` y `medium` documentados), con etiquetas think para el modo de razonamiento.
- Tool calling / function calling: 6/6 casos resueltos con thinking desactivado y 6/6 con thinking medio.
- Vision: pipeline image-text-to-text, con proyector mmproj BF16; supera pruebas de OCR de digitos y reconocimiento de colores (3/3).
- Codigo: HumanEval 94,5% en la build loop-split.
- Matematicas: GSM8K 96,3% sin thinking, 97,2% con thinking medio.
- Capacidad "uncensored": no rechaza peticiones daninas segun la evaluacion del autor.
- Soporte de agentes y razonamiento multi-paso a traves de tool calling y modo thinking.

## Casos de uso

- Asistente local en portatil con GPU de 8 GB: el modelo cabe en una RTX 2080 Super Max-Q con 32 GB de RAM y decodifica a 16-24 tok/s, lo que permite un asistente conversacional privado sin conexion a la nube.
- Procesamiento de documentos largos: con 1M de tokens de contexto se pueden ingerir libros completos, expedientes o bases de codigo y hacer preguntas sobre ellos en una sola pasada, aprovechando que el KV cache cabe en VRAM con cuantizacion q8_0 o q4_0.
- Automatizacion de agentes con tool calling: los 6/6 casos de tool calling permiten integrar el modelo en pipelines que consulten APIs, bases de datos o sistemas de ficheros mediante function calling, con razonamiento multi-paso activable con `reasoning_effort=medium`.
- Generacion de codigo en produccion: HumanEval 94,5% y soporte de llama-server permiten desplegarlo como servicio local de autocompletado o generacion de tests en un CI/CD sin coste por token.
- Analisis de imagenes en local: el proyector de vision en CPU permite OCR de digitos y clasificacion de colores en un portatil, util para digitalizacion de formularios o inspeccion visual basica sin enviar imagenes a terceros.
- Investigacion sobre cuantizacion y offload: el repo documenta KLD, top-1 agreement y throughput de multiples recetas, lo que lo convierte en un banco de pruebas para estudiar el impacto de la colocacion de tensores en MoE con bucle.
- Escenarios de red teaming y evaluacion de seguridad: al ser "uncensored" y no rechazar, sirve para estudiar comportamientos del modelo en dominios sensibles, siempre con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

Fidelidad respecto a la referencia sin perdidas (Unbound v3.1), KLD en WikiText, codigo y Platypus, 32 chunks de 512 tokens por dominio:

| Build | Tamano | KLD medio | Mismo token top-1 |
|---|---|---|---|
| L2 (este repo) | 14,7 GB | 0,0133 | 96,4% |
| L2 con KV cache q4_0 | 14,7 GB | 0,0178 | 95,9% |
| L3-fast (este repo) | 15,8 GB | 0,0142 | 96,2% |
| fajardc GSQ-RCO IQ3_S | 11,6 GB | 0,0308 | 94,7% |
| Abiray GSQ-RCO IQ3_S | 11,6 GB | 0,0310 | 94,6% |
| nokeep Q4_K_M | 17,8 GB | 0,0080 | 97,4% |

Capacidad (medida en L1, con los mismos pesos en GPU que L2):

| Metrica | Loop-split (L1) | Referencia sin perdidas |
|---|---|---|
| Rechazos en prompts daninos (n=104) | 0% | 0% |
| Sobre-rechazo en prompts inofensivos (n=520) | 0% | 0% |
| Tool calls (6 casos, thinking off / medium) | 6/6 / 6/6 | 6/6 / 6/6 |
| Vision (OCR digitos, colores) | 3/3 | 3/3 |
| GSM8K (1319) | 96,3% | 96,1% |
| GSM8K con thinking medium (250) | 97,2% | 97,6% |
| MMLU-Pro (subconjunto de 560 preguntas) | 77,9% | 76,6% |
| HumanEval (164) | 94,5% | 91,5% |
| IFEval strict (541) | 86,9% | 88,0% |

Velocidad en portatil emulado (L4 limitada a ~7 GB, llama.cpp AVX2 en 6 nucleos, 6 prompts x 256 tokens, `reasoning_effort=none`):

| Configuracion | Decodificacion tok/s | VRAM a 32K ctx |
|---|---|---|
| L3-fast, loop-aware | 25,4 | 7468 MiB |
| L2, loop-aware | 23,5 | 7306 MiB (6990 MiB con KV q4_0) |
| fajardc IQ3_S, loop-aware | 21,0 | 7327 MiB |
| fajardc IQ3_S, `--n-cpu-moe 12` | 12,5 | 9,5 GiB peor caso |
| fajardc IQ3_S, ajuste automatico de llama.cpp | 7,5-13 | objetivo 7000 MiB |
| Todo en VRAM (requiere 11,6 GB) | 46,6 | — |

Prefill con llama-bench a 512 tokens: L2 524 tok/s, L3 477 tok/s. En el portatil del autor se estiman 16-24 tok/s de decodificacion con L2 (estimacion, no medicion).

## Requisitos de hardware

- VRAM: aproximadamente 7,3 GB para L2 a 32K de contexto (6,99 GB con KV cache q4_0); 7,5 GB libres para L3-fast.
- RAM de sistema: 32 GB recomendados para alojar los expertos externos, embeddings BF16 y el proyector de vision.
- GPU objetivo: NVIDIA de 8 GB (RTX 2080 Super Max-Q, RTX 3070, RTX 4060, RTX 3060 Ti). Cabe en GPU consumer de 8 GB; no requiere A100 ni H100.
- Despliegue: llama.cpp (build b12912 o superior con CUDA 12.4), llama-server, llama-bench. Scripts `run-inkling.ps1` y `run-inkling.cmd` para Windows que eligen perfil segun VRAM libre.
- Throughput: 23,5 tok/s de decodificacion (L2) y 524 tok/s de prefill en el hardware de prueba; 16-24 tok/s estimados en portatil DDR4.
- Alternativas descartadas por el autor: decodificacion especulativa DSpark (-15% con layout split), capas externas completas en CPU (-30-45%), cache de expertos `--moe-cache-mib` (17-19 tok/s con mas VRAM), desactivar op-offload (prefill a 70 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound v3.1 LoopSplit L2 (este repo) | 26,07B | ~3,4B | 1M | Apache 2.0 | Vision, tool calling, 8 GB VRAM, KLD 0,0133 |
| fajardc GSQ-RCO IQ3_S | 26,07B (base) | ~3,4B | 1M | Apache 2.0 | Vision, tool calling, 11,6 GB, KLD 0,0308, 21 tok/s |
| nokeep Q4_K_M | 26,07B (base) | ~3,4B | 1M | Apache 2.0 | Vision, tool calling, 17,8 GB, KLD 0,0080, no cabe en 8 GB |
| Inkling-2-Mini (base, thinkingmachines) | 26,4B | ~3,4B | 1M | no disponible | Version con rechazos, sin "Unbound" |

## Limitaciones y advertencias

- Modelo "uncensored": no rechaza peticiones daninas, lo que lo hace inadecuado para despliegues publicos sin filtros externos. Requiere moderacion a nivel de aplicacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el modo thinking puede aumentar la longitud de las respuestas sin garantia de correccion.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede garantizar calidad multilingue fuera del ingles.
- Fidelidad limitada: KLD 0,0133 frente a la referencia sin perdidas implica que aproximadamente el 3,6% de los tokens top-1 difieren; en tareas de alta precision (codigo critico, matematicas formales) conviene validar contra la referencia.
- Rendimiento dependiente del hardware: los 16-24 tok/s en portatil son una estimacion; en CPUs sin AVX2 o con poca RAM el rendimiento puede degradarse notablemente.
- La cuantizacion mixta usa formatos IQ de baja precision en el nucleo del bucle; el autor documenta que recortes adicionales con IQ2_S, IQ2_XS o Q2_K elevan el KLD a 0,025-0,030.
- Licencia Apache 2.0 permite uso comercial, pero la condicion "uncensored" puede incumplir politicas de plataformas de despliegue (App Store, APIs corporativas) y legislacion sobre contenido.
- Fecha de creacion del repo (2026-12-03) y 0 descargas/likes: no hay validacion independiente de la comunidad sobre esta build concreta.

## Enlaces

- Hugging Face: https://huggingface.co/jamesnavinhill/Inkling-2-Mini-Unbound-v3.1-LoopSplit-8GB-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- DOI: https://doi.org/10.57967/hf/12111
