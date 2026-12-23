# 1bit-MONSTER/qwen2.5-omni-7b-loom

## Resumen

`1bit-MONSTER/qwen2.5-omni-7b-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) para el checkpoint GGUF `Qwen2.5-Omni-7B-Q4_K_M.gguf` del repositorio `ggml-org/Qwen2.5-Omni-7B-GGUF`, es decir, el modelo multimodal Qwen2.5-Omni-7B de 7.000 millones de parametros en su cuantizacion Q4_K_M. El autor no es el desarrollador del modelo base: empaqueta un GGUF ajeno para ejecutarlo con `loom-serve` sobre GPU AMD (Ryzen AI Max+ 395 "Strix Halo", Radeon 8060S) mediante el stack `hrx-loom` de ROCm.

El interes practico del paquete es su tabla de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina: mejoras de entre el 3 % y el 61 % en decodificacion segun contexto y de entre el 73 % y el 115 % en prefill, con un 50-92 % del limite roofline. No obstante, la propia model card advierte de que la cuantizacion empaquetada (Q4_K_M) no alcanza su umbral de calidad interno: 92,28 % de coincidencia top-1 frente al F16, por debajo del 95 % exigido; el Q8_0 del mismo repositorio si lo supera (98,33 %) y hay una reconstruccion en cola.

La relevancia actual es acotada pero clara: sirve como referencia de inferencia local de un modelo omni (texto, audio, vision) en hardware AMD integrado con memoria unificada, y documenta de forma reproducible la perdida de calidad de Q4_K_M frente a F16 con KLD medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen2.5-Omni-7B; el paquete es un contenedor Loom sobre GGUF) |
| Parametros totales | 7B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible como cifra oficial; las mediciones del paquete cubren hasta 32k tokens de contexto |
| Tipos de cuantizacion | Q4_K_M (empaquetada, 4,68 GB); el repositorio base ofrece F16 (15,24 GB), Q8_0 (8,10 GB), Q4_K_M y Q3_K_M (3,80 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base Qwen2.5-Omni-7B (tipo de transformer, mecanismo de atencion, torre de audio o vision, datos de entrenamiento, tokens vistos, RLHF o DPO). Lo unico documentado es que el paquete Loom enlaza el GGUF `Qwen2.5-Omni-7B-Q4_K_M.gguf` sin modificarlo ("unmodified GGUF checkpoint") del repositorio `ggml-org/Qwen2.5-Omni-7B-GGUF`, en la revision `89b78543`.

La innovacion tecnica documentada pertenece al runtime, no al modelo: el paquete incluye un preset de `loom-serve` con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), y se compara contra llama.cpp ROCm en la misma sesion y con los mismos prompts. La evaluacion de calidad se hizo con `llama-perplexity --kl-divergence` de un fork de llama.cpp (`345dbad3c`), solo CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw, tomando como referencia los logits del F16 (PPL 10,1032 ± 0,43017).

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- El modelo base es Qwen2.5-Omni-7B, de la familia omni de Qwen; las capacidades concretas de audio, vision o modo thinking no estan detalladas en la informacion proporcionada.
- Servicio HTTP local con `loom-serve` sobre `amdgpu://`.
- Procesamiento de prompts largos: el paquete mide prefill hasta 32k tokens y decodificacion tras contexto de 32k.
- Concurrencia: soporte de 4 peticiones en paralelo (medicion de 4 streams, 178,9 tok/s agregados).
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa: no disponible (sin cabecera MTP en el GGUF y sin drafter para este modelo).

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta generado y medido en un Ryzen AI Max+ 395 con Radeon 8060S, de modo que un desarrollador con ese hardware puede levantar el servicio con `loom-fetch` y `loom-serve` sin compilar llama.cpp.
- Servidor de chat compatible con OpenAI: expone `/v1/chat/completions`, por lo que se puede conectar directamente a clientes y frameworks que hablan el protocolo de OpenAI cambiando solo la URL base.
- Procesamiento de documentos largos con prefill acelerado: con 1,6k-2,0k tok/s de prefill en documentos de 1k a 16k tokens (hasta 115 % mas rapido que llama.cpp ROCm), es adecuado para resumir o extraer informacion de documentos extensos.
- Conversaciones con contexto de 32k: la decodificacion a 32k de contexto alcanza 33,6 tok/s frente a 20,9 tok/s de llama.cpp (+61 %), lo que lo hace viable para chat de contexto largo en GPU integrada.
- Servicio multiusuario ligero: con 4 streams concurrentes y 178,9 tok/s agregados (+26 % sobre llama.cpp), sirve para pequenos equipos o demos internas con varias sesiones simultaneas.
- Evaluacion y comparacion de runtimes: la tabla de la model card, con metodologia y hashes, sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF.
- Prototipado de aplicaciones multimodales: al estar basado en Qwen2.5-Omni-7B, puede servir de banco de pruebas para pipelines que necesiten un modelo omni, siempre que se asuma la perdida de calidad de Q4_K_M o se cambie a Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan metricas de calidad de cuantizacion y de rendimiento del runtime:

