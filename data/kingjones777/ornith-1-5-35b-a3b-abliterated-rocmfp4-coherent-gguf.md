# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT es una cuantizacion GGUF de 4 bits del modelo Ornith-1.5-35B-A3B en su variante abliterated (sin censura), publicada por el usuario kingjones777. El modelo original lo desarrolla ornith-ai; la abliteracion la realiza huihui-ai, y la cuantizacion BF16 de partida es de PocketAiHub. Este repositorio anade unicamente la escalera de cuantizacion ROCmFP4/ROCmFPX, la compilacion de doble backend (ROCm y Vulkan) y las mediciones de rendimiento.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 34.660.610.688 parametros totales (aproximadamente 35B) y 3B activos por token, lo que explica su alta velocidad de decodificacion pese al tamano. La cuantizacion COHERENT (ftype 102) ocupa 18,5 GiB con 4,58 bits por peso y preserva tanto la cabeza de salida como los embeddings de tokens en q6_K, algo unico entre las variantes de 4 bits de esta familia.

Su relevancia actual radica en que esta optimizado para hardware AMD Strix Halo (gfx1151, Radeon 8060S), un segmento con poca cobertura de cuantizaciones especializadas. Alcanza 64,51 tok/s en decodificacion sobre Vulkan, un 14,4 % mas que el mismo fichero sobre ROCm, y requiere una compilacion especifica de llama.cpp (ROCmFPX) porque usa tipos de tensor ggml 100-119 que el llama.cpp upstream no reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (configuracion medida; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | GGUF ROCmFP4 (ftype 102, Q4_0_ROCMFP4_COHERENT); familia con variantes ftype 103, 106, 111, 115 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos ggml 100-119, requiere ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token manteniendo la capacidad del modelo completo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada.

La innovacion tecnica de este repositorio es la cuantizacion ROCmFP4, que introduce tipos de tensor ggml propios (100-119) para aprovechar las capacidades de computo en 4 bits de las GPU AMD RDNA 3.5 (gfx1151). La variante COHERENT mantiene la cabeza de salida (`output.weight`) y los embeddings de tokens (`token_embd.weight`) en q6_K, lo que preserva la coherencia de la generacion frente a cuantizaciones mas agresivas. El binario unico soporta ambos backends (ROCm/HIP y Vulkan) seleccionables en tiempo de ejecucion mediante el flag `-dev`, sin recompilacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento y generacion de prosa, codigo y JSON (las cuatro categorias medidas en los benchmarks del autor).
- Flujos agenticos y bucles multi-paso, con recomendacion explicita de usar penalizacion de repeticion para evitar bucles divergentes.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modelo abliterated: sin las capas de rechazo del modelo original, orientado a uso sin restricciones de contenido.
- No se documenta soporte de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Chat conversacional local en hardware Strix Halo: con 64,51 tok/s de decodificacion en Vulkan y 32K de contexto, permite conversaciones fluidas multi-turno en una unica maquina sin GPU dedicada.
- Bucles agenticos con cache caliente: al ser un modelo de 3B activos y decodificacion rapida, es adecuado para agentes que encadenan muchas llamadas cortas donde el cuello de botella es la generacion, no el prefill.
- Generacion de JSON estructurado: la categoria JSON mantiene 64,03 tok/s en Vulkan, util para extraccion de datos y pipelines de salida estructurada.
- RAG y contextos largos en ROCm: el prefill de 395 tok/s en ROCm (frente a 249 en Vulkan) lo hace preferible para cargas dominadas por prompt, como recuperacion aumentada con documentos largos.
- Generacion de codigo asistida: la categoria code alcanza 64,51 tok/s en Vulkan; util para autocompletado y generacion en editores locales.
- Prototipado de investigacion sin censura: la variante abliterated permite estudiar comportamientos del modelo sin las capas de rechazo, en entornos controlados.
- Despliegue en estaciones AMD unificadas: con ~20-21 GiB de VRAM/GTT a 32K de contexto, cabe en los 128 GB de memoria unificada de un Ryzen AI Max+ 395.

## Benchmarks y rendimiento

Mediciones del autor sobre Ryzen AI Max+ 395 (Strix Halo), Radeon 8060S gfx1151, 128 GB unificados, ROCm 7.2.4, Ubuntu 24.04, contexto 32768, cache KV q8_0, temperatura 0, top_k 1, 400 tokens, mediana de 3 ejecuciones.

| Backend | code (tok/s) | prose (tok/s) | reason (tok/s) | json (tok/s) | prefill (tok/s) | GTT |
|---|---:|---:|---:|---:|---:|---:|
| Vulkan0 | 64,51 | 62,63 | 64,27 | 64,03 | 249 | 20 GiB |
| ROCm0 | 56,38 | 56,28 | 56,15 | 56,32 | 395 | 21 GiB |
| Diferencia | +14,4 % | +11,3 % | +14,4 % | +13,7 % | -37 % | |

Comparativa dentro de la familia de cuantizaciones del mismo autor:

| Variante | ftype | Tamano | Decode Vulkan | Decode ROCm | Prefill ROCm |
|---|---|---:|---:|---:|---:|
| COHERENT (esta) | 102 | 18,5 GiB | 64,51 | 56,38 | 395 |
| STRIX_LEAN | 106 | 17,5 GiB | 62,69 | 56,59 | 423 |
| FAST | 103 | 17,4 GiB | 62,30 | 57,35 | 426 |
| Q8_ROCMFPX | 111 | 33,4 GiB | 46,82 | 42,28 | 331 |
| Q8_ROCMFPX_AGENT | 115 | 33,9 GiB | 46,17 | 41,67 | no disponible |

Prueba de truncacion: 0 fallos en 48 generaciones tanto en Vulkan como en ROCm, alcanzando los 400 tokens completos en todas. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/GTT estimada: ~20 GiB en Vulkan y ~21 GiB en ROCm con contexto de 32K y cache KV q8_0.
- Hardware de referencia: Ryzen AI Max+ 395 (Strix Halo) con Radeon 8060S gfx1151 y 128 GB de memoria unificada.
- No cabe en GPU de consumo con menos de 20 GB de VRAM; requiere memoria unificada o GPU con al menos 24 GB para contexto completo.
- Despliegue: exclusivamente mediante llama.cpp compilado desde ROCmFPX (https://github.com/charlie12345/ROCmFPX) con `-DGGML_HIP=ON -DGGML_VULKAN=ON -DAMDGPU_TARGETS=gfx1151`. El llama.cpp upstream no carga el fichero (error de tipo ggml 101 fuera del rango [0, 43)).
- Flags recomendados: `-dev Vulkan0` o `-dev ROCm0`, `-fa on`, `-ngl 999`, `-ctk q8_0 -ctv q8_0`, `-c 32768`, `-b 8192 -ub 2048`, `--jinja`, `--repeat-penalty 1.05 --repeat-last-n 256`.
- Throughput: 64,51 tok/s decode en Vulkan y 395 tok/s prefill en ROCm. La penalizacion de repeticion cuesta entre un 7 % y un 11 % de throughput.
- Nota de compilacion: usar Unix Makefiles con gmake (Ninja no suele estar disponible), pasar `-DVulkan_GLSLC_EXECUTABLE=/usr/bin/glslc`, y limitar a `-j16` para evitar OOM en maquinas de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B COHERENT (esta) | 35B totales / 3B activos | 32K | 64,51 (Vulkan) | Apache 2.0 | GGUF en HF |
| Ornith-1.5-35B-A3B STRIX_LEAN | 35B totales / 3B activos | 32K | 62,69 (Vulkan) | Apache 2.0 | GGUF en HF |
| Ornith-1.5-35B-A3B FAST | 35B totales / 3B activos | 32K | 62,30 (Vulkan) | Apache 2.0 | GGUF en HF |
| Ornith-1.5-35B-A3B Q8_ROCMFPX | 35B totales / 3B activos | 32K | 46,82 (Vulkan) | Apache 2.0 | GGUF en HF |

No se dispone de datos comparativos frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado las capas de rechazo, por lo que puede generar contenido sensible sin filtros. Requiere supervision en produccion.
- Riesgo de bucles de repeticion: con los controles de repeticion por defecto, una decodificacion greedy puede entrar en un bucle sin fin en tareas agenticas. Es obligatorio usar `--repeat-penalty 1.05 --repeat-last-n 256`.
- No usar DRY sampling en tareas de checksum o hash: el autor midio que DRY corrompia un sha256 que el modelo debia reproducir.
- Compatibilidad restringida: no funciona con llama.cpp estandar ni con vLLM, Ollama o TGI sin soporte de los tipos ggml 100-119. Solo ROCmFPX compilado especificamente.
- Optimizado para gfx1151 (Strix Halo); el rendimiento en otras GPU AMD o NVIDIA no esta documentado.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura puede conllevar obligaciones legales adicionales segun la jurisdiccion.
- El contexto medido es de 32K; no se confirma si el modelo base soporta ventanas mayores.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF
- Repositorio de la familia completa de cuantizaciones: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF
- Modelo base cuantizado BF16: https://huggingface.co/PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF
- Abliteracion original: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Compilacion ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfil del autor de la abliteracion: https://huggingface.co/huihui-ai
- Perfil del autor de la cuantizacion BF16: https://huggingface.co/PocketAiHub
- Perfil del desarrollador original: https://huggingface.co/ornith-ai
