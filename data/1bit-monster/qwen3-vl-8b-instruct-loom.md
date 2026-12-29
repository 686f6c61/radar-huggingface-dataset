# 1bit-MONSTER/qwen3-vl-8b-instruct-loom

## Resumen

`1bit-MONSTER/qwen3-vl-8b-instruct-loom` es un paquete de despliegue para el modelo multimodal Qwen3-VL-8B-Instruct de Alibaba, empaquetado en formato Loom (programas `.loom` y una tarjeta `model.json`) a partir del checkpoint GGUF oficial `Qwen3VL-8B-Instruct-Q8_0.gguf`. Lo publica el usuario 1bit-MONSTER, generado sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con el flujo de trabajo loom-skills, y está pensado para servirse en GPUs AMD mediante `loom-serve` en lugar de llama.cpp.

El problema que resuelve es doble: por un lado, ofrece una ruta de inferencia específica para el hardware Strix Halo; por otro, documenta con mediciones reproducibles la elección de cuantización, seleccionando Q8_0 como el menor cuant que supera el umbral propio del autor del 95 % de coincidencia top-1 frente a la referencia F16 (97,84 ± 0,23 %). El modelo base es un transformer multimodal de 8B parámetros con soporte de imagen y texto, licencia Apache 2.0 y pesos GGUF.

