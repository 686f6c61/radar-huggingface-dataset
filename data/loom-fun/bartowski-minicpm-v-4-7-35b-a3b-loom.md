# loom-fun/bartowski-MiniCPM-V-4.7-35B-A3B-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `MiniCPM-V-4.7-35B-A3B-Q4_K_M.gguf` publicado por bartowski. El autor del paquete es `loom-fun`, un proyecto centrado en servir modelos en GPUs AMD mediante `loom-serve` y el stack `hrx-loom`. El modelo subyacente es MiniCPM-V-4.7-35B-A3B, un modelo multimodal de la familia MiniCPM (OpenBMB), con arquitectura de mezcla de expertos (35B totales, 3B activos segun la nomenclatura A3B) y capacidades de vision y texto.

La relevancia del paquete es practica: ofrece presets y comandos listos para ejecutar el GGUF cuantizado Q4_K_M en hardware AMD concretamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), con mediciones de rendimiento frente a llama.cpp ROCm y Vulkan. No se trata de un fine-tune ni de una modificacion de pesos: el README indica explicitamente que el checkpoint GGUF se usa sin modificar.

El modelo base esta pensado para tareas multimodales (comprension de imagen y texto) con soporte de modo de razonamiento opcional, controlado mediante `enable_thinking` en la plantilla de chat. La licencia declarada es MIT, lo que facilita el uso comercial, aunque conviene verificar la licencia del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun nomenclatura A3B; arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 32k tokens medidos en las pruebas de rendimiento del paquete (contexto de servicio configurado a 65536 en llama.cpp ROCm); limite maximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del modelo base no detalladas en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `MiniCPM-V-4.7-35B-A3B-Q4_K_M.gguf`); paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Lo unico deducible de la informacion disponible es que MiniCPM-V-4.7-35B-A3B es un modelo de mezcla de expertos con 35B parametros totales y 3B activos, multimodal (la nomenclatura V indica vision), con un modo de razonamiento opcional activable mediante `enable_thinking` en la plantilla de chat. El README menciona que el GGUF no incluye cabeza MTP (multi-token prediction) y que no hay drafter publicado para este modelo exacto, lo que descarta la decodificacion especulativa en las mediciones realizadas.

