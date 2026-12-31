# Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom

## Resumen

Gemma 4 E2B-it es un modelo de generacion de texto conversacional desarrollado por Google, distribuido aqui como paquete de cuantizacion para GPUs AMD RDNA4 mediante la libreria `hrx-loom` (v0.3.0). El repositorio, publicado por Kawlyn, no contiene pesos propios: empaqueta el GGUF oficial de Unsloth (`gemma-4-E2B-it-Q4_K_M.gguf`, 3,11 GB) junto con un segundo fichero de Multi-Token Prediction (`mtp-gemma-4-E2B-it.gguf`, 97,8 MB) para habilitar decodificacion especulativa nativa con `draft_depth=3`.

El paquete esta optimizado para las nuevas GPU AMD Radeon RX 9070 XT (16 GB) y RX 9060 (8 GB), con arquitectura RDNA4 y target `gfx1201`, e incluye perfilado de memoria y streaming de Per-Layer Embeddings (PLE) especifico para esa familia. Segun los datos del autor en una RX 9070 XT, el modelo alcanza 247-357 tok/s en decodificacion, hasta 16,1K tok/s en prefill y 11,0 ms de Time To First Token con `draft_depth=3`, con presets de 32K de contexto tanto para tarjetas de 16 GB como de 8 GB.

