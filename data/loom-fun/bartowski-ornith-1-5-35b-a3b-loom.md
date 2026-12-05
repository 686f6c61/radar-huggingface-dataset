# loom-fun/bartowski-Ornith-1.5-35B-A3B-loom

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) con capacidades de vision, desarrollado por Ornith AI. El checkpoint original se distribuye en formato GGUF a traves de bartowski, y esta ficha corresponde a un empaquetado especifico para el ecosistema Loom de AMD: un conjunto de programas `.loom` y una tarjeta `model.json` que permiten servir el GGUF sin modificar sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB).

El paquete lo publica el usuario loom-fun y se genera con el flujo de trabajo loom-skills. Su relevancia radica en que ofrece una via de despliegue optimizada para hardware AMD consumer y profesional, con decodificacion especulativa mediante DFlash y mejoras de rendimiento declaradas frente a llama.cpp (ROCm y Vulkan) en el mismo hardware y con el mismo GGUF.

El modelo base emplea una arquitectura MoE con 35B parametros totales y 3B activos por token, contexto nativo de 262.144 tokens y licencia MIT. Este empaquetado concreto usa la cuantizacion Q4_K_M y esta pensado para inferencia local en GPU AMD con el servidor loom-serve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; capacidades de vision (image-text-to-text) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens nativos; el preset para R9700 sirve hasta 55.296 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); borrador especulativo DFlash en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Ornith-1.5-35B-A3B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | DFlash (modelo borrador `Ornith-1.5-35B-A3B-DFlash-Q8_0.gguf`) |
| Servidor | `loom-serve` (hrx-loom 0.3.0), tambien via Lemonade |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza MoE (35B totales, 3B activos) y su soporte de vision. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El modelo base procede del checkpoint GGUF de bartowski, que a su vez deriva de los pesos originales de Ornith AI; este paquete no modifica los pesos.

