# loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom

## Resumen

`loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `ggml-org/Qwen2.5-VL-7B-Instruct-GGUF`, en concreto la cuantizacion `Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf`. El modelo subyacente es Qwen2.5-VL-7B-Instruct, un modelo multimodal de vision y lenguaje de 7.000 millones de parametros desarrollado por Alibaba Qwen, aqui empaquetado por el autor `loom-draft` para GPUs AMD.

El objetivo del paquete no es entrenar ni ajustar el modelo, sino ofrecer un runtime optimizado para hardware AMD concreto: el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las GPUs Radeon de clase gfx1201 con 16 GB de VRAM (RX 9070 XT y RX 9070). El repositorio incluye presets de memoria, comandos de servicio (`loom-serve`) y mediciones comparativas frente a llama.cpp ROCm.

Es relevante porque documenta una via de ejecucion de un VLM de 7B en GPUs AMD de consumo y en APUs con memoria unificada, con cifras de rendimiento publicadas y reproducibles. El paquete se publica bajo licencia MIT y esta marcado como runtime en borrador (draft), por lo que requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen2.5-VL-7B-Instruct, familia Qwen2.5-VL) |
| Parametros totales | 7B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los benchmarks evalúan hasta 32k tokens de contexto |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Pipeline | image-text-to-text |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Runtime | hrx-loom 0.3.0 / `loom-serve` desde `loom-port` commit `c78994a957` |
| Descargas / likes | 75 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-17 |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base en la informacion disponible. El paquete es una conversion de despliegue: toma el GGUF `Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf` de `ggml-org` sin modificarlo y lo traduce a programas `.loom` mediante `loom-port` en el commit `c78994a957`, construido contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime propios.

La innovacion tecnica relevante esta en el runtime, no en el modelo: el preset de Strix Halo activa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y reserva fija del pool de memoria (`--pool_backing=fixed`); el preset de 16 GB fija un presupuesto de memoria de 15.000.000.000 bytes con slabs de estado de 4 MiB y de pesos de 64 MiB. El paquete no incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa no esta disponible en estas mediciones.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y comprension de documentos largos: los benchmarks miden prefill y decode con contextos de hasta 32k tokens.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions` en `http://127.0.0.1:8080`).
- Ejecucion en GPU AMD mediante `loom-serve`, con presets diferenciados para Strix Halo y para Radeon gfx1201 de 16 GB.
- Integracion con Lemonade mediante `lemonade pull loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom`.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en local sobre APU Strix Halo: el modelo recibe imagen y texto y responde en el mismo equipo, sin depender de la nube, con un presupuesto de memoria unificada gestionado por `loom-serve`.
- Procesamiento de documentos largos con contexto de hasta 32k tokens: util para resumir o extraer informacion de documentos extensos, aunque el prefill cae a 184,9 tok/s a 32k, por lo que conviene reservarlo a cargas por lotes.
- Asistente conversacional multimodal en estacion de trabajo con RX 9070 XT: el preset `chat-16gb` fija 15 GB de presupuesto de memoria, adecuado para un uso interactivo de un solo usuario.
- Prototipado de pipelines de vision-lenguaje antes de migrar a produccion: permite validar prompts y flujos con el mismo GGUF Q4_K_M que se usaria en otros motores.
- Evaluacion comparativa de runtimes AMD: el paquete incluye metodologia y cifras frente a llama.cpp ROCm `b1411`, util para decidir motor de inferencia en gfx1151 o gfx1201.
- Servicio local con API OpenAI-compatible para integrar en herramientas internas que ya hablan el protocolo de chat completions, cambiando solo la URL base.
- Despliegue en entornos con requisitos de licencia permisiva: el paquete se distribuye bajo MIT, lo que simplifica su inclusion en productos internos.

## Benchmarks y rendimiento

Mediciones publicadas para AMD Strix Halo (gfx1151) en runners AMD DevLab Dispatch a 85 W, comparadas con llama.cpp ROCm `llamacpp-rocm/b1411` usando el mismo GGUF, los mismos prompts y el mismo runner. Margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,9 | +3 % |
| Decode tok/s, contexto 2k | 45,8 | +4 % |
| Decode tok/s, contexto 32k | 28,3 | +30 % |
| Prefill tok/s, documento 1k | 1406,9 | +0 % |
| Prefill tok/s, documento 2k | 1214,0 | -15 % |
| Prefill tok/s, documento 8k | 597,9 | -54 % |
| Prefill tok/s, documento 16k | 343,8 | -70 % |
| Prefill tok/s, documento 32k | 184,9 | -80 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplica | No aplica |

Metodologia: valores mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; sin drafting en ninguna fila. Medicion del 2026-12-17 en runner X2-LA03-S01-D03, Linux, hrx-loom desde `loom-port c78994a957` (hrx-system `4804a02`), run de DevLab Dispatch 50087264156. El roofline no se calculo.

Para Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070) la model card anuncia una seccion de rendimiento, pero los datos no aparecen en la informacion proporcionada. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/presupuesto de memoria: 15.000.000.000 bytes en el preset para Radeon gfx1201 de 16 GB; en Strix Halo se usa memoria unificada con `--pool_backing=fixed`.
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPUs NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que apunta a `amdgpu://`.
- Despliegue: `loom-serve` (compilado con Bazel desde `loom-port c78994a957` si se usa el runtime en borrador) o Lemonade mediante `lemonade pull`. La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Throughput medido en Strix Halo: 47,9 tok/s en decode con prompt corto, 45,8 tok/s a 2k y 28,3 tok/s a 32k; prefill de 1406,9 tok/s con 1k y 184,9 tok/s con 32k.
- Latencia: no disponible de forma explicita; puede derivarse de las cifras de throughput anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (este paquete, Q4_K_M) | 7B | No disponible (evaluado hasta 32k) | `.loom` + `model.json`, runtime Loom en AMD | MIT | Hugging Face, 75 descargas |
| Qwen2.5-VL-7B-Instruct-GGUF (ggml-org) | 7B | No disponible | GGUF, llama.cpp / otros motores GGUF | No disponible en la informacion | Hugging Face (modelo base) |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 7B | 65536 configurado (`-c 65536`) | GGUF, llama.cpp | No disponible en la informacion | Referencia de comparacion en la model card |

La comparativa se limita al mismo modelo base en distintos formatos y motores; no se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port c78994a957` con backports de runtime; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia y es necesario compilar `loom-serve` desde ese commit.
- El paquete solo funciona en hardware AMD gfx1151 y gfx1201 de 16 GB; no hay soporte documentado para otras GPUs.
- El prefill empeora respecto a llama.cpp a partir de 2k tokens (-15 %) y llega a -80 % a 32k, por lo que cargas con prompts muy largos son menos eficientes que en llama.cpp.
- La decodificacion especulativa no esta disponible: el GGUF no incluye cabecera MTP ni hay drafter publicado para este modelo exacto.
- Las mediciones se hicieron en runners DevLab que varian entre sesiones y con un unico ajuste de configuracion por motor, sin barrido de parametros.
- No hay datos publicados de benchmarks de calidad ni de sesgos o tasas de alucinacion en la informacion disponible.
- La licencia MIT del paquete no sustituye a las condiciones del modelo base; no se detallan en la informacion disponible las condiciones de uso del checkpoint Qwen2.5-VL-7B-Instruct.
- El numero de descargas (75) y de likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen2.5-VL-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50087264156
- `info.json` con throughput y fuentes de medida: incluido en el repositorio de Hugging Face
