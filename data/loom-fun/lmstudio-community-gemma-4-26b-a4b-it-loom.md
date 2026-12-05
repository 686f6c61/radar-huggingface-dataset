# loom-fun/lmstudio-community-gemma-4-26B-A4B-it-loom

## Resumen

Loom-fun/lmstudio-community-gemma-4-26B-A4B-it-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `gemma-4-26B-A4B-it-Q4_K_M.gguf` del repositorio lmstudio-community/gemma-4-26B-A4B-it-GGUF. Lo publica el usuario loom-fun dentro del ecosistema Loom, un stack de inferencia orientado a GPUs AMD (ROCm) que incluye el servidor `loom-serve` y la herramienta de empaquetado `loom-skills`.

El objetivo no es ofrecer un modelo nuevo, sino un artefacto listo para ejecutar Gemma 4 26B-A4B (arquitectura MoE con 26.000 millones de parametros totales y 4.000 millones activos, segun la nomenclatura del checkpoint) sobre hardware AMD concreto: el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete incluye presets de memoria, configuracion de decodificacion especulativa con un modelo drafter DFlash y ajustes de espera activa de completaciones GPU.

Su relevancia es practica: demuestra que el mismo GGUF puede servirse con mejoras de throughput frente a llama.cpp en el mismo hardware, con margenes medidos de entre +20 % y +100 % en decodificacion y de +73 % a +81 % en prefill, y con una tasa de aceptacion del 77 % en decodificacion especulativa. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con mezcla de expertos (MoE), segun nomenclatura del checkpoint base |
| Parametros totales | 26B (segun nombre del checkpoint base) |
| Parametros activos | 4B (segun nombre del checkpoint base) |
| Longitud de contexto | 65.536 tokens en el preset Strix Halo (flag `-c 65536` en la comparativa); 36.864 en Vulkan; no confirmado como limite nativo del modelo |
| Tipos de cuantizacion | Q4_K_M (unico peso incluido en el paquete); el drafter DFlash tambien en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |
| Modelo base | lmstudio-community/gemma-4-26B-A4B-it-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Version de runtime | hrx-loom 0.3.0 |
| Tamano del repositorio | 0,0 GB (los pesos se descargan aparte con `loom-fetch`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo subyacente: no se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo unico deducible del nombre del checkpoint es que se trata de un modelo Gemma de cuarta generacion con arquitectura MoE de 26B totales y 4B activos, en variante instruct (`-it`). Cualquier dato adicional sobre la arquitectura interna (mecanismos de atencion, normalizacion, tokenizador) no esta disponible en la informacion proporcionada.

La innovacion tecnica del paquete reside en la capa de serving. Loom ejecuta el GGUF con un preset de memoria de asignacion fija (`--pool_backing=fixed`) y espera activa de completaciones GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo pero reduce la latencia de sincronizacion. Ademas integra decodificacion especulativa con un modelo drafter DFlash (`gemma4-26b-a4b-it-dflash-Q4_K_M.gguf`) y profundidad de borrador 1, frente a los 15 tokens de borrador de llama.cpp en la comparativa. El paquete incluye dos presets distintos, `chat` para Strix Halo y `chat-r9700` para la R9700.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs.enable_thinking` (etiquetas think); el ejemplo de la model card lo desactiva.
- Decodificacion especulativa integrada con drafter DFlash, con una tasa de aceptacion medida del 77 % de tokens borrador aceptados.
- Serving concurrente: el preset soporta al menos 4 peticiones en paralelo con un agregado de 159,8 tok/s en decodificacion.
- Contexto largo: rendimiento medido con contextos de hasta 32k tokens y ventana configurada de 65.536 tokens.
- Capacidades multimodales, tool calling, agentes o audio: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete arranca con `loom-serve` sobre Strix Halo o R9700 y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores. Es adecuado porque el preset ya incluye memoria fija y espera activa optimizadas para ese hardware.
- Procesamiento de documentos largos en local: con 65.536 tokens de contexto y un prefill medido de 1.664 tok/s a 32k, se pueden ingestar informes o bases de codigo extensas en una sola pasada sin salir del equipo.
- Generacion de codigo asistida en el IDE: el modelo instruct con modo de razonamiento opcional puede alternar entre respuestas rapidas (thinking desactivado) y respuestas mas elaboradas, manteniendo el throughput de decodificacion por encima de 50 tok/s incluso con 32k de contexto.
- Servicio multiinquilino ligero: con 4 streams agregando 159,8 tok/s, el preset sirve a varios usuarios concurrentes en una unica GPU R9700 de 32 GB, util para equipos pequenos o entornos de desarrollo compartidos.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia reproducible (prompts, flags, runs de DevLab) que permite replicar la comparacion Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF.
- Prototipado de decodificacion especulativa: al incorporar un drafter DFlash y exponer la tasa de aceptacion, sirve para medir el impacto de speculative decoding en cargas reales antes de adoptarlo en produccion.
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT, encaja en productos comerciales internos sin las restricciones de licencias de modelos con terminos de uso adicionales, siempre que se respeten las condiciones del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom 0.3.0 frente al mejor resultado de llama.cpp (ROCm b1374 o Vulkan b12211), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 68,2 | +100 % | 68 % |
| Decode tok/s, contexto 2k | 54,8 | +68 % | 62 % |
| Decode tok/s, contexto 32k | 50,4 | +96 % | 77 % |
| Prefill tok/s, documento 1k | 2.208,0 | +79 % | 33 % |
| Prefill tok/s, documento 2k | 2.271,3 | +74 % | 35 % |
| Prefill tok/s, documento 8k | 2.214,2 | +73 % | 37 % |
| Prefill tok/s, documento 16k | 1.988,7 | +74 % | 36 % |
| Prefill tok/s, documento 32k | 1.664,0 | +81 % | 35 % |
| 4 streams, decode agregado tok/s | 159,8 | +20 % | 49 % |
| Tokens borrador aceptados (speculative) | 77 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de throughput. La medicion se realizo el 2026-12-01 con hrx-loom 0.3.0, mediana de 3 sesiones (2 en el caso de 4 streams), y llama.cpp se midio el 2026-11-13 en el mismo tipo de runner pero en jobs distintos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un MoE de 26B totales ronda los 15-16 GB de pesos, a lo que hay que sumar la cache KV para 65.536 tokens y el drafter DFlash, por lo que el preset encaja en los 32 GB de la R9700 y en la memoria unificada del Strix Halo.
- GPU soportadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan GPUs NVIDIA ni otras Radeon.
- GPU de consumo: no disponible; el paquete esta generado exclusivamente para los dos dispositivos AMD indicados.
- Despliegue: `loom-serve` (runtime propietario del ecosistema Loom, instalable con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` y cliente alternativo Lemonade (`lemonade pull loom-fun/lmstudio-community-gemma-4-26B-A4B-it-loom`). Tambien es posible servir el GGUF subyacente con llama.cpp ROCm o Vulkan, segun la metodologia de la comparativa.
- Throughput: 68,2 tok/s en decodificacion con prompt corto, 50,4 tok/s con 32k de contexto, 2.271,3 tok/s de prefill a 2k y 159,8 tok/s agregados con 4 streams.
- Nota de configuracion: `completion_spin_ns=4294967295` activa espera activa y consume CPU; `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-loom (este paquete) | 26B totales / 4B activos | 65.536 configurado | MIT | Hugging Face, ecosistema Loom | Preset optimizado para Strix Halo y R9700; incluye drafter DFlash |
| lmstudio-community/gemma-4-26B-A4B-it-GGUF | 26B totales / 4B activos | no disponible | no disponible | Hugging Face | Mismo checkpoint sin preset de serving; sirve con llama.cpp, LM Studio u otros |
| llama.cpp ROCm b1374 / Vulkan b12211 sobre el mismo GGUF | 26B totales / 4B activos | 65.536 (ROCm) / 36.864 (Vulkan) en la comparativa | MIT (llama.cpp) | Codigo abierto | Referencia de rendimiento: entre un 20 % y un 100 % por debajo de Loom en las metricas medidas |

No se dispone de datos para comparar con otros modelos de tamano o categoria similar (por ejemplo, otros MoE de 20-30B) en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es especifico de hardware: solo se han generado presets para Strix Halo (gfx1151) y R9700 (gfx1201). En otras GPUs habria que servir el GGUF con otro motor.
- Dependencia de un runtime propietario del ecosistema (hrx-loom 0.3.0, `loom-serve`) y de una version concreta; no hay garantia de compatibilidad futura ni de soporte fuera de ese stack.
- Solo se incluye cuantizacion Q4_K_M; no hay variantes Q5, Q8 ni FP16 en el repositorio, lo que limita el ajuste fino de calidad frente a memoria.
- La configuracion de espera activa (`completion_spin_ns=4294967295`) consume CPU de forma continua mientras la GPU trabaja; en equipos con CPU limitada puede degradar otras cargas.
- El repositorio ocupa 0,0 GB porque los pesos se descargan aparte; un despliegue offline requiere descargar previamente el GGUF y el drafter.
- No hay informacion sobre sesgos, tasas de alucinacion ni calidad multilingue del modelo base; deben evaluarse antes de usarlo en produccion.
- La licencia MIT del paquete no sustituye necesariamente los terminos del modelo base Gemma; conviene verificar las condiciones de uso comercial del checkpoint original.
- Los benchmarks de rendimiento se tomaron en runners de DevLab con jobs distintos para Loom y llama.cpp y sin barrido de tuning en ninguno de los dos motores; los margenes pueden variar en otras configuraciones.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan comparar la capacidad del modelo frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/lmstudio-community-gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Workflow de empaquetado loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab con la medicion de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46568393215
- Run de DevLab con la medicion de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300361
