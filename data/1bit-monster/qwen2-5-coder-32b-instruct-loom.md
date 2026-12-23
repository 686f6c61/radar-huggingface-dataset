# 1bit-MONSTER/qwen2.5-coder-32b-instruct-loom

## Resumen

`1bit-MONSTER/qwen2.5-coder-32b-instruct-loom` es un empaquetado en formato Loom (programas `.loom` y un `model.json`) del checkpoint GGUF `qwen2.5-coder-32b-instruct-q5_k_m.gguf` de Qwen2.5-Coder-32B-Instruct, publicado por el usuario 1bit-MONSTER. No es un modelo entrenado desde cero ni un fine-tuning nuevo: los pesos son los originales de Qwen, sin modificar, y el valor anadido esta en el empaquetado y en las mediciones de calidad y rendimiento que acompanan a la ficha.

El paquete esta generado con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y se sirve con `hrx-loom` 0.3.0 mediante `loom-serve`, exponiendo una API compatible con `/v1/chat/completions`. La seleccion de cuantizacion se justifica con una escalera de mediciones: Q5_K_M es la cuantizacion mas pequena que supera el umbral interno del 95 % de coincidencia en el token top-1 frente al GGUF FP16 de referencia (96,544 ± 0,286 % naive, error estandar agrupado por chunks de 0,276 % sobre 16 chunks).

Es relevante para desarrolladores que quieran ejecutar un modelo de codigo de 32B en hardware AMD integrado (APU Strix Halo) sin depender de CUDA, con datos reproducibles de fidelidad frente al modelo original y comparativas medidas contra llama.cpp ROCm en el mismo equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura de Qwen2.5-Coder-32B-Instruct; no se detalla en la informacion disponible) |
| Parametros totales | 32B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; las mediciones de rendimiento cubren hasta 32k tokens de contexto/prompt |
| Tipos de cuantizacion | GGUF; el paquete usa Q5_K_M. La escalera medida incluye FP16, Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M |
| Idiomas soportados | no disponibles en la ficha (heredados del modelo base Qwen2.5-Coder-32B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); tamano del fichero Q5_K_M: 23,26 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-32B-Instruct, un transformer decoder-only de 32B parametros afinado para instrucciones y generacion de codigo. Esta ficha no aporta detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion corresponde a la documentacion oficial de Qwen y no esta incluida aqui.

La innovacion tecnica de este paquete es de despliegue, no de entrenamiento. El autor ejecuta una escalera de cuantizaciones con `llama-perplexity --kl-divergence` (fork propio de llama.cpp en el commit `345dbad3c`, solo CPU con `-ngl 0 -t 4`, 16 ventanas de 512 tokens de `wikitext-2-raw`) y compara la distribucion de logits de cada cuantizacion contra el GGUF FP16 de referencia (9 shards, PPL 7,5431 ± 0,31495). El resultado se resume en la siguiente tabla:

| Fichero | Tamano | KLD medio vs F16 | Same top-1 token |
|---|---|---|---|
| FP16 (referencia, 9 shards) | 65,54 GB | 0,0000 | 100,00 % |
| Q8_0 | 34,82 GB | 0,0005 | 99,02 ± 0,15 % |
| Q6_K | 26,89 GB | 0,0031 | 97,18 ± 0,26 % |
| Q5_K_M (este paquete) | 23,26 GB | 0,0055 | 96,54 ± 0,29 % naive (EE agrupado 0,28 %) |
| Q4_K_M | 19,85 GB | 0,0135 | 94,12 ± 0,37 % (por debajo del umbral) |
| Q3_K_M | 15,94 GB | 0,0434 | 90,66 ± 0,46 % (por debajo del umbral) |

## Capacidades

