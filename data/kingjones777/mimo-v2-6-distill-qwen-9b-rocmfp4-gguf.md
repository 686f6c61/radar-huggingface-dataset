# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario kingjones777. Se trata de un modelo multimodal (image-text-to-text) de aproximadamente 8.950 millones de parámetros, destilado sobre una base Qwen de 9B, orientado a cargas de trabajo agénticas y de uso de herramientas (tool calling). La particularidad de esta versión es que emplea los formatos ROCmFP4/ROCmFPX (tipos GGML 100-106), diseñados específicamente para la GPU integrada Radeon 8060S del Ryzen AI Max+ 395 (Strix Halo, gfx1151) con memoria unificada de 128 GiB.

El modelo base incorpora una torre de visión que se exporta como archivo `mmproj` independiente en F16, aunque la build de inferencia documentada por el autor indica que la visión no está soportada en ese build concreto. El repositorio ofrece dos niveles de cuantización (STRIX_LEAN y FAST) con métricas medidas en hardware real: hasta 43,46 tok/s de decodificación y 681,4 tok/s de prefill en la variante FAST, con 131.072 tokens de contexto cargados.

Su relevancia radica en que demuestra que un modelo de 9B multimodal con capacidades agénticas puede ejecutarse a velocidad interactiva en hardware de consumo AMD (un mini-PC con Ryzen AI Max+ 395), sin necesidad de GPUs dedicadas de datacenter, usando cuantización de 4 bits específica para ROCm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilado de Qwen 9B); multimodal con torre de visión exportada como `mmproj` |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (cargados y medidos en la build de referencia) |
| Tipos de cuantización | ROCmFP4 (Q4_0), Q6_K en la cabeza de salida (STRIX_LEAN), F16 (mmproj); tipos GGML 100-106 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Tamaño del repositorio | 10,9 GB |
| Tamaños de archivo | STRIX_LEAN: 5.251.552.384 bytes; FAST: 4.771.353.728 bytes; mmproj F16: 918.166.048 bytes |
| Ftype | 106 (STRIX_LEAN) / 103 (FAST) |

## Arquitectura y entrenamiento

El modelo base es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo denso de ~8,95B parámetros construido sobre una arquitectura Qwen de 9B y destilado. El checkpoint declara en su `config.json` un `mtp_num_hidden_layers: 1`, pero el índice de pesos (760 tensores) no contiene tensores `mtp`/`nextn`, ni aparecen en ninguno de los cuatro shards safetensors, por lo que no dispone de cabeza MTP funcional. Tampoco existen cabezas entrenadas para decodificación especulativa tipo `draft-mtp`, `draft-dflash`, `draft-dspark` o `draft-eagle3`.

