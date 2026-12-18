# loom-draft/ggml-org-Qwen3-1.7B-loom

## Resumen

`loom-draft/ggml-org-Qwen3-1.7B-loom` es un paquete de despliegue para AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `ggml-org/Qwen3-1.7B-GGUF` (concretamente `Qwen3-1.7B-Q4_K_M.gguf`) en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (sin LLM en el bucle) y pensados para ejecutarse sobre ROCm/hrx-system.

El objetivo es servir Qwen3-1.7B en hardware AMD de consumo y gama alta: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). El paquete incluye presets de memoria, servidor compatible con la API de chat completions (`loom-serve`) y mediciones comparativas frente a llama.cpp ROCm en Strix Halo.

Su relevancia es de infraestructura: permite ejecutar un modelo de 1.7B en GPU AMD con un runtime alternativo a llama.cpp y con un formato de despliegue reproducible. Es un borrador de runtime (build `c78994a957` de loom-port contra hrx-system `4804a0259e`), y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B, segun el checkpoint base) |
| Parametros totales | 1.7B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (unico GGUF empaquetado) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-1.7B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Qwen3-1.7B-Q4_K_M.gguf` de `ggml-org/Qwen3-1.7B-GGUF` y lo compila a programas `.loom` mediante `loom-port`. Por tanto, la arquitectura subyacente es la del checkpoint Qwen3-1.7B (transformer denso de 1.7B parametros, cuantizado a Q4_K_M), y no hay datos de entrenamiento, tokens vistos, composicion del dataset ni fases de RLHF/DPO en la informacion disponible.

La innovacion tecnica esta en el runtime: `loom-serve` expone una API compatible con `/v1/chat/completions`, permite configurar el dispositivo (`amdgpu://`), el presupuesto de memoria (`--memory_bytes`), el tamano de slabs de estado y pesos (`--state_slab_bytes`, `--weight_slab_bytes`) y el modo de espera activa de completions (`completion_spin_ns=4294967295`). El paquete incluye dos presets: `chat` para Strix Halo (gfx1151) y `chat-16gb` para gfx1201 de 16 GB, con `--pool_backing=fixed` en el primero para reservar el pool de memoria por adelantado.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con chat completions.
- Razonamiento, codigo y matematicas: heredados del checkpoint Qwen3-1.7B (no se detallan en la informacion disponible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.
- Ejecucion en GPU AMD mediante ROCm/hrx-system, con presets de memoria por dispositivo.

## Casos de uso

- Servicio local de chat en Strix Halo: con el preset `chat` y `loom-serve`, se levanta un endpoint `/v1/chat/completions` en `127.0.0.1:8080` para asistentes locales sin salida a la nube, aprovechando los 128.6 tok/s de decode a 2k de contexto medidos.
- Prototipado de aplicaciones sobre API OpenAI-compatible: el endpoint acepta el formato estandar de mensajes (`role`/`content`) y el nombre de modelo `Qwen/Qwen3-1.7B`, por lo que se puede apuntar un cliente existente al servidor local sin cambios de codigo.
- Evaluacion de runtimes en GPU AMD: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts, con metricas de decode y prefill documentadas.
- Despliegue en Radeon de 16 GB (RX 9070 XT, RX 9070): el preset `chat-16gb` fija un presupuesto de memoria de 15.000.000.000 bytes y slabs de 4 MiB (estado) y 64 MiB (pesos), adecuado para equipos con 16 GB de VRAM.
- Procesado de documentos largos: el prefill medido en Strix Halo alcanza 6315.6 tok/s con un documento de 2k, lo que permite alimentar prompts largos en tareas de resumen o extraccion.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/ggml-org-Qwen3-1.7B-loom`, aunque el propio autor advierte de que las versiones publicadas de Lemonade todavia no pueden servirlo.
- Reproduccion de builds de runtime: al estar generado con un commit concreto de `loom-port`, sirve como artefacto de referencia para validar builds de `loom-serve` en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si hay mediciones de rendimiento del runtime en Strix Halo (gfx1151), a 85 W, comparadas con llama.cpp ROCm `llamacpp-rocm/b1411`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 145.8 | -1 % |
| Decode tok/s, contexto 2k | 128.6 | +4 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 5903.6 | +15 % |
| Prefill tok/s, documento 2k | 6315.6 | +33 % |
| Prefill tok/s, documento 8k | no medido | no medido |
| Prefill tok/s, documento 16k | no medido | no medido |
| Prefill tok/s, documento 32k | no medido | no medido |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | n/a | n/a |

Metodologia: mismo GGUF, mismo runner de AMD DevLab Dispatch, mismos prompts; Loom con espera activa; mediana de 6 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ninguno de los dos motores; sin drafting (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo). Medido el 2026-12-17 en un runner Strix Halo (X2-LA03-S01-D05) con Linux, hrx-loom `loom-serve` de loom-port `c78994a957` (hrx-system `4804a02`). Un margen dentro de +-3 % se considera empate. Roofline no calculado. En Radeon gfx1201 de 16 GB el paquete sirve, pero el rendimiento no esta medido todavia.

## Requisitos de hardware

- VRAM estimada: el preset para gfx1201 fija `--memory_bytes=15000000000` (unos 15 GB), mas slabs de 4 MiB para estado y 64 MiB para pesos; el preset de Strix Halo usa `--pool_backing=fixed` sin cifra de memoria en la informacion disponible.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, en las dos familias anteriores; no hay datos para otras GPU AMD ni para NVIDIA.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull`), con `loom-fetch` para descargar el preset. Hasta que una release de hrx-loom incluya el commit `c78994a957`, hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: en Strix Halo a 85 W, 145.8 tok/s de decode en prompt corto, 128.6 tok/s a 2k de contexto, 5903.6 tok/s de prefill con 1k y 6315.6 tok/s con 2k. En gfx1201 no hay mediciones.

## Comparativa con modelos similares

No hay comparativa de calidad publicada. A nivel de empaquetado y runtime, la referencia directa es el propio checkpoint base servido con llama.cpp ROCm:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1411 |
|---|---|---|
| Modelo | Qwen3-1.7B Q4_K_M | Qwen3-1.7B Q4_K_M |
| Formato | `.loom` + `model.json` | GGUF directo |
| Decode corto (Strix Halo) | 145.8 tok/s | referencia (-1 % para Loom) |
| Decode 2k (Strix Halo) | 128.6 tok/s | referencia (+4 % para Loom) |
| Prefill 2k (Strix Halo) | 6315.6 tok/s | referencia (+33 % para Loom) |
| Licencia | MIT | MIT (heredada del modelo) |
| Madurez | borrador de runtime | release estable |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Cobertura de hardware limitada: solo hay presets y mediciones para Strix Halo (gfx1151) y gfx1201 de 16 GB; en gfx1201 el rendimiento no esta medido.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares, ni informacion sobre sesgos o riesgo de alucinacion en la informacion disponible.
- Idiomas no declarados: el campo de idiomas del repo esta vacio; no se puede confirmar soporte multilingue.
- Contexto no declarado: la longitud de contexto del modelo no aparece en la informacion disponible (el ejemplo de llama.cpp usa 65536).
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Uso comercial: la licencia MIT del paquete lo permite, pero conviene verificar la licencia del checkpoint base Qwen3-1.7B antes de distribuirlo.
- El endpoint se sirve en `127.0.0.1:8080` por defecto; para exponerlo en red hay que anadir control de acceso.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos compartidos puede ser preferible desactivarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-1.7B-loom
- Checkpoint base: https://huggingface.co/ggml-org/Qwen3-1.7B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50087275146