La innovacion tecnica de este empaquetado reside en el runtime: Loom sirve el GGUF con un preset propio, decodificacion especulativa DFlash (profundidad de borrador 1 en Loom, frente a `--spec-draft-n-max 8` en llama.cpp), espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de tamano fijo (`--pool_backing=fixed`). La model card indica que la cabeza MTP esta presente pero aun no soportada por Loom (expertos NextN en q4_0).

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional controlable mediante `chat_template_kwargs` (`enable_thinking`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de vision-lenguaje.
- Generacion de codigo y matematicas: capacidad esperable en un modelo de esta familia, aunque no se aportan benchmarks que la cuantifiquen.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) a traves de loom-serve.
- Decodificacion especulativa con aceptacion del 85 % de tokens redactados en Strix Halo.
- Multiplexacion de peticiones: soporta 4 streams en paralelo con decodificacion agregada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el modelo se sirve con loom-serve sobre Strix Halo o R9700 y responde por API compatible con OpenAI, lo que permite integrarlo en clientes existentes sin cambios de codigo.
- Procesamiento de documentos largos: con contexto nativo de 262.144 tokens (hasta 55.296 tokens por peticion en el preset de R9700), es adecuado para resumir o consultar contratos, informes o bases de conocimiento extensas en una sola pasada.
- Analisis de imagenes con texto: al ser un modelo image-text-to-text, puede describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes en flujos de documentacion tecnica.
- Generacion de codigo en local: un modelo MoE de 3B activos con cuantizacion Q4_K_M cabe en 32 GB de VRAM y permite autocompletado y generacion de codigo sin enviar datos a la nube, util en entornos con requisitos de confidencialidad.
- Despliegue en hardware consumer de gama alta: el paquete esta afinado para Strix Halo, de modo que un equipo con APU Ryzen AI Max+ 395 puede ejecutar inferencia a 73,3 tok/s en decodificacion de contexto corto.
- Servicio multiusuario ligero: con 4 streams en paralelo y 167,9 tok/s agregados en Strix Halo, puede atender a un pequeno equipo de desarrollo o investigacion.
- Prototipado de agentes con razonamiento multi-paso: el modo de pensamiento activable permite separar la fase de razonamiento de la respuesta final en pipelines internos.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del runtime Loom frente a llama.cpp sobre el mismo GGUF y hardware. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento en Strix Halo (gfx1151), Loom frente al mejor llama.cpp:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 73,3 | +89 % | 55 % |
| Decodificacion tok/s, contexto 2k | 61,9 | +61 % | 48 % |
| Decodificacion tok/s, contexto 32k | 50,4 | +76 % | 64 % |
| Prefill tok/s, documento 1k | 2199,1 | +91 % | 26 % |
| Prefill tok/s, documento 2k | 2442,5 | +100 % | 29 % |
| Prefill tok/s, documento 8k | 2738,4 | +122 % | 35 % |
| Prefill tok/s, documento 16k | 2429,9 | +113 % | 35 % |
| Prefill tok/s, documento 32k | 2112,6 | +114 % | 37 % |
| 4 streams, decodificacion agregada tok/s | 167,9 | +24 % | 41 % |
| Decodificacion especulativa, tokens aceptados | 85 % | n/a | n/a |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1374` y Vulkan `llamacpp-vulkan/b12211`, mismo GGUF, mismo tipo de runner DevLab y mismos prompts. Valores medianos de 3 sesiones (2 en el caso de 4 streams). Las mediciones de llama.cpp son del 2026-11-13 y las de Loom del 2026-12-02; no se remidio llama.cpp para este paquete. Un margen dentro de +-3 % se considera empate. No se midio el rendimiento en R9700.

## Requisitos de hardware

- VRAM estimada: el paquete esta pensado para GPU con al menos 32 GB (Radeon AI PRO R9700); en Strix Halo se ejecuta sobre memoria unificada de la APU.
- GPU soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- No hay informacion sobre ejecucion en GPU NVIDIA ni en GPU consumer AMD de gama media.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con pipx) o Lemonade (`lemonade pull loom-fun/bartowski-Ornith-1.5-35B-A3B-loom`).
- Rendimiento medido en Strix Halo: 73,3 tok/s de decodificacion en contexto corto, 50,4 tok/s a 32k de contexto y 167,9 tok/s agregados con 4 streams.
- El preset de R9700 limita el servicio a 55.296 tokens por peticion pese al contexto nativo de 262.144.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica comparacion documentada es de runtime, no de modelo: Loom frente a llama.cpp ROCm y Vulkan sirviendo el mismo GGUF.

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1374 | llama.cpp Vulkan b12211 |
|---|---|---|---|
| Modelo servido | Ornith-1.5-35B-A3B Q4_K_M | mismo GGUF | mismo GGUF |
| Decodificacion, prompt corto (Strix Halo) | 73,3 tok/s | base de comparacion | base de comparacion |
| Prefill, documento 8k | 2738,4 tok/s | base de comparacion | base de comparacion |
| Decodificacion especulativa | DFlash, profundidad 1 | DFlash, profundidad 8 | DFlash, profundidad 8 |
| Cabeza MTP | presente, no soportada | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad publicadas para este checkpoint.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (y posiblemente chino) es incierto.
- El paquete esta afinado exclusivamente para dos GPU AMD concretas; no hay garantia de funcionamiento en otro hardware.
- La cabeza MTP no esta soportada por Loom, por lo que se pierde esa via de aceleracion.
- El preset de R9700 recorta el contexto servible a 55.296 tokens por peticion, muy por debajo de los 262.144 nativos.
- Las mediciones comparativas no se remidieron en la misma sesion para llama.cpp y Loom, y los runners DevLab difieren entre sesiones; los margenes pueden variar.
- La licencia MIT del modelo permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Ornith AI y del empaquetado Loom antes de desplegar en produccion.
- El modelo no incluye garantias de soporte; el numero de descargas (137) y likes (1) indica una adopcion muy temprana.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/bartowski-Ornith-1.5-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Ornith-1.5-35B-A3B-GGUF
- Modelo borrador DFlash: https://huggingface.co/na0x2c6/Ornith-1.5-35B-A3B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46770838159
- Ejecucion DevLab de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43392400146/job/131775276608
