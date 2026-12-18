# loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

`loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF `Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`, un fine-tune sin censura de Qwen3.5-9B publicado por el usuario HauhauCS. El paquete lo genera loom-draft con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) para ejecutar el modelo sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`, con soporte para Strix Halo.

Su relevancia es acotada pero especifica: no es un modelo nuevo, sino un artefacto de portabilidad para el ecosistema Loom que permite servir el GGUF en AMD con un endpoint compatible con OpenAI (`/v1/chat/completions`). El modelo subyacente tiene 9B parametros en cuantizacion Q4_K_M y una ventana de contexto configurada de 40.960 tokens por peticion. La publicacion es un borrador de runtime: los programas se generaron contra una revision concreta de `ROCm/hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, segun el modelo base; detalles no disponibles) |
| Parametros totales | 9B (segun nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El artefacto no introduce una arquitectura nueva: es un port del GGUF `Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf` al formato de ejecucion de Loom. La arquitectura subyacente corresponde a Qwen3.5-9B, un transformer de 9.000 millones de parametros, sobre el que HauhauCS aplico un ajuste fino orientado a eliminar rechazos ("uncensored" y "aggressive" en el nombre del checkpoint). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se emplearon tecnicas de RLHF o DPO en el fine-tune.

La innovacion tecnica del paquete es el propio port: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin modificar el checkpoint, apuntando a GPUs AMD (ROCm) y en particular a Strix Halo. El preset configura un pool de memoria fijo (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), concurrencia de una peticion y un maximo de 4.096 tokens de salida. No hay decodificacion especulativa: el GGUF no incluye cabecera MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos.
- Concurrencia limitada a 1 peticion simultanea en el preset.
- Maximo de 4.096 tokens generados por respuesta.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Estrategia de muestreo: no determinada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat en GPU AMD: el paquete expone un endpoint OpenAI en `127.0.0.1:8080` que permite integrar el modelo en aplicaciones existentes sin cambiar el codigo cliente, usando `loom-serve` sobre ROCm.
- Procesamiento de documentos largos en hardware de consumo AMD: con 40.960 tokens de contexto y un throughput de prefill de 1.205 a 1.570 tok/s en Strix Halo, es viable resumir o extraer informacion de documentos de decenas de miles de tokens en una sola pasada.
- Evaluacion de runtime Loom frente a llama.cpp: el paquete incluye mediciones reproducibles (decode y prefill en distintos tamanos de contexto) que sirven para comparar el rendimiento de Loom frente a llama.cpp ROCm en el mismo GGUF y hardware.
- Desarrollo de aplicaciones con requisitos de contenido sin filtros: el fine-tune "uncensored" esta orientado a escenarios donde se necesita que el modelo no rechace peticiones por politica de contenido, como investigacion en seguridad o generacion creativa sin restricciones.
- Prototipado de pipelines de inferencia en Strix Halo: el preset con `pool_backing=fixed` y espera activa permite caracterizar latencia y memoria en APUs AMD antes de pasar a produccion.
- Inferencia de un solo flujo con baja concurrencia: con una peticion concurrente y 39,4 tok/s de decode en prompt corto, encaja en asistentes personales o herramientas de linea de comandos donde no se requiere escalado horizontal.

## Benchmarks y rendimiento

Se han publicado mediciones de throughput del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre AMD Strix Halo a 85 W, con el mismo GGUF y los mismos prompts (mediana de 3 sesiones, 2026-12-17, runner X2-LA03-S01-D03):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,4 | +2 % |
| Decode tok/s, contexto 2k | 38,6 | +0 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1.538,0 | +46 % |
| Prefill tok/s, documento 2k | 1.570,1 | +43 % |
| Prefill tok/s, documento 8k | 1.505,1 | +36 % |
| Prefill tok/s, documento 16k | 1.409,0 | +31 % |
| Prefill tok/s, documento 32k | 1.205,8 | +23 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 9B ocupa aproximadamente 5-6 GB de pesos, mas la cache KV para hasta 40.960 tokens, que depende de la configuracion de atencion del modelo base.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners AMD DevLab Dispatch a 85 W.
- Otras GPU: no se documentan pruebas en NVIDIA ni en GPUs AMD discretas.
- Cabe en GPU de consumo: si, en el caso de Strix Halo; no hay datos para otras consumer GPU.
- Despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull`), aunque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas.
- Throughput medido: 39,4 tok/s de decode en prompt corto, 32,5 tok/s con 32k de contexto, y 1.205-1.570 tok/s de prefill segun el tamano del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Este paquete (Qwen3.5-9B-Uncensored, port Loom) | 9B | 40.960 tokens (preset Loom) | MIT | `.loom` + `model.json`, `loom-serve` |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (upstream) | 9B | no disponible | MIT | GGUF, sirve en llama.cpp y otros runtimes GGUF |
| llama.cpp ROCm `b1411` con el mismo GGUF | 9B | 65.536 (`-c 65536` en el benchmark) | MIT (modelo) | GGUF, servidor llama.cpp |

No se dispone de comparativas de calidad con otros modelos de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra una revision concreta de `ROCm/hrx-system`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia de 1 peticion y maximo de 4.096 tokens de salida en el preset, lo que limita el uso en produccion con carga concurrente.
- Vision no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, modo thinking y muestreo no determinados: no se puede asumir su funcionamiento.
- El fine-tune "uncensored/aggressive" elimina filtros de contenido; puede producir respuestas inapropiadas o inseguras y requiere moderacion propia en produccion.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y el fine-tune upstream deben verificarse por separado.
- Tamano del repo de 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos pueden no estar completamente subidos o que la medicion no los refleja.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base en Hugging Face: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50097389836
