# loom-fun-staging/ggml-org-Flint-loom

## Resumen

Flint (Q4_K_M) para AMD Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `ggml-org/Flint-GGUF` (`Flint-Q4_K_M.gguf`). Lo publica la organizacion `loom-fun-staging` y esta orientado a las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada del modelo base Flint para el runtime Loom sobre ROCm.

El interes principal de esta ficha no esta en el modelo en si, sino en el stack de inferencia: el autor publica mediciones comparativas frente a llama.cpp (ROCm y Vulkan) usando el mismo GGUF y las mismas peticiones, con mejoras notables en prefill (hasta +97 % en documentos de 8k tokens) y en decodificacion de contexto corto (+35 %), asi como decodificacion especulativa con DFlash y una tasa de aceptacion del 67 % de tokens redactados. La licencia es MIT.

La informacion disponible sobre el modelo base es muy limitada: la model card no detalla arquitectura, numero de parametros, longitud de contexto nativa, idiomas ni datos de entrenamiento. Las etiquetas indican que es un modelo MoE (`moe`), y el contexto servido en las pruebas es de 65536 tokens en configuracion de un solo stream. Cualquier dato adicional debe considerarse no disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun etiqueta `moe`); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65536 tokens en la configuracion de servicio de referencia (1 stream); contexto nativo del modelo no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Flint-Q4_K_M.gguf`), empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | `ggml-org/Flint-GGUF` |
| Modelo de drafting | `incoai/Flint-DFlash2-GGUF` (`Flint-DFlash2-Q4_K_M.gguf`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.3.0 (`loom-fetch`, `loom-serve`) sobre ROCm |
| API | Compatible con OpenAI (`/v1/chat/completions`) en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Flint mas alla de la etiqueta `moe`, que indica un transformer con mezcla de expertos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card de este repositorio se centra exclusivamente en el empaquetado y el rendimiento del runtime, no en el modelo.

La innovacion tecnica destacable esta en el stack de inferencia. El paquete usa decodificacion especulativa con un modelo borrador DFlash (profundidad de drafting 3 en Loom) y una espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), ademas de un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. Segun el autor, la combinacion alcanza el 67 % de aceptacion de tokens redactados y mejora el prefill entre un 58 % y un 97 % frente a llama.cpp en documentos de 1k a 32k tokens.

## Capacidades

- Generacion de texto conversacional multi-turno a traves de una API compatible con OpenAI.
- Razonamiento y generacion de codigo: capacidades esperables de un modelo de la familia Flint, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Decodificacion especulativa integrada mediante el modelo borrador DFlash, con aceptacion del 67 % de tokens redactados.
- Servicio concurrente: soporta configuracion de 4 streams en paralelo (con drafting desactivado en ese modo).
- Contexto largo en servicio: hasta 65536 tokens en configuracion de un solo stream.
- Capacidades multilingues, tool calling, modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete se instala con `pipx` y se sirve en `127.0.0.1:8080` con una API compatible con OpenAI, lo que permite conectar clientes existentes sin cambios de codigo. Es adecuado para entornos donde los datos no pueden salir de la maquina.
- Procesamiento de documentos largos en local: con 65536 tokens de contexto y un prefill de hasta 2714 tok/s en documentos de 8k tokens, resulta viable resumir o extraer informacion de contratos, informes o documentacion tecnica en una sola pasada.
- Prototipado de agentes y pipelines de razonamiento multi-paso: la API compatible con OpenAI y el soporte de 4 streams permiten montar orquestadores que lancen varias consultas concurrentes sobre el mismo servidor.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan con el mismo GGUF, lo que lo convierte en una referencia util para equipos que comparan motores de inferencia en hardware AMD.
- Despliegue en GPU de consumo profesional: la Radeon AI PRO R9700 con 32 GB puede servir el modelo cuantizado a Q4_K_M, lo que facilita estaciones de trabajo con una sola GPU para desarrollo y pruebas.
- Generacion de codigo asistida en local: integrable en editores o CLIs mediante la API HTTP, con la ventaja de no depender de servicios en la nube y de mantener el codigo del usuario dentro de la infraestructura propia.
- Benchmarking de hardware Strix Halo: los datos de decodificacion (112 tok/s en contexto corto, 78,4 tok/s a 2k, 59,1 tok/s a 32k) sirven como linea base para validar el rendimiento de equipos con Ryzen AI Max+ 395.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente a llama.cpp ROCm y Vulkan, mismo GGUF y mismas peticiones. Medianas de 6 sesiones (4 streams: mediana de 4).

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 82,8 | 112,0 | +35 % | 159,9 | 70 % | 78,2 |
| Decode tok/s, contexto 2k | 68,7 | 78,4 | +14 % | 130,8 | 60 % | 62,8 |
| Decode tok/s, contexto 32k | 66,8 | 59,1 | -11 % | 110,2 | 54 % | 49,3 |
| Prefill tok/s, documento 1k | 1351,1 | 2133,6 | +58 % | 9092,9 | 23 % | 932,8 |
| Prefill tok/s, documento 2k | 1420,8 | 2619,9 | +84 % | 8868,0 | 30 % | 985,9 |
| Prefill tok/s, documento 8k | 1380,0 | 2714,8 | +97 % | 7783,6 | 35 % | 950,8 |
| Prefill tok/s, documento 16k | 1268,5 | 2448,8 | +93 % | 6692,4 | 37 % | 870,7 |
| Prefill tok/s, documento 32k | 1077,1 | 2018,1 | +87 % | 5226,9 | 39 % | 744,1 |
| 4 streams, decode agregado tok/s | 141,0 | 185,8 | +28 % | 387,0 | 48 % | 145,5 |
| Decodificacion especulativa, tokens aceptados | — | 67 % | — | n/a | n/a | — |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el modelo se sirve en una GPU de 32 GB (Radeon AI PRO R9700) y en Strix Halo con memoria unificada, en ambos casos con cuantizacion Q4_K_M.
- GPU soportadas segun la model card: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta compatibilidad con GPUs consumer tipo RTX 4090; el stack esta orientado a ROCm y hardware AMD.
- Despliegue: runtime propietario Loom (`hrx-loom[hf]==0.3.0`) mediante `pipx`, con `loom-fetch` para descargar el preset y `loom-serve` para servir. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: decodificacion de 112 tok/s en contexto corto y 59,1 tok/s a 32k; prefill de 2133,6 a 2714,8 tok/s segun tamano del documento; 185,8 tok/s agregados con 4 streams.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma familia o tamano. La comparacion disponible en la model card es exclusivamente de rendimiento de runtime frente a llama.cpp, no de modelos alternativos.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint Q4_K_M sobre llama.cpp ROCm b1374 | no disponible | 65536 | Inferior en prefill y decode corto; superior en decode a 32k | MIT (modelo) | Publico |
| Flint Q4_K_M sobre llama.cpp Vulkan b12211 | no disponible | 36864 (1 stream) / 147456 (4 streams) | Inferior en todas las filas medidas | MIT (modelo) | Publico |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion sobre el modelo base es minima: no se documentan parametros, contexto nativo, idiomas ni datos de entrenamiento, lo que dificulta evaluar su calidad mas alla del rendimiento del runtime.
- El rendimiento a contexto de 32k en decodificacion es un 11 % inferior a llama.cpp ROCm (59,1 frente a 66,8 tok/s), por lo que cargas con contextos muy largos y generacion sostenida pueden no beneficiarse del cambio.
- Las mediciones proceden de runners de AMD DevLab Dispatch y el propio autor advierte que los runners difieren entre sesiones; llama.cpp no se re-midio para este paquete (datos del 2026-11-13 frente a Loom del 2026-12-01).
- El margen de ruido declarado es de +-3 %, por lo que diferencias menores deben considerarse empate.
- El paquete depende del runtime Loom (`hrx-loom`), no de herramientas estandar del ecosistema; esto limita la portabilidad y la inspeccion con utilidades habituales de GGUF.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los habituales de un modelo de lenguaje sin evaluacion publicada.
- Licencia MIT para el empaquetado; conviene verificar la licencia del checkpoint base `ggml-org/Flint-GGUF` antes de uso comercial.
- El repositorio es de staging (`loom-fun-staging`), con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un estado de publicacion preliminar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/ggml-org-Flint-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Flint-GGUF
- Modelo de drafting DFlash: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Run de medicion Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46566366923
- Run de medicion llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300467
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
