# loom-fun-staging/unsloth-gemma-4-12B-it-loom

## Resumen

`loom-fun-staging/unsloth-gemma-4-12B-it-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/gemma-4-12B-it-GGUF` (variante `Q4_K_M`). El paquete lo publica la organizacion `loom-fun-staging` y esta orientado a dos aceleradores AMD concretos: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB). Se genera con el flujo de trabajo `loom-skills` y se sirve con `loom-serve`, el runtime del ecosistema Loom.

El modelo subyacente es Gemma 4 12B instruct, de Google, en cuantizacion Q4_K_M, con licencia MIT segun la model card. La relevancia de este paquete no esta en el modelo —que no se modifica— sino en el rendimiento del runtime: la model card reporta incrementos de hasta +79 % en decodificacion y +63 % en prefill frente a llama.cpp ROCm sobre Strix Halo, ademas de decodificacion especulativa con DFlash y una tasa de aceptacion de borradores del 64 %.

El repositorio tiene 0 GB y 0 descargas en el momento de la consulta, y las etiquetas indican `region:us`. No hay informacion sobre idiomas, pipeline ni detalles de entrenamiento en la informacion disponible; todo lo relativo al entrenamiento corresponde al modelo base de Google, no a este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, modelo base); el paquete Loom solo aporta artefactos de despliegue |
| Parametros totales | 12B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65 536 tokens en la configuracion de llama.cpp ROCm citada; el preset Loom no la explicita |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); el paquete se distribuye como programas `.loom` y `model.json` |
| Modelo base | unsloth/gemma-4-12B-it-GGUF |
| Runtime | hrx-loom 0.3.0 (`loom-serve`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | DFlash (Anbeeld/gemma4-12B-it-DFlash-GGUF, Q4_K_M), profundidad 3 en Loom |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: reutiliza el GGUF `gemma-4-12b-it-Q4_K_M.gguf` de Unsloth, derivado de Gemma 4 12B instruct de Google. Por tanto, la arquitectura es la del transformer Gemma 4 y los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) corresponden al modelo original de Google, sobre los que la informacion proporcionada no aporta ningun dato. La innovacion tecnica de este repositorio esta en el plano del runtime: presets de memoria (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y decodificacion especulativa con un modelo borrador DFlash especifico para Gemma 4 12B.

El paquete incluye dos presets, `chat` (Strix Halo) y `chat-r9700` (R9700), que se descargan con `loom-fetch` y se sirven con `loom-serve` exponiendo una API compatible con `/v1/chat/completions`. La model card documenta que el modo thinking es opcional y se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo thinking opcional, activable o desactivable por peticion a traves de `chat_template_kwargs`.
- Decodificacion especulativa con DFlash, con una tasa de aceptacion de tokens borrador del 64 % medida en Strix Halo.
- Servicio multi-stream: la model card reporta pruebas con 4 peticiones paralelas y throughput agregado.
- Contexto largo: las mediciones cubren prompts de hasta 32k tokens y la configuracion de llama.cpp usa 65 536 tokens.
- Capacidades del modelo base (codigo, matematicas, multilingue, tool calling): no disponible en la informacion proporcionada para este paquete.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU Strix Halo: el preset `chat` arranca con `loom-serve` y sirve una API OpenAI-compatible, adecuada para prototipos sin conexion a la nube.
- Despliegue en servidores con Radeon AI PRO R9700: el preset `chat-r9700` esta ajustado a los 32 GB de esa GPU, lo que permite servir el modelo Q4_K_M en un unico acelerador.
- Procesamiento de documentos largos: con contexto de hasta 32k tokens medido y 65 536 configurados en llama.cpp, encaja en tareas de resumen o extraccion sobre contratos, informes o transcripciones.
- Evaluacion comparativa de runtimes AMD: el paquete incluye metodologia y resultados frente a llama.cpp ROCm y Vulkan, util para equipos que deciden que motor usar en hardware AMD.
- Atencion a varios usuarios concurrentes: las pruebas de 4 streams con 107,2 tok/s agregados en Strix Halo permiten dimensionar un servicio de chat para un equipo pequeno.
- Integracion en pipelines con cliente HTTP: al exponer `/v1/chat/completions`, se puede conectar a frameworks de orquestacion que hablen el protocolo OpenAI, desactivando thinking cuando la latencia importa.
- Laboratorio de decodificacion especulativa: sirve para reproducir y medir la aceptacion de borradores DFlash con distintas profundidades (3 en Loom frente a 16 en llama.cpp).

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151), mismo GGUF y mismos prompts, medianas de 3 sesiones (4 streams: mediana de 2):

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 29,7 | 52,3 | +76 % | 69,4 | 75 % | 16,0 |
| Decode tok/s, contexto 2k | 27,9 | 40,9 | +46 % | 59,3 | 69 % | 14,5 |
| Decode tok/s, contexto 32k | 20,6 | 36,9 | +79 % | 64,2 | 57 % | 13,5 |
| Prefill tok/s, documento 1k | 662,1 | 1078,1 | +63 % | 1967,8 | 55 % | 536,5 |
| Prefill tok/s, documento 2k | 694,0 | 1129,1 | +63 % | 1928,0 | 59 % | 570,2 |
| Prefill tok/s, documento 8k | 687,3 | 1059,9 | +54 % | 1862,3 | 57 % | 574,3 |
| Prefill tok/s, documento 16k | 627,9 | 993,7 | +58 % | 1782,8 | 56 % | 531,1 |
| Prefill tok/s, documento 32k | 525,0 | 858,5 | +64 % | 1642,6 | 52 % | 450,6 |
| 4 streams, decode agregado | 79,4 | 107,2 | +33 % | 122,9 | 87 % | 80,4 |
| Decodificacion especulativa, borradores aceptados | — | 64 % | — | n/a | n/a | — |

