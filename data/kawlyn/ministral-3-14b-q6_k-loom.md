# Kawlyn/ministral-3-14b-q6_k-loom

## Resumen

`Kawlyn/ministral-3-14b-q6_k-loom` es un paquete de despliegue para el modelo Ministral 3 14B Instruct 2512, distribuido como pesos GGUF cuantizados en Q6_K y empaquetado para el runtime AMD Loom (`hrx-loom v0.3.0`). El autor es Kawlyn y el modelo base es la release GGUF de Unsloth, `unsloth/Ministral-3-14B-Instruct-2512-GGUF`, que a su vez deriva del modelo Mistral 3 de Mistral AI.

El paquete está sintonizado específicamente para la GPU AMD Radeon RX 9070 XT (`gfx1201`, arquitectura RDNA 4, 16 GB de VRAM) y se distribuye mediante el servidor Lemonade (`lemonade pull Kawlyn/ministral-3-14b-q6_k-loom`) o de forma autónoma con `loom-serve`. Su relevancia radica en que ofrece un preset verificado (`chat-16gb`, contexto de 16 384 tokens) con mediciones comparativas frente a `llama.cpp` ROCm, un caso poco habitual en modelos de 14B orientados a hardware AMD de consumo.

No se trata de un modelo entrenado desde cero: el repositorio aporta configuración, presets y artefactos de empaquetado sobre un GGUF de terceros, y no documenta cambios en los pesos respecto al original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, familia Mistral 3 (según tag `mistral3`); no se detallan detalles internos en la información disponible |
| Parámetros totales | 14B (según denominación del modelo base) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 16 384 tokens en el preset verificado `chat-16gb` |
| Tipos de cuantización | GGUF Q6_K (fichero de 11,09 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Ministral 3 de Mistral AI, etiquetada como `mistral3`, con 14 000 millones de parámetros y una variante Instruct alineada para conversación (sufijo `2512`). El repositorio `Kawlyn/ministral-3-14b-q6_k-loom` no aporta información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; todos esos datos son no disponibles en la información proporcionada.

Técnicamente, el aporte de este repositorio es el empaquetado para AMD Loom: presets de ejecución (`chat-16gb` con `ctx=16384`, `rows=4`, `prefill=1024`), parámetros de slabs de memoria (`state_slab_bytes=4MiB`, `weight_slab_bytes=64MiB`), asignación de 15 GB (`memory_bytes=15000000000`) y ocho workers, sobre un backend específico para `gfx1201`. Los pesos se descargan del repositorio de Unsloth en una revisión fija (`9b948841b705cc11285ff274b84ba6c885908b19`) con SHA-256 publicado, lo que permite reproducibilidad del artefacto.

## Capacidades

- Generación de texto y conversación multi-turno con el preset de chat.
- Prompting de tipo instrucción, al ser una variante Instruct.
- Procesamiento de prompts largos: la tabla de benchmarks incluye casos de prefill (`pp`) y decodificación (`dec`) de hasta 8 000 tokens, aunque el preset declara 16 384 de contexto.
- Generación de código: existe un caso de benchmark etiquetado `code`.
- Redacción de textos extensos: existe un caso de benchmark etiquetado `essay`.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio o modo de pensamiento; no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en un PC con RX 9070 XT: el paquete se distribuye como preset `chat-16gb` listo para servir con `lemonade pull` y una ventana de 16 384 tokens, suficiente para mantener contexto de conversación largo sin salir de la GPU.
- Generación de código asistida en entorno de desarrollo: con un rendimiento de decodificación medido de 46,9 tok/s en el caso `code`, el modelo produce token a token a una velocidad compatible con autocompletado interactivo y revisión de código.
- Prellenado de documentos largos y preguntas posteriores: los casos `1k_pp`, `2k_dec` y `8k_pp` muestran TTFT de 277,4 ms, 553,7 ms y 2 453,4 ms respectivamente, lo que permite cargar contexto extenso con latencias de unos pocos segundos.
- Servicio de inferencia local para prototipos y pruebas de IA: `loom-serve` expone una API HTTP en `127.0.0.1:8080` con ocho workers, utilizable como backend propio sin depender de servicios en la nube.
- Evaluación comparativa de backends en AMD: el repositorio incluye scripts y datos de Loom frente a `llama.cpp` ROCm `b12973`, por lo que sirve como banco de pruebas reproducible para decidir el runtime de producción en RDNA 4.
- Despliegue en máquinas de mesa o estaciones de trabajo sin GPU NVIDIA: al activar el backend `amdgpu://` específico para `gfx1201`, se evita la capa CUDA y se aprovecha la VRAM de 16 GB de la RX 9070 XT con un modelo de 14B en Q6_K.
- Aplicaciones de resumen y redacción de textos largos: el tiempo de carga de 2,52 s y el throughput de decodificación de 44-47 tok/s permiten throughput sostenido en tareas interactivas de un solo usuario.

## Benchmarks y rendimiento

Datos publicados en el repositorio para la RX 9070 XT con preset `chat-16gb` (`ctx=16384`, `rows=4`, `prefill=1024`). Tiempo de carga del modelo: 2,52 s en Loom frente a 5,65 s en `llama.cpp` ROCm `b12973` (2,24 veces más rápido).

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| short | 36,9 | 44,0 | 47,1 | 41,2 | 406,1 | 12 465,0 |
| essay | 64,2 | 52,2 | 46,7 | 43,7 | 342,4 | 10 624,5 |
| code | 63,6 | 42,9 | 46,9 | 44,2 | 456,0 | 13 095,7 |
| 1k_pp | 277,4 | 633,5 | 45,7 | 43,5 | 3 659,6 | 2 443,5 |
| 2k_dec | 553,7 | 1 377,8 | 44,3 | 43,0 | 3 659,0 | 1 857,3 |
| 8k_pp | 2 453,4 | 5 161,2 | 41,1 | 39,4 | 3 266,9 | 1 656,2 |
| 8k_dec | 2 203,6 | 5 589,9 | 41,0 | 40,0 | 3 643,1 | 1 531,5 |

Lectura de los datos: Loom obtiene mejores TTFT en prompts largos (`1k_pp`, `2k_dec`, `8k_pp`, `8k_dec`) y una decodificación ligeramente superior en todos los casos (entre 1,0 y 5,9 tok/s de diferencia). En cambio, `llama.cpp` domina de forma evidente en prefill (`pp`) con prompts cortos (`short`, `essay`, `code`), con 10 000-13 000 tok/s frente a 342-456 tok/s de Loom. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: el preset declara `memory_bytes=15000000000` (unos 14,0 GiB) sobre una GPU de 16 GB; el fichero GGUF Q6_K pesa 11,09 GB.
- GPU recomendada: AMD Radeon RX 9070 XT (`gfx1201`, RDNA 4). No se documenta compatibilidad con otras GPU en la información disponible.
- Cabida en GPU de consumo: sí, en destino, la RX 9070 XT de 16 GB; no hay datos para otras tarjetas.
- Despliegue: `hrx-loom v0.3.0` con `loom-serve` sobre `amdgpu://` (parámetro `completion_spin_ns=4294967295`) o `lemonade` como servidor.
- Configuración de memoria de Loom: `state_slab_bytes=4MiB`, `weight_slab_bytes=64MiB`, `workers=8`, escucha en `127.0.0.1:8080`.
- Latencia: TTFT de 36,9 ms en prompts cortos, 63,6 ms en el caso `code` y 2 453,4 ms en `8k_pp`.
- Throughput: decodificación de 41,0 a 47,1 tok/s; prefill de 342,4 a 3 659,6 tok/s en Loom según longitud.
- Comparación de referencia: `llama.cpp` ROCm `b12973` sobre el mismo hardware, con tiempo de carga de 5,65 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Kawlyn/ministral-3-14b-q6_k-loom | 14B | 16 384 (preset) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Benchmarks RX 9070 XT en el repo |
| unsloth/Ministral-3-14B-Instruct-2512-GGUF | 14B | No disponible | Apache 2.0 | Hugging Face (modelo base) | No disponible en la información proporcionada |
| Ministral 3 14B Instruct 2512 (original Mistral) | 14B | No disponible | No disponible | No disponible en la información proporcionada | No disponible |

La comparativa directa con alternativas de tamaño equivalente (otros modelos 14B quantizados) no está disponible en la información proporcionada, ya que no se han aportado datos de terceros ni benchmarks de calidad del propio modelo.

## Limitaciones y advertencias

- Este repositorio es un paquete de empaquetado, no un modelo nuevo: los pesos se descargan de `unsloth/Ministral-3-14B-Instruct-2512-GGUF` en la revisión `9b948841b705cc11285ff274b84ba6c885908b19`, por lo que hereda las limitaciones del modelo base.
- La compatibilidad está documentada únicamente para `gfx1201` (RX 9070 XT) con AMD Loom `v0.3.0`; el uso en otras GPU AMD, en NVIDIA o en CPU no se ha validado en la información disponible.
- El prefill con prompts cortos es mucho más lento en Loom que en `llama.cpp` (por ejemplo, 456,0 frente a 13 095,7 tok/s en el caso `code`), lo que penaliza cargas con muchos prompts breves y sistemas embebidos en bucle.
- La licencia Apache 2.0 es permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de la release GGUF de Unsloth antes de redistribuir.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación medias; conviene evaluar y validar el comportamiento en el idioma objetivo antes de producción.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento solo está caracterizado en velocidad y latencia.
- El modelo requiere asignación explícita de 15 GB de memoria; en GPUs con menos VRAM o con escritorio activo que consuma VRAM, la carga puede fallar.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el 2026-12-24, sin historial de validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/ministral-3-14b-q6_k-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Ministral-3-14B-Instruct-2512-GGUF
- Repositorio de scripts y reportes: https://github.com/kawlyn/rx9070xt-loom-models
- Revisión concreta del GGUF base: https://huggingface.co/unsloth/Ministral-3-14B-Instruct-2512-GGUF/tree/9b948841b705cc11285ff274b84ba6c885908b19
