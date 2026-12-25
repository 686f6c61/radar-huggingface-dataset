# Kawlyn/devstral-small-2-24b-q3_k_m-loom

## Resumen

Kawlyn/devstral-small-2-24b-q3_k_m-loom es un paquete fuente para AMD Loom (librería `hrx-loom 0.3.0`) derivado del checkpoint GGUF `Devstral-Small-2-24B-Instruct-2512-Q3_K_M` de Unsloth. No contiene pesos duplicados: el repositorio empaqueta archivos `.loom` y un manifiesto `model.json` con orígenes, tamaños y resúmenes SHA-256 del checkpoint fijado en el commit `6e458b8add42681bfd023de5eab93637694aaf82`.

El objetivo del paquete es habilitar la inferencia cuantizada Q3_K_M del modelo de código Devstral Small 2 de 24B en una GPU de consumo AMD Radeon RX 9070 XT (arquitectura RDNA4, `gfx1201`, 16 GB de VRAM), con un preset `chat-16gb` de 14.336 tokens de capacidad de contexto, 4 filas y 1.024 tokens de prefill. Es relevante para desarrolladores que quieran ejecutar en local un modelo de programación de 24B con licencia permisiva y herramientas de código, aprovechando la aceleración nativa de Loom en GPUs RDNA4.

