# loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `Qwen2.5-1.5B-Instruct-Q4_K_M.gguf` de bartowski (derivado del modelo instruct de Qwen2.5 con 1.500 millones de parametros) en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port`.

El objetivo es ejecutar ese GGUF en hardware AMD concreto: el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las GPU Radeon de clase 16 GB gfx1201 (RX 9070 XT, RX 9070). La propuesta es una alternativa a llama.cpp ROCm con un preset de servicio preconfigurado (pool de memoria fijo, espera activa de finalizaciones de GPU) y un servidor compatible con la API de chat completions de OpenAI.

Su relevancia es acotada pero practica: es un artefacto de nicho, en estado de borrador (draft runtime), que exige compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5); empaquetado como programas `.loom` sobre GGUF Q4_K_M |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32k tokens en las mediciones publicadas (contexto nativo de Qwen2.5 1.5B: 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-1.5B-Instruct-Q4_K_M.gguf) empaquetado en `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, afinado para instrucciones. Este repositorio no aporta entrenamiento ni modificacion de pesos: toma el GGUF cuantizado Q4_K_M de bartowski y lo traduce a programas `.loom` mediante `loom-port` (commit `85a695125d`), compilado contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime. El generador funciona sin LLM en el bucle.

El paquete define dos presets de servicio: `chat` para Strix Halo (gfx1151) y `chat-16gb` para Radeon gfx1201 con 16 GB, con parametros de slab de estado (4 MiB) y de pesos (64 MiB), presupuesto de memoria de 15.000.000.000 bytes y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU. No se documentan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible; corresponderian a la model card original de Qwen2.5-1.5B-Instruct.

## Capacidades

- Generacion de texto e instrucciones en el modelo base Qwen2.5-1.5B-Instruct (razonamiento basico, codigo y matematicas de nivel pequeno).
- Servicio HTTP compatible con `/v1/chat/completions` (formato OpenAI), lo que permite integrarlo con clientes existentes.
- Ejecucion en GPU AMD via `loom-serve`, con presets especificos para Strix Halo y gfx1201 16 GB.
- Soporte de contexto largo en inferencia: las mediciones cubren decodificacion tras contextos de ~2k y ~32k tokens y prefill de documentos de hasta 32k tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada; dependeria del modelo base, no del empaquetado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat en un Ryzen AI Max+ 395: arrancar `loom-serve` con el preset `chat` y exponer un endpoint compatible con OpenAI para asistentes personales o prototipos, aprovechando los 167,5 tok/s de decodificacion en prompt corto medidos en Strix Halo.
- Evaluacion comparativa de runtimes en GPU AMD: usar el paquete como banco de pruebas reproducible frente a llama.cpp ROCm `b1412` con el mismo GGUF y los mismos prompts, tal como describe la metodologia del autor.
- Procesamiento de documentos medianos en local: el prefill de 4.151 tok/s en documentos de 1k tokens y 632,9 tok/s en 16k permite resumir o extraer informacion de textos de varios miles de tokens en un equipo de escritorio con GPU integrada.
- Despliegue en Radeon RX 9070 XT / RX 9070 (16 GB): el preset `chat-16gb` con presupuesto de 15 GB ofrece una via de servicio para modelos de 1.5B cuantizados en GPUs de consumo de gama alta AMD.
- Integracion en pipelines de prueba de `loom-port`: al ser un artefacto generado por una herramienta concreta (commit `85a695125d`), sirve para validar regresiones del generador y del runtime `hrx-loom` antes de publicar releases.
- Base para experimentos de cuantizacion y contexto largo: las filas de decodificacion a 2k y 32k tokens y de prefill hasta 32k permiten caracterizar el comportamiento de la ventana de contexto en hardware AMD sin depender de CUDA.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (gfx1151, limite de 85 W, runners DevLab Dispatch), comparado con llama.cpp ROCm `b1412` usando el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 167,5 | +5 % |
| Decode tok/s, contexto 2k | 161,3 | +8 % |
| Decode tok/s, contexto 32k | 75,4 | -18 % |
| Prefill tok/s, documento 1k | 4.151,1 | -29 % |
| Prefill tok/s, documento 2k | 2.994,4 | -44 % |
| Prefill tok/s, documento 8k | 1.199,7 | -73 % |
| Prefill tok/s, documento 16k | 632,9 | -83 % |
| Prefill tok/s, documento 32k | 324,6 | -88 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa (tokens aceptados) | No aplica | No aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras de la seccion de Radeon gfx1201 16 GB aparecen truncadas en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: el preset de Strix Halo no fija presupuesto explicito; el de gfx1201 16 GB usa `--memory_bytes=15000000000` (15 GB) con slabs de estado de 4 MiB y de pesos de 64 MiB. El GGUF Q4_K_M de un modelo de 1.5B ocupa del orden de 1 GB de pesos, por lo que el presupuesto de 15 GB es holgado y deja margen para contexto y estado.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, en las Radeon RX 9070 XT y RX 9070; no se documenta soporte para otras GPU de consumo ni para NVIDIA.
- Despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` o compilado desde el commit `85a695125d` de `loom-port`) y Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom`), con la salvedad de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Latencia y throughput: 167,5 tok/s de decode en prompt corto y 4.151,1 tok/s de prefill en documento de 1k en Strix Halo a 85 W; a 32k de contexto, 75,4 tok/s de decode y 324,6 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom` | 1,5B | 32k (medido) | 167,5 tok/s decode en Strix Halo; prefill hasta 4.151 tok/s | MIT | Paquete `.loom` para AMD Loom; 96 descargas |
| `bartowski/Qwen2.5-1.5B-Instruct-GGUF` | 1,5B | 32k | Depende del runtime (llama.cpp y otros) | MIT | GGUF universal, ampliamente usado |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | 32k | Depende del runtime (transformers, vLLM) | MIT | Pesos safetensors en Hugging Face |

La comparativa de rendimiento frente a llama.cpp ROCm `b1412` con el mismo GGUF esta en la seccion de benchmarks: Loom gana en decode de contexto corto y 2k (+5 % y +8 %) y pierde en decode a 32k (-18 %) y en prefill (de -29 % a -88 % segun tamano del documento).

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` commit `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Hardware muy restringido: solo Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte documentado para NVIDIA ni para otras GPU AMD.
- Rendimiento inferior a llama.cpp en prefill (hasta -88 % en documentos de 32k) y en decode con contexto de 32k (-18 %), lo que penaliza cargas de trabajo con prompts largos.
- El modelo base de 1.5B tiene capacidad limitada de razonamiento, matematicas y codigo complejo; no es adecuado para tareas que requieran precision alta sin verificacion.
- Riesgo de alucinacion propio de un modelo pequeno cuantizado a Q4_K_M; la cuantizacion puede degradar ligeramente la calidad respecto al modelo en precision completa.
- Idiomas soportados no documentados en este repositorio; consultar la model card de Qwen2.5-1.5B-Instruct.
- Licencia MIT declarada en el repositorio; verificar las condiciones del modelo base y de los pesos GGUF de bartowski antes de uso comercial.
- No se documentan capacidades de tool calling, agentes ni vision en este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50534103276): https://github.com/loom-fun/loom-port/actions/runs/50534103276