- Generacion de texto y codigo en el marco del modelo base Qwen2.5-Coder-32B-Instruct.
- Razonamiento y matematicas: capacidades heredadas del modelo base; la ficha no las detalla ni las evalua.
- Servido como API HTTP compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`.
- Ejecucion en GPU AMD via `--device=amdgpu://` con espera activa de finalizacion (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).
- Multiples streams concurrentes: se han medido 4 streams con un agregado de 43,8 tok/s en decode (paquete Q4_K_M).
- Decodificacion especulativa: no disponible (marcada como `n/a` en las mediciones).
- Tool calling, function calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo con APU AMD: el paquete se sirve con `loom-serve` sobre un Ryzen AI Max+ 395 y expone una API compatible con OpenAI, de modo que cualquier cliente (IDE, CLI, scripts) puede consumirlo sin CUDA y con 23,26 GB de pesos Q5_K_M.
- Generacion de codigo en local para entornos con requisitos de privacidad: al ejecutarse en hardware propio con pesos Apache 2.0, permite autocompletado y generacion de funciones sin enviar codigo a servicios externos.
- Procesamiento de documentos largos: las mediciones de prefill cubren prompts de hasta 32k tokens (259,1 tok/s en Loom frente a 112,1 tok/s en llama.cpp ROCm), adecuado para analisis de repositorios o ficheros extensos en una sola peticion.
- Servicio multi-cliente de baja concurrencia: con 4 streams concurrentes y 43,8 tok/s agregados en decode, es viable para un equipo pequeno que comparta un unico nodo Strix Halo.
- Evaluacion y benchmarking de motores de inferencia: la escalera de KLD y las tablas de rendimiento permiten reproducir comparativas entre Loom y llama.cpp ROCm con el mismo GGUF, la misma maquina y los mismos prompts.
- Integracion en pipelines de chat internos: la API `/v1/chat/completions` con el identificador `Qwen/Qwen2.5-Coder-32B-Instruct` permite sustituir un endpoint remoto por uno local manteniendo el formato de peticion.
- Prototipado de agentes de codigo en hardware de consumo profesional: al caber en un APU con memoria unificada, sirve para validar flujos de generacion y revision de codigo antes de escalar a GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion y de rendimiento de inferencia.

Fidelidad frente al FP16 (instrumento: `llama-perplexity --kl-divergence`, 16 ventanas x 512 tokens de wikitext-2-raw):

| Cuantizacion | KLD medio vs F16 | Same top-1 |
|---|---|---|
| Q8_0 | 0,0005 | 99,02 ± 0,15 % |
| Q6_K | 0,0031 | 97,18 ± 0,26 % |
| Q5_K_M (paquete) | 0,0055 | 96,54 ± 0,29 % |
| Q4_K_M | 0,0135 | 94,12 ± 0,37 % |
| Q3_K_M | 0,0434 | 90,66 ± 0,46 % |

Rendimiento medido en el paquete Q5_K_M (2026-12-20, `loom-benchmark perf.py`, AMD Ryzen AI Max+ 395, gfx1151, hrx-loom 0.3.0, preset `chat`, greedy sin drafter):

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens) | 9,57 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 9,20 |
| Prefill tok/s (~1,1k) | 430,7 |
| Prefill tok/s (~2,2k) | 426,1 |

Comparativa Loom vs llama.cpp ROCm medida en el paquete anterior Q4_K_M (no re-medida en Q5_K_M):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 10,9 | 11,6 | +6 % | 11,7 | 99 % |
| Decode tok/s, contexto 2k | 8,6 | 11,0 | +28 % | 11,4 | 96 % |
| Decode tok/s, contexto 32k | 4,2 | 7,8 | +86 % | 8,2 | 95 % |
| Prefill tok/s, documento 1k | 268,4 | 421,0 | +57 % | 694,5 | 61 % |
| Prefill tok/s, documento 2k | 237,5 | 437,5 | +84 % | 687,4 | 64 % |
| Prefill tok/s, documento 8k | 217,6 | 379,7 | +74 % | 647,4 | 59 % |
| Prefill tok/s, documento 16k | 170,3 | 322,5 | +89 % | 600,8 | 54 % |
| Prefill tok/s, documento 32k | 112,1 | 259,1 | +131 % | 525,3 | 49 % |
| 4 streams, decode agregado tok/s | 35,6 | 43,8 | +23 % | 46,4 | 94 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

## Requisitos de hardware