El autor reporta una validación de 74/74 pruebas de kernels GPU y paridad codiciosa exacta frente a `llama.cpp` ROCm `b12973` en una secuencia de 9.525 tokens, así como una carga en frío 7,6 veces más rápida que `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral3, según tag de la model card; derivado de Devstral Small 2 24B Instruct 2512) |
| Parametros totales | 24B (según el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 14.336 tokens en el preset `chat-16gb` (límite del preset; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | GGUF Q3_K_M (11.474.619.552 bytes, SHA-256 `53466aa3e486e6f0068c2593d12aeb15fb079c1dfe443ab922c468c39761bd16`) |
| Idiomas soportados | No disponible |
| Licencia | MIT para el empaquetado `.loom`; los pesos siguen los términos del upstream (Mistral / Apache-2.0 según la model card) |
| Formato de pesos | GGUF referenciado externamente; empaquetado en archivos `hrx-loom` + `tokenizer.json` (8.155.450 bytes) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Devstral Small 2 24B Instruct 2512, etiquetado como `mistral3` y orientado a generación de código y razonamiento sobre código. Se trata de un transformer denso de aproximadamente 24.000 millones de parámetros. El paquete no modifica los pesos: presenta el checkpoint cuantizado Q3_K_M tal cual lo publica Unsloth, junto con un tokenizador empaquetado y un manifiesto `model.json` con orígenes fijados por commit y digest.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada. La innovación técnica del paquete es el soporte nativo en AMD Loom v0.3.0 para GPUs RDNA4 (`gfx1201`), con kernels de inferencia GPU validados (74/74 pruebas pasadas, 45/45 kernels cubiertos, incluida la corrección `%chbase` en `gen_llm.py` del bucle de chunks `t16`). Para `q3_k` se usan los matvec de arranque de Loom v0.3.0, que no están optimizados para RDNA4, por lo que decode y prefill quedan por detrás de `llama.cpp` ROCm.

## Capacidades

- Generación de texto y código de programación (tag `coding`), con orientación a tareas de desarrollo de software.
- Formato de chat instructivo (variante Instruct 2512), con plantilla de conversación del modelo base.
- Tool calling / function calling: el autor verifica una llamada `get_weather` en Lemonade Server E2E con un tiempo de 0,74 s.
- Conversación multi-turno: validada E2E en Lemonade Server (respuesta multi-turno `Teal.`).
- Decodificación con contexto largo: paridad exacta frente a `llama.cpp` en una secuencia de 9.525 tokens, más allá del umbral de 8.192 tokens de `attn_temp_scale`.
- Exposición como servidor HTTP con streaming SSE (`loom-serve`), con 32,2 tok/s en flujo SSE.
- No consta un modo de razonamiento dedicado: la model card indica explícitamente que no se necesita conmutador de modo "thinking".
- Capacidades de visión, audio o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en una estación Linux con RX 9070 XT: desplegando `loom-serve` con el preset `chat-16gb`, el modelo ofrece completado de código y explicación sobre contexto de hasta 14.336 tokens, suficiente para ficheros grandes y discusiones multi-turno sobre un repositorio.
- Integración en un cliente tipo Lemonade Server: `lemonade pull Kawlyn/devstral-small-2-24b-q3_k_m-loom` descarga el paquete y los pesos fijados, y el servidor expone una API de chat compatible con tool calling para tareas automatizadas de edición de código.
- Agente de refactorización multi-paso: el soporta de tool calling verificado (`get_weather` en 0,74 s) permite encadenar herramientas de análisis estático y edición de ficheros dentro de un bucle de agente sobre el código local.
- Generación de tests unitarios y revisión de parches: el modelo, entrenado/curado para código (tag `coding`), puede recibir diffs y contexto de hasta ~14k tokens y devolver propuestas de test o comentarios estilísticos sin salir de la máquina local.
- Prototipado en entornos de privacidad estricta: al ejecutarse íntegramente offline con `loom-fetch`, sirve para proyectos con código propietario que no puede enviarse a APIs de terceros.
- Evaluación comparativa con `llama.cpp` ROCm: el paquete incluye resultados de paridad y rendimiento frente a `llama.cpp` b12973, útil como referencia para decidir el stack de inferencia en AMD RDNA4.

## Benchmarks y rendimiento

Métricas reportadas por el autor en RX 9070 XT (`gfx1201`, 16 GB) frente a `llama.cpp` ROCm `b12973` con el mismo checkpoint Q3_K_M:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom decode (tok/s) | llama.cpp decode (tok/s) | Loom prefill (tok/s) | llama.cpp prefill (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 135,3 | 56,8 | 33,2 | 40,5 | 110,9 | 9.984,6 |
| `essay` | 253,9 | 58,4 | 32,5 | 41,6 | 86,6 | 9.829,4 |
| `code` | 257,0 | 62,7 | 32,8 | 41,7 | 112,8 | 9.266,3 |
| `1k_pp` | 1.081,4 | 693,9 | 32,3 | 41,1 | 938,6 | 2.258,2 |
| `2k_dec` | 2.148,0 | 1.500,9 | 31,4 | 40,4 | 943,2 | 1.717,7 |
| `8k_pp` | 9.100,2 | 5.395,7 | 28,9 | 37,8 | 880,8 | 1.587,7 |
| `8k_dec` | 8.301,9 | 5.196,6 | 29,5 | 37,9 | 967,0 | 1.651,1 |

Carga en frío: 4,08 s (Loom) frente a 30,94 s (`llama.cpp` ROCm `b12973`), una mejora de 7,6 veces. Paridad codiciosa: exacta en 279/279 caracteres en `p9k` (9.525 tokens, más allá de 8.192) y prefijo exacto de 565 caracteres en `essay`. El autor atribuye la desventaja en decode/prefill a los matvec de arranque de Loom v0.3.0 no optimizados para RDNA4.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: cuantización Q3_K_M de 11,47 GB de pesos; el preset `chat-16gb` se ha validado con un límite de `--memory_bytes=15000000000` (15.000.000.000 bytes), más 4 MiB de `state_slab` y 64 MiB de `weight_slab`.
- GPU objetivo: AMD Radeon RX 9070 XT (RDNA4, `gfx1201`, 16 GB de VRAM). Otras GPU no están validadas en la información disponible.
- Cabe en GPU de consumo: sí, al menos en RX 9070 XT de 16 GB; el paquete está pensado específicamente para ese perfil. No hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (servidor HTTP local, puerto 127.0.0.1:8080, 8 workers), Lemonade Server (`lemonade pull` + servidor E2E con SSE), y descarga mediante `loom-fetch` o `lemonade pull`. No se menciona integración con vLLM, Ollama ni TGI para este paquete.
- Latencia y throughput: decode 28,9-33,2 tok/s y prefill 86,6-9.984,6 tok/s según longitud; en SSE de Lemonade Server, 32,2 tok/s; carga en frío de 4,08 s; llamada a herramienta en 0,74 s.
- Sistema híbrido: en equipos con iGPU + dGPU hay que verificar el minor `/dev/dri/renderD*` y fijar `HAL_AMD_GPU_ASSIGNMENT=linux_device:<mayor>:<minor>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RX 9070 XT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q3_K_M) | 24B | Hasta 14.336 (preset) | Decode 28,9-33,2 tok/s; prefill hasta ~9.985 tok/s | MIT (empaquetado) / términos upstream | HF `Kawlyn/devstral-small-2-24b-q3_k_m-loom` |
| `llama.cpp` ROCm `b12973` con el mismo GGUF | 24B | Limitado por configuración de `llama.cpp` | Decode 37,8-41,7 tok/s; prefill hasta ~9.985 tok/s; carga 30,94 s | Según `llama.cpp` y pesos upstream | `llama.cpp` + GGUF de `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` |
| `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` | 24B | Depende del runtime | No disponible | MIT según la model card | HF |
| Devstral Small 2 24B Instruct 2512 (pesos originales) | 24B | 14.336 según preset validado en Loom; no confirmado en la información | No disponible | Mistral / Apache-2.0 (según model card) | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Rendimiento inferior a `llama.cpp` ROCm en decode (≈33 frente a ≈42 tok/s) y prefill en secuencias cortas (≈111 frente a ≈9.985 tok/s), atribuido por el autor a los matvec de arranque no optimizados para RDNA4.
- El paquete está validado únicamente en RX 9070 XT (`gfx1201`); otras GPU AMD o NVIDIA no están cubiertas.
- La cuantización Q3_K_M introduce pérdida de precisión frente a los pesos originales; no se reportan mediciones de calidad (p. ej. HumanEval) que lo cuantifiquen.
- Los pesos no están en el repositorio: dependen de la disponibilidad del commit fijado en `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` @ `6e458b8add42681bfd023de5eab93637694aaf82`. Si ese commit se retira, la descarga fallará.
- Licencia: el empaquetado `.loom` es MIT, pero los pesos heredan los términos de Mistral / Apache-2.0; es obligatorio revisar esos términos antes de uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la model card.
- La capacidad de contexto está limitada a 14.336 tokens por el preset `chat-16gb`; superar `--memory_bytes=15000000000` devuelve HTTP 400 según la validación del autor.
- Requiere `hrx-loom 0.3.0` y, en sistemas híbridos, configurar correctamente `HAL_AMD_GPU_ASSIGNMENT`; de lo contrario, el modelo podría asignarse a la iGPU o fallar al arrancar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/devstral-small-2-24b-q3_k_m-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF
- Commit fijado del modelo base: `6e458b8add42681bfd023de5eab93637694aaf82`
- Librería `hrx-loom`: `pip install "hrx-loom[hf]==0.3.0"` (no se proporciona URL del repositorio en la información disponible)
