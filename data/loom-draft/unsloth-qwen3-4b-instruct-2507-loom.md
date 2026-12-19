# loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom

## Resumen

Paquete Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/Qwen3-4B-Instruct-2507-GGUF`, concretamente la variante `Qwen3-4B-Instruct-2507-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y esta pensado para GPUs AMD de la clase Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). El paquete se genera con la herramienta `loom-port`, sin bucle de LLM en la generacion.

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros de la familia Qwen3 de Alibaba, en su revision instruct de julio de 2025. Este repositorio no aporta pesos nuevos ni fine-tuning: su valor esta en el formato de despliegue y en las mediciones de rendimiento frente a llama.cpp ROCm sobre hardware AMD.

Es relevante ahora porque el ecosistema Loom (hrx-system, `loom-serve`, Lemonade) propone una via de ejecucion nativa en GPUs AMD con presupuesto de memoria explicito y slab allocators, y este paquete sirve como referencia reproducible de rendimiento (decode y prefill) en Strix Halo y gfx1201.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (heredados del modelo base; no se detalla en la ficha) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; en gfx1201 16 GB el paquete sirve hasta 76.800 tokens por peticion con `--memory_bytes=15000000000` |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (Unsloth Dynamic 4-bit) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | `unsloth/Qwen3-4B-Instruct-2507-GGUF` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Runtime | hrx-loom 0.3.0 (con backports de loom-port `c78994a957`); `loom-serve`, Lemonade |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de Qwen3-4B en su variante Instruct-2507, con 4.000 millones de parametros y una ventana de contexto nativa de 262.144 tokens. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card de Qwen3-4B-Instruct-2507 y no aparecen en este repositorio.

