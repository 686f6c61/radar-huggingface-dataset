# Kawlyn/ling-mini-2.0-q4_k_m-loom

## Resumen

Kawlyn/ling-mini-2.0-q4_k_m-loom es un paquete de inferencia nativo para HRX Loom (v0.3.0) del modelo inclusionAI/Ling-mini-2.0 de Ant Group, una arquitectura Mixture-of-Experts (bailingmoe2) con 16.000 millones de parámetros totales y 1.400 millones activos. El repositorio no almacena pesos GGUF propios: fija mediante `model.json.lock` el archivo `Ling-mini-2.0-Q4_K_M.gguf` (9,23 GiB) publicado en inclusionAI/Ling-mini-2.0-GGUF para su descarga automática desde Lemonade Server o loom-fetch.

Su relevancia reside en que ofrece kernels nativos duales para GPUs AMD RDNA4 (gfx12-generic) y RDNA3 (gfx11-generic), con dos configuraciones predefinidas: chat-16gb (contexto de 32K, rows=4) y chat-8gb (contexto de 8K, rows=1) pensada para tarjetas de 8 GB y APUs RDNA3. Incluye benchmarks medidos con Lemonade Server 2026.51.5 frente a ROCm y Vulkan en RX 9070 XT y Radeon 780M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (bailingmoe2), transformer con RoPE parcial 64/128, 1 capa densa inicial, 1 experto compartido y 256 expertos con enrutamiento sigmoid+bias top-4 en 8 grupos |
| Parametros totales | 16B |
| Parametros activos | 1.4B |
| Longitud de contexto | 32K en perfil chat-16gb; 8K en perfil chat-8gb |
| Tipos de cuantizacion | Q4_K_M (unico nivel distribuido en este bundle) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | No se almacenan pesos en el repo; se referencia GGUF (`Ling-mini-2.0-Q4_K_M.gguf`, 9,23 GiB) con formato de bundle HRX Loom (`model.json.lock`) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura bailingmoe2 de inclusionAI: un transformer MoE con 256 expertos, enrutamiento top-4 sobre 8 grupos con funcion sigmoid e inclinacion (bias), un experto compartido y una capa densa inicial. Aplica Rotary Position Embedding parcial con 64 de 128 dimensiones rotadas. La cuantizacion Q4_K_M reduce el peso a 9,23 GiB, lo que permite encajar el modelo en GPU de 16 GB con contexto de 32K y en GPU de 8 GB o APUs con contexto de 8K.

El paquete Loom incluye kernels compilados para RDNA4 (`gfx12-generic`) y RDNA3 (`gfx11-generic`), gestion de memoria por slabs en GPU discreta y por GTT+UMA en APUs. Segun la model card, no hubo entrenamiento adicional en este repositorio: es una conversión de la cuantizacion publicada por inclusionAI.

## Capacidades

- Generacion de texto en ingles y codigo; el benchmark de decodificacion de codigo alcanza 286,4 tok/s en RX 9070 XT con Loom.
- Razonamiento de contexto largo mediante el perfil de 32K tokens (Mini-NIAH 6/6 en 8K y 31K).
- Seguimiento de instrucciones: 10/10 en IFEval dentro de la evaluacion de usabilidad de 18 pruebas.
- Decodificacion especulativa no documentada; el rendimiento reportado se basa en decodificacion estandar con kernels Loom.
- Compatibilidad con Lemonade Server mediante `lemonade pull`.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponible en la informacion.
- Idiomas distintos del ingles: no disponibles.

## Casos de uso

- Servicio local en GPU AMD de escritorio: con el perfil chat-16gb y 12,25 GiB de VRAM pico, se puede servir un asistente de chat a mas de 290 tok/s en una RX 9070 XT, compitiendo con despliegues en la nube por coste y latencia.
- Asistente en APUs y portatiles con GPU integrada Radeon 780M: el perfil chat-8gb con kernels @rdna3 mantiene 41,8-42,6 tok/s con solo 8K de contexto, adecuado para tareas de escritura y resumenes locales sin GPU dedicada.
- Generacion de codigo en editor local: la decodificacion de 286,4 tok/s con 3,44 ms de ITL permite autocompletado de codigo interactivo sobre GGUF Q4_K_M en RX 9070 XT.
- Evaluacion de arquitecturas MoE en hardware AMD: los benchmarks comparados con ROCm b12973 y Vulkan permiten validar el bundle como capa de compatibilidad para bailingmoe2 antes de migrar a produccion.
- Atendimiento por lotes con concurrencia moderada: el agregado N=4 en RX 9070 XT reporta 543,0 tok/s (179,8 tok/s por usuario), util para backends que atienden varios usuarios simultaneos.
- Integracion en pipelines de inferencia via Lemonade Server: el bundle se instala con un comando (`lemonade pull`) y elimina la gestion manual de pesos, sirviendo como paso de despliegue en entornos Windows/Linux con graficas AMD.

## Benchmarks y rendimiento

Datos medidos por el autor con Lemonade Server 2026.51.5:

