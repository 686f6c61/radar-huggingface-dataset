# 1bit-MONSTER/minicpm-o-2.6-vision-loom

## Resumen

MiniCPM-o-2.6 es un modelo multimodal de codigo abierto desarrollado por OpenBMB (Tsinghua University) que combina comprension de imagen, video y audio con generacion de texto. Con 7.600 millones de parametros, esta ficha corresponde a un empaquetado especifico realizado por 1bit-MONSTER para el ecosistema Loom de AMD (GPU integrada Radeon 8060S en Ryzen AI Max+ 395, arquitectura "Strix Halo"), partiendo del checkpoint GGUF oficial `OpenBMB/MiniCPM-o-2_6-gguf`.

El paquete selecciona la cuantizacion Q8_0 (8,10 GB) tras medir la fidelidad frente al modelo F16 de referencia con `llama-perplexity --kl-divergence` sobre wikitext-2-raw: Q8_0 alcanza un 98,19 % de coincidencia en el token top-1 frente al 94,78 % de Q6_K, el 91,69 % de Q4_K_M y el 85,86 % de Q3_K_M local. El autor fija un umbral del 95 % y descarta las cuantizaciones inferiores.

Es relevante ahora porque demuestra que un modelo multimodal de 7,6B puede servirse en una GPU integrada AMD con decodificacion de ~28 tok/s y prefill de ~1.950 tok/s, con ganancias de hasta el 110 % en prefill frente a llama.cpp ROCm en el mismo hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-o-2.6 de OpenBMB; transformer multimodal con vision y audio) |
| Parametros totales | 7.600 millones (segun nombre de archivo `Model-7.6B-*`) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la ficha; los benchmarks miden hasta 32k tokens |
| Tipos de cuantizacion | Q8_0 (paquete servido), F16, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (medidos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como `.loom` con `model.json` para `loom-serve`) |
| Tamano del paquete Q8_0 | 8,10 GB |
| Modelo base | OpenBMB/MiniCPM-o-2_6-gguf (commit `4659f577`) |
| Herramienta de empaquetado | hrx-loom 0.3.0, loom-skills, loom-fetch |
| Hardware de referencia | AMD Ryzen AI Max+ 395 (gfx1151, "Strix Halo"), Radeon 8060S |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni el proceso de entrenamiento en la model card proporcionada. La ficha solo documenta el empaquetado y las mediciones de fidelidad y rendimiento sobre el checkpoint GGUF de OpenBMB.

