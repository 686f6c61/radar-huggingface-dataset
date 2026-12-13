# loom-draft/unsloth-gemma-4-31B-it-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `gemma-4-31B-it-Q4_K_M.gguf` del repositorio `unsloth/gemma-4-31B-it-GGUF`. Lo publica el usuario `loom-draft` y está orientado a dos aceleradores AMD concretos: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete se ha generado con el flujo de trabajo `loom-skills` y sirve para ejecutar el modelo con el runtime `loom-serve` del ecosistema Loom de ROCm.

La relevancia del artefacto es de infraestructura, no de modelado: la model card incluye mediciones comparativas frente a llama.cpp (ROCm b1374 y Vulkan b12211) sobre el mismo GGUF, los mismos prompts y el mismo runner, con ganancias de entre el 44 % y el 60 % en decodificación y prefill según el caso, y hasta un 102 % del techo teórico (roofline) en decodificación agregada con 4 flujos. También documenta decodificación especulativa con un modelo borrador DFlash y una tasa de aceptación del 48 % de los tokens propuestos.

El modelo subyacente es Gemma 4 31B en variante instruct, cuantizado a Q4_K_M, con una ventana nativa de 262.144 tokens. El paquete Loom, sin embargo, limita el servicio a 8.192 tokens por petición en la R9700 por el dimensionado fijo del pool de memoria. El repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB (solo metadatos y programas, sin pesos) y licencia MIT declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint original de Google; el paquete no modifica los pesos |
| Parametros totales | 31B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; el preset de la R9700 sirve hasta 8.192 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (según la model card del paquete); la del checkpoint base no se detalla en la información proporcionada |
| Formato de pesos | GGUF (Q4_K_M); el paquete distribuye programas `.loom` y `model.json`, no los pesos |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: envuelve el GGUF `gemma-4-31B-it-Q4_K_M.gguf` de `unsloth/gemma-4-31B-it-GGUF` con presets de ejecución para `loom-serve`. La arquitectura del modelo subyacente es la de Gemma 4 en su variante de 31B parámetros e instruct, pero la información proporcionada no detalla capas, atención, composición del dataset de preentrenamiento, número de tokens ni si hubo RLHF o DPO. Todo eso debe consultarse en la model card del checkpoint base, no en este repositorio.

La innovación técnica que sí documenta la tarjeta es la integración de decodificación especulativa mediante DFlash: se carga un modelo borrador (`Anbeeld/gemma-4-31B-it-DFlash-GGUF`, cuantización Q4_K_M) con profundidad de borrador 3 en Loom y `--spec-draft-n-max 15` en llama.cpp. En las pruebas de un solo flujo, el 48 % de los tokens propuestos por el borrador fueron aceptados. Además, el paquete usa un pool de memoria de tamaño fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), ajustes que condicionan las cifras de rendimiento publicadas.

## Capacidades

