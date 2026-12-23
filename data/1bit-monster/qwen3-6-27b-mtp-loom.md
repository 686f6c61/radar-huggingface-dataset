# 1bit-MONSTER/qwen3.6-27b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.6-27b-mtp-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) para el checkpoint GGUF `Qwen3.6-27B-Q5_K_M.gguf` del repositorio `unsloth/Qwen3.6-27B-MTP-GGUF`. Lo publica el usuario 1bit-MONSTER y no contiene pesos nuevos: empaqueta un GGUF cuantizado a Q5_K_M (19,83 GB) para ejecutarse con el runtime `loom-serve` sobre hardware AMD, específicamente en un Ryzen AI Max+ 395 «Strix Halo» (gfx1151).

El interés del paquete es doble. Por un lado, documenta una escalera de cuantizaciones medida con `llama-perplexity --kl-divergence` frente al BF16 de referencia, con la que justifica la elección de Q5_K_M como el punto de equilibrio más pequeño que supera el 95 % de coincidencia en top-1. Por otro, incluye decodificación especulativa DFlash (profundidad 3) que, según las mediciones del autor, casi duplica el throughput de decodificación respecto al modo sin drafting (22,61 frente a 11,57 tok/s).

El modelo subyacente es Qwen3.6-27B en su variante MTP (multi-token prediction), con licencia Apache 2.0. La ficha del paquete no aporta datos propios sobre el entrenamiento del modelo base, por lo que las secciones de arquitectura y capacidades se limitan a lo que se puede inferir de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MTP (multi-token prediction), segun el nombre del checkpoint base; detalles no disponibles |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones del paquete cubren hasta 32k tokens de prompt) |
| Tipos de cuantizacion | Q5_K_M (paquete principal, 19,83 GB); en la escalera medida: BF16, Q8_0, Q6_K, Q5_K_M, UD-Q4_K_XL, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.6-27B-Q5_K_M.gguf) empaquetado como paquete Loom (.loom + model.json) |
| Tamano del paquete | 19,83 GB (Q5_K_M) |
| Referencia BF16 | 54,66 GB en 2 shards |
| Runtime objetivo | loom-serve (hrx-loom 0.3.0), AMD gfx1151 |
| Decodificacion especulativa | DFlash, profundidad 3 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. El nombre del checkpoint (`Qwen3.6-27B-MTP`) indica que se trata de una variante con prediccion multi-token (MTP), una tecnica que entrena cabezas adicionales para predecir varios tokens por paso y que habilita decodificacion especulativa. El paquete no modifica los pesos: es un envoltorio de despliegue generado con el flujo `loom-skills` sobre el GGUF sin modificar de `unsloth/Qwen3.6-27B-MTP-GGUF`.

El elemento tecnico diferencial del paquete es la escalera de cuantizaciones. El autor mide la divergencia KL media frente al BF16 de referencia sobre 16 ventanas de 512 tokens de `wikitext-2-raw`, con `llama-perplexity --kl-divergence` en CPU (`-ngl 0 -t 4`) y un fork propio de llama.cpp en el commit `345dbad3c`. La regla de seleccion es escoger la cuantizacion mas pequena que supere el 95 % de coincidencia en top-1 con un margen de al menos un error estandar. Con esa regla, Q5_K_M (96,62 ± 0,28 %) desplaza a UD-Q4_K_XL (95,03 ± 0,34 %), que queda dentro del margen de error.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable por peticion con `chat_template_kwargs.enable_thinking` (desactivado en el ejemplo de la model card).
- Decodificacion especulativa con DFlash a profundidad 3, que acelera la generacion en el runtime Loom.
- Procesamiento de prompts largos: las mediciones cubren prefill de documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Servicio concurrente: se reportan mediciones con 4 streams agregados.
- Capacidades de codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta generado y medido especificamente para un Ryzen AI Max+ 395 (gfx1151), de modo que un desarrollador con ese hardware puede ejecutar un modelo de 27B en Q5_K_M con `loom-fetch` y `loom-serve` sin compilar ni ajustar nada.
- Servidor de chat compatible con OpenAI en local: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat) contra el modelo en la propia maquina, con el modo de pensamiento desactivable por peticion para reducir latencia.
- Procesamiento de documentos largos: con velocidades de prefill de 526-539 tok/s en prompts de 1k-2k y 426 tok/s en 32k, el paquete es adecuado para resumir o analizar documentos de decenas de miles de tokens en una sola pasada.
- Generacion interactiva con decodificacion especulativa: DFlash a profundidad 3 eleva la decodificacion de 11,57 a 22,61 tok/s (300 tokens), lo que hace viable la generacion de respuestas de varios cientos de tokens en tiempo casi interactivo sobre GPU integrada.
- Despliegue multiusuario ligero: las mediciones con 4 streams (46,7 tok/s agregados en Loom frente a 38,4 en llama.cpp ROCm) indican que el paquete puede atender a varios usuarios concurrentes en un unico equipo Strix Halo.
- Evaluacion de cuantizaciones: la escalera medida (BF16, Q8_0, Q6_K, Q5_K_M, UD-Q4_K_XL, Q3_K_M) con KLD y coincidencia top-1 sirve como referencia reproducible para decidir que cuantizacion usar en funcion de la memoria disponible.

