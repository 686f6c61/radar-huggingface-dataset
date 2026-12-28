# Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom

## Resumen

Gemma 4 E4B-it es un modelo multimodal de Google (etiqueta `gemma4`) del que esta ficha empaqueta una variante cuantizada en GGUF (`Q4_K_M`) junto con el módulo de visión `mmproj-F16.gguf` y un borrador MTP (`mtp-gemma-4-E4B-it.gguf`, en Q8_0) para decodificación especulativa con profundidad 3. El paquete lo distribuye Kawlyn bajo el ecosistema `hrx-loom` (`loom-serve` y Lemonade Server), orientado específicamente a GPU AMD RDNA4: RX 9070 XT (16 GB) y RX 9060 (8 GB, `gfx1201`).

El problema que resuelve es doble: por un lado, ofrece una ruta de inferencia local de un modelo con visión sobre hardware AMD sin depender de ROCm/llama.cpp; por otro, explota el MTP (multi-token prediction) incluido en el modelo base para multiplicar el throughput de decodificación. Según las mediciones publicadas por el autor, el paquete alcanza 199-281 tok/s de decodificación, 9,7K tok/s de prefill, 16,9 ms de TTFT y aproximadamente 0,7-0,8 s por pregunta sobre imagen en una RX 9070 XT.

