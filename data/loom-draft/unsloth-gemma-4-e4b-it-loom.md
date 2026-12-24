# loom-draft/unsloth-gemma-4-E4B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-E4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `gemma-4-E4B-it-UD-Q4_K_XL.gguf` de Unsloth, derivado de Gemma 4 E4B instruct. Lo publica el usuario `loom-draft` y esta orientado a la ejecucion del modelo en GPUs AMD concretas: el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la clase Radeon gfx1201 con 16 GB de memoria (RX 9070 XT y RX 9070). No es un modelo nuevo ni un fine-tune: es un port del GGUF original generado con la herramienta `loom-port`, sin LLM en el bucle.

El interes practico reside en que demuestra que el modelo se puede servir en Linux sobre ROCm con el runtime `hrx-loom` y obtener rendimiento competitivo frente a llama.cpp ROCm. Segun los datos del autor en Strix Halo (limite de 85 W), la decodificacion alcanza 58,4 tok/s en prompt corto (+3 % respecto al mejor llama.cpp), 56,1 tok/s con contexto de 2k (+5 %) y 45,7 tok/s con 32k (+10 %); el prefill es entre un 5 % y un 26 % mas lento que llama.cpp segun la longitud del documento.

El paquete se publica como draft de runtime: requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` (frente a `hrx-system` `cffb8e5e85`), ya que `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo. El modelo hereda la licencia MIT del paquete y expone un endpoint compatible con la API de chat completions en `http://127.0.0.1:8080/v1/chat/completions`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con vision (pipeline `image-text-to-text`); detalles internos no disponibles |
| Parametros totales | no disponible (el nombre indica sufijo E4B; la cifra exacta no figura en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens nativos; hasta 73.728 tokens por peticion en gfx1201 con presupuesto de 15.000.000.000 bytes |
| Tipos de cuantizacion | GGUF Q4_K_XL (variante UD-Q4_K_XL de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-4-E4B-it-UD-Q4_K_XL.gguf`), empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

Del empaquetado se deduce que el modelo subyacente es `google/gemma-4-E4B-it`, en su variante instruct, exportada a GGUF por Unsloth y cuantizada a Q4_K_XL. El modelo base procesa texto e imagen (pipeline `image-text-to-text`), pero la informacion disponible no detalla la arquitectura interna, el numero de capas ni las dimensiones de atencion de Gemma 4.

No hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion como RLHF o DPO en el material proporcionado. El aporte especifico de este repositorio es de despliegue: `loom-port` traduce el GGUF a un preset de ejecucion para Loom, con configuracion por GPU (memoria, slabs de estado y de pesos, espera activa de completiiones con `completion_spin_ns=4294967295`) y soporte de planificacion multi-flujo. El paquete no usa todavia el drafter clasificado para decodificacion especulativa ("classified assist drafter"), segun la metodologia publicada.

## Capacidades

- Generacion de texto conversacional multi-turno en el formato de mensajes OpenAI (`/v1/chat/completions`).
- Procesamiento conjunto de imagen y texto segun el pipeline declarado (`image-text-to-text`).
- Contextos largos: hasta 131.072 tokens nativos, ampliables a 73.728 tokens por peticion en GPUs gfx1201 de 16 GB.
- Servicio HTTP con API compatible con OpenAI, lo que permite clientes y orquestadores estandar.
- Ajuste de servicion por GPU: presupuestos de memoria, slabs de estado y de pesos, y modo de espera activa de completiions.
- Capacidades exactas de tool calling, agentes, matemati cas o razonamiento multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: desplegar un asistente conversacional en el propio APU con `loom-fetch` y `loom-serve` a 58,4 tok/s en prompt corto y 56,1 tok/s a 2k de contexto, sin depender de servicios en la nube.
- Despliegue en escritorio con GPU Radeon de 16 GB: servir el modelo en RX 9070 XT o RX 9070 con un presupuesto fijo de 15 GB y slabs de estado de 4 MiB, lo que permite manejar hasta 73.728 tokens por peticion en un equipo de gama de consumo alto.
- Analisis de documentos largos: con 32k de contexto la decodificacion se mantiene en 45,7 tok/s (+10 % frente a llama.cpp), adecuado para resumir, extraer campos o responder preguntas sobre PDFs e informes extensos.
- Frontends compatibles con OpenAI: cualquier cliente que hable `/v1/chat/completions` (por ejemplo, interfaces tipo OpenAI Chat) puede apuntar a `http://127.0.0.1:8080` y consumir el modelo sin adaptar codigo.
- Comparacion y ajuste de motores en ROCm: usar el mismo GGUF, el mismo runner y los mismos prompts que llama.cpp para medir rendimiento por backend (ROCm, Vulkan) en Strix Halo y gfx1201.
- Flujos multimodales locales: al declararse `image-text-to-text`, el paquete sirve para prototipos de descripcion de imagenes o pregunta-respuesta visual en hardware AMD de consumo, siempre que el cliente envie contenido de imagen en el formato de mensajes.

## Benchmarks y rendimiento

El autor publica mediciones de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) en Strix Halo (gfx1151) a 85 W, con el mismo GGUF, runner y prompts. Median de 3 sesiones (4 muestras para `decode_2k`, una muestra en el resto). No hay tablas de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Metrica | Loom | Diferencia vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 58,4 | +3 % |
| Decode tok/s, contexto 2k | 56,1 | +5 % |
| Decode tok/s, contexto 32k | 45,7 | +10 % |
| Prefill tok/s, documento 1k | 2247,8 | -6 % |
| Prefill tok/s, documento 2k | 2284,2 | -9 % |
| Prefill tok/s, documento 8k | 2439,9 | -5 % |
| Prefill tok/s, documento 16k | 1928,8 | -15 % |
| Prefill tok/s, documento 32k | 1418,8 | -26 % |
| 4 flujos, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia relevante: Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y el preset del paquete; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajuste en ninguno de los dos. Los margenes dentro de +-3 % se consideran empate. Medicion del 2026-12-20 en el runner X2-LA03-S03-D06 de DevLab Dispatch; los runners difieren entre sesiones.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Memoria: en gfx1201 el presupuesto de servicion es de 15.000.000.000 bytes (`--memory_bytes`), con `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`.
- Sin `--memory_bytes`, el APU Strix Halo usa `--pool_backing=fixed` para comprometer el pool completo de memoria por adelantado.
- VRAM estimada para inferencia: no disponible mas alla de las cotas del preset (Q4_K_XL en un modelo de la clase E4B); el repositorio ocupa 0,0 GB segun la metadata de Hugging Face.
- Compatibilidad con GPU de consumo: si, limitada a las familias indicadas; no se documenta soporte en NVIDIA ni en otras Radeon.
- Opciones de despliegue: `hrx-loom` (0.3.0 inicialmente, y `loom-serve` compilado desde el commit `85a695125d` de `loom-port`), Lemonade para la descarga (`lemonade pull`), con servicion pendiente de soporte en versiones publicadas.
- Compilacion del servidor draft: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: ver la tabla de benchmarks (58,4 tok/s de decode en prompt corto; 45,7 tok/s a 32k; prefill entre 1418,8 y 2439,9 tok/s segun longitud).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-E4B-it-loom` (este) | clase E4B, cifra exacta no disponible | 131.072 nativos; 73.728 por peticion en gfx1201 | 58,4 tok/s decode en Strix Halo; +3 %/+10 % vs llama.cpp en prompt corto y 32k | MIT | Paquete Loom para Strix Halo y gfx1201 16 GB |
| `unsloth/gemma-4-E4B-it-GGUF` | misma base E4B | mismo modelo; contexto segun GGUF | Mismo GGUF, sin preset Loom ni mediciones publicadas en esta ficha | no disponible en la informacion | GGUF generico, sirvible con llama.cpp, vLLM u Ollama |
| llama.cpp ROCm (`llamacpp-rocm/b1413`) como motor | no aplica (motor) | configurable; en la comparativa `-c 65536` | Decode inferior en prompt corto (58,4 como referencia Loom); prefill entre 5 % y 26 % mas rapido | licencia del motor no disponible | habitual en ROCm Linux |

No se dispone de comparaciones con otros modelos de la misma categoria salvo el propio checkpoint base y el motor de referencia usado en el benchmark.

## Limitaciones y advertencias

- Estado "draft runtime": las build publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado, lo que complica la reproducibilidad en produccion.
- Alcance de hardware muy restringido: solo se documenta Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte declarado para NVIDIA, otras Radeon ni Apple Silicon.
- Presupuesto de memoria: en gfx1201 el limite de 15 GB reduce el contexto servible de 131.072 a 73.728 tokens por peticion.
- Rendimiento de prefill inferior a llama.cpp en documentos largos, con una penalizacion de hasta el 26 % a 32k tokens; puede afectar cargas RAG o de resumen con prompts extensos.
- Sin decodificacion especulativa todavía: no se usa el drafter clasificado, por lo que el decode no se acelera con ese mecanismo.
- Sesgo, idiomas y alucinacion del modelo base Gemma 4 E4B: no hay datos especificos en la informacion disponible; se recomienda validar en el dominio de uso.
- Mediciones con espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en la GPU; puede no ser adecuado en equipos compartidos o con restricciones de energia.
- El benchmark se hizo en runners de DevLab Dispatch cuyas condiciones varian entre sesiones; los margenes dentro de +-3 % se consideran empate.
- Licencia MIT en el paquete de empaquetado; revisar los terminos del modelo subyacente y del GGUF de Unsloth antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-E4B-it-loom
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark: https://github.com/loom-fun/loom-port/actions/runs/50664484809
- `info.json` con throughput y fuentes: https://huggingface.co/loom-draft/unsloth-gemma-4-E4B-it-loom/blob/main/info.json
