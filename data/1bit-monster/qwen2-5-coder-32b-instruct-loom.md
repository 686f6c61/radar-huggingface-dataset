# 1bit-MONSTER/qwen2.5-coder-32b-instruct-loom

## Resumen

`qwen2.5-coder-32b-instruct-loom` es un paquete de despliegue para AMD Loom del modelo Qwen2.5-Coder-32B-Instruct en cuantizacion Q4_K_M, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de un fine-tune: el checkpoint GGUF subyacente es el original de Qwen, sin modificar, y lo que aporta este repositorio es un formato `.loom` (programas y un `model.json`) generado con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo".

Su interes es de infraestructura mas que de modelado: permite servir un modelo de codigo de 32B parametros en un SoC AMD con memoria unificada, con un servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`) y con mejoras medidas frente a llama.cpp ROCm en el mismo hardware, especialmente en contextos largos (hasta +131 % en prefill a 32k y +86 % en decode a 32k).

El propio autor advierte de que el paquete incumple su umbral de calidad interno: la cuantizacion Q4_K_M usada obtiene un 94,1 % de coincidencia top-1 frente al F16 (KLD medio 0,0135), por debajo del 95 % que exigen. El archivo Q5_K_M del mismo repo si supera el umbral (96,5 %) y hay una reconstruccion del paquete sobre el encolada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), no disponible el detalle en la informacion proporcionada |
| Parametros totales | 32B (segun el nombre del modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32k tokens medidos en las pruebas de rendimiento; el limite nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (paquete actual); la escalera de referencia del repo incluye tambien Q3_K_M, Q5_K_M, Q6_K, Q8_0 y FP16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como `.loom` con `model.json`); el GGUF referenciado es `qwen2.5-coder-32b-instruct-q4_k_m.gguf` de 19,85 GB |

## Arquitectura y entrenamiento

Este repositorio no documenta arquitectura ni entrenamiento propios: es un paquete de inferencia sobre el checkpoint `Qwen/Qwen2.5-Coder-32B-Instruct-GGUF` (revision `9d3053fc`), que hereda la arquitectura transformer del modelo Qwen2.5-Coder-32B-Instruct y su entrenamiento original. Lo relevante tecnicamente es la capa de ejecucion: programas `.loom` y un `model.json` que describen el grafo y la configuracion de memoria para el runtime Loom (proyecto `hrx-system` de ROCm), con opciones como `--pool_backing=fixed` (pool de memoria reservado por adelantado) y `completion_spin_ns=4294967295` (espera activa de las finalizaciones en GPU).

El autor publica una escalera de cuantizaciones medida con `llama-perplexity --kl-divergence` de un fork de llama.cpp (`345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw, tomando como referencia el FP16 del repo oficial (PPL 7,5431 ± 0,315):

| Archivo | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| FP16 (referencia, 9 shards) | 65,54 GB | 0,0000 | 100,00 % |
| Q8_0 | 34,82 GB | 0,0005 | 99,02 ± 0,15 % |
| Q6_K | 26,89 GB | 0,0031 | 97,18 ± 0,26 % |
| Q5_K_M | 23,26 GB | 0,0055 | 96,54 ± 0,29 % |
| Q4_K_M (paquete actual) | 19,85 GB | 0,0135 | 94,12 ± 0,37 % |
| Q3_K_M | 15,94 GB | 0,0434 | 90,66 ± 0,46 % |

## Capacidades

- Generacion de codigo y asistencia de programacion, heredadas de Qwen2.5-Coder-32B-Instruct (completado, explicacion, refactorizacion y depuracion de codigo).
- Razonamiento y matematicas: capacidades del modelo base, no verificadas en la informacion disponible.
- Instrucciones conversacionales: la variante es `-Instruct`, con API de chat completions (`/v1/chat/completions`) expuesta por `loom-serve`.
- Servicio HTTP local compatible con el esquema de OpenAI: campo `model` y `messages` con roles.
- Multiples flujos concurrentes: se miden 4 streams simultaneos con 43,8 tok/s agregados de decode.
- Contextos largos de hasta 32k tokens documentados en las mediciones de rendimiento.
- Tool calling, function calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo local en estaciones de trabajo AMD Strix Halo: servir el modelo con `loom-serve` y consumirlo desde un IDE o CLI mediante la API compatible con OpenAI, aprovechando los 11,6 tok/s de decode en prompts cortos y los 421 tok/s de prefill con documentos de 1k.
- Revision y analisis de repositorios completos: con 32k de contexto y 259 tok/s de prefill a 32k, es viable pasar ficheros o diffs largos y obtener respuestas en un unico turno, algo relevante para auditorias de codigo en local.
- Generacion de codigo en pipelines internos: el endpoint HTTP permite integrar el modelo en scripts de build o CI autoalojados sin depender de servicios externos, siempre que el entorno tenga el hardware AMD y el runtime Loom.
- Prototipado de agentes multi-turno: la API de chat completions y los 4 streams concurrentes (43,8 tok/s agregados) permiten atender varias sesiones de desarrollo en paralelo en una sola maquina.
- Evaluacion de cuantizaciones: la escalera publicada (KLD y coincidencia top-1 frente a FP16) sirve como metodologia reproducible para decidir entre Q4_K_M, Q5_K_M y Q6_K segun el presupuesto de memoria.
- Despliegue en entornos con memoria unificada: un paquete de 19,85 GB cabe en los 128 GB de memoria compartida de un Ryzen AI Max+ 395, permitiendo ejecutar un modelo de 32B sin GPU dedicada.
- Banco de pruebas de motores de inferencia: la comparativa Loom frente a llama.cpp ROCm (mismo GGUF, misma maquina, mismos prompts) es un caso de uso en si para decidir el motor de serving.