El paquete está pensado para usuarios que quieran ejecutar un modelo multimodal de 4B con contexto de hasta 32K en GPU de gama media-alta de AMD, con presets verificados tanto para 16 GB como para 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión, proyector `gemma4v`) con cabezas MTP para decodificación especulativa |
| Parametros totales | No disponible de forma explícita; el nombre E4B sugiere un modelo de ~4B efectivos |
| Parametros activos | No disponible (no se confirma si es MoE) |
| Longitud de contexto | 32K en el preset `chat-16gb`; 8K (8192) en el preset `chat-8gb` |
| Tipos de cuantizacion | GGUF `Q4_K_M` para el modelo principal; `Q8_0` para el borrador MTP; `F16` para el proyector de visión (`mmproj-F16.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos principales, MTP y `mmproj`) |

Tamaños de fichero publicados: `gemma-4-E4B-it-Q4_K_M.gguf` 4.977.171.584 B; `mtp-gemma-4-E4B-it.gguf` 98.653.248 B; `mmproj-F16.gguf` 990.372.672 B. Los pesos se descargan de `unsloth/gemma-4-E4B-it-GGUF` en la revisión `bfc15c382204943c3a8fff0c750b94ae2364d7a3`, con hashes SHA-256 indicados en la model card.

## Arquitectura y entrenamiento

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF/DPO). Sí se indica que Gemma 4 E4B-it es un modelo multimodal de texto e imagen (`pipeline_tag: image-text-to-text`) con un proyector de visión identificado como `gemma4v` (fichero `mmproj-F16.gguf`).

En el plano de inferencia, el paquete añade tres optimizaciones del runtime Loom (`hrx-loom v0.3.0`): decodificación especulativa con MTP (`draft_depth=3`), streaming de embeddings de posición (PLE streaming) y proceso multimodal mediante el proyector `mmproj-F16`. El borrador MTP va en Q8_0 (98,6 MB), separado de los pesos Q4_K_M, y la carga se configura con slabs de memoria (`state_slab_bytes=4mib`, `weight_slab_bytes=64mib`) y un número de workers de 8.

## Capacidades

- Generación de texto y razonamiento en un modelo de tamaño E4B (4B efectivos según la nomenclatura).
- Visión: entrada de imagen más texto (`image-text-to-text`), con proyector `gemma4v` en F16.
- Decodificación especulativa nativa mediante MTP con profundidad de borrador 3.
- Ejecución local en GPU AMD RDNA4 (RX 9070 XT y RX 9060, arquitectura `gfx1201`).
- Soporte de dos presets de memoria/contexto: `chat-16gb` (32K) y `chat-8gb` (8K).
- Servido como API HTTP local: `loom-serve` en `127.0.0.1:8080`, o integración con Lemonade Server.
- Tool calling, capacidades de agente, razonamiento multi-paso y listado de idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistente local con visión para escritorio: el preset `chat-16gb` con 32K de contexto permite mantener conversaciones largas con imágenes (capturas, documentos escaneados) sin salir del equipo, con latencia de imagen de ~0,7-0,8 s.
- Preguntas y respuestas sobre capturas de pantalla o diagramas: con 16,9 ms de TTFT y ~0,7-0,8 s por consulta de imagen, es apto para un flujo interactivo de revisión visual repetida.
- Generación de código asistida en local: el caso `code` del benchmark reporta 280,5 tok/s de decodificación y 1.629,5 tok/s de prefill en RX 9070 XT, por encima del `llama-mtp` de referencia (147,7 tok/s dec / 781 tok/s pp).
- Procesamiento por lotes de documentos largos: el prefill de 8K alcanza 9.698 tok/s en `8k_dec` y 8.500 tok/s en `8k_pp`, adecuado para ingerir contexto extenso antes de responder.
- Servidor de inferencia local multiusuario ligero: `--workers=8` con API HTTP permite atender varias peticiones concurrentes de un equipo pequeño sin coste de nube.
- Despliegue en equipos con GPU de 8 GB: el preset `chat-8gb` (`ctx=8192, rows=1, pf=512, d=3`, `memory_bytes=7500000000`) cubre tarjetas como RX 9060 con visión verificada en 0,73 s.
- Sustitución de `llama.cpp` en entornos ROCm/AMD: el benchmark comparativo muestra mejoras de 2-4x en decodificación y 7-15x en prefill frente a `llama.cpp` ROCm b12973 con `draft-mtp`.

## Benchmarks y rendimiento

Tabla comparativa publicada en la model card, RX 9070 XT, Loom MTP `d=3` frente a `llama.cpp` ROCm b12973 con `draft-mtp`:

| Caso | Loom TTFT (ms) | llama-mtp TTFT (ms) | Loom dec (tok/s) | llama-mtp dec (tok/s) | Loom pp (tok/s) | llama-mtp pp (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 16,9 | 177,7 | 97,1 | 28,7 | 1.242,4 | 118,2 |
| `essay` | 17,6 | 595,7 | 198,7 | 93,7 | 1.588,0 | 47,0 |
| `code` | 20,9 | 43,5 | 280,5 | 147,7 | 1.629,5 | 781,0 |
| `1k_pp` | 120,6 | 184,9 | 178,5 | 93,1 | 8.469,3 | 5.522,8 |
| `2k_dec` | 222,8 | 337,4 | 172,4 | 83,4 | 9.122,9 | 6.024,9 |
| `8k_pp` | 943,6 | 1.223,1 | 138,0 | 74,4 | 8.500,2 | 6.558,1 |
| `8k_dec` | 828,4 | 1.155,7 | 183,6 | 93,1 | 9.698,3 | 6.951,8 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible; los datos anteriores miden rendimiento de inferencia, no calidad.

## Requisitos de hardware

- RX 9070 XT (16 GB): preset recomendado `chat-16gb`, contexto de 32K, `memory_bytes=15000000000`.
- RX 9060 (8 GB): preset `chat-8gb`, contexto 8192, `rows=1`, `pf=512`, `d=3`, `memory_bytes=7500000000`; visión verificada a 0,73 s.
- Tamaño de pesos en disco: ~6,1 GB sumando Q4_K_M (~4,98 GB), MTP (~98 MB) y `mmproj-F16` (~990 MB).
- Arquitectura objetivo: RDNA4, `gfx1201` (tags `rx-9070-xt`, `rx-9060`).
- Opciones de despliegue: `loom-serve` standalone (escucha en 127.0.0.1:8080, `--workers=8`) o Lemonade Server mediante `lemonade pull Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom`.
- Dispositivo: `amdgpu://?completion_spin_ns=4294967295`, con slabs de memoria configurables (`state_slab_bytes=4mib`, `weight_slab_bytes=64mib`).
- Compatibilidad con vLLM, llama.cpp, Ollama, TGI, o GPUs NVIDIA/A100/H100/RTX: no disponible para este paquete concreto; la comparativa del autor usa llama.cpp ROCm como referencia, no como formato de este paquete.
- Throughput y latencia: ver tabla de benchmarks (TTFT mínimo de 16,9 ms; decodificación de 97,1 a 280,5 tok/s; prefill de 1.242 a 9.698 tok/s según caso y longitud de contexto).

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento (RX 9070 XT, casos compartidos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Gemma 4 E4B-it Q4_K_M + MTP, Loom) | ~4B efectivos (E4B) | 32K (16 GB) / 8K (8 GB) | dec 97-281 tok/s; pp 1.242-9.698 tok/s; TTFT 16,9-943,6 ms | Apache 2.0 | Hugging Face + Lemonade + `loom-serve` |
| `llama.cpp` ROCm b12973 con `draft-mtp` | mismos pesos Q4_K_M | no disponible | dec 28,7-147,7 tok/s; pp 47-6.951 tok/s; TTFT 43,5-1.223,1 ms | Apache 2.0 (modelo base) | llama.cpp |
| `unsloth/gemma-4-E4B-it-GGUF` | mismos pesos Q4_K_M | no disponible | no disponible | Apache 2.0 | Hugging Face (fuente de pesos) |

Alternativas de terceros del mismo tamaño o tarea (otras familias multimodales de ~4B) no se han incluido en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgo de alucinación ni idiomas soportados; estos aspectos no se pueden verificar con las fuentes disponibles.
- El paquete está validado solo sobre GPU AMD RDNA4 (RX 9070 XT y RX 9060, `gfx1201`); no se ha verificado su funcionamiento en NVIDIA, Apple Silicon u otros runtimes.
- El contexto efectivo depende del preset: 32K en `chat-16gb` y 8192 en `chat-8gb`. Forzar más contexto en la tarjeta de 8 GB no está soportado según la configuración publicada.
- El repositorio declara tamaño 0.0 GB y 30 descargas con 0 likes: es un empaquetado de configuración raro, no un almacenamiento de pesos; los pesos se descargan de `unsloth/gemma-4-E4B-it-GGUF` en una revisión fija. Conviene verificar el SHA-256 de los tres ficheros.
- Q4_K_M y `mmproj-F16` implican cuantización del modelo principal y proyector sin cuantizar; el uso de borrador MTP en Q8_0 introduce dependencia de que el runtime soporte `draft_depth`. Sin él, no debe esperarse el throughput de la tabla.
- Los resultados de benchmark corresponden al entorno del autor (Lemonade/Loom v0.3.0, RX 9070 XT, 15 GB de `memory_bytes`); no son comparaciones de calidad del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Google (Gemma 4) en su propia publicación, que no se detalla aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom
- Modelo base (pesos): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF (revisión `bfc15c382204943c3a8fff0c750b94ae2364d7a3`)
- Benchmarks interactivos y reporte: https://lemoncream.paniclab.org/