La innovacion de este paquete es de despliegue, no de entrenamiento: `loom-port` compila el GGUF en programas `.loom` con un `model.json` que define presets de memoria. El runtime `loom-serve` expone una API compatible con `/v1/chat/completions` y permite fijar el presupuesto de memoria (`--memory_bytes`), el slab de estado (`--state_slab_bytes`) y el slab de pesos (`--weight_slab_bytes`), ademas de `--pool_backing=fixed` para reservar el pool por adelantado. La espera activa de finalizaciones de GPU se controla con `completion_spin_ns=4294967295`.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento y matematicas (capacidades heredadas de Qwen3-4B-Instruct-2507; no se detallan en esta ficha).
- Generacion de codigo (heredada del modelo base; no verificada aqui).
- Contexto largo: hasta 262.144 tokens nativos y hasta 76.800 tokens por peticion en gfx1201 16 GB.
- Servicio HTTP compatible con la API de chat completions de OpenAI.
- Ejecucion nativa en GPUs AMD (Strix Halo gfx1151 y Radeon gfx1201 16 GB) mediante `loom-serve`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en Strix Halo: el paquete se sirve con `loom-serve` y ofrece decodificacion de 73,2 tok/s en prompt corto y 65,6 tok/s tras 2k de contexto, suficiente para uso interactivo en un equipo de escritorio sin GPU dedicada.
- Procesamiento de documentos largos en gfx1201 16 GB: con el preset `chat-16gb` y `--memory_bytes=15000000000` se pueden atender peticiones de hasta 76.800 tokens, util para resumir o consultar documentos extensos en una RX 9070 XT.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm (`llamacpp-rocm/b1411`), por lo que sirve como banco de pruebas para medir decode y prefill en Strix Halo.
- Integracion en pipelines con Lemonade: `lemonade pull loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom` permite desplegar el modelo desde el gestor de Lemonade y consumirlo por HTTP.
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` en `127.0.0.1:8080` permite reutilizar clientes existentes sin cambios de codigo.
- Servicio de chat multiusuario limitado: el benchmark incluye una fila de 4 streams agregados, lo que indica que el runtime soporta peticiones concurrentes, aunque el dato de throughput agregado no se registro.
- Inferencia en entornos con presupuesto de memoria estricto: los parametros `--memory_bytes`, `--state_slab_bytes` y `--weight_slab_bytes` permiten acotar el consumo de VRAM de forma explicita, util en GPUs de 16 GB compartidas con el escritorio.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (gfx1151), limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; diferencias dentro de +-3 % se consideran empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 73,2 | +0 % |
| Decode tok/s, contexto 2k | 65,6 | +2 % |
| Decode tok/s, contexto 32k | 26,9 | -6 % |
| Prefill tok/s, documento 1k | 678,2 | -70 % |
| Prefill tok/s, documento 2k | 408,2 | -81 % |
| Prefill tok/s, documento 8k | 121,6 | -93 % |
| Prefill tok/s, documento 16k | 58,9 | -96 % |
| Prefill tok/s, documento 32k | 28,7 | -97 % |
| 4 streams, decode agregado | no registrado | no registrado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia: valores medianos de 3 sesiones; sin drafting en ninguno de los dos motores (el drafter DFlash de Qwen3-4B se entreno para Qwen3-4B, no para Instruct-2507); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa; medicion del 2026-12-18 en el runner X2-LA03-S03-D06. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset `chat-16gb` esta disenado para GPUs de 16 GB (RX 9070 XT, RX 9070) con `--memory_bytes=15000000000`; en Strix Halo (memoria unificada) se usa el preset `chat` con `--pool_backing=fixed`.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU consumer: si, en las Radeon gfx1201 de 16 GB y en equipos Strix Halo; no hay datos para GPUs NVIDIA.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 con backports de loom-port `c78994a957`) y Lemonade; la comparativa usa llama.cpp ROCm como alternativa.
- Throughput estimado en Strix Halo a 85 W: 73,2 tok/s de decode en prompt corto, 65,6 tok/s a 2k, 26,9 tok/s a 32k; prefill de 678,2 tok/s en 1k y 28,7 tok/s en 32k.
- Latencia: no disponible de forma explicita; se puede derivar del throughput de prefill y decode.
- Aviso de runtime: los programas se generaron con un commit de loom-port que no esta incluido en hrx-loom 0.3.0 publicado ni en Lemonade; hasta que haya una release con esa revision hay que compilar `loom-serve` desde el commit `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3-4B-Instruct-2507 UD-Q4_K_XL, Loom) | 4B | 262.144 nativos; 76.800 en gfx1201 16 GB | `.loom` + GGUF | MIT | Runtime Loom; decode a la par de llama.cpp, prefill muy inferior |
| `unsloth/Qwen3-4B-Instruct-2507-GGUF` | 4B | 262.144 | GGUF | MIT | Mismo checkpoint; sirve con llama.cpp, Ollama, vLLM |
| llama.cpp ROCm `b1411` con el mismo GGUF | 4B | 65.536 configurado en el benchmark | GGUF | MIT (del modelo) | Mejor prefill en Strix Halo (+70 % a +97 %), decode similar |
| Qwen3-4B (revision original) | 4B | 32.768 nativos (ampliable) | safetensors, GGUF | Apache 2.0 | Generacion anterior; no disponible en esta busqueda para comparar cifras |

## Limitaciones y advertencias

- El paquete es un draft: requiere `loom-serve` compilado desde el commit `c78994a957` de loom-port; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlo todavia.
- El prefill es entre un 70 % y un 97 % mas lento que llama.cpp ROCm en Strix Halo, lo que penaliza cargas con prompts largos (RAG, documentos extensos).
- El decode a 32k de contexto cae a 26,9 tok/s (-6 % frente a llama.cpp).
- En gfx1201 16 GB el contexto efectivo por peticion se limita a 76.800 tokens frente a los 262.144 nativos, por el presupuesto de memoria.
- Sin decodificacion especulativa: el drafter DFlash de Qwen3-4B no es compatible con Instruct-2507.
- No hay datos de calidad (benchmarks academicos) ni de sesgos en la informacion proporcionada; el riesgo de alucinacion es el propio de un modelo de 4B.
- Idiomas soportados no documentados en esta ficha; consultar la model card de Qwen3-4B-Instruct-2507.
- Licencia MIT declarada en el repositorio; verificar que el modelo base mantiene compatible su licencia para uso comercial.
- Tamano del repo reportado como 0,0 GB en los metadatos, lo que sugiere que los artefactos pueden no estar completamente indexados o que la medicion es incompleta.
- Los resultados de rendimiento provienen de runners de DevLab que varian entre sesiones; no son extrapolables a otros equipos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch (parcial en la informacion): https://github.com/loom-fun/loom-port/actions/runs/5032559