- VRAM/memoria: el fichero Q5_K_M ocupa 23,26 GB, por lo que se necesita al menos esa cantidad de memoria accesible para el modelo, mas el overhead del pool de memoria (`--pool_backing=fixed` reserva el pool por adelantado). En hardware con memoria unificada, como el Ryzen AI Max+ 395, se comparte con el sistema.
- GPU objetivo: AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con ROCm; es la plataforma en la que se han realizado todas las mediciones.
- GPU consumer NVIDIA: no hay datos de ejecucion en CUDA en esta ficha; el paquete esta orientado a Loom sobre AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (API HTTP compatible con OpenAI). El GGUF subyacente es compatible con llama.cpp, pero las metricas publicadas para este paquete son de Loom.
- Nota de arranque: en hosts con memlock de 8 MiB, el autor recomienda lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` (sin root, IREE usa el proactor POSIX) o elevar `ulimit -l`.
- Latencia y throughput: 9,57 tok/s en decode y 430,7 tok/s en prefill (~1,1k) para Q5_K_M en el equipo de referencia; en Q4_K_M, Loom alcanza el 94-99 % del roofline en decode y el 49-64 % en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen2.5-Coder-32B-Instruct Q5_K_M, Loom) | 32B | no disponible (medido hasta 32k) | 96,54 % same top-1 vs FP16; 9,57 tok/s decode en Strix Halo | Apache 2.0 | Hugging Face, paquete Loom |
| Qwen/Qwen2.5-Coder-32B-Instruct-GGUF (upstream) | 32B | no disponible en esta ficha | Referencia FP16 (PPL 7,5431); Q4_K_M 94,12 % same top-1 | Apache 2.0 | Hugging Face |
| Mismo GGUF servido con llama.cpp ROCm | 32B | no disponible (medido hasta 32k) | 10,9 tok/s decode corto; 4,2 tok/s a 32k; 112,1 tok/s prefill 32k | Apache 2.0 | llama.cpp |
| Mismo GGUF servido con Loom en Q4_K_M (paquete anterior) | 32B | no disponible (medido hasta 32k) | 11,6 tok/s decode corto; 7,8 tok/s a 32k; 259,1 tok/s prefill 32k | Apache 2.0 | Paquete anterior del autor |

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son los de Qwen2.5-Coder-32B-Instruct sin modificar. Cualquier limitacion del modelo base (sesgos, alucinaciones, calidad en dominios fuera de codigo) aplica integramente.
- La ficha no documenta sesgos conocidos, tasas de alucinacion ni idiomas soportados; hay que consultar la model card de Qwen para esos datos.
- La cuantizacion Q5_K_M introduce una divergencia medible frente al FP16: KLD medio 0,0055 y 96,54 % de coincidencia top-1. Aunque supera el umbral del autor, no es equivalente bit a bit al modelo original.
- Las mediciones de rendimiento corresponden a un unico equipo (Ryzen AI Max+ 395) y, en el caso de la comparativa Loom vs llama.cpp, a una sola sesion (mediana de 1) y al paquete Q4_K_M, no al Q5_K_M de esta ficha.
- La comparativa con llama.cpp usa una build ROCm cuyo numero de version no se registro, lo que limita la reproducibilidad exacta.
- En hosts con memlock bajo (8 MiB) es necesario un arranque especial de `loom-serve` o elevar `ulimit -l`; de lo contrario puede fallar el inicio.
- La decodificacion especulativa no esta disponible en las mediciones (`n/a`).
- El ecosistema Loom (`hrx-loom`, `loom-skills`) es especifico del autor y de AMD; la portabilidad a otros entornos no esta documentada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; conviene revisar tambien la licencia del modelo base Qwen.

## Enlaces

- [Hugging Face: 1bit-MONSTER/qwen2.5-coder-32b-instruct-loom](https://huggingface.co/1bit-MONSTER/qwen2.5-coder-32b-instruct-loom)
- [Modelo base: Qwen/Qwen2.5-Coder-32B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct-GGUF)
- [Loom (ROCm/hrx-system)](https://github.com/ROCm/hrx-system)
- [loom-skills](https://github.com/loom-fun/loom-skills)
- [Sitio del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
