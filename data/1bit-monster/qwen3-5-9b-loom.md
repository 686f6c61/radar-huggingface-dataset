# 1bit-MONSTER/qwen3.5-9b-loom

## Resumen

`1bit-MONSTER/qwen3.5-9b-loom` es un paquete de despliegue para el runtime Loom (ecosistema HRX/ROCm) que empaqueta el checkpoint GGUF no modificado `Qwen3.5-9B-Q5_K_M.gguf` de `unsloth/Qwen3.5-9B-GGUF`, un modelo multimodal de 9.000 millones de parametros de la familia Qwen3.5 con soporte de vision (pipeline `image-text-to-text`). No se trata de un modelo nuevo ni de un fine-tuning: es una distribucion optimizada del checkpoint original con programas `.loom` y una tarjeta `model.json` generados mediante el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

Su relevancia radica en dos aportaciones concretas: por un lado, una seleccion de cuantizacion justificada con datos (Q5_K_M es el quant mas pequeno que supera el umbral interno del 95 % de coincidencia top-1 frente a BF16, con un 95,578 % medido en una ejecucion de 80 chunks y KLD medio de 0,0115); por otro, un motor de inferencia con decodificacion especulativa (DFlash, profundidad 3) que, segun las mediciones del autor, alcanza 49,88 tok/s de decodificacion frente a 34,48 tok/s sin draft, y mejoras del 44-61 % en decodificacion frente a llama.cpp ROCm en el paquete 4-bit anterior.

El interes practico es acotado pero claro: desarrolladores que quieran ejecutar Qwen3.5-9B con vision sobre hardware AMD integrado de memoria unificada (Strix Halo) con un runtime especifico, en lugar de las rutas habituales (llama.cpp, Ollama, vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); arquitectura interna exacta no disponible |
| Parametros totales | 9B (segun el nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las mediciones de rendimiento llegan a 32k tokens de contexto) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M (paquete principal), UD-Q4_K_XL, Q3_K_M; referencia BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B en su variante multimodal (image-text-to-text), distribuido por Unsloth en GGUF. La model card de este paquete no detalla la arquitectura interna (atencion, capas, tipo de vision encoder), los datos de entrenamiento ni si hubo fases de RLHF o DPO; toda esa informacion corresponde al modelo base y no esta disponible en la informacion proporcionada.

Lo que si documenta el paquete es el proceso de cuantizacion y validacion: se midio una escalera de cuantizaciones contra los logits de referencia de `Qwen3.5-9B-BF16.gguf` (PPL 9,1043 ± 0,37701) usando `llama-perplexity --kl-divergence` de un fork de llama.cpp, en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de wikitext-2-raw. La regla de seleccion fue escoger el quant mas pequeno que superase el 95 % de coincidencia top-1; Q5_K_M lo consigue (95,81 % en la escalera de 16 chunks; 95,578 % en la ejecucion de asentamiento de 80 chunks, con error estandar agrupado por chunk de 0,157 %), mientras que UD-Q4_K_XL se queda en 94,90 % y Q3_K_M en 88,87 %.

La innovacion tecnica del paquete es la integracion con Loom: decodificacion especulativa DFlash con profundidad 3, espera activa de completaciones en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete se sirve con `loom-serve` mediante una API compatible con `/v1/chat/completions`.

## Capacidades

- Generacion de texto y razonamiento conversacional en formato chat (plantilla de chat con parametro `enable_thinking` para activar o desactivar el modo de razonamiento; las etiquetas think se gestionan via `chat_template_kwargs`).
- Entrada de imagen y texto (pipeline `image-text-to-text`), es decir, comprension visual multimodal.
- Decodificacion especulativa con drafter DFlash (el tag `base_model:drafter` apunta a `unsloth/Qwen3.5-9B-GGUF`).
- Servicio HTTP compatible con el esquema OpenAI chat completions, con soporte de streaming y multiples streams concurrentes (medido con 4 streams).
- Capacidades de tool calling, agentes y multi-step reasoning: no disponibles en la informacion proporcionada (no se documentan en la model card).
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades de audio: no disponibles.