El trabajo tecnico del repositorio se centra en el runtime, no en el modelo: `loom-serve` con `hrx-loom 0.3.0` sirve el GGUF en GPUs AMD con dos ajustes destacados, `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elastico). Las mediciones comparan este runtime con llama.cpp ROCm b1374 y llama.cpp Vulkan b12211 usando el mismo GGUF y los mismos prompts.

## Capacidades

- Generacion de texto y comprension de imagenes: el modelo base es multimodal (sufijo V), aunque el paquete no detalla tareas concretas de vision evaluadas.
- Modo de razonamiento opcional: la plantilla de chat acepta `enable_thinking` (desactivado en el ejemplo de peticion del README).
- Servicio compatible con API OpenAI: el endpoint `/v1/chat/completions` acepta peticiones con `model`, `messages` y `chat_template_kwargs`.
- Multiplexacion de peticiones: el preset soporta 4 streams paralelos con decodificacion agregada medida.
- Contexto largo en servicio: hasta 32k tokens medidos en prefill y decodificacion; la configuracion de llama.cpp ROCm del paquete usa 65536 tokens de contexto.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en estacion de trabajo AMD: el paquete permite servir el modelo en una Radeon AI PRO R9700 de 32 GB con un solo comando (`loom-fetch` + `loom-serve`), adecuado para prototipos de analisis de imagen y texto sin depender de la nube.
- Procesamiento por lotes de documentos largos: con prefill medido de 2129 a 2801 tok/s en prompts de 1k a 32k tokens en Strix Halo, el modelo es apto para resumir o extraer informacion de documentos de decenas de miles de tokens en una maquina de escritorio.
- Chat interactivo con baja latencia percibida: la decodificacion de 59 a 61 tok/s en contexto corto y medio (2k) permite conversaciones fluidas en hardware integrado Strix Halo.
- Servicio multiusuario ligero: con 4 streams agregando 156 tok/s en Strix Halo, puede atender un pequeno equipo interno mediante la API compatible con OpenAI.
- Evaluacion de modelos MoE multimodales en hardware AMD: util para investigadores que quieran comparar el rendimiento de `loom-serve` frente a llama.cpp con el mismo GGUF y prompts.
- Integracion en pipelines con Lemonade: el comando `lemonade pull loom-fun/bartowski-MiniCPM-V-4.7-35B-A3B-loom` permite incorporar el modelo a un servidor local gestionado, util para entornos de desarrollo con GPUs AMD.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor llama.cpp (ROCm o Vulkan), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 61,4 | +9 % | 78 % |
| Decode tok/s, contexto 2k | 59,4 | +10 % | 77 % |
| Decode tok/s, contexto 32k | 47,7 | +6 % | 75 % |
| Prefill tok/s, documento 1k | 2400,8 | +89 % | 20 % |
| Prefill tok/s, documento 2k | 2588,9 | +89 % | 22 % |
| Prefill tok/s, documento 8k | 2801,1 | +104 % | 26 % |
| Prefill tok/s, documento 16k | 2468,2 | +96 % | 26 % |
| Prefill tok/s, documento 32k | 2129,4 | +99 % | 27 % |
| 4 streams, decode agregado tok/s | 156,4 | +24 % | 51 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de metodologia: valores medianos de 3 sesiones (4 streams: mediana de 2); llama.cpp medido el 2026-11-13 (run 43376548212) y Loom el 2026-12-01 (run 46580273399), mismo tipo de runner pero trabajos distintos; sin barrido de ajustes en ninguno de los dos motores; sin drafting en ninguna fila de 1 stream; roofline calculado para 216 GB/s y 59 TFLOP/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete esta orientado a la Radeon AI PRO R9700 con 32 GB; el Ryzen AI Max+ 395 "Strix Halo" usa memoria unificada (hasta 216 GB/s de ancho de banda segun el roofline). El tamano exacto del GGUF Q4_K_M no figura en la informacion disponible.
- GPUs validadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPUs de consumo: no se documenta compatibilidad con GPUs consumer NVIDIA o AMD de gama de escritorio en la informacion disponible.
- Despliegue: `loom-serve` via `hrx-loom 0.3.0` (instalacion con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade (`lemonade pull`). El paquete incluye presets distintos por GPU (`chat` para Strix Halo, `chat-r9700` para R9700).
- Throughput: 61,4 tok/s de decode en contexto corto y 156,4 tok/s agregados con 4 streams en Strix Halo; no hay mediciones publicadas para la R9700 en la informacion disponible.
- Latencia de prefill: 2400-2800 tok/s en documentos de 1k a 8k tokens en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B (este paquete) | 35B totales / 3B activos | hasta 32k medidos en servicio | MIT | GGUF Q4_K_M + paquete Loom para AMD | Mediciones frente a llama.cpp en Strix Halo |
| bartowski/MiniCPM-V-4.7-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF en Hugging Face | Checkpoint base sin modificar que usa este paquete |
| llama.cpp (ROCm b1374 / Vulkan b12211) | n/a (runtime) | 65536 configurado (ROCm) | MIT | Multiplataforma | Referencia de rendimiento: Loom supera su prefill en ~89-104 % en Strix Halo |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado: es un paquete de despliegue; cualquier evaluacion de calidad debe hacerse sobre el modelo base MiniCPM-V-4.7-35B-A3B.
- La licencia MIT declarada corresponde al paquete; conviene verificar la licencia del checkpoint original de OpenBMB/bartowski antes de uso comercial.
- Las mediciones de rendimiento comparan sesiones distintas (llama.cpp no se re-midio para este paquete) y runners que difieren entre sesiones; los margenes dentro de +-3 % se consideran empate.
- No hay decodificacion especulativa disponible: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- El soporte esta limitado a dos GPUs AMD documentadas; no se garantiza funcionamiento en otras GPUs o plataformas.
- No se detallan sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la informacion disponible.
- El uso de `completion_spin_ns=4294967295` consume CPU durante la espera activa de la GPU; en equipos con CPU limitada puede afectar a otras cargas.
- El repositorio ocupa 0.0 GB segun los metadatos, lo que sugiere que los pesos se descargan aparte mediante `loom-fetch`; verificar el espacio en disco antes del despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/bartowski-MiniCPM-V-4.7-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/MiniCPM-V-4.7-35B-A3B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46580273399
- Run de medicion de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300488