## Benchmarks y rendimiento

Escalera de cuantizaciones medida frente al BF16 de referencia (16 ventanas x 512 tokens de wikitext-2-raw, `llama-perplexity --kl-divergence`, CPU, fork de llama.cpp `345dbad3c`):

| Fichero | Tamano | KLD media vs BF16 | Mismo top-1 |
|---|---|---|---|
| Qwen3.6-27B-BF16 (referencia) | 54,66 GB (2 shards) | 0,0000 | 100,00 % |
| Qwen3.6-27B-Q8_0 | 29,05 GB | 0,0008 | 98,78 ± 0,17 % |
| Qwen3.6-27B-Q6_K | 22,88 GB | 0,0046 | 97,30 ± 0,25 % |
| Qwen3.6-27B-Q5_K_M (este paquete) | 19,83 GB | 0,0074 | 96,62 ± 0,28 % |
| Qwen3.6-27B-UD-Q4_K_XL | 17,91 GB | 0,0130 | 95,03 ± 0,34 % |
| Qwen3.6-27B-Q3_K_M | 13,82 GB | 0,0536 | 90,91 ± 0,45 % |

Perplejidad del BF16 de referencia: 7,3300 ± 0,29242.

Rendimiento medido en el paquete Q5_K_M (loom-benchmark `perf.py`, Ryzen AI Max+ 395, 2026-12-17):

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|
| DFlash, profundidad 3 | 22,61 | 22,63 | 526,3 | 529,3 |
| Sin drafting (profundidad 0) | 11,57 | 11,41 | 535,0 | 539,0 |

Comparativa Loom frente a llama.cpp ROCm, medida sobre el paquete anterior UD-Q4_K_XL (no re-medida en Q5_K_M):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 18,1 | 25,7 | +42 % | 13,3 | 193 % |
| Decode tok/s, contexto 2k | 15,4 | 22,4 | +45 % | 13,2 | 170 % |
| Decode tok/s, contexto 32k | 14,4 | 18,7 | +30 % | 11,8 | 158 % |
| Prefill tok/s, documento 1k | 294,1 | 509,0 | +73 % | 880,4 | 58 % |
| Prefill tok/s, documento 2k | 295,0 | 498,8 | +69 % | 876,9 | 57 % |
| Prefill tok/s, documento 8k | 303,9 | 509,7 | +68 % | 856,7 | 59 % |
| Prefill tok/s, documento 16k | 286,6 | 477,3 | +67 % | 831,1 | 57 % |
| Prefill tok/s, documento 32k | 261,3 | 426,0 | +63 % | 784,3 | 54 % |
| 4 streams, decode agregado | 38,4 | 46,7 | +22 % | 52,9 | 88 % |

Notas de metodologia del autor: misma maquina, misma sesion y mismos prompts; Loom con espera activa (`completion_spin_ns=4294967295`); valores medianos de 1 sesion; sin barrido de ajuste en ninguno de los dos motores; en las filas de un solo stream Loom usa DFlash profundidad 3 mientras llama.cpp ROCm no usa drafting (la model card advierte de que no es la misma eleccion en ambos motores). El porcentaje del roofline superior al 100 % en decode se explica, segun el autor, por el efecto del drafting.