## Casos de uso

- Servidor local de chat multimodal en un equipo con AMD Ryzen AI Max+ 395: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"`, se descarga con `loom-fetch` y se sirve con `loom-serve`, exponiendo un endpoint compatible con OpenAI al que se puede apuntar cualquier cliente de chat.
- Analisis de imagenes y documentos con texto en un flujo de escritorio o laboratorio: al ser un modelo image-text-to-text de 9B en Q5_K_M (6,58 GB), cabe en la memoria unificada de un Strix Halo y permite describir, resumir o extraer informacion de imagenes sin depender de la nube.
- Procesamiento de documentos largos (hasta 32k tokens, segun las mediciones de prefill): el rendimiento medido de prefill se mantiene entre 1.309 y 1.569 tok/s con prompts de 1k a 32k, adecuado para resumir o consultar documentos extensos en local.
- Atencion al cliente o asistentes conversacionales autoalojados: el modelo responde en formato chat con modo de razonamiento opcional, y el servidor admite 4 streams concurrentes con 134,9 tok/s agregados (medido en el paquete 4-bit anterior), suficiente para un equipo pequeno.
- Evaluacion de cuantizaciones y reproducibilidad de inferencia: el paquete incluye hashes SHA-256 de cada GGUF, KLD y coincidencia top-1 frente a BF16, lo que permite a un equipo de investigacion auditar el impacto de la cuantizacion antes de desplegar.
- Benchmarking de runtimes de inferencia en hardware AMD: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, las mismas prompts y la misma maquina.
- Prototipado de aplicaciones con decodificacion especulativa: el modo drafted (DFlash, profundidad 3) eleva la decodificacion de 34,48 a 49,88 tok/s en prompts cortos, util para iterar rapido en demos interactivas.

## Benchmarks y rendimiento

Calidad de cuantizacion frente a BF16 (wikitext-2-raw, 16 ventanas de 512 tokens, `llama-perplexity --kl-divergence`):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| Qwen3.5-9B-BF16.gguf (referencia) | 17,92 GB | 0,0000 | 100,00 % |
| Qwen3.5-9B-Q8_0.gguf | 9,53 GB | 0,0014 | 98,68 ± 0,18 % |
| Qwen3.5-9B-Q6_K.gguf | 7,46 GB | 0,0077 | 96,52 ± 0,29 % |
| Qwen3.5-9B-Q5_K_M.gguf (este paquete) | 6,58 GB | 0,0126 (0,0115 en la ejecucion de 80 chunks) | 95,81 ± 0,31 % (16 chunks); 95,578 ± 0,144 % naive (80 chunks) |
| Qwen3.5-9B-UD-Q4_K_XL.gguf | 5,97 GB | 0,0160 | 94,90 ± 0,34 % |
| Qwen3.5-9B-Q3_K_M.gguf | 4,67 GB | 0,0737 | 88,87 ± 0,49 % |

Rendimiento del paquete Q5_K_M en Loom (loom-benchmark `perf.py`, Ryzen AI Max+ 395 gfx1151, 2026-12-16):

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q5_K_M (este paquete) | drafted (DFlash, profundidad 3) | 49,88 | 47,26 | 1546,6 | 1569,1 |
| Q5_K_M (este paquete) | undrafted | 34,48 | 29,90 | 1608,2 | 1565,1 |
| UD-Q4_K_XL (paquete anterior) | drafted | 55,91 | 49,86 | 1503,1 | 1544,1 |
| UD-Q4_K_XL (paquete anterior) | undrafted | 34,85 | 34,68 | 1399,7 | 1370,1 |