- Generación de texto conversacional en formato chat mediante endpoint compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs.enable_thinking`; en el ejemplo de la tarjeta aparece desactivado.
- Decodificación especulativa con modelo borrador DFlash para acelerar la generación en un solo flujo.
- Servicio multi-flujo: la tarjeta reporta pruebas con 4 peticiones paralelas y throughput agregado.
- Procesamiento de prompts largos (prefill medido hasta 32k tokens de documento).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de Gemma 4 31B en estaciones con Ryzen AI Max+ 395: el paquete permite servir el modelo cuantizado a Q4_K_M con `loom-fetch` y `loom-serve` en dos comandos, sin compilar llama.cpp ni ajustar flags manualmente.
- Servicio de chat en GPU Radeon AI PRO R9700 de 32 GB: el preset `chat-r9700` dimensiona el pool de memoria para 8.192 tokens por petición, adecuado para asistentes conversacionales de contexto medio en una única GPU de consumo profesional.
- Aceleración de decodificación en producción interactiva: con DFlash y profundidad de borrador 3 se obtienen 24,2 tok/s en prompt corto frente a 16,6 tok/s de llama.cpp ROCm, lo que reduce la latencia percibida en asistentes en tiempo real.
- Procesamiento por lotes de documentos largos: el prefill de 388,6 tok/s en documentos de 8k tokens y 313,8 tok/s en 32k permite indexar o resumir corpus extensos con mayor rapidez que llama.cpp (268,8 y 195,8 tok/s respectivamente).
- Servicio concurrente para equipos pequeños: con 4 flujos en paralelo el paquete alcanza 42,9 tok/s agregados, un 13 % por encima de llama.cpp ROCm y un 13,5 % por encima de llama.cpp Vulkan, suficiente para varias sesiones simultáneas en una sola máquina.
- Evaluación comparativa de runtimes en hardware AMD: las tablas de la model card, con metodología detallada (mediana de 3 sesiones, mismos prompts, mismo runner DevLab), sirven como referencia reproducible para decidir entre Loom y llama.cpp en Strix Halo.
- Integración en pipelines con API OpenAI: el endpoint local `/v1/chat/completions` permite conectar herramientas existentes que ya hablan el formato de OpenAI sin cambios de código.

## Benchmarks y rendimiento

Mediciones de la model card sobre Strix Halo (gfx1151), mismo GGUF y mismos prompts, mediana de 3 sesiones:

| Métrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 16,6 | 24,2 | +46 % | 27,9 | 87 % | 8,6 |
| Decode tok/s, contexto 2k | 13,1 | 18,8 | +44 % | 22,9 | 82 % | 7,1 |
| Decode tok/s, contexto 32k | 9,1 | 14,1 | +55 % | 23,3 | 61 % | 6,2 |
| Prefill tok/s, documento 1k | 268,2 | 392,9 | +46 % | 987,9 | 40 % | 217,0 |
| Prefill tok/s, documento 2k | 275,9 | 413,5 | +50 % | 969,3 | 43 % | 229,0 |
| Prefill tok/s, documento 8k | 268,8 | 388,6 | +45 % | 938,4 | 41 % | 226,4 |
| Prefill tok/s, documento 16k | 239,5 | 363,1 | +52 % | 900,8 | 40 % | 208,3 |
| Prefill tok/s, documento 32k | 195,8 | 313,8 | +60 % | 834,1 | 38 % | 176,7 |
| 4 flujos, decode agregado tok/s | 33,5 | 42,9 | +13 % | 42,2 | 102 % | 37,8 |
| Decodificación especulativa, tokens aceptados | — | 48 % | — | n/a | n/a | — |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores son exclusivamente de rendimiento del runtime.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- El paquete no incluye pesos (tamaño de repo 0,0 GB); hay que descargar el GGUF Q4_K_M de 31B desde `unsloth/gemma-4-31B-it-GGUF` con `loom-fetch`.
- En la R9700, el preset dimensiona un pool de memoria fijo que limita el servicio a 8.192 tokens por petición, muy por debajo del contexto nativo de 262.144.
- Runtime: `hrx-loom[hf]==0.2.0`, instalable con `pipx`; servidor `loom-serve` con `--pool_backing=fixed` y `--parameter_mode=preload`.
- Decodificación especulativa: requiere además el borrador `Anbeeld/gemma-4-31B-it-DFlash-GGUF` (`gemma4-31b-it-dflash-Q4_K_M.gguf`).
- VRAM exacta para inferencia: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo (RTX 4090, etc.), vLLM, llama.cpp, Ollama o TGI: no documentada para este paquete; las instrucciones solo cubren `loom-serve` sobre AMD.
- Throughput y latencia: ver tabla de benchmarks (24,2 tok/s de decode en prompt corto y 392,9 tok/s de prefill en 1k en Strix Halo).

## Comparativa con modelos similares

La comparación relevante aquí es de runtimes sobre el mismo modelo, no de modelos distintos:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1374 | llama.cpp Vulkan b12211 |
|---|---|---|---|
| Modelo servido | Gemma 4 31B Q4_K_M (GGUF) | Gemma 4 31B Q4_K_M (GGUF) | Gemma 4 31B Q4_K_M (GGUF) |
| Decode, prompt corto | 24,2 tok/s | 16,6 tok/s | 8,6 tok/s |
| Prefill, 32k | 313,8 tok/s | 195,8 tok/s | 176,7 tok/s |
| 4 flujos agregados | 42,9 tok/s | 33,5 tok/s | 37,8 tok/s |
| Decodificación especulativa | DFlash, profundidad 3, 48 % aceptación | DFlash, `--spec-draft-n-max 15` | DFlash, `--spec-draft-n-max 15` |
| Licencia | MIT | no disponible en la información | no disponible en la información |
| Contexto servido | 8.192 tok/petición en R9700; nativo 262.144 | 65.536 (`-c 65536`) en la prueba ROCm | 36.864 en 1 flujo; 147.456 en 4 flujos |

Comparación con otros modelos de 31B (Gemma 4 frente a alternativas de tamaño similar): no disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: es un paquete de despliegue. Cualquier evaluación de calidad (razonamiento, código, matemáticas) debe hacerse sobre el checkpoint base, cuyos benchmarks no se incluyen aquí.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0,0 GB; los pesos no están incluidos y deben obtenerse por separado.
- El contexto efectivo en la R9700 queda recortado a 8.192 tokens por petición por el pool de memoria fijo, lejos de los 262.144 nativos; para prompts largos hay que revisar el preset.
- Las cifras de rendimiento se midieron con espera activa de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo; en servidores compartidos esto puede penalizar.
- La comparación con llama.cpp usa los valores por defecto de cada motor sin barrido de ajustes; no es una comparativa exhaustiva y los propios autores reconocen ruido de ±3 % entre sesiones.
- Solo se documenta soporte para dos aceleradores AMD concretos; no hay garantía de funcionamiento en otras GPU, ni instrucciones para CUDA, vLLM u Ollama.
- La licencia MIT se declara en la tarjeta del paquete, pero la licencia del checkpoint base (`unsloth/gemma-4-31B-it-GGUF`) no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- No hay datos sobre sesgos, tasa de alucinación ni cobertura de idiomas del modelo subyacente en la información disponible.
- Los resultados de búsqueda web recibidos corresponden a Loom (la herramienta de grabación de pantalla) y a la marca de ropa Loom, no al ecosistema Loom de ROCm; no aportan información válida sobre este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-31B-it-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/gemma-4-31B-it-DFlash-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