## Requisitos de hardware

- VRAM/memoria para inferencia: 19,83 GB de pesos en Q5_K_M, mas overhead de contexto y pool de memoria del runtime; el paquete esta pensado para memoria unificada de un Ryzen AI Max+ 395 (Strix Halo, gfx1151).
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395). No hay datos de funcionamiento en GPU NVIDIA ni en otras GPU AMD.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras tarjetas de consumo, y el paquete depende del runtime Loom, orientado a AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` (`pipx install`), `loom-fetch` para materializar el paquete y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Alternativa: al ser un GGUF estandar, el fichero `Qwen3.6-27B-Q5_K_M.gguf` es ejecutable con llama.cpp (el autor compara contra llama.cpp ROCm), aunque las mediciones de rendimiento de la model card corresponden a Loom.
- Latencia y throughput: 22,61 tok/s de decode con DFlash (11,57 sin drafting) y 526-539 tok/s de prefill en prompts de 1k-2k; 426 tok/s de prefill y 18,7 tok/s de decode en contexto de 32k (estos ultimos sobre el paquete UD-Q4_K_XL).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-MTP Q5_K_M (este paquete) | 27B | no disponible (medido hasta 32k) | Apache 2.0 | GGUF + paquete Loom | DFlash profundidad 3, runtime Loom en gfx1151 |
| Qwen3.6-27B-MTP Q8_0 | 27B | no disponible | Apache 2.0 | GGUF | 29,05 GB, 98,78 % top-1 vs BF16, KLD 0,0008 |
| Qwen3.6-27B-MTP UD-Q4_K_XL | 27B | no disponible | Apache 2.0 | GGUF | 17,91 GB, 95,03 % top-1, paquete anterior del mismo autor |
| Qwen3.6-27B-MTP Q3_K_M | 27B | no disponible | Apache 2.0 | GGUF | 13,82 GB, 90,91 % top-1, por debajo del umbral del autor |

No se dispone de datos de benchmarks de tarea (MMLU, HumanEval, GSM8K) ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no incluye pesos nuevos ni modifica el modelo: cualquier limitacion del checkpoint `unsloth/Qwen3.6-27B-MTP-GGUF` (sesgos, alucinacion, idiomas) aplica integramente, y la model card no documenta ninguna.
- La cuantizacion Q5_K_M introduce una divergencia medible frente al BF16: KLD media de 0,0074 y 96,62 % de coincidencia top-1, es decir, aproximadamente un 3,4 % de tokens con top-1 distinto al de referencia.
- Las mediciones de rendimiento de la comparativa Loom frente a llama.cpp se hicieron sobre el paquete anterior UD-Q4_K_XL, no sobre el Q5_K_M que distribuye esta ficha; el autor lo advierte explicitamente.
- La comparativa de decode no usa la misma configuracion de drafting en ambos motores (DFlash profundidad 3 en Loom, sin drafting en llama.cpp ROCm), por lo que el margen de +30 % a +45 % no aisla solo la diferencia de runtime.
- Los valores son medianas de una unica sesion y sin barrido de ajuste en ninguno de los dos motores.
- Los porcentajes de roofline superiores al 100 % en decode indican que el modelo de roofline usado no captura el efecto del drafting; no deben interpretarse como rendimiento por encima del limite fisico.
- El despliegue esta orientado a AMD gfx1151 y al runtime Loom 0.3.0; no hay datos de compatibilidad con otras GPU ni con vLLM, TGI u Ollama.
- En hosts con memlock de 8 MiB es necesario lanzar `loom-serve` con `systemd-run` y el filtro de syscalls o elevar `ulimit -l`; de lo contrario IREE recurre a su proactor POSIX.
- La licencia Apache 2.0 permite uso comercial, pero la informacion disponible no detalla condiciones adicionales del modelo base ni del runtime Loom.
- No hay datos publicados de benchmarks de tarea ni de idiomas soportados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-mtp-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.6-27B-MTP-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