La contribución técnica de esta publicación es la cuantización a ROCmFP4/ROCmFPX, formatos de 4 bits desarrollados por el equipo ROCmFPX y compatibles con builds específicos de llama.cpp/ggml para gfx1151. La variante STRIX_LEAN protege la cabeza de salida en Q6_K, lo que añade 0,45 GB y cuesta un 6,1 % de velocidad de decodificación pero mejora la perplejidad un 4,9 % (8,2378 frente a 8,6603 en wikitext-2, 40 chunks). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking`, desactivado por defecto en el comando de ejemplo.
- Soporte de tool calling / function calling: medido en 6/8 llamadas correctas en modo requerido y 5/8 en modo automático.
- Capacidades agénticas y razonamiento multi-paso (etiquetado como `agentic` y `tool-use`).
- Capacidades multimodales (image-text-to-text): la torre de visión se distribuye como `mmproj` F16, aunque la build de referencia del autor indica visión no soportada.
- Generación de código: 42,9 tok/s de media en dos prompts de código.
- Caché de prompt: 6.962 de 6.986 tokens en el segundo turno.
- Compatible con endpoints (tag `endpoints_compatible`).
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistente local de código en estación de trabajo AMD: con 131.072 tokens de contexto y 42,9 tok/s en generación de código, el modelo puede mantener sesiones largas de programación asistida sobre repositorios completos sin salir del equipo, usando Super Roc o llama-server con `--jinja`.
- Agentes autónomos con tool calling en local: el soporte medido de function calling (6/8 en modo requerido) permite construir agentes que invocan APIs, ejecutan comandos o consultan bases de datos en entornos con requisitos de privacidad, sin depender de la nube.
- Atención al cliente automatizada multi-turno: la ventana de 131.072 tokens y la caché de prompt (6.962/6.986 tokens reutilizados en el segundo turno) permiten conversaciones largas con historial extenso y baja latencia en turnos sucesivos.
- Procesamiento de documentos largos con razonamiento: activando el modo thinking por petición, el modelo puede analizar informes extensos, resumir contratos o extraer datos estructurados de documentos de decenas de miles de tokens.
- Prototipado multimodal en Strix Halo: aunque la build de referencia no soporta visión, el `mmproj` F16 se distribuye para builds de llama.cpp que sí la habiliten, permitiendo experimentar con image-text-to-text en hardware de consumo AMD.
- Despliegue en mini-PC o nodo edge con memoria unificada: con 5,25 GB (STRIX_LEAN) o 4,77 GB (FAST) de pesos, el modelo cabe holgadamente en los 128 GiB del Ryzen AI Max+ 395 y deja espacio para el contexto KV y otros servicios.
- Evaluación comparativa de cuantizaciones: las dos variantes (STRIX_LEAN y FAST) con perplejidad y velocidades medidas permiten estudiar el compromiso calidad/velocidad de ROCmFP4 en modelos de 9B.

## Benchmarks y rendimiento

Métricas medidas por el autor en un Ryzen AI Max+ 395 (Radeon 8060S, 128 GiB), Super Roc 0.20.0, una petición a la vez, 2026-11-23:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 7 s |
| Prompt tok/s (p1k) | 1937,6 |
| Prompt tok/s (p8k) | 2014,9 |
| Generación tok/s (p1k) | 42,64 |
| Generación tok/s (p8k) | 39,4 |
| Generación de código tok/s | 42,9 (media de 2 prompts) |
| Tool calls (requerido / auto) | 6/8 / 5/8 |
| Caché de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | no soportada en esta build |
| Drafter | off |

Comparativa de archivos (decode tok/s, prefill tok/s, perplejidad wikitext-2):

| Archivo | Bytes | Ftype | Decode tok/s | Prefill tok/s | PPL (wikitext-2) |
|---|---:|---:|---:|---:|---:|
| Q4_0-ROCmFP4-STRIX_LEAN | 5.251.552.384 | 106 | 40,97 | 650,6 | 8,2378 ±0,079 |
| Q4_0-ROCmFP4-FAST | 4.771.353.728 | 103 | 43,46 | 681,4 | 8,6603 ±0,084 |
| BF16 origen (referencia) | 17.920.693.376 | — | — | — | 8,4921 ±0,084 |

Backend y decodificación especulativa (tier FAST, generaciones de 256 tokens):

| Backend | `--spec-type` | Decode tok/s | Prefill tok/s |
|---|---|---:|---:|
| ROCm0 | none | 43,48 | 687,6 |
| ROCm0 | ngram-map-k | 43,48 | 688,4 |
| ROCm0 | ngram-simple | 43,23 | 689,6 |
| ROCm0 | ngram-mod | 43,42 | 682,6 |
| ROCm0 | ngram-cache | 42,19 | 681,3 |
| Vulkan0 | none | 42,14 | 509,9 |
| Vulkan0 | ngram-simple | 41,66 | 519,5 |
| Vulkan0 | ngram-cache | 41,69 | 509,4 |
| Vulkan0 | ngram-map-k | 41,59 | 517,0 |
| Vulkan0 | ngram-mod | 41,93 | 498,8 |
| Control de deriva (Vulkan0/none, re-ejecutado) | — | 42,06 | 497,1 |

No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~5,25 GB para STRIX_LEAN, ~4,77 GB para FAST, más ~0,92 GB para el `mmproj` F16 si se usa visión, más el espacio del KV cache para el contexto configurado (hasta 131.072 tokens).
- GPU objetivo principal: Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151), con 128 GiB de memoria unificada.
- No es compatible con llama.cpp estándar: requiere una build con soporte ROCmFP4 (tipos GGML 100-106).
- Backends medidos: ROCm0 (preferido, 43,48 tok/s decode y 687,6 tok/s prefill) y Vulkan0 (42,14 tok/s decode y 509,9 tok/s prefill).
- Opciones de despliegue: Super Roc 0.20.0 (`superroc serve`), llama-server con `-dev ROCm0 -ngl 999 -fa on -dio --jinja`, y Lemonade con configuración `llamacpp.rocm_bin=/opt/superroc/lemonade`.
- Decodificación especulativa: no aporta nada en prompts no vistos; el modelo no tiene cabeza MTP ni cabezas draft entrenadas.
- Latencia y throughput: 1937,6-2014,9 tok/s de prefill y 42,64-39,4 tok/s de generación (p1k-p8k) en Ryzen AI Max+ 395.
- En GPUs consumer NVIDIA o en GPUs AMD distintas de gfx1151 no está verificado; los tipos ROCmFP4 son específicos de la plataforma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4 (este) | ~8,95B | 131.072 | MIT | GGUF ROCmFP4 en HF | Cuantización para Strix Halo; build propia de llama.cpp |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | ~8,95B | no disponible | MIT | safetensors en HF | Modelo original sin cuantizar; BF16 ~17,9 GB |
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix | ~8,95B | no disponible | MIT | GGUF en HF | Variante con matriz de importancia del mismo autor |
| Otros modelos Qwen 9B cuantizados en GGUF | ~9B | variable | variable | GGUF estándar | Compatibles con llama.cpp estándar sin build ROCmFP4 |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere una build no estándar de llama.cpp con soporte ROCmFP4 (tipos GGML 100-106); llama.cpp estándar rechaza estos tipos de tensor.
- La build de referencia no soporta visión, pese a que el modelo base es multimodal y se distribuye el `mmproj`.
- No dispone de cabeza MTP ni cabezas draft entrenadas: la decodificación especulativa (`draft-mtp`, `draft-dflash`, `draft-dspark`, `draft-eagle3`) no funciona.
- La decodificación especulativa basada en ngram no mejora el rendimiento en prompts no vistos.
- La mejora de perplejidad de STRIX_LEAN frente al BF16 origen (8,2378 frente a 8,4921) se midió en una muestra estrecha de 40 chunks con ±0,08 de error; el autor advierte que no debe interpretarse como que 4 bits superen a 16.
- El tool calling medido es imperfecto: 6/8 en modo requerido y 5/8 en modo automático.
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y las dependencias (ROCmFPX, llama.cpp/ggml) tienen sus propias licencias que deben verificarse.
- El rendimiento medido es específico de Ryzen AI Max+ 395 con 128 GiB; en otras configuraciones de memoria unificada o GPUs distintas no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante imatrix: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