Su relevancia actual es practica: demuestra que la decodificacion especulativa MTP y los presets afinados de contexto largo permiten que un modelo de ~4,6B de parametros totales con cuantizacion Q4_K_M ofrezca un rendimiento de servidor de inferencia serio en GPUs de consumo AMD, un segmento historicamente mal cubierto por ROCm y llama.cpp. Se distribuye bajo licencia Apache 2.0 con compatibilidad con endpoints y despliegue via Lemonade Server o `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Token Prediction (MTP) y Per-Layer Embeddings (PLE); detalles internos del backbone no disponibles |
| Parametros totales | 4.647.450.147 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (32.768 tokens en presets `chat-16gb` y `chat-8gb`) |
| Tipos de cuantizacion | Q4_K_M (pesos principales) + Q8_0 (MTP); uso de imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-E2B-it-Q4_K_M.gguf`, `mtp-gemma-4-E2B-it.gguf`); empaquetado como Loom package (`hrx-loom`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B-it en version instruct, cuyos pesos completos se descargan del snapshot `0314792d7f1f7e229411f620751375812bb9faf2` de `unsloth/gemma-4-E2B-it-GGUF`. La innovacion de este paquete es la integracion de un modulo MTP cuantizado en Q8_0 (97,8 MB) que permite usar decodificacion especulativa con `draft_depth=3` de forma nativa dentro de `hrx-loom`, sin depender de un modelo drafter separado. Ademas, se habilita streaming de Per-Layer Embeddings (PLE) para reducir el footprint de memoria.

Los datos de entrenamiento del modelo original (composicion del dataset, numero de tokens, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se detalla la arquitectura interna del backbone de Gemma 4 (atencion, capas, dimensiones). La informacion disponible confirma unicamente el uso de cuantizacion con matriz de importancia (imatrix), el pipeline `text-generation` y la naturaleza conversacional del modelo (tag `conversational`).

## Capacidades

- Generacion de texto conversacional multi-turno, con contexto de 32K tokens.
- Decodificacion especulativa acelerada mediante Multi-Token Prediction (`draft_depth=3`).
- Servicio de inferencia local sobre GPU AMD RDNA4 (RX 9070 XT y RX 9060), con presets optimizados de memoria.
- Compatibilidad con endpoints HTTP (`endpoints_compatible`, `--listen=127.0.0.1:8080 --workers=8`).
- Integracion con Lemonade Server via `lemonade pull`.
- Soporte de prefill de contexto largo (medido hasta 8K tokens en los benchmarks del autor).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Servidor de inferencia local en estaciones de trabajo con GPU AMD Radeon RX 9070 XT o RX 9060: el paquete trae presets `chat-16gb` y `chat-8gb` con 32K de contexto, por lo que se puede desplegar un endpoint compatible con API de chat sin ajustar manualmente memoria ni slab de estados.
- Asistentes conversacionales de contexto medio (hasta 32K tokens): permite mantener conversaciones de varios turnos con historial extenso, con TTFT de 11,0 ms medido en peticiones cortas en RX 9070 XT.
- Generacion de codigo interactiva: el escenario `code` del benchmark reporta 357,4 tok/s con Loom MTP frente a 163,0 tok/s con `llama-mtp`, lo que reduce el tiempo de respuesta en autocompletado y generacion asistida de codigo en IDE.
- Procesamiento de prompts largos: con 16.052 tok/s de prefill en el caso `8k_dec`, es adecuado para tareas de resumen, extraccion de informacion o analisis de documentos largos embebidos en el contexto.
- Entornos de evaluacion e investigacion sobre decodificacion especulativa: el paquete sirve como caso reproducible para comparar MTP con `draft_depth=3` frente a `llama.cpp` ROCm `draft-mtp` en el mismo hardware.
- Prototipado de aplicaciones que dependen de endpoints compatibles: la flag `endpoints_compatible` y `loom-serve --listen` permiten exponer el modelo como servicio HTTP para integrarlo con clientes existentes sin adaptar el codigo de aplicacion.
- Despliegue en hardware de 8 GB: el preset `chat-8gb` con `--memory_bytes=7500000000`, `ctx=32768`, `rows=1`, `pf=512` y `d=3` permite mantener contexto completo en una RX 9060, algo habitual en equipos personales.

## Benchmarks y rendimiento

Resultados publicados por el autor en RX 9070 XT, comparando Loom MTP (`d=3`) frente a `llama.cpp` ROCm `b12973` con `draft-mtp` habilitado:

| Caso | Loom TTFT (ms) | llama-mtp TTFT (ms) | Loom dec (tok/s) | llama-mtp dec (tok/s) | Loom pp (tok/s) | llama-mtp pp (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 11,0 | 191,1 | 129,3 | 34,0 | 1908,2 | 109,9 |
| `essay` | 11,4 | 450,9 | 247,0 | 103,1 | 2459,3 | 62,1 |
| `code` | 13,9 | 25,9 | 357,4 | 163,0 | 2442,5 | 1311,1 |
| `1k_pp` | 74,6 | 95,2 | 222,1 | 74,4 | 13691,2 | 10719,8 |
| `2k_dec` | 132,5 | 165,1 | 199,4 | 96,8 | 15338,3 | 12311,9 |
| `8k_pp` | 563,0 | 604,8 | 168,8 | 81,0 | 14245,8 | 13262,6 |
| `8k_dec` | 500,5 | 605,5 | 289,6 | 127,6 | 16052,1 | 13269,1 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni evaluaciones academicas equivalentes del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M ocupan 3,11 GB y el modulo MTP 97,8 MB; el preset de 16 GB se ejecuta con `--memory_bytes=15000000000` y el de 8 GB con `--memory_bytes=7500000000`, con `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`.
- GPU recomendadas: AMD Radeon RX 9070 XT (16 GB, RDNA4, `gfx1201`) para el preset `chat-16gb`; AMD Radeon RX 9060 (8 GB) para `chat-8gb` con `ctx=32768`, `rows=1`, `pf=512`, `d=3`.
- Cabe en GPU de consumo: si, en ambas tarjetas AMD citadas; no hay datos para GPU NVIDIA en esta configuracion de Loom.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom`) y `loom-serve` standalone con `--device='amdgpu://?completion_spin_ns=4294967295' --workers=8`.
- Latencia y throughput medidos en RX 9070 XT: TTFT de 11,0-13,9 ms en prompts cortos y 563,0 ms en `8k_pp`; decodificacion entre 129,3 y 357,4 tok/s; prefill entre 1908,2 y 16052,1 tok/s segun caso.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento (decodificacion, RX 9070 XT) | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Gemma 4 E2B-it Q4_K_M + MTP (Loom) | 4.647.450.147 | 32K | 129,3-357,4 tok/s (MTP `d=3`) | Apache 2.0 | Hugging Face, via Lemonade o `loom-serve` |
| Gemma 4 E2B-it Q4_K_M (llama.cpp ROCm `b12973`, `draft-mtp`) | no disponible | no disponible | 34,0-163,0 tok/s | Apache 2.0 | GGUF de Unsloth |
| Otros modelos de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos numericos en la informacion disponible es la del propio autor entre el paquete Loom y `llama.cpp` ROCm `b12973` sobre el mismo modelo base.

## Limitaciones y advertencias

- Los pesos no se alojan en este repositorio; se descargan de `unsloth/gemma-4-E2B-it-GGUF` en el snapshot `0314792d7f1f7e229411f620751375812bb9faf2`, por lo que la reproducibilidad depende de que ese snapshot siga disponible.
- La configuracion esta orientada a GPU AMD RDNA4 (`gfx1201`); no hay datos de rendimiento ni de compatibilidad con GPU NVIDIA, Apple Silicon u otras arquitecturas.
- Los benchmark publicados proceden exclusivamente del autor y no incluyen evaluaciones academicas (MMLU, HumanEval, GSM8K); no se dispone de validacion independiente.
- El numero de descargas (41) y de likes (0) es muy bajo, y la fecha de creacion es del 24 de diciembre de 2026, por lo que el paquete no tiene todavia un historial amplio de uso en produccion.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Los datos de entrenamiento del modelo base, sus sesgos conocidos y su riesgo de alucinacion no estan documentados en este repositorio; deben consultarse en la model card original de Gemma 4 E2B-it.
- Los parametros de memoria de los presets (`--memory_bytes`, slabs) estan calibrados para RX 9070 XT y RX 9060; usarlos con otras tarjetas puede provocar errores de asignacion o inestabilidad.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar los terminos adicionales del modelo base original antes de desplegarlo en productos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Revision de pesos: `0314792d7f1f7e229411f620751375812bb9faf2`
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
