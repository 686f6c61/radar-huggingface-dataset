# 1bit-MONSTER/qwen2.5-coder-32b-instruct-loom

## Resumen

Este repositorio no contiene pesos nuevos: es un empaquetado en formato Loom (programas `.loom` y una tarjeta `model.json`) del checkpoint GGUF `qwen2.5-coder-32b-instruct-q5_k_m.gguf` de Qwen/Qwen2.5-Coder-32B-Instruct-GGUF, el modelo de código de 32.000 millones de parámetros de Alibaba Qwen. El autor, 1bit-MONSTER, lo genera con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 («Strix Halo», gfx1151) para servir el modelo con `loom-serve` mediante IREE/HRX en lugar de llama.cpp.

El interés del paquete es doble: por un lado, la selección de cuantización está justificada con datos instrumentales (KLD frente a FP16 y porcentaje de coincidencia de top-1 en wikitext-2-raw); por otro, aporta mediciones de rendimiento frente a llama.cpp ROCm en la misma máquina, con mejoras de hasta el 131 % en prefill a 32k y del 86 % en decodificación a 32k. Es, por tanto, una ficha relevante para quien despliegue modelos de código de 32B en hardware AMD APU/GPU de gama integrada y quiera una alternativa medida a llama.cpp.

Actualmente el repositorio acumula 234 descargas y ninguna interacción social, con licencia Apache 2.0 heredada del modelo base. La última actualización data del 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros totales | 32.000 millones (modelo base; no se detalla en la ficha) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el rendimiento se mide hasta 32k) |
| Tipos de cuantizacion | GGUF Q5_K_M empaquetado (en la escalera de referencia: FP16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (23,26 GB), empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-32B-Instruct, un transformer denso de la familia Qwen2.5-Coder entrenado por Alibaba Qwen y ajustado por instrucciones. En los datos proporcionados no se detalla la composición del dataset de entrenamiento, el número de tokens, la existencia de RLHF/DPO ni innovaciones de atención o decodificación del modelo base; la información disponible se centra en el empaquetado y en la validación del checkpoint cuantizado.

La novedad técnica del repositorio es la metodología de selección de cuantización y el empaquetado para Loom. El autor aplica una regla de «sweet spot»: elegir la cuantización más pequeña medida que supera el umbral del 95 % de coincidencia de top-1 frente a la referencia FP16. Según la escalera proporcionada, Q5_K_M alcanza 96,544 ± 0,286 % (error estándar con agrupación por chunks de 0,276 % sobre 16 chunks), mientras que Q4_K_M se queda en 94,12 ± 0,37 % y Q3_K_M en 90,66 ± 0,46 %. La KL-divergence media frente a FP16 es de 0,0055 para Q5_K_M, frente a 0,0135 en Q4_K_M y 0,0434 en Q3_K_M. Las mediciones se realizaron con `llama-perplexity --kl-divergence` de un fork de llama.cpp a `345dbad3c`, en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw (sha256 `173c87a5…`). La referencia es el GGUF FP16 en 9 shards (`qwen2.5-coder-32b-instruct-fp16-00001-of-00009.gguf`, sha256 `6d86833b…`, PPL 7,5431 ± 0,31495).

## Capacidades

- Generación de código en múltiples lenguajes de programación (heredadas de Qwen2.5-Coder-32B-Instruct).
- Razonamiento y generación de texto asistida por instrucciones, en el formato de chat expuesto por `loom-serve` (`/v1/chat/completions`).
- Servicio HTTP compatible con la API de OpenAI para chat completions (`model: Qwen/Qwen2.5-Coder-32B-Instruct`).
- Ejecución de un único paquete Loom con copia materializada de los archivos (`--materialize=copy`) y pool de memoria fijo (`--pool_backing=fixed`).
- Espera activa de finalizaciones de GPU mediante `completion_spin_ns=4294967295`.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de asistente de código en un AMD Ryzen AI Max+ 395: el paquete se descarga con `loom-fetch` y se sirve con `loom-serve` en `127.0.0.1:8080`, permitiendo completar y revisar código en el propio equipo sin subir el repositorio a la nube.
- Sustitución de llama.cpp en pipelines existentes de código: al exponer un endpoint de chat compatible con OpenAI, cualquier cliente que ya consuma llama.cpp puede redirigirse y obtener, según las mediciones en Q4_K_M, hasta un 131 % más de prefill a 32k de documento.
- Procesamiento de ficheros de código largos (hasta 16k-32k de contexto): los datos mide prefill de 259,1 tok/s a 32k frente a 112,1 tok/s en llama.cpp, lo que reduce la latencia de primera respuesta en tareas de revisión de pull requests o de documentación de módulos completos.
- Atención concurrente a varias sesiones de desarrollo: el paquete mide 43,8 tok/s agregados en 4 streams (frente a 35,6 en llama.cpp), adecuado para un pequeno equipo compartiendo una misma máquina con el modelo servido localmente.
- Evaluación y auditoría de cuantizaciones: la tabla de la escalera (KLD y coincidencia de top-1 por cuantización, con hashes sha256 de cada archivo) sirve como referencia reproducible para decidir qué cuantización usar en despliegues con restricciones de VRAM/RAM.
- Generación asistida en entornos con restricciones de permisos: las instrucciones (`systemd-run --user ...` con `SystemCallFilter=~io_uring_setup`) permiten levantar el servicio en hosts con `memlock` bajo sin privilegios de root.

## Benchmarks y rendimiento

Datos de fidelidad de cuantización (medidos el 2026-12-16 frente a la referencia FP16):

| Archivo | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| FP16 (referencia, 9 shards) | 65,54 GB | 0,0000 | 100,00 % |
| Q8_0 | 34,82 GB | 0,0005 | 99,02 ± 0,15 % |
| Q6_K | 26,89 GB | 0,0031 | 97,18 ± 0,26 % |
| Q5_K_M (paquete de esta ficha) | 23,26 GB | 0,0055 | 96,54 ± 0,29 % |
| Q4_K_M (tarjeta anterior) | 19,85 GB | 0,0135 | 94,12 ± 0,37 % |
| Q3_K_M | 15,94 GB | 0,0434 | 90,66 ± 0,46 % |

Rendimiento del paquete Q5_K_M con `loom-benchmark perf.py` (2026-12-20, Ryzen AI Max+ 395, greedy sin drafter):

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens) | 9,57 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 9,20 |
| Prefill tok/s (~1,1k) | 430,7 |
| Prefill tok/s (~2,2k) | 426,1 |

