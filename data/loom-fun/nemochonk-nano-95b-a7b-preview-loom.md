# loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom

## Resumen

NemoChonk-Nano-95B-A7B-Preview-loom es un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) publicado por el usuario loom-fun para servir el checkpoint GGUF `NemoChonk-Nano-95B-A7B-Preview-MXFP4_MOE.gguf` en GPUs AMD mediante el runtime `loom-serve`. No es un modelo entrenado desde cero: el repositorio empaqueta un GGUF preexistente (publicado por el mismo autor como `loom-fun/NemoChonk-Nano-95B-A7B-Preview-GGUF`) junto con presets de ejecución optimizados para el SoC AMD Ryzen AI Max+ 395 ("Strix Halo", gráfica Radeon 8060S).

El interés del paquete es de infraestructura más que de modelado: ofrece una alternativa a llama.cpp en GPUs AMD con mediciones reproducibles de decodificación y prefill. Según la model card, la decodificación alcanza 36,0 tok/s en prompt corto (101 % del techo roofline modelado), 35,1 tok/s con 2k de contexto y 34,0 tok/s con 32k, mientras que el prefill se sitúa en torno a 1309-1384 tok/s, aproximadamente un 31-37 % del roofline. Frente a llama.cpp Vulkan, el margen reportado es de +7 % en decodificación y +120 % en prefill de 2k.

El nombre indica una arquitectura MoE con 95B de parámetros totales y 7B activos (sufijo A7B), cuantizada en MXFP4 para expertos, aunque la ficha del modelo base no está disponible en la información proporcionada para confirmar los detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A7B y del nombre del GGUF `MXFP4_MOE`); detalles no disponibles |
| Parametros totales | 95B (segun el nombre del modelo) |
| Parametros activos | 7B (segun el sufijo A7B) |
| Longitud de contexto | 128k (preset `chat-128k`); 4x8k en preset `chat-4x8k` |
| Tipos de cuantizacion | MXFP4 para pesos MoE (GGUF `MXFP4_MOE`); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (checkpoint base) y paquete Loom (`.loom` + `model.json`) |
| Tamano del repo | 0.0 GB (el paquete no incluye los pesos; se descargan con `loom-fetch`) |
| Modelo base | loom-fun/NemoChonk-Nano-95B-A7B-Preview-GGUF |
| Runtime | hrx-loom 0.3.0 (hrx-system e2c41a7), backend IREE |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El paquete no documenta el entrenamiento del modelo subyacente: la model card describe únicamente el empaquetado y las mediciones de rendimiento. Por el nombre del checkpoint (`NemoChonk-Nano-95B-A7B-Preview-MXFP4_MOE.gguf`) se deduce una arquitectura de mezcla de expertos con 95B de parámetros totales y 7B activos, cuantizada en MXFP4 para los expertos. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones de atención.

Lo que sí documenta la model card es la capa de ejecución: el paquete Loom incluye presets (`chat-128k`, `chat-4x8k`) y programas `.loom` generados con el flujo `loom-skills` sobre una máquina AMD Ryzen AI Max+ 395 con Radeon 8060S. El runtime `loom-serve` (IREE) soporta espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No hay cabezal MTP en el GGUF ni drafter publicado, por lo que la decodificación especulativa no está disponible; la fila de drafting del benchmark aparece como "n/a".

## Capacidades

- Generación de texto conversacional mediante API compatible con `/v1/chat/completions`.
- Parámetro `reasoning_effort` (por ejemplo, `low`) en las peticiones, lo que sugiere soporte de modo de razonamiento configurable.
- Contexto efectivo de hasta 128k tokens en el preset `chat-128k`.
- Servicio concurrente: el preset `chat-4x8k` soporta 4 flujos paralelos de 8k de contexto cada uno.
- Tool calling, function calling, capacidades de agente, visión, audio y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de chat en un equipo con Ryzen AI Max+ 395: el paquete permite levantar un endpoint OpenAI-compatible en la iGPU Radeon 8060S con `loom-serve`, sin depender de CUDA ni de una GPU discreta, a unos 36 tok/s de decodificación.
- Procesamiento de documentos largos: con 128k de contexto y un prefill de ~1309 tok/s con 32k de entrada, es viable resumir o extraer información de documentos extensos en una sola pasada.
- Atención al cliente automatizada multi-turno: el contexto de 128k permite mantener historiales largos y el modo `reasoning_effort` ajustable permite equilibrar latencia y calidad de respuesta.
- Evaluación comparativa de runtimes en AMD: el paquete incluye metodología y mediciones frente a llama.cpp Vulkan y ROCm, útil para decidir entre `loom-serve` y llama.cpp en Strix Halo.
- Servicio concurrente de baja carga: el preset `chat-4x8k` con 60,3 tok/s agregados en 4 flujos sirve para pequeños equipos o entornos de desarrollo compartidos.
- Prototipado de pipelines de inferencia MoE cuantizada en MXFP4: sirve como referencia reproducible para medir el efecto de la cuantización de expertos en hardware AMD integrado.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (Ubuntu 24.04, hrx-loom 0.3.0, 2026-12-17). Valores medianos de 1 sesión; sin intervalo de confianza.