La relevancia actual reside en que el paquete incluye datos de rendimiento medidos frente a llama.cpp ROCm (hasta +84 % en prefill de 2k documentos y +20 % en decodificación con contexto de 2k, según la medición sobre el paquete Q4_K_M anterior), lo que lo convierte en una alternativa evaluable para despliegue local en APU AMD con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 8B (segun denominacion del modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; las mediciones cubren prompts de hasta 32k tokens |
| Tipos de cuantizacion | El paquete incluye Q8_0 (8,71 GB). La escalera medida del autor cubre tambien F16 (16,39 GB), Q4_K_M (5,03 GB) y Q3_K_M (4,12 GB, generado localmente sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF empaquetado en Loom (`.loom` + `model.json`); checkpoint fuente `Qwen3VL-8B-Instruct-Q8_0.gguf` |

## Arquitectura y entrenamiento

El paquete no modifica los pesos: distribuye el checkpoint GGUF `Qwen3VL-8B-Instruct-Q8_0.gguf` del repositorio oficial `Qwen/Qwen3-VL-8B-Instruct-GGUF` (revision `f982a075`) envuelto en programas `.loom` y una tarjeta `model.json` para el runtime `loom-serve` (paquete `hrx-loom` 0.3.0). El modelo base es un transformer multimodal de 8B parámetros que acepta entradas de imagen y texto y produce texto; los detalles de arquitectura interna, composición del dataset de entrenamiento, número de tokens y si hubo RLHF/DPO no están disponibles en la información proporcionada.

El trabajo técnico del autor se centra en la selección y validación de la cuantización. Mediante `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw, mide la divergencia KL y la coincidencia top-1 frente a la referencia F16 (PPL 9,7721 ± 0,43202). Con la regla de elegir el cuant más pequeño que supere el 95 % de coincidencia top-1, Q8_0 (KLD 0,0031; 97,84 ± 0,23 % naive, error estándar agrupado por chunks de 0,25 % sobre 16 chunks) supera el umbral, mientras que Q4_K_M (KLD 0,0377; 90,73 ± 0,45 %) y Q3_K_M (KLD 0,1223; 84,41 ± 0,57 %) quedan por debajo.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline `image-text-to-text`), es decir, descripción de imágenes, respuesta a preguntas visuales y conversación multimodal.
- Conversación multi-turno a través de un endpoint compatible con la API de OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: las mediciones del paquete cubren contextos de hasta 32k tokens.
- Servicio multiusuario: el benchmark incluye 4 streams concurrentes con decodificación agregada (169,6 tok/s en Loom frente a 131,6 tok/s en llama.cpp, medido sobre Q4_K_M).
- Modo de decodificación greedy sin drafter (no hay cabecera MTP en el GGUF ni drafter para este modelo; la decodificación especulativa figura como no aplicable en las mediciones).
- Capacidades adicionales del modelo base (tool calling, agentes, modo thinking, etc.): no disponibles en la información proporcionada para este paquete.

## Casos de uso

- Asistente de imagen para escritorio o portátil con APU AMD Strix Halo: el paquete está generado y medido en Ryzen AI Max+ 395 y se sirve con `loom-serve` usando memoria unificada, lo que permite tener un modelo de visión de 8B en Q8_0 (8,71 GB) sin GPU discreta.
- Análisis de documentos con imágenes en local: el prefill medido sobre Q8_0 alcanza 1675 tok/s en prompts de ~1,1k tokens y 1739 tok/s en ~2,2k tokens, adecuado para extracción de información de capturas, facturas o informes escaneados en flujos por lotes.
- Chat multimodal interactivo: con 26,62 tok/s de decodificación en modo greedy (300 tokens) y 25,30 tok/s tras un prompt de ~2k tokens, sirve para conversaciones de pregunta-respuesta sobre imágenes donde la latencia perceptible sea aceptable.
- Servicio multiusuario ligero: la configuración con 4 streams concurrentes (169,6 tok/s agregados medidos en Q4_K_M) encaja en equipos de desarrollo o laboratorios pequeños que quieran exponer un endpoint compatible con OpenAI en red local.
- Evaluación y benchmarking de runtimes: el paquete incluye instrumentación (`loom-benchmark perf.py`, `llama-perplexity --kl-divergence`) y datos reproducibles que permiten comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas máquinas, útil para equipos que decidan el motor de inferencia.
- Integración en pipelines existentes: al exponer `/v1/chat/completions`, puede conectarse a clientes que ya hablan la API de OpenAI sin cambios de código en el cliente.

## Benchmarks y rendimiento

Mediciones de calidad de cuantización (CPU, 16 ventanas × 512 tokens de wikitext-2-raw, referencia F16):

| Fichero | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| F16 (referencia) | 16,39 GB | 0,0000 | 100,00 % |
| Q8_0 (este paquete) | 8,71 GB | 0,0031 | 97,84 ± 0,23 % (SE agrupado 0,25 % sobre 16 chunks) |
| Q4_K_M (paquete anterior) | 5,03 GB | 0,0377 | 90,73 ± 0,45 % |
| Q3_K_M (local, sin imatrix) | 4,12 GB | 0,1223 | 84,41 ± 0,57 % |

Rendimiento del paquete Q8_0 (2026-12-19, `loom-benchmark perf.py`, AMD Ryzen AI Max+ 395 gfx1151, `hrx-loom` 0.3.0, preset `chat`):

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1,1k) | Prefill tok/s (~2,2k) |
|---|---|---|---|---|
| Greedy sin drafter | 26,62 | 25,30 | 1675,0 | 1739,3 |

Comparativa Loom frente a llama.cpp ROCm (medida sobre el paquete Q4_K_M anterior, no re-medida en Q8_0):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 42,5 | 44,6 | +5 % |
| Decode tok/s, contexto 2k | 33,7 | 40,6 | +20 % |
| Decode tok/s, contexto 32k | 22,3 | 22,9 | +3 % |
| Prefill tok/s, documento 1k | 1048,8 | 1475,4 | +41 % |
| Prefill tok/s, documento 2k | 837,9 | 1540,5 | +84 % |
| Prefill tok/s, documento 8k | 721,8 | 1268,5 | +76 % |
| Prefill tok/s, documento 16k | 596,7 | 1061,8 | +78 % |
| Prefill tok/s, documento 32k | 471,5 | 811,0 | +72 % |
| 4 streams, decode agregado | 131,6 | 169,6 | +29 % |
| Decodificacion especulativa (tokens aceptados) | n/a | n/a | n/a |

No se proporcionan benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: Q8_0 ocupa 8,71 GB de pesos; F16 16,39 GB (referencia); Q4_K_M 5,03 GB; Q3_K_M 4,12 GB. Hay que añadir el espacio de KV cache y activaciones según longitud de contexto.
- GPU probada: AMD Ryzen AI Max+ 395 (gfx1151, "Strix Halo"), con memoria unificada; el autor fija `--device=amdgpu://` y `--pool_backing=fixed` para reservar el pool al arranque.
- GPU recomendadas alternativas (A100, H100, RTX 4090, etc.): no disponibles en la información proporcionada; el paquete está orientado a AMD Loom.
- Cabe en consumer GPU: sí, en equipos con al menos ~9 GB de memoria utilizable para Q8_0; no se detallan modelos concretos de GPU de consumo probados.
- Opciones de despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`, `loom-fetch` para descargar el paquete) y llama.cpp ROCm como referencia comparada. Ollama, vLLM y TGI no aparecen en la información disponible.
- Latencia y throughput estimados: Q8_0 en Strix Halo, 26,62 tok/s de decodificación en prompt corto y 25,30 tok/s tras ~2k; prefill de 1675–1739 tok/s en ~1,1k–2,2k tokens. En Q4_K_M: 44,6 tok/s corto, 40,6 tok/s a 2k, 22,9 tok/s a 32k, 169,6 tok/s agregados con 4 streams.
- Nota operativa: en hosts con 8 MiB de memlock, el autor recomienda arrancar `loom-serve` mediante `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS`, o subir `ulimit -l`. La opción `completion_spin_ns=4294967295` activa espera activa para completions de GPU y consume CPU mientras hay trabajo en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3-vl-8b-instruct-loom (Q8_0) | 8B | no disponible (medido hasta 32k) | 26,62 tok/s decode y 1675–1739 tok/s prefill en Strix Halo | Apache 2.0 | Hugging Face, via `hrx-loom` |
| Qwen/Qwen3-VL-8B-Instruct-GGUF (oficial, F16/Q8_0/Q4_K_M) | 8B | no disponible | Referencia de calidad (100 % top-1 en F16); sin mediciones de rendimiento en esta informacion | Apache 2.0 (segun base_model del paquete) | Hugging Face |
| Mismo GGUF en llama.cpp ROCm (Q4_K_M) | 8B | hasta 32k medido | 42,5 tok/s corto, 33,7 tok/s a 2k, 834–1049 tok/s prefill | Apache 2.0 | Construccion local |

El único competidor directo medido es el mismo GGUF servido con llama.cpp ROCm: Loom gana en prefill (+41 % a +84 %) y en concurrencia (+29 %), con ventajas menores en decodificación (+3 % a +20 %) según las cifras de Q4_K_M.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un finetune/empaquetado del modelo base Qwen, hereda los sesgos del mismo, que no se documentan aquí.
- Riesgo de alucinación: no se aportan evaluaciones de fidelidad ni de tasas de alucinación; en tareas de visión, validar las salidas en producción.
- Las mediciones de rendimiento de Loom frente a llama.cpp corresponden al paquete Q4_K_M anterior y no se han repetido sobre Q8_0; las cifras de Q8_0 solo cubren modo greedy sin drafter.
- Los valores son de una única sesión (mediana de 1 sesión; 4 streams también mediana de 1) y sin barrido de ajuste en ninguno de los dos motores; la compilación concreta de llama.cpp ROCm no está registrada.
- La decodificación especulativa no está soportada para este modelo en este paquete (no hay cabecera MTP en el GGUF ni drafter).
- La cuantización Q8_0 implica ~8,71 GB de pesos, notablemente más que Q4_K_M (5,03 GB), lo que puede ser inviable en equipos con menos de ~9 GB de memoria utilizable.
- El paquete es específico para el runtime Loom y hardware AMD; no se documenta compatibilidad con Ollama, vLLM u otros motores, ni con GPUs NVIDIA.
- Licencia Apache 2.0, permisiva para uso comercial; verificar igualmente las condiciones del modelo base Qwen3-VL-8B-Instruct.
- El ecosistema Loom y `hrx-loom` 0.3.0 es reciente y está muy acoplado a un fork específico de llama.cpp y a hardware Strix Halo; el número de descargas del repositorio es bajo (244), lo que reduce la cantidad de usuarios que lo hayan validado.
- El paquete no indica los idiomas soportados; no asumir cobertura multilingüe sin probarla.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3-vl-8b-instruct-loom
- Modelo base (GGUF oficial): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