Comparativa Loom frente a llama.cpp ROCm (medida en el paquete Q4_K_M anterior, no re-medida en Q5_K_M):

| Metrica | llama.cpp | Loom | Margen | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 10,9 | 11,6 | +6 % | 11,7 | 99 % |
| Decode tok/s, contexto 2k | 8,6 | 11,0 | +28 % | 11,4 | 96 % |
| Decode tok/s, contexto 32k | 4,2 | 7,8 | +86 % | 8,2 | 95 % |
| Prefill tok/s, 1k | 268,4 | 421,0 | +57 % | 694,5 | 61 % |
| Prefill tok/s, 2k | 237,5 | 437,5 | +84 % | 687,4 | 64 % |
| Prefill tok/s, 8k | 217,6 | 379,7 | +74 % | 647,4 | 59 % |
| Prefill tok/s, 16k | 170,3 | 322,5 | +89 % | 600,8 | 54 % |
| Prefill tok/s, 32k | 112,1 | 259,1 | +131 % | 525,3 | 49 % |
| 4 streams, decode agregado | 35,6 | 43,8 | +23 % | 46,4 | 94 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la decodificacion especulativa aparece marcada como «n/a» en la tabla de rendimiento.

## Requisitos de hardware

- Tamaño del paquete en disco: 23,26 GB (Q5_K_M); la referencia FP16 ocupa 65,54 GB en 9 shards.
- VRAM/RAM estimada: no se indica explícitamente, aunque el sistema de referencia es un AMD Ryzen AI Max+ 395 (gfx1151, «Strix Halo») y las mediciones se hicieron con `--pool_backing=fixed`, que reserva por adelantado el pool de memoria predefinido.
- GPU recomendadas: ninguna lista indicada por el autor más allá del Ryzen AI Max+ 395; las mediciones de KLD se ejecutaron en CPU con `-ngl 0 -t 4`.
- Compatibilidad con GPU de consumo: no disponible (el perfil Strix Halo corresponde a una APU con memoria unificada, no a una GPU discreta).
- Opciones de despliegue: `loom-serve` (HRX/IREE, `hrx-loom[hf]==0.3.0`) con `--device=amdgpu://`; la comparativa se realiza contra llama.cpp ROCm; no se mencionan vLLM, Ollama ni TGI.
- Ajustes de entorno: en hosts con `memlock` de 8 MiB hay que lanzar `loom-serve` dentro de `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS ...` (IREE recurre al proactor POSIX) o elevar `ulimit -l`.
- Latencia y throughput: véase la tabla de benchmarks (9,57 tok/s de decode en Q5_K_M greedy; 430,7 tok/s de prefill a ~1,1k con `completion_spin_ns=4294967295`).
- Nota de metodología: las cifras frente a llama.cpp son medianas de 1 sesión (4 streams: mediana de 1), con el cliente cronometrando Loom y el servidor cronometrando llama.cpp; la build de llama.cpp ROCm no se registra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen2.5-Coder-32B-Instruct Q5_K_M para Loom) | 32.000 M | no disponible (medido hasta 32k) | 96,54 % top-1 vs FP16; 9,57 tok/s decode, 430,7 tok/s prefill en Strix Halo | Apache 2.0 | Loom (`.loom` + `model.json`), 23,26 GB |
| Qwen2.5-Coder-32B-Instruct GGUF Q5_K_M (upstream) | 32.000 M | no disponible | Referencia de fidelidad; rendimiento en llama.cpp Q4_K_M: 10,9 tok/s decode corto, 268,4 tok/s prefill 1k | Apache 2.0 | GGUF estándar en Hugging Face |
| Qwen2.5-Coder-32B-Instruct Q4_K_M (tarjeta anterior del autor) | 32.000 M | no disponible | 94,12 % top-1 (no supera el umbral del 95 %); 35,6 vs 43,8 tok/s agregados en suma por streams en el comparativo | Apache 2.0 | Loom, 19,85 GB |
| Qwen2.5-Coder-32B-Instruct Q3_K_M | 32.000 M | no disponible | 90,66 % top-1 | Apache 2.0 | GGUF, 15,94 GB |

