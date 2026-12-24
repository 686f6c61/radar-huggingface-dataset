# loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom

## Resumen

NemoChonk-Nano-95B-A7B-Preview-loom es un paquete de despliegue en formato `.loom` (programas `.loom` mas una tarjeta `model.json`) publicado por el usuario `loom-fun` para el checkpoint GGUF sin modificar `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, en su cuantizacion `UD-Q4_K_XL`. El paquete no es un modelo nuevo: es un empaquetado que permite ejecutar ese GGUF sobre el runtime AMD Loom (`loom-serve`, distribuido en el extra `hrx-loom[hf]==0.3.0`), generado en un AMD Ryzen AI Max+ 395 "Strix Halo" con el flujo de trabajo `loom-skills`.

Por el nombre del checkpoint base se deduce un modelo multimodal de tipo imagen-texto con arquitectura MoE de 95.000 millones de parametros totales y unos 7.000 millones activos, con contexto nativo de 1M tokens segun la documentacion del paquete (`chat-1m` admite 1.048.495 tokens). La tarjeta esta centrada en rendimiento de inferencia local sobre GPU integrada AMD: declara entre 60,9 y 104,5 tokens/s en decodificacion segun carga, y 2.174-2.799 tokens/s en prefill, con ganancias de entre el +93 % y el +399 % frente a llama.cpp en la misma maquina.

Su relevancia actual es practica: demuestra decodificacion especulativa (MTP, con un 55 % de tokens aceptados) y planificacion mixta por ITL para servir contextos de 128K-1M en hardware consumer AMD. La licencia del paquete es MIT y el repositorio acumula 1.394 descargas y 9 "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto (inferido del pipeline y del nombre del checkpoint; no detallado en la tarjeta) |
| Parametros totales | 95 000 millones (95B, segun el nombre del checkpoint) |
| Parametros activos | 7 000 millones (A7B, segun el nombre del checkpoint) |
| Longitud de contexto | Hasta 1M tokens (preset `chat-1m`; admite 1 048 495 tokens). Se reportan mediciones a 128K y 256K |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unsloth) para el modelo; `Q8_0` para el cabezal MTP de decodificacion especulativa |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El checkpoint subyacente es una mezcla de expertos (MoE) de 95B totales y ~7B activos por token, con capacidades de vision y entrada imagen-texto (tags `vision` e `image-text-to-text`, pipeline `image-text-to-text`). El paquete anade decodificacion especulativa mediante un cabezal MTP (`mtp-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf`), con profundidad de borrador configurable (7 en Loom, 3 en el `--spec-draft-n-max` de llama.cpp) y un amortiguador de aceptacion del 55 % de tokens esbozados. Tambien declara decodificacion adaptativa sobre prompts estructurados (codigo, matematicas, tool calling, edicion/copia) combinando MTP y prompt-lookup.

En el plano de entrenamiento no hay informacion publicada en la tarjeta: no se indican tokens de entrenamiento, composicion del dataset, fases SFT/RLHF/DPO ni detalles de la vision encoder. La contribucion tecnica del paquete es de inferencia, no de modelado: memoria elástica por defecto (`--pool_backing=elastic`), espera activa de completions en GPU (`completion_spin_ns=4294967295`), y planificacion mixta acotada por ITL (`decode-itl-v3`) que mantiene flujos de decodificacion concurrentes durante un prefill de 128K (ITL mediana de 250 ms frente a 2.328 ms).

## Capacidades

- Generacion de texto y conversacion multi-turno en formato de API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento con nivel de esfuerzo configurable (`reasoning_effort`, p. ej. `low`).
- Soporte de tool calling: la tarjeta evalua el modelo con 4 esquemas de funciones OpenAI.
- Capacidades de agente y razonamiento multi-paso, con decodificacion adaptativa para prompts estructurados.
- Vision: pipeline imagen-texto (inferido del pipeline y de los tags; no hay detalles de resolucion ni numero de imagenes por prompt).
- Generacion de codigo y resolucion de problemas matematicos (cargas incluidas en sus benchmarks).
- Contexto largo nativo de hasta 1M tokens admitidos.
- Decodificacion especulativa integrada (MTP) y copia/edicion rapida mediante prompt-lookup.
- Concurrencia: multiples flujos de decodificacion simultaneos (mediciones a 4 streams y a 3 streams + prefill de 128K).

## Casos de uso

- **Asistente de codigo local sobre portatil AMD**: usar `loom-serve` sobre un Ryzen AI Max+ 395 para autocompletado y explicacion de codigo a ~75-77 tokens/s en decodificacion, sin depender de la nube ni de una GPU dedicada.
- **Agentes con tool calling en produccion interna**: el modelo se ha medido con 4 esquemas OpenAI a 87,1-87,3 tokens/s, lo que permite ciclos de herramienta iterativos con latencia acotada en entornos de escritorio y edge.
- **Analisis de documentos extensos (128K-1M tokens)**: gracias al preset `chat-1m` y a un prefill de ~2.571 tokens/s a 128K, es viable indexacion y preguntas sobre contratos, manuales tecnicos o bases de codigo completas en local.
- **Transcripcion y analisis de capturas de pantalla o diagramas**: combinando la pipeline imagen-texto con contexto largo se pueden procesar series de imagenes acompanadas de texto de referencia.
- **Tutoria matematica paso a paso**: las cargas de soluciones matematicas trabajadas rinden 84,9-89,0 tokens/s, adecuadas para generar explicaciones detalladas e iterativas en un entorno interactivo.
- **Traduccion y reescritura de ficheros**: el perfil de "copy/edit" combina prompt-lookup y MTP y alcanza 104,5-105,7 tokens/s, apropiado para transformar plantillas, configuraciones o documentacion masiva.
- **Atencion al cliente automatizada multi-turno**: contexto de 1M tokens y concurrencia de varios flujos con ITL estable (250 ms con 3 flujos y prefill de 128K) permiten mantener sesiones largas sin bloquearse.
- **Servidor de inferencia experimental para investigacion**: el paquete incluye metodologia de comparacion frente a llama.cpp ROCm y Vulkan, util para reproducir benchmarks en hardware Strix Halo.

## Benchmarks y rendimiento

La tarjeta no publica benchmarks academicos (MMLU, HumanEval, GSM8K, etc.); los unicos datos son de rendimiento de inferencia en un GMKtec EVO-X2 con Ryzen AI Max+ 395 (Radeon 8060S), limite de 123 W, GGUF `UD-Q4_K_XL`.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---:|---:|---:|
| Decode tok/s, prompt corto, muestreo recomendado | 60,9 | +93 % | — |
| Decode tok/s, prompt corto, greedy | 68,4 | +126 % | 123 % |
| Decode tok/s, 2K contexto, muestreo recomendado | 71,8 | +135 % | — |
| Decode tok/s, 2K contexto, greedy | 79,3 | +113 % | 109 % |
| Decode tok/s, 32K contexto, muestreo recomendado | 66,5 | +110 % | — |
| Decode tok/s, 32K contexto, greedy | 78,1 | +157 % | 117 % |
| Prefill tok/s, documento 1K | 2.174,1 | +254 % | 47 % |
| Prefill tok/s, documento 8K | 2.701,1 | +329 % | 60 % |
| Prefill tok/s, documento 32K | 2.764,7 | +399 % | 71 % |
| 4 streams, decode agregado, greedy | 165,2 | +86 % | 116 % |
| Tokens esbozados aceptados (especulativa) | 55 % | n/a | n/a |

Decodificacion con MTP adaptativo (tokens/s):

| Carga | Loom greedy | Loom muestreo recomendado | llama.cpp ROCm HIP (MTP n=3) | llama.cpp Vulkan (MTP n=3) |
|---|---:|---:|---:|---:|
| Generacion de codigo (4 prompts) | 77,3 | 75,6 | 35,7 / 31,1 | 31,4 / 28,0 |
| Soluciones matematicas (4 prompts) | 89,0 | 84,9 | 38,7 / 38,7 | 35,4 / 35,6 |
| Tool calling (4 esquemas OpenAI) | 87,3 | 87,1 | 36,5 / 34,0 | 35,4 / 29,7 |
| Copiar / editar (prompt-lookup + MTP) | 104,5 | 105,7 | 46,1 / 44,7 | 43,0 / 38,8 |

Contexto largo (`chat-1m`, mediana de 3 ejecuciones):

| Profundidad | Prefill tok/s | Decode tok/s |
|---|---:|---:|
| 128K | 2.571,6 | 71,5 |
| 256K | 2.381,1 | 68,6 |
| Admision de 1M | — | — (1.048.495 tokens admitidos) |

## Requisitos de hardware

- Al ser un MoE de 95B con ~7B activos y los pesos en `Q4_K_XL`, el peso del checkpoint ocupa decenas de gigabytes; el repositorio de la tarjeta indica 0,0 GB porque los pesos residen en el repo base `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`.
- El entorno de referencia es una GPU integrada AMD Radeon 8060S (Ryzen AI Max+ 395 "Strix Halo") con memoria unificada, no una GPU dedicada; no se especifica la VRAM exacta consumida.
- El preset `chat-1m` emplea respaldo elástico de memoria (`--pool_backing=elastic`); `--pool_backing=fixed` no esta soportado para `chat-1m` en Windows 64/64.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom`). Como comparativa tambien se puede ejecutar con llama.cpp (ROCm HIP o Vulkan) cargando el GGUF del repo base.
- Rendimiento esperado en el hardware de referencia: 60,9-79,3 tok/s en decodificacion a 1 stream, hasta 165,2 tok/s agregados con 4 streams, y 2.174-2.799 tok/s en prefill; frente a llama.cpp el margen medido va del +76 % al +399 %.
- No se dan requisitos ni mediciones para GPU NVIDIA (A100, H100, RTX 4090) ni para despliegue con vLLM o TGI: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de ejecucion | Licencia | Rendimiento en hardware local AMD |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-loom (este paquete) | 95B totales / 7B activos | Hasta 1M | `.loom` sobre `loom-serve` o Lemonade | MIT | 60,9-105,7 tok/s decode; 2.174-2.799 tok/s prefill |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (unsloth, base) | 95B totales / 7B activos | Hasta 1M (preset `chat-1m`) | GGUF para llama.cpp, Ollama, Lemonade | No detallada en la informacion disponible | Medido aqui en llama.cpp ROCm HIP / Vulkan: 28-46 tok/s en cargas estructuradas |
| llama.cpp ROCm HIP PR #35028 (14e7c7ad) ejecutando el mismo GGUF | Igual al checkpoint base | Igual al checkpoint base | Binario llama.cpp | Segun el proyecto llama.cpp | 35,7 / 31,1 tok/s (codigo, greedy/muestreo), 46,1 / 44,7 tok/s (copia/edicion) |