| Metrica | RX 9070 XT · Loom v0.3.0 | RX 9070 XT · ROCm b12973 | RX 9070 XT · Vulkan0 | Radeon 780M iGPU · Loom @rdna3 | Radeon 780M iGPU · Vulkan1 |
|---|---:|---:|---:|---:|---:|
| Carga en frio | 1,77 s | 6,93 s | 5,83 s | 2,80 s | 6,78 s |
| Decodificacion (ensayo) | 291,8 tok/s (3,42 ms ITL) | 175,8 tok/s | 251,1 tok/s | 41,8 tok/s | 44,1 tok/s |
| Decodificacion (codigo) | 286,4 tok/s (3,44 ms ITL) | 226,2 tok/s | 251,7 tok/s | 42,6 tok/s | 44,3 tok/s |
| Prefill 1K | 13.544 tok/s | 10.130 tok/s | 3.047 tok/s | 1.008 tok/s | 995 tok/s |
| Prefill 8K | 16.417 tok/s (TTFT 489 ms) | 11.299 tok/s | 8.225 tok/s | no disponible | no disponible |
| Agregado N=4 | 543,0 tok/s (179,8/usuario) | 435,0 tok/s | 329,7 tok/s | no disponible | no disponible |
| Eficiencia energetica | 1,169 tok/s/W (224,9 W) | 1,176 tok/s/W (175,1 W) | 2,772 tok/s/W (87,8 W) | no disponible | no disponible |
| VRAM pico | 12,25 GiB | 13,54 GiB | 13,14 GiB | slab | GTT+UMA |
| Mini-NIAH (2x3) | 6/6 (8K y 31K) | no disponible | no disponible | no disponible | no disponible |
| Usabilidad (18) | 16/18 (10/10 IFEval, 0 fugas) | no disponible | no disponible | no disponible | no disponible |
| Paridad greedy vs ROCm | 67,7% prefijo (4/8 exactos) | — | — | — | — |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 12,25 GiB medidos en perfil chat-16gb sobre RX 9070 XT con Q4_K_M; el perfil chat-8gb para 8 GB de VRAM y APUs RDNA3 requiere menos memoria, aunque el valor exacto no esta publicado.
- GPU recomendadas: RDNA4 (serie RX 9000, p. ej. RX 9070 XT) para el perfil chat-16gb; RDNA3 (serie RX 7000 y APUs como Radeon 780M) para el perfil chat-8gb.
- Caben en GPU de consumo de 16 GB (RX 9070 XT) y de 8 GB con el perfil reducido; no hay datos para NVIDIA en la informacion disponible.
- Despliegue: Lemonade Server 2026.51.5 con bundle HRX Loom; tambien puede cargarse el GGUF de inclusionAI/Ling-mini-2.0-GGUF con backend GGUF generico, aunque no hay cifras publicadas.
- Latencia y throughput: 291,8 tok/s de decodificacion y TTFT de 489 ms en 8K prefill sobre RX 9070 XT; 41,8-42,6 tok/s en Radeon 780M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ling-mini-2.0 Q4_K_M (Loom, RX 9070 XT) | 16B totales / 1,4B activos | 32K | 291,8 tok/s max | MIT | Hugging Face + Lemonade |
| Ling-mini-2.0 Q4_K_M (ROCm b12973) | 16B / 1,4B | 32K | 175,8-226,2 tok/s | MIT | inclusionAI/Ling-mini-2.0-GGUF |
| Ling-mini-2.0 Q4_K_M (Vulkan0) | 16B / 1,4B | 32K | 251,1-251,7 tok/s | MIT | inclusionAI/Ling-mini-2.0-GGUF |

No se aportan comparativas con modelos fuera de la misma familia (Qwen, DeepSeek, Kimi, etc.) en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones academicas (MMLU, HumanEval, GSM8K) en la informacion; el rendimiento solo esta documentado en `lemoncream.paniclab.org` y en el repositorio de GitHub del autor.
- La paridad greedy frente a ROCm es del 67,7% de prefijo (4/8 salidas exactas), lo que implica diferencias de generacion respecto a la implementacion de referencia.
- La citada medicion de usabilidad es 16/18; no se detallan los dos casos fallidos.
- No se documentan idiomas soportados ni sesgos conocidos; la evidencia disponible sugiere uso orientado a ingles.
- El repositorio no contiene pesos: el uso aislado de los archivos del bundle no es posible sin descargar el GGUF de inclusionAI/Ling-mini-2.0-GGUF.
- La licencia MIT se declara en la model card, pero la fuente y propiedad de los pesos originales corresponde a inclusionAI; verificar la licencia del GGUF base antes de distribuirlo.
- Requiere Lemonade Server o loom-fetch para instalacion directa; no hay documentacion de soporte para vLLM, TGI u otros backends en la informacion disponible.
- El rendimiento en VRAM pico de 12,25 GiB deja poco margen en GPU de 16 GB con otras cargas de sistema; el perfil chat-8gb rebaja el contexto a 8K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/ling-mini-2.0-q4_k_m-loom
- Modelo base: https://huggingface.co/inclusionAI/Ling-mini-2.0
- GGUF base: https://huggingface.co/inclusionAI/Ling-mini-2.0-GGUF
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
- Repositorio de scripts y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
