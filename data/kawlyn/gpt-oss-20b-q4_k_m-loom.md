# Kawlyn/gpt-oss-20b-q4_k_m-loom

## Resumen

Kawlyn/gpt-oss-20b-q4_k_m-loom es un paquete fuente para el motor de inferencia AMD Loom (librería `hrx-loom 0.3.0`) que empaqueta el checkpoint GGUF `gpt-oss-20b-Q4_K_M.gguf` de `unsloth/gpt-oss-20b-GGUF` y lo optimiza específicamente para la GPU AMD Radeon RX 9070 XT (`gfx1201`, arquitectura RDNA4, 16 GB de VRAM). No contiene los pesos duplicados: incluye programas `.loom`, un `model.json` con preset de chat y ficheros de bloqueo con los orígenes, tamaños y hashes SHA-256 del checkpoint upstream, que se descargan automáticamente con `lemonade pull` o `loom-fetch`.

El modelo subyacente es gpt-oss-20b, un modelo de lenguaje de 20 000 millones de parámetros en cuantización Q4_K_M (11,62 GB en disco) con modo de razonamiento (etiquetas think) y soporte de tool calling. El repositorio es relevante porque demuestra una ruta de despliegue GGUF completa sobre GPUs AMD de consumo, con benchmarks comparativos frente a `llama.cpp` ROCm `b12973` que reportan mejoras de 1,25× a 5,61× en carga, TTFT, decodificación y prefill.

La licencia del paquete `.loom` es MIT, pero los pesos upstream conservan la licencia Apache-2.0. El repo tiene 50 descargas y 0 likes, con tamaño registrado de 0,0 GB porque no aloja los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base gpt-oss-20b; arquitectura detallada no disponible en la información proporcionada) |
| Parametros totales | 20 000 millones (según nombre del modelo base gpt-oss-20b) |
| Parametros activos | no disponible |
| Longitud de contexto | 38 912 tokens (capacidad del preset `chat-16gb`; `prefill_capacity` 1024, `max_tokens` 4096) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT para el paquete `.loom`; Apache-2.0 para los pesos upstream |
| Formato de pesos | GGUF (11 624 759 488 B, SHA-256 `c27536640e410032865dc68781d80a08b98f8db5e93575919af8ccc0568aeb4f`) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo base es `gpt-oss-20b` en la variante GGUF publicada por Unsloth, checkpoint fijado al commit `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`. Este repositorio no entrena ni modifica los pesos: actúa como empaquetado para el runtime HRX Loom, que sirve el GGUF Q4_K_M mediante `loom-serve` con un preset específico (`chat-16gb`) para RX 9070 XT de 16 GB. Los detalles de arquitectura interna, datos de entrenamiento, tokens vistos y si hubo RLHF/DPO no están disponibles en la información proporcionada.

La innovación técnica destacable es la integración del runtime: Loom gestiona el contexto con `rows: 4` (gestión de KV cache por filas) y slab de estado de 4 MiB junto con slab de pesos de 64 MiB, además de `completion_spin_ns=4294967295` para reduce la latencia en AMD. El formato de plantilla empleado es Harmony, que emite razonamiento antes del contenido final y que introduce un desplazamiento de 11 tokens en prompts largos frente al renderizado Jinja de `llama.cpp`.

## Capacidades

- Generación de texto y modo de razonamiento nativo (etiquetas think de Harmony), controlable con `reasoning_effort` (`"low"` en los benchmarks).
- Tool calling / function calling: validado con la llamada `get_weather` en Lemonade Server.
- Conversaciones multi-turno con contexto largo: validada petición de 38 207 tokens (respuesta HTTP 200) y rechazo HTTP 400 al superar el límite de 38 912 tokens.
- Despliegue como servidor HTTP: `loom-serve` en puerto 8080 con streaming SSE.
- Compatibilidad con Lemonade Server mediante `lemonade pull`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Atención al cliente multi-turno**: con 38 912 tokens de contexto efectivo sobre RX 9070 XT, el modelo puede mantener historial extenso de conversación y razonar antes de responder, lo que reduce respuestas erróneas en consultas ambiguas.
- **Asistente con acceso a herramientas**: el tool calling validado permite construir agentes ligeros (clima, búsqueda, consultas a bases de datos) en local sobre una GPU de consumo, sin depender de API externas.
- **Generación de código en desarrollo**: el benchmark de decodificación de código reporta 180,4 tok/s en Loom frente a 123,1 en `llama.cpp` ROCm, adecuado para generación interactiva en IDE o pipelines de CI/CD que requieran completado local.
- **Servidor local de chat para conjuntos pequeños**: con Lemonade Server y streaming SSE a 57,1 ms de TTFT, un equipo con RX 9070 XT puede servir a un equipo de 2-5 desarrolladores con latencia interactiva.
- **Procesamiento de documentos largos**: el prefill de 7 506 tok/s en 8k y la admisión de 38k tokens permiten resumir o analizar contratos, informes e issues largos en una sola pasada.
- **Prototipado de agentes con razonamiento**: el modo thinking controlable permite experimentar con cadenas de razonamiento acotadas (`reasoning_effort: "low"`) sin disparar el coste computacional en una GPU de 16 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor en RX 9070 XT con los mismos pesos, `temperature: 0` y `reasoning_effort: "low"`.