No se dispone de datos de modelos comparables de otros fabricantes con este tamano, contexto o hardware; no disponible.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos, calidad multilingue, tasas de alucinacion ni evaluaciones academicas; la tarjeta solo documenta rendimiento de inferencia.
- Los idiomas soportados no estan declarados en la tarjeta.
- El paquete esta orientado a hardware AMD (Strix Halo); no se documenta soporte para NVIDIA ni para backends como vLLM, TGI u Ollama.
- La decodificacion especulativa acepta el 55 % de los tokens esbozados: un 45 % se descarta, con el coste de computo asociado.
- La opcion `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU; puede competir con otras cargas del sistema.
- `--pool_backing=fixed` no esta soportado para `chat-1m` en Windows 64/64.
- Todas las cifras proceden de una unica maquina GMKtec EVO-X2 a 123 W con una sesion de medicion (algunas, mediana de 3) y sin barrido de ajustes en ninguno de los dos motores; no son extrapolables a otros sistemas.
- El estado "Preview" del checkpoint y la fecha de creacion (17 de diciembre de 2026) sugieren un artefacto experimental y reciente.
- Aunque la licencia del paquete es MIT, no se detalla la licencia del checkpoint original de Mistral (referenciado en el ejemplo de peticion como `mistralai/NemoChonk-Nano-95B-A7B-Preview`), lo que debe verificarse antes de uso comercial en produccion.
- El contenido de la model card termina truncado en la seccion de metodologia (ultima frase incompleta), por lo que falta parte de la descripcion del procedimiento con 4 streams.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom
- Checkpoint base GGUF (unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Repositorio `hrx-system` (Loom): https://github.com/ROCm/hrx-system
- Flujo `loom-skills`: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Referencia arXiv 2402.13516 (tag de la model card): https://arxiv.org/abs/2402.13516
- Referencia arXiv 1401.7662 (tag de la model card): https://arxiv.org/abs/1401.7662