Notas de metodologia de la model card: llama.cpp ROCm es `llamacpp-rocm/b1374`, llama.cpp Vulkan es `llamacpp-vulkan/b12211`; llama.cpp se midio el 2026-11-13 y Loom el 2026-11-30 en runners distintos del mismo tipo (AMD DevLab Dispatch Strix Halo), sin barrido de tuning en ninguno de los dos motores. En las filas de 1 stream se usa DFlash en ambos motores con profundidad 3 en Loom y 16 en llama.cpp. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso Q4_K_M de un modelo de 12B ronda los 7-8 GB, pero el pool de memoria del preset Loom no se detalla.
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- No se mencionan GPU de NVIDIA ni consumer de otras marcas; el paquete esta construido sobre el runtime AMD `hrx-loom`.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` del preset (`chat` o `chat-r9700`) y `loom-serve --model=... --pool_backing=fixed`.
- Throughput medido en Strix Halo: 52,3 tok/s en decodificacion con prompt corto, 36,9 tok/s a 32k de contexto, 107,2 tok/s agregados con 4 streams y entre 858 y 1129 tok/s de prefill.
- No hay datos de latencia ni throughput para la R9700 en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Gemma 4 12B Q4_K_M + Loom) | 12B | 65 536 en llama.cpp; preset Loom no disponible | 52,3 tok/s decode (Strix Halo) | MIT | Hugging Face, 0 descargas |
| Gemma 4 12B it GGUF (Unsloth) servido con llama.cpp ROCm | 12B | 65 536 | 29,7 tok/s decode (Strix Halo) | MIT | Hugging Face |
| Gemma 4 12B it GGUF servido con llama.cpp Vulkan | 12B | 36 864 (1 stream) | 16,0 tok/s decode (Strix Halo) | MIT | Hugging Face |
| Otras alternativas de 12B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al mismo checkpoint servido con distintos motores, que es lo unico documentado. No se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 GB y 0 descargas: es un paquete en staging, sin evidencia de uso en produccion.
- Solo cubre hardware AMD concreto (Strix Halo y R9700); no es portable a otras GPU sin adaptar el preset.
- Las mediciones comparan sesiones distintas (llama.cpp el 2026-11-13, Loom el 2026-11-30) y la propia model card advierte de que los runners difieren entre sesiones y de que no se re-midio llama.cpp para este paquete.
- La licencia MIT se declara en la model card, pero los pesos derivan de Gemma 4 de Google; conviene verificar las condiciones de uso del modelo base antes de un despliegue comercial.
- No hay datos de sesgos, alucinacion ni calidad multilingue especificos de este paquete; dependen del modelo base y no se documentan aqui.
- El modo thinking esta activado por defecto en el modelo base segun la plantilla de chat; hay que desactivarlo explicitamente si se busca minima latencia.
- La cuantizacion Q4_K_M implica perdida de precision frente a pesos completos; no se publican evaluaciones de calidad que la cuantifiquen.
- El paquete depende de `hrx-loom==0.3.0` y de un commit de `hrx-system` no identificado, lo que introduce riesgo de deriva de versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-gemma-4-12B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-12B-it-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Run de medicion de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46521588165
- Run de medicion de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300399
- Modelo borrador DFlash: Anbeeld/gemma4-12B-it-DFlash-GGUF (referenciado en la model card, sin URL directa en la informacion disponible)