Lo que si se detalla es la metodologia de seleccion de cuantizacion: se comparan las logits de cada cuantizacion frente a las del F16 de referencia (`Model-7.6B-F16.gguf`, sha256 `d43cdc07...`, PPL 9,4906 ± 0,39289) usando `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de wikitext-2-raw. La tabla de fidelidad es:

| Archivo | Tamano | KLD medio vs F16 | Same top-1 |
|---|---|---|---|
| F16 (referencia) | 15,23 GB | 0,0000 | 100,00 % |
| Q8_0 (paquete) | 8,10 GB | 0,0011 | 98,19 ± 0,21 % |
| Q6_K | 6,25 GB | 0,0080 | 94,78 ± 0,35 % |
| Q5_K_M | 5,44 GB | 0,0115 | 93,92 ± 0,37 % |
| Q4_K_M | 4,68 GB | 0,0266 | 91,69 ± 0,43 % |
| Q3_K_M local | 3,80 GB | 0,0757 | 85,86 ± 0,55 % |

## Capacidades

- El modelo base MiniCPM-o-2.6 es multimodal (vision y audio segun el nombre del repositorio "vision-loom" y la nomenclatura "o" de omni de OpenBMB); las capacidades concretas no se detallan en la model card.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), lo que permite integracion directa en clientes existentes.
- Ejecucion local en GPU AMD integrada mediante `loom-serve`.
- No se documenta tool calling, function calling, modo thinking ni capacidades de agente en la informacion disponible.

## Casos de uso

- Inferencia local multimodal en portatiles con Ryzen AI Max+ 395: el paquete Q8_0 (8,10 GB) cabe en la memoria unificada de la APU y ofrece ~28 tok/s de decodificacion, suficiente para asistentes interactivos sin GPU dedicada.
- Procesamiento de documentos largos en local: el prefill de ~1.950 tok/s permite analizar prompts de 2k-8k tokens en pocos segundos, adecuado para resumen y extraccion sobre documentos extensos.
- Servicio multi-cliente en un solo equipo: con 4 streams paralelos el sistema alcanza 176,8 tok/s agregados en Loom, util para pequenos equipos o demos internas.
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un proveedor en la nube por el servidor local sin cambiar el codigo del cliente.
- Evaluacion de cuantizaciones para despliegue: la metodologia KLD vs F16 documentada sirve como referencia reproducible para elegir el equilibrio tamano/fidelidad en otros modelos GGUF.
- Desarrollo e investigacion de stacks de inferencia AMD: el paquete Loom con `completion_spin_ns` y `pool_backing=fixed` permite medir y comparar el rendimiento de Loom frente a llama.cpp ROCm en el mismo hardware.

## Benchmarks y rendimiento

Rendimiento medido en el paquete Q8_0 (2026-12-18, loom-benchmark `perf.py`, Ryzen AI Max+ 395):

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q8_0 (este paquete) | greedy, sin drafter | 28,31 | 27,34 | 1953,2 | 1954,8 |

Comparativa Loom vs llama.cpp ROCm **medida sobre el paquete Q4_K_M anterior** (no re-medida sobre Q8_0):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % roofline Loom |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,3 | 46,9 | +1 % | 52,2 | 90 % |
| Decode tok/s, contexto 2k | 36,8 | 44,1 | +20 % | 50,8 | 87 % |
| Decode tok/s, contexto 32k | 20,8 | 33,2 | +60 % | 36,7 | 90 % |
| Prefill tok/s, documento 1k | 1176,0 | 1925,9 | +64 % | 3305,3 | 58 % |
| Prefill tok/s, documento 2k | 1078,2 | 1923,4 | +78 % | 3256,0 | 59 % |
| Prefill tok/s, documento 8k | 963,0 | 1801,1 | +87 % | 2988,5 | 60 % |
| Prefill tok/s, documento 16k | 765,4 | 1607,1 | +110 % | 2693,4 | 60 % |
| Prefill tok/s, documento 32k | 558,0 | 1133,0 | +103 % | 2249,3 | 50 % |
| 4 streams, decode agregado tok/s | 141,0 | 176,8 | +25 % | 206,2 | 86 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 8,10 GB para el paquete Q8_0; 15,23 GB para F16; 4,68 GB para Q4_K_M.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada, Puppy 26.04.
- GPU dedicadas: no se documentan pruebas en NVIDIA/AMD dedicadas; el paquete esta orientado a Loom sobre AMD (amdgpu).
- Cabe en GPU de consumo: si, en APUs con memoria unificada suficiente (Strix Halo) y, por tamano, en GPUs consumer de 12-16 GB si se sirviera el GGUF con otro runtime (no verificado en esta ficha).
- Despliegue: `loom-fetch` + `loom-serve` con `hrx-loom 0.3.0`; opciones `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia/throughput: ~28 tok/s decode y ~1.950 tok/s prefill en Q8_0; en Q4_K_M, Loom alcanza 46,9 tok/s en prompt corto y 33,2 tok/s a 32k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-2.6 Q8_0 (Loom, esta ficha) | 7,6B | no disponible (medido hasta 32k) | 28,3 tok/s decode, 1953 tok/s prefill en Strix Halo | Apache 2.0 | Hugging Face (1bit-MONSTER) |
| MiniCPM-o-2.6 Q4_K_M (Loom, paquete anterior) | 7,6B | no disponible (medido hasta 32k) | 46,9 tok/s decode corto, 33,2 tok/s a 32k; same top-1 91,69 % | Apache 2.0 | Hugging Face |
| MiniCPM-o-2.6 F16 (referencia OpenBMB) | 7,6B | no disponible | no disponible | Apache 2.0 | Hugging Face (OpenBMB) |

No se dispone de datos de otros modelos comparables (p. ej. Qwen2-VL, Llama-3.2-Vision) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma; deben consultarse en la ficha del modelo base OpenBMB/MiniCPM-o-2_6.
- La cuantizacion Q8_0 degrada ligeramente la fidelidad (KLD 0,0011, 98,19 % same top-1); cuantizaciones inferiores a Q8_0 no cumplen el umbral del 95 % fijado por el autor.
- Las mediciones de rendimiento comparativas Loom vs llama.cpp se hicieron sobre el paquete Q4_K_M, no sobre el Q8_0 servido; los numeros de Q8_0 solo existen para Loom.
- Las cifras de rendimiento son de una unica sesion (mediana de 1), por lo que la variabilidad no esta caracterizada; el margen de ruido admitido es ±3 %.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad exacta de la comparativa.
- El paquete depende de `hrx-loom 0.3.0` y de un flujo de trabajo Loom especifico; no es un GGUF generico directamente usable en llama.cpp sin extraer el archivo.
- `completion_spin_ns=4294967295` activa espera activa en CPU mientras la GPU trabaja, lo que consume CPU de forma continua.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base OpenBMB.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/1bit-MONSTER/minicpm-o-2.6-vision-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-o-2_6-gguf
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