| Métrica | Loom (`chat-16gb`) | llama.cpp ROCm `b12973` | Loom vs llama.cpp |
|---|---:|---:|---:|
| Tiempo de carga | 1,52 s | 8,52 s | 5,61× más rápido (−82,2%) |
| TTFT corto | 55,7 ms | 114,4 ms | 2,05× menor (−51,3%) |
| Decode ensayo (tok/s) | 180,9 | 98,2 | +84,2% |
| Decode código (tok/s) | 180,4 | 123,1 | +46,5% |
| Prefill 1k (tok/s) | 5 170,7 | 1 841,2 | 2,81× más rápido |
| Decode / prefill 2k | 166,8 / 5 390,1 | 90,0 / 2 704,3 | +85,3% / 1,99× |
| Prefill 8k (tok/s) | 7 506,2 | 3 762,9 | 1,99× más rápido |
| Decode / prefill 8k | 153,0 / 7 540,0 | 125,1 / 6 036,6 | +22,3% / 1,25× |

Validaciones adicionales: petición de 38 207 tokens con HTTP 200, rechazo HTTP 400 por encima del límite, recuperación `"Paris"` y, en Lemonade Server E2E, chat en frío (`'Paris'`), streaming SSE (57,1 ms TTFT / 179,7 tok/s), thinking (`'3'`), tool call `get_weather` y multi-turno (`'Teal.'`).

## Requisitos de hardware

- **VRAM**: ~11,6 GB de pesos cuantizados Q4_K_M, más overhead de estado y KV cache; el preset `chat-16gb` reserva `memory_bytes=15000000000` (14,0 GiB).
- **GPU objetivo**: AMD Radeon RX 9070 XT (16 GB VRAM, `gfx1201`, RDNA4). Probado en esa tarjeta; otras GPUs no están validadas en la información disponible.
- **Cabe en GPU de consumo**: sí, en GPU AMD de 16 GB; el paquete está optimizado para AMD y no menciona soporte de CUDA/nVIDIA.
- **Despliegue**: `lemonade pull Kawlyn/gpt-oss-20b-q4_k_m-loom` o `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (`--preset=chat-16gb --workers=8`). Soporte de `llama.cpp` solo como referencia comparativa.
- **Latencia y throughput**: TTFT 55,7 ms, 180,9 tok/s en decode de ensayo, 7 506 tok/s de prefill a 8k (cifras proporcionadas por el autor).
- **Consideración de sistemas híbridos**: en equipos con iGPU y dGPU es necesario fijar `HAL_AMD_GPU_ASSIGNMENT` al `/dev/dri/renderD*` correcto.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b Q4_K_M en Loom (este) | 20B | Q4_K_M | 38 912 (preset RX 9070 XT) | MIT (paquete) / Apache-2.0 (pesos) | Hugging Face + Lemonade/Loom |
| gpt-oss-20b GGUF (unsloth) | 20B | GGUF | según runtime | Apache-2.0 | Hugging Face |
| gpt-oss-20b en llama.cpp ROCm `b12973` | 20B | Q4_K_M | según runtime | Apache-2.0 | Runtime comunitario |
| Alternativas de 20B de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con la misma cuantización en `llama.cpp` ROCm muestra ventajas de Loom de 1,25× a 5,61× según métrica. No se dispone de comparativa con otros modelos de distinto autor.

## Limitaciones y advertencias

- El repositorio **no contiene los pesos**: requiere conexión a `unsloth/gpt-oss-20b-GGUF` para descargar `gpt-oss-20b-Q4_K_M.gguf` (11,6 GB) y `tokenizer.json` (13 MB) con los hashes indicados.
- Los pesos upstream rigen por **Apache-2.0**, no por MIT; el MIT aplica solo a los ficheros `.loom`.
- **Sesgos y riesgo de alucinación**: no hay datos publicados en la información proporcionada; son inherentes al modelo base gpt-oss-20b.
- **Idiomas**: no disponible; no se puede asegurar calidad multilingüe sin datos.
- **Contexto**: el preset del repositorio limita a 38 912 tokens y `max_tokens` a 4096; peticiones por encima devuelven HTTP 400.
- **Compatibilidad de hardware**: validado solo en RX 9070 XT (`gfx1201`, 16 GB); otras GPU AMD o nVIDIA no están confirmadas.
- **Formato Harmony**: siempre emite razonamiento antes del contenido final, por lo que puede haber truncamiento si `max_tokens` es insuficiente; se recomienda `reasoning_effort: "low"` en uso productivo y fijar `max_tokens` suficiente.
- **Discrepancia de 11 tokens** en prompts largos frente a `llama.cpp` por el renderizado de la cabecera de sistema Harmony (fecha y cutoff).
- Repo con 50 descargas y 0 likes: bajo respaldo de comunidad; documentación y mantenimiento limitados.
- Tamaño del repo registrado como 0,0 GB: no aloja artefactos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/gpt-oss-20b-q4_k_m-loom
- Checkpoint base: https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
- Repositorio de benchmarks y metodología: https://github.com/kawlyn/rx9070xt-loom-models