| Metrica | Loom | llama.cpp Vulkan | Margen vs mejor llama.cpp | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 36,0 | 33,5 | +7 % | 35,7 | 101 % |
| Decode tok/s, contexto 2k | 35,1 | no disponible | no disponible | 35,6 | 99 % |
| Decode tok/s, contexto 32k | 34,0 | no disponible | no disponible | 34,3 | 99 % |
| Prefill tok/s, documento 1k | 1308,9 | no disponible | no disponible | 4226,3 | 31 % |
| Prefill tok/s, documento 2k | 1383,5 | 629,7 | +120 % | 4199,7 | 33 % |
| Prefill tok/s, documento 8k | 1360,9 | no disponible | no disponible | 4047,1 | 34 % |
| Prefill tok/s, documento 16k | 1340,6 | no disponible | no disponible | 3860,1 | 35 % |
| Prefill tok/s, documento 32k | 1309,2 | no disponible | no disponible | 3533,6 | 37 % |
| 4 flujos, tok/s agregados (sin drafting) | 60,3 | no disponible | no disponible | 142,7 | 42 % |
| 4 flujos con drafting | n/a | n/a | n/a | n/a | n/a |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Datos adicionales de `llama-bench` (mediana de 3 repeticiones) reportados en la model card:

| Benchmark | Loom (chat-128k) | llama.cpp Vulkan (d=0) | llama.cpp Vulkan (d=8192) |
|---|---|---|---|
| pp512 | 1105,2 | 578,2 | 533,4 |
| pp2048 | 1539,96 | 629,7 | 602,2 |
| pp4096 | 1427,69 | no disponible | no disponible |
| tg128 | 36,64 | 33,5 | 32,3 |

Notas de metodología: llama.cpp ROCm no está soportado en ROCm 7.2 por un bug del compilador clang; la única línea base GPU de llama.cpp en Strix Halo es Vulkan (commit 14e7c7ad, RADV GFX1151). No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo), 120 W de consumo medido en carga, 2,757 GHz.
- VRAM: no disponible de forma explícita; un MoE de 95B en MXFP4 requiere del orden de decenas de GB de memoria unificada, aunque la información proporcionada no da la cifra exacta.
- GPU recomendadas: el paquete está dirigido específicamente a AMD Strix Halo (gfx1151). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en el SoC integrado mencionado; no hay confirmación para GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (IREE) con `hrx-loom[hf]==0.3.0`; el GGUF base también puede servirse con llama.cpp Vulkan. llama.cpp ROCm no está soportado en ROCm 7.2.
- Latencia y throughput: decodificación de 34-36 tok/s en un flujo; 60,3 tok/s agregados con 4 flujos; prefill de ~1309-1384 tok/s.
- En hosts con memlock de 8 MiB, la model card recomienda lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o elevar `ulimit -l`.

## Comparativa con modelos similares

No hay información suficiente para comparar con modelos de la misma categoría (MoE de ~95B con 7B activos). La única comparación disponible es de runtime, no de modelo:

| Aspecto | NemoChonk-Nano-95B-A7B-Preview-loom | llama.cpp Vulkan (mismo GGUF) | llama.cpp ROCm (mismo GGUF) |
|---|---|---|---|
| Runtime | loom-serve 0.3.0 (IREE) | llama.cpp commit 14e7c7ad | No soportado en ROCm 7.2 |
| Decode prompt corto (tok/s) | 36,0 | 33,5 | no disponible |
| Prefill 2k (tok/s) | 1383,5 | 629,7 | no disponible |
| 4 flujos agregados (tok/s) | 60,3 | no disponible | no disponible |
| Licencia | other | según llama.cpp | según llama.cpp |

## Limitaciones y advertencias

- El repositorio no contiene los pesos (tamaño 0.0 GB); hay que descargarlos del GGUF base con `loom-fetch`.
- La licencia es "other" y no se detallan sus términos en la información disponible; hay que consultar el repositorio base antes de cualquier uso comercial.
- Sin datos de idiomas soportados, sesgos ni tasas de alucinación.
- Las mediciones son de una única sesión (mediana de 1), sin intervalo de confianza; el margen de ruido admitido es de ±3 %.
- El margen de +7 % en decodificación se calcula frente a llama.cpp Vulkan, ya que la build ROCm no funciona en ROCm 7.2.
- La decodificación especulativa no está disponible: el GGUF no tiene cabezal MTP ni hay drafter publicado.
- El paquete está orientado a Strix Halo (gfx1151); el soporte en otras GPUs AMD o NVIDIA no está documentado.
- El prefill se queda en el 31-37 % del roofline modelado, por lo que el rendimiento en prompts largos está limitado por el motor más que por el modelo.
- En hosts con memlock bajo (8 MiB) hace falta un lanzamiento especial de `loom-serve` o elevar `ulimit -l`.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom
- Modelo base GGUF: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Papers citados en los tags: arxiv:2610.32057 y arxiv:2607.11976 (no verificados en la búsqueda web)