## Benchmarks y rendimiento

Rendimiento medido en un AMD Ryzen AI Max+ 395 "Strix Halo", mismo GGUF y mismos prompts, Loom con espera activa frente a llama.cpp ROCm (build no registrado):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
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

Notas de metodologia: valores mediana de 1 sesion (4 streams: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp ejecutado con los valores por defecto de su build mas los argumentos de servidor indicados (offload, contexto y slots). No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete Q4_K_M pesa 19,85 GB; en memoria unificada de un Strix Halo (hasta 128 GB compartidos) queda holgado. Para el Q5_K_M (23,26 GB) o Q6_K (26,89 GB) el requisito sube en consecuencia.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con `--device=amdgpu://`; el paquete esta generado y medido en ese SoC.
- GPU consumer: no hay datos de ejecucion en GPUs NVIDIA o AMD dedicadas; el runtime Loom y el paquete estan orientados a AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` (instalacion con pipx), `loom-fetch` para materializar el paquete y `loom-serve` como servidor. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o elevar `ulimit -l`.
- Latencia y throughput: 11,6 tok/s de decode con prompt corto, 7,8 tok/s a 32k de contexto; prefill entre 421 tok/s (1k) y 259 tok/s (32k); 43,8 tok/s agregados con 4 streams.
- Alternativa de ejecucion: al ser un GGUF estandar, el archivo subyacente puede servirse con llama.cpp, aunque las cifras anteriores corresponden a Loom.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen2.5-coder-32b-instruct-loom` (este paquete) | 32B | 32k medidos | 94,1 % top-1 vs F16 (Q4_K_M); 11,6 tok/s decode en Strix Halo | Apache 2.0 | Paquete `.loom` en HF (142 descargas) |
| `Qwen/Qwen2.5-Coder-32B-Instruct-GGUF` (base) | 32B | No detallado en la informacion disponible | Referencia FP16: PPL 7,5431 ± 0,315; Q5_K_M 96,5 % top-1 | Apache 2.0 | Repo oficial en HF, 9 shards FP16 y cuantizaciones |
| llama.cpp ROCm sirviendo el mismo GGUF | 32B | 32k | 10,9 tok/s decode corto; 4,2 tok/s a 32k; 112,1 tok/s prefill 32k | Apache 2.0 (modelo) | Runtime generico, multiplataforma |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de la misma categoria (por ejemplo, otros code models de 30B) en parametros, contexto o benchmarks de calidad.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: el paquete se construye sobre Q4_K_M, con 94,1 % de coincidencia top-1 frente al F16 y KLD medio de 0,0135, frente al 95 % exigido. El propio autor recomienda usar Q5_K_M (96,5 %) o el GGUF a precision completa hasta que se publique la reconstruccion (issue #3723).
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas en la informacion disponible; las unicas metricas son de divergencia de logits y de rendimiento.
- Dependencia de plataforma: el paquete `.loom` requiere el runtime Loom y hardware AMD; no es portable a otros backends sin usar el GGUF subyacente por separado.
- Requisitos de sistema: en hosts con memlock de 8 MiB hay que aplicar el workaround con `systemd-run` o elevar `ulimit -l`; la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.
- Metodologia de rendimiento limitada: medianas de una sola sesion, sin barrido de ajuste, y llama.cpp cronometrado por su servidor frente a Loom cronometrado por el cliente; las cifras deben tomarse como orientativas.
- Idiomas soportados no documentados en este repositorio; hay que remitirse a la model card de Qwen2.5-Coder-32B-Instruct para cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias del runtime.
- Repositorio con muy poca traccion (142 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-coder-32b-instruct-loom
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
