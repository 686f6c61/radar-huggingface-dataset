# loom-draft/lmstudio-community-gemma-4-12B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-12B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `gemma-4-12B-it-Q4_K_M.gguf` de `lmstudio-community/gemma-4-12B-it-GGUF`. Lo publica el usuario `loom-draft` y no contiene pesos nuevos: envuelve el GGUF original sin modificar para ejecutarlo sobre el runtime Loom del ecosistema `hrx-system` de ROCm, orientado a GPUs AMD (en concreto Strix Halo). El modelo subyacente es Gemma 4 12B instruct, un transformer de 12.000 millones de parametros en cuantizacion Q4_K_M.

Su relevancia es acotada pero tecnica: demuestra que el mismo GGUF puede servirse con un runtime alternativo a llama.cpp sobre hardware AMD, con mejoras medidas de prefill (hasta +50 % en documentos de 1k tokens) y de decode en contexto corto (+4 %), aunque con perdida en contexto largo (-19 % a 32k). Es un paquete en estado de borrador (draft runtime), pensado para validar el generador `loom-port` y no para produccion estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), segun modelo base; detalles de capas no disponibles |
| Parametros totales | 12B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se ejecuta con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo base Gemma 4 12B it; esos datos corresponden a la model card de `lmstudio-community/gemma-4-12B-it-GGUF` y no estan incluidos en la informacion disponible. Lo que si se documenta es la capa de ejecucion: `loom-port` (commit `c78994a957`) genera kernels y programas `.loom` a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (`4804a0259e`) con backports del runtime.

La innovacion tecnica del paquete es el propio runtime Loom sobre AMD: espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`) para evitar crecimiento elastico. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida (limite del preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD: comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts en Strix Halo, usando las metricas de decode y prefill ya publicadas como linea base.
- Procesamiento de documentos largos en local: el prefill alcanza 989,4 tok/s con documentos de 1k tokens y 544,1 tok/s con 32k, adecuado para resumir o extraer informacion de documentos extensos en una GPU integrada AMD.
- Asistentes conversacionales de contexto corto: con 27,6 tok/s de decode en prompt corto, es viable para chat interactivo de un solo usuario en hardware Strix Halo a 85 W.
- Prototipado de servidores compatibles con OpenAI: la API `/v1/chat/completions` permite sustituir clientes existentes sin cambiar el codigo, util para pruebas de integracion con Lemonade o `loom-serve`.
- Validacion de kernels generados: el paquete sirve para ejercitar las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) del generador `loom-port` antes de un release de hrx-loom.
- Despliegue en entornos sin NVIDIA: al estar orientado a ROCm/amdgpu, cubre escenarios donde no hay CUDA disponible y se quiere servir un 12B cuantizado en Q4_K_M con memoria de pool fija.
- Benchmarking de prefill a distintas longitudes: las mediciones de 1k, 2k, 8k, 16k y 32k permiten caracterizar el escalado del motor en cargas de ingestion de documentos.

## Benchmarks y rendimiento

Mediciones publicadas en la model card frente a llama.cpp ROCm `llamacpp-rocm/b1411`, mismo GGUF, mismo runner AMD DevLab Dispatch Strix Halo a 85 W, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,6 | +4 % |
| Decode tok/s, contexto 2k | 26,2 | +9 % |
| Decode tok/s, contexto 32k | 17,9 | -19 % |
| Prefill tok/s, documento 1k | 989,4 | +50 % |
| Prefill tok/s, documento 2k | 1010,8 | +42 % |
| Prefill tok/s, documento 8k | 891,9 | +27 % |
| Prefill tok/s, documento 16k | 734,4 | +14 % |
| Prefill tok/s, documento 32k | 544,1 | +1 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF de 12B en Q4_K_M suele requerir del orden de 8-9 GB, pero la model card no lo confirma.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch (`devlab-perf`), Linux.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime es ROCm/amdgpu.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de `loom-port`) y Lemonade (`lemonade pull`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir todavia estos programas; requiere compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: 27,6 tok/s de decode en prompt corto y 989,4 tok/s de prefill en 1k tokens, con espera activa en GPU y pool de memoria fijo.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Gemma 4 12B it en Loom) | 12B | 40.960 tokens (preset Loom) | Loom sobre ROCm | MIT | Draft runtime; sin vision ni audio en Loom |
| Gemma 4 12B it GGUF (lmstudio-community) | 12B | no disponible | llama.cpp y otros | MIT (segun este paquete) | Modelo base; soporta vision y audio upstream |
| Mismo GGUF en llama.cpp ROCm b1411 | 12B | 65.536 (`-c 65536`) | llama.cpp ROCm | MIT | Referencia de rendimiento en la comparativa |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `c78994a957` contra hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como no verificadas, por lo que la fidelidad numerica frente a llama.cpp no esta garantizada.
- Perdida de rendimiento en contexto largo: -19 % de decode a 32k frente a llama.cpp.
- Capacidades multimodales deshabilitadas en Loom: vision y audio existen en el modelo upstream pero no se soportan en este paquete.
- Tool calling, razonamiento y muestreo sin determinar; no conviene asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sesgos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Gemma 4 no se detalla aqui; conviene verificar los terminos del checkpoint original antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-12B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-12B-it-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50146727383