## Limitaciones y advertencias

- El paquete no modifica el checkpoint: es un empaquetado del GGUF upstream, por lo que hereda los sesgos, riesgos de alucinación y limitaciones de idioma (no declaradas en esta ficha) de Qwen2.5-Coder-32B-Instruct.
- La validación de calidad se limita a la fidelidad de la cuantización (KLD y top-1 sobre wikitext-2-raw); no incluye evaluaciones de código ni de razonamiento en los datos proporcionados.
- El umbral del 95 % depende de la metodología del autor (16 ventanas de 512 tokens, error estándar agrupado por chunks); no es una garantía de calidad equivalente al modelo FP16 en todas las tareas.
- Las cifras comparativas frente a llama.cpp se midieron en el paquete Q4_K_M anterior y no se han re-medido en Q5_K_M; además provienen de una única sesión (mediana de 1) y la build de llama.cpp ROCm no queda registrada.
- El paquete está atado a `hrx-loom[hf]==0.3.0` y a la plataforma AMD (gfx1151 / Strix Halo); fuera de ese entorno no hay soporte declarado.
- En hosts con `memlock` de 8 MiB, `loom-serve` falla salvo que se aplique el lanzamiento con `systemd-run` o se incremente `ulimit -l`.
- La licencia Apache 2.0 es permisiva para uso comercial, pero las obligaciones de atribución se trasladan del modelo base; no se han revisado en esta ficha los términos adicionales del upstream.
- `completion_spin_ns=4294967295` activa espera activa, por lo que el proceso consume CPU mientras hay trabajo de GPU en curso; no es una configuración adecuada si la CPU es contendida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-coder-32b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Referencia de la medición: kit loom-fun/loom-skills commit `ccb275c0b1ab63607418b4fd886d4fd1da19a2a1`