Comparativa Loom frente a llama.cpp ROCm, medida en el paquete 4-bit anterior (no re-medida en Q5_K_M):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 36,1 | 58,3 | +61 % |
| Decode tok/s, contexto 2k | 34,2 | 53,2 | +56 % |
| Decode tok/s, contexto 32k | 29,9 | 43,2 | +44 % |
| Prefill tok/s, documento 1k | 998,3 | 1494,5 | +50 % |
| Prefill tok/s, documento 2k | 1020,2 | 1490,7 | +46 % |
| Prefill tok/s, documento 8k | 989,6 | 1516,5 | +53 % |
| Prefill tok/s, documento 16k | 906,0 | 1458,7 | +61 % |
| Prefill tok/s, documento 32k | 811,5 | 1309,5 | +61 % |
| 4 streams, decode agregado tok/s | 111,3 | 134,9 | +21 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero Q5_K_M ocupa 6,58 GB; el BF16 de referencia ocupa 17,92 GB. En un sistema de memoria unificada como el Ryzen AI Max+ 395, el modelo cabe holgadamente en el pool de memoria.
- GPU recomendadas: las mediciones se realizaron en un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con el runtime Loom sobre ROCm. No hay datos de otros aceleradores en la informacion proporcionada.
- GPU de consumo: no hay datos sobre compatibilidad con GeForce RTX 4090 u otras GPU de consumo; el paquete esta orientado a AMD/ROCm.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`loom-fetch` + `loom-serve`) con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. El GGUF subyacente es compatible con llama.cpp (el autor lo usa como referencia), pero no se documentan otras rutas de despliegue.
- Latencia y throughput: 49,88 tok/s de decodificacion con drafting y 34,48 tok/s sin drafting en prompts cortos; 47,26 tok/s con drafting tras un prompt de ~2k; prefill de 1.546-1.569 tok/s con prompts de 1k-2k. En el paquete 4-bit anterior, 134,9 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3.5-9b-loom` (Q5_K_M) | 9B | No disponible (medido hasta 32k) | 95,578 % top-1 vs BF16; 49,88 tok/s drafted en Strix Halo | Apache 2.0 | Hugging Face (195 descargas) |
| `unsloth/Qwen3.5-9B-GGUF` (modelo base) | 9B | No disponible | Referencia BF16 con PPL 9,1043; incluye Q8_0, Q6_K, Q4_K_XL, Q3_K_M | Apache 2.0 | Hugging Face |
| Paquete Loom 4-bit anterior (UD-Q4_K_XL) | 9B | No disponible | 94,90 % top-1 (por debajo del umbral del autor); 55,91 tok/s drafted | Apache 2.0 | Sustituido por este paquete |

No se dispone de datos para comparar con otras familias de modelos de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: es una distribucion de despliegue. Cualquier limitacion del Qwen3.5-9B original (sesgos, alucinaciones, idiomas, contexto) aplica igualmente aqui.
- La cuantizacion Q5_K_M introduce una perdida medible frente a BF16: KLD medio de 0,0115-0,0126 y un 4,4 % de tokens con top-1 distinto. Para tareas sensibles a la precision puede ser preferible Q6_K o Q8_0.
- El umbral de calidad del 95 % es una regla interna del autor, no un estandar aceptado; la comparacion se hizo con wikitext-2-raw en CPU, no con benchmarks de tareas.
- El rendimiento documentado corresponde exclusivamente a un AMD Ryzen AI Max+ 395 con Loom 0.3.0; no hay datos para otras GPU ni para otros runtimes.
- La comparativa Loom vs llama.cpp (margenes del +44 % al +61 %) se midio en el paquete 4-bit anterior y no se ha re-medido en Q5_K_M; ademas, la metodologia indica medianas de 1 sesion, lo que limita la robustez estadistica.
- La fila de "speculative decoding, drafted tokens accepted" aparece como no disponible en la tabla comparativa.
- El ecosistema Loom (hrx-loom, loom-skills, loom-fun) es un proyecto joven y poco extendido; la dependencia de un runtime especifico es un riesgo operativo.
- No se documentan idiomas soportados ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B.
- El modelo tiene 195 descargas y 0 likes: no hay evidencia de comunidad ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-9b-loom
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