Calidad de cuantizacion frente al F16 (16 ventanas x 512 tokens de wikitext-2, CPU):

| Fichero | Tamano | KLD medio vs F16 | Top-1 coincidente |
|---|---|---|---|
| `Qwen2.5-Omni-7B-f16.gguf` (referencia) | 15,24 GB | 0,0000 | 100,00 % |
| `Qwen2.5-Omni-7B-Q8_0.gguf` | 8,10 GB | 0,0008 | 98,33 ± 0,20 % |
| `Qwen2.5-Omni-7B-Q4_K_M.gguf` (empaquetado) | 4,68 GB | 0,0227 | 92,28 ± 0,42 % |
| `Qwen2.5-Omni-7B-local-Q3_K_M.gguf` | 3,80 GB | 0,0767 | 84,95 ± 0,56 % |

Rendimiento Loom frente a llama.cpp ROCm (Ryzen AI Max+ 395, Radeon 8060S):

| Metrica | llama.cpp | Loom | Margen | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,3 | 47,8 | +3 % | 52,2 | 92 % |
| Decode tok/s, contexto 2k | 36,4 | no disponible | no disponible | 50,8 | no disponible |
| Decode tok/s, contexto 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill tok/s, documento 1k | 1117,5 | 1928,1 | +73 % | 3305,3 | 58 % |
| Prefill tok/s, documento 2k | 1052,4 | 1997,0 | +90 % | 3256,0 | 61 % |
| Prefill tok/s, documento 8k | 960,1 | 1816,2 | +89 % | 2988,5 | 61 % |
| Prefill tok/s, documento 16k | 752,4 | 1614,2 | +115 % | 2693,4 | 60 % |
| Prefill tok/s, documento 32k | 555,1 | 1127,7 | +103 % | 2249,3 | 50 % |
| 4 streams, decode agregado tok/s | 142,4 | 178,9 | +26 % | 206,2 | 87 % |

## Requisitos de hardware

- VRAM/memoria para inferencia: aproximadamente 4,68 GB para el fichero Q4_K_M empaquetado; 8,10 GB para Q8_0; 15,24 GB para F16 (tamanos de fichero, el consumo real en ejecucion es algo mayor).
- GPU medidas: AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada), sistema Puppy 26.04. El runtime usa `--device=amdgpu://` sobre ROCm.
- No hay datos de ejecucion en GPUs NVIDIA (A100, H100, RTX 4090) en la informacion proporcionada; el paquete esta orientado a AMD.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el GGUF subyacente es compatible con llama.cpp (se usa como referencia de comparacion).
- Latencia y throughput: 47,8 tok/s de decodificacion en prompt corto, 33,6 tok/s a 32k de contexto, 1928 tok/s de prefill en 1k y 178,9 tok/s agregados con 4 streams.
- El preset recomienda `--pool_backing=fixed` para reservar el pool de memoria de antemano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen2.5-omni-7b-loom` (Q4_K_M) | 7B | hasta 32k medidos | 92,28 % top-1 vs F16; 47,8 tok/s decode (Strix Halo) | Apache-2.0 | 139 descargas, 0 likes |
| `ggml-org/Qwen2.5-Omni-7B-GGUF` (Q8_0) | 7B | no disponible | 98,33 % top-1 vs F16 | Apache-2.0 | disponible en Hugging Face |
| `ggml-org/Qwen2.5-Omni-7B-GGUF` (F16) | 7B | no disponible | referencia, PPL 10,1032 | Apache-2.0 | disponible en Hugging Face |
| llama.cpp ROCm sobre el mismo GGUF | 7B | hasta 32k medidos | 46,3 tok/s decode corto; 20,9 tok/s a 32k | MIT (llama.cpp) | disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, otros modelos omni de 7B) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: la cuantizacion empaquetada Q4_K_M obtiene 92,28 % de coincidencia top-1 frente al F16 (KLD 0,0227), por debajo del 95 % que el autor exige; la model card marca el paquete como "gate-waived" y anuncia una reconstruccion sobre Q8_0 (issue #3723).
- Para uso con requisitos de calidad, el autor recomienda el Q8_0 o el GGUF a precision completa.
- Perdida adicional si se baja a Q3_K_M: 84,95 % de coincidencia top-1 y KLD 0,0767.
- Las mediciones de rendimiento son la mediana de una sola sesion (4 streams: mediana de 1) y los argumentos del servidor llama.cpp ROCm no estan registrados; el margen de ruido admitido es de ±3 %.
- La comparativa de rendimiento es especifica de una maquina concreta (Ryzen AI Max+ 395, Radeon 8060S) y no es extrapolable a otras GPUs.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- El paquete depende de `hrx-loom==0.3.0` y de ROCm; no es un formato portable a otros runtimes sin convertir o usar el GGUF original.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el GGUF son de terceros; conviene verificar las condiciones del repositorio `ggml-org/Qwen2.5-Omni-7B-GGUF`.
- El repositorio tiene 139 descargas y 0 likes, sin senales de adopcion ni mantenimiento a largo plazo; la ultima actualizacion registrada es del 19 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-7b-loom
- Repositorio GGUF base: https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
