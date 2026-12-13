# hstolte/Qwen4-35B-A3B-HTR-SO4

## Resumen

Qwen4-35B-A3B-HTR-SO4 es una cuantizacion calibrada del modelo Qwen4-35B-A3B (un transformer de mezcla de expertos, MoE, de 35 mil millones de parametros totales con unos 3 mil millones activos por token) publicada por el usuario hstolte. No es un checkpoint estandar de Transformers ni un GGUF: es un formato propietario del runtime HTR, disenado especificamente para ejecutar inferencia en NPUs AMD XDNA2 combinadas con CPUs Zen 5 en plataformas Strix Halo, sin usar GPU.

El objetivo del autor es eliminar la dependencia de VRAM de GPU en la ruta de inferencia. Para ello combina un backbone cuantizado a 5 bits (esquema SO4-K5.0, 5.000 bits por peso) con expertos enrutados a 3 bits (SO4-K3.0, 3.000 bits por peso), mantiene las embeddings por capa (PLE) en BF16 sin cuantizar y las transmite por streaming desde NVMe, e incorpora un drafter especulativo MTP nativo. El resultado declarado son 16.04 GB de pesos residentes activos y 0 GB de VRAM de GPU.

Es relevante ahora porque demuestra una ruta practica de despliegue local de un MoE de 35B en hardware de consumo sin GPU discreta, con un servidor compatible con la API de OpenAI. La licencia es Apache 2.0 y el modelo base es Qwen4-35B-A3B. El repositorio ocupa 81.9 GB y acumula 798 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con 256 expertos enrutados; cuantizacion HTR-XDNA-SO4-K5bb-K3moe |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base A3B) |
| Longitud de contexto | no disponible (el runtime menciona `--max-seq 20480` en pruebas) |
| Tipos de cuantizacion | SO4-K5.0 a 5.000 BPW en backbone (L=11, V=2, S_CB=32); SO4-K3.0 a 3.000 BPW en expertos MoE (L=11, V=4, S_CB=24); PLE en BF16 sin cuantizar (sidecar); tabla PLE `lm4` opcional a 4 bits |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | HTR propietario (no GGUF, no safetensors estandar); shards `.bin` de pesos MoE y PLE (`ple_bf16_00..07.bin`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados y aproximadamente 3B parametros activos por token sobre 35B totales. Sobre esa base, el checkpoint HTR-SO4 aplica una cuantizacion por bloques con codebooks tipo trellis: 5 bits por peso en las 164 matrices del backbone y 3 bits por peso en los 256 expertos enrutados. Las embeddings por capa (PLE) se mantienen en BF16 y se sirven como sidecar de 40.96 GB transmitido bajo demanda desde SSD mediante la libreria `libqwen4_ple_ssd.so`, con una cache LRU de filas calientes de 2 GiB.

El checkpoint incorpora un drafter especulativo MTP nativo (0.37 GB) que permite decodificacion especulativa con tasas de aceptacion declaradas del 62-76% en modo greedy. El autor no detalla en la informacion disponible el volumen ni la composicion de los datos de entrenamiento del modelo base, ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen4-35B-A3B, no incluida aqui. La innovacion tecnica destacable es el propio esquema de cuantizacion HTR y el pipeline NPU + CPU con streaming de PLE, que evita asignar VRAM de GPU.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas (el autor cita prompts de prueba de math, code y zh).
- Capacidades multilingues: ingles, chino y otros idiomas (etiqueta multilingual).
- Decodificacion especulativa nativa mediante drafter MTP incluido en el checkpoint.
- Servidor compatible con la API de OpenAI a traves de `HawgAuto/HTR-xdna-server`.
- Inferencia sin GPU: ruta de ejecucion en NPU AMD XDNA2 + CPU Zen 5.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local sin GPU discreta: el modelo esta pensado para ejecutarse en un equipo Strix Halo con NPU XDNA2 y CPU Zen 5, usando 16.04 GB de pesos residentes y 0 GB de VRAM. Adecuado para estaciones de trabajo o mini-PC sin tarjeta grafica dedicada.
- Servicio de chat compatible con OpenAI: el runtime expone un servidor con API compatible, lo que permite sustituir un endpoint remoto por inferencia local en aplicaciones existentes sin reescribir el cliente.
- Asistencia de codigo en local: con prompts de codigo medidos a 89.9 tok/s en B=1 y aceptacion especulativa del 62-76%, resulta viable para autocompletado y generacion de fragmentos en un entorno de desarrollo aislado.
- Procesamiento por lotes de documentos largos: la prefill caliente alcanza 1.469-1.497 tok/s en 4K-16K tokens, lo que permite clasificar, resumir o extraer informacion de documentos extensos en lotes.
- Atencion al cliente automatizada multi-turno: el modelo base soporta contexto largo y el servidor mantiene sesiones; el throughput agregado sube a 127.6 tok/s en B=4, adecuado para varias conversaciones concurrentes.
- Escenarios con requisitos de privacidad o air-gapped: al ejecutarse integramente en hardware local sin GPU ni servicios externos, los datos no salen del equipo, lo que encaja en entornos con restricciones de confidencialidad.
- Experimentacion con cuantizacion e inferencia en NPU: util para investigadores que quieran evaluar el esquema HTR-SO4, el streaming de PLE por NVMe o la decodificacion especulativa MTP en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de rendimiento de inferencia en NPU + CPU:

| Metrica | Valor medido | Notas |
|---|---|---|
| Pesos residentes activos | 16.04 GB (14.94 GiB) | 15.67 GB tronco + 0.37 GB drafter MTP; 0 GB VRAM de GPU |
| RAM de host viva (PSS) | 16.26 GiB cargado | Incluye MTP y cache LRU de PLE de 2 GiB |
| Sidecar PLE BF16 | 40.96 GB (38.15 GiB) | 8 shards de 5.12 GB, streaming desde NVMe |
| Descarga total | 57.00 GB (~49 archivos) | 4 shards MoE de 3.02 GB + 8 shards PLE de 5.12 GB |
| Prefill caliente 4K / 8K / 16K | 1.492,3 / 1.497,3 / 1.469,6 tok/s | 54 W sostenidos; 4K en frio 1.802,2 tok/s |
| Servidor en vivo, extremo a extremo | 71,84 tok/s (B=1) · 94,12 (B=2) · 127,02 (B=4) | API OpenAI, MTP nativo |
| Decodificacion por defecto (ultima) | 89,9 (B=1, codigo) · 98,7 (B=2) · 113,2 (B=3) · 127,6 tok/s (B=4) | Greedy; a T=1.0: 68,3 / 90,2 / 113,0 / 126,7 |
| Prefill en frio, prompts unicos | 1.189 / 1.765 / 1.539 / 1.452 tok/s | A 512 / 2.048 / 8.185 / 16.384 tokens |
| Tiempo hasta el primer token | 430 ms / 1,16 s / 5,3 s / 11,3 s | Segun longitud de entrada |

## Requisitos de hardware

- VRAM de GPU: 0 GB en la ruta de inferencia NPU + CPU.
- RAM de host: aproximadamente 16.26 GiB de PSS cargada, mas cache LRU de PLE de 2 GiB.
- Almacenamiento: 57 GB de descarga autocontenida; el sidecar PLE BF16 ocupa 40.96 GB y requiere NVMe para el streaming.
- Hardware objetivo: NPU AMD XDNA2 (AIE2P, 32 nucleos) y CPU Zen 5 de 16 nucleos con AVX-512 (`vpermi2b`), plataforma Strix Halo.
- GPU recomendadas: no aplica; el modelo no usa GPU. No se documenta ejecucion en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no aplica, ya que el formato HTR no es compatible con runtimes de GPU estandar.
- Opciones de despliegue: runtime propietario `HawgAuto/HTR-xdna-server` con servidor compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 71,4-89,9 tok/s en B=1 y hasta 127,6 tok/s en B=4; prefill caliente en torno a 1.470-1.500 tok/s; variacion entre ejecuciones de aproximadamente el 5%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HTR-SO4 | 35B totales, 3B activos | no disponible | Apache 2.0 | HTR propietario, NPU + CPU | Sin GPU; 16.04 GB residentes |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 | Safetensors, GPU | Requiere VRAM de GPU; calidad de referencia |
| Alternativas GGUF del mismo tamano | no disponible | no disponible | no disponible | GGUF, llama.cpp | No se dispone de datos especificos |
| Alternativas de 3B densos | no disponible | no disponible | no disponible | Multiples | Menor capacidad, sin MoE |

No se dispone de datos de benchmarks del checkpoint HTR-SO4 frente al modelo base ni frente a otras cuantizaciones, por lo que la comparacion de rendimiento de calidad no esta disponible.

## Limitaciones y advertencias

- No es un modelo drop-in de Transformers ni un GGUF: requiere el runtime HTR especifico y no funciona con vLLM, llama.cpp, Ollama o TGI.
- Dependencia de hardware muy concreta: NPU AMD XDNA2 y CPU Zen 5 en Strix Halo. No hay ruta documentada para GPU o para otras NPUs.
- El sidecar PLE en BF16 ocupa 40.96 GB y exige NVMe; sin almacenamiento rapido el rendimiento se degrada.
- La tabla PLE `lm4` a 4 bits (9.54 GiB) no se incluye en el repositorio y debe generarse con un script del runtime.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Limitaciones de contexto e idioma: la longitud de contexto no esta confirmada; las pruebas usan `--max-seq 20480`. Los idiomas declarados son en, zh y multilingual.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- Variacion de rendimiento entre ejecuciones de aproximadamente el 5%; las cifras publicadas dependen de la configuracion concreta.
- La afirmacion de "sin GPU" aplica solo a la inferencia; la calibracion y la evaluacion de referencia en BF16 son procesos separados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/Qwen4-35B-A3B-HTR-SO4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime y servidor OpenAI: https://github.com/HawgAuto/HTR-xdna-server
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Documentacion del codec SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Documentacion del runtime para Qwen4: https://github.com/HawgAuto/HTR-XDNA2-server-/blob/main/docs/QWEN4.md
- Checkpoints hermanos: https://huggingface.co/hstolte/Inkling-2-Mini-HTR-SO4 · https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4 · https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4 · https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
