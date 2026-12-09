# gong0907/Qwen4-35B-A3B-StructuredOutput-Lite-GGUF

## Resumen

Qwen4-35B-A3B-StructuredOutput-Lite-GGUF es una versión podada a nivel de expertos del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante, publicada por el usuario gong0907, reduce el número de expertos enrutados de 256 a 192 por capa (manteniendo el enrutamiento top-8 original), lo que rebaja el tamaño del paquete GGUF de 36,24 GB a 30,73 GB (un 15,2% menos) y el pico de VRAM en una RTX 4090 de 20,32 GiB a 15,96 GiB. El objetivo declarado es la extracción estructurada de datos, la generación de JSON Schema y el tool calling nativo.

La poda se realizó mediante calibración forward-only sobre 128 registros con la plantilla de chat nativa, ponderando tareas de extracción (0,40), herramientas (0,35), JSON (0,15) y lenguaje general (0,10). Los pesos retenidos no se reentrenaron ni se recuantizaron: se copiaron los bytes cuantizados originales y se actualizaron metadatos, formas de tensor y offsets. El modelo conserva el experto compartido y la tabla PLE, y desactiva la decodificación especulativa.

El modelo base Qwen4-35B-A3B tiene 35.000 millones de parámetros totales con 3.000 millones activos por token (de ahí el sufijo A3B), lo que lo sitúa en la categoría de MoE de tamaño medio con coste de inferencia reducido. Esta variante Lite está pensada para despliegues en una sola GPU de consumo con llama.cpp, priorizando la fiabilidad del formato de salida sobre la cobertura completa de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), arquitectura `qwen4exp` |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones por token (top-8 routing) |
| Longitud de contexto | No disponible en la informacion proporcionada (los tests usan 2.048 tokens) |
| Tipos de cuantizacion | UD-Q4_K_XL (mezcla por capas) e IQ4_NL para la tabla PLE de embeddings |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas principales, 256 expertos enrutados por capa en el original (192 tras la poda) y enrutamiento top-8. Incluye un experto compartido y una tabla de embeddings PLE (per-layer embedding) cuantizada en IQ4_NL. La variante podada mantiene los pesos del router y de las puertas Gate, Up y Down podados conjuntamente por el eje de expertos, con el experto compartido y la tabla PLE intactos. La capa MTP (multi-token prediction) adicional usa un conjunto fijo de índices de expertos y la decodificación especulativa está deshabilitada.

El entrenamiento original del modelo base no está documentado en la información proporcionada (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es el proceso de poda: inferencia teacher-forced sobre 128 registros con la plantilla de chat nativa, normalización de la masa de enrutamiento por tarea y combinación ponderada de extracción, herramientas, JSON y lenguaje general. La cobertura mediana de expertos entre capas fue del 99,2%, con la capa más baja en 96,9%. Se verificaron 912 tensores y se ejecutaron pruebas de humo de texto, JSON, extracción en chino y tool calling en una RTX 4090.

## Capacidades

- Generación de texto y razonamiento general en chino e inglés.
- Extracción estructurada de datos con salida JSON validable contra JSON Schema (soporte de `response_format` con `json_schema` estricto).
- Generación de JSON Schema a partir de descripciones.
- Tool calling nativo compatible con la API de OpenAI (`tools` y `tool_choice`, con respuesta en `choices[0].message.tool_calls`).
- Salida restringida por gramática cuando se habilita la variante E (grammar-constrained generation por petición).
- Capacidades multilingües limitadas a chino e inglés según los tags del modelo.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (el ejemplo de despliegue usa `--reasoning off`).

## Casos de uso

- Extracción de datos de facturas y documentos: el modelo convierte texto libre en objetos JSON validados contra un esquema estricto, como el ejemplo de la model card que extrae `invoice_id` y `amount_cents` de una factura en lenguaje natural. Es adecuado porque la poda prioriza tareas de extracción (peso 0,40) y el modo estricto garantiza el formato.
- Generación de JSON Schema: dado un caso de uso descrito en lenguaje natural, el modelo produce el esquema correspondiente, útil para pipelines de validación y contratos de API.
- Tool calling en agentes: con `tools` y `tool_choice` compatibles con OpenAI, el modelo puede invocar funciones en flujos de automatización, validando nombre y argumentos antes de ejecutar.
- Procesamiento por lotes en una sola GPU de consumo: con un pico de 15,96 GiB en RTX 4090, permite desplegar extracción estructurada a escala en hardware asequible sin recurrir a A100/H100.
- Enrutamiento de datos en pipelines ETL: el modelo puede clasificar y normalizar registros no estructurados (chino e inglés) a un esquema fijo antes de cargarlos en una base de datos.
- Asistente de back-office con salida verificable: al forzar JSON Schema estricto, las respuestas son parseables por sistemas downstream, lo que reduce la necesidad de post-procesado y manejo de errores de formato.
- Servicio local con llama.cpp: el despliegue documentado con `llama-server`, offload de expertos a CPU en seis capas y contexto de 2.048 tokens encaja en entornos de desarrollo y pruebas sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre RTX 4090 (24 GB), CUDA 12.8, llama.cpp revisión `d264076`, contexto de 2.048 tokens, un slot y offload de expertos a CPU en seis capas. BFCL usa un subconjunto de 64 casos con el comprobador AST oficial; Strict Schema cubre 64 casos de extracción y 32 de generación de esquema; WikiText PPL usa 1.024 tokens objetivo por variante.

| ID | Configuracion | Tamano GB | BFCL | Strict Schema | Exact extraction | WikiText PPL | Pico VRAM GiB |
|---|---|---:|---:|---:|---:|---:|---:|
| A | Original UD-Q4_K_XL | 36,24 | 48/64 | 0/96 | 0/64 | 7,60 | 20,32 |
| B | No disponible en la informacion proporcionada | — | — | — | — | — | — |
| C | Variante publicada (192E, pesos) | 30,73 | No disponible | No disponible | No disponible | No disponible | 15,96 |

Los datos de las variantes B, D, E y F no están completos en la información proporcionada. El pico de memoria del proceso (RSS) fue de 29,40 GiB para la variante C y 36,23 GiB para la variante E con gramática.

## Requisitos de hardware

- VRAM estimada: 15,96 GiB de pico en dispositivo para la variante C en RTX 4090; el paquete GGUF ocupa 30,73 GB en disco (dos shards).
- Memoria host: pico de RSS de 29,40 GiB para la variante C y 36,23 GiB para la variante E con gramática; es necesario reservar memoria del sistema para la carga de trabajo.
- GPU recomendadas: RTX 4090 24 GB es la plataforma validada; el modelo cabe en GPUs de consumo de 24 GB con offload de expertos a CPU. Para GPUs de 16 GB no hay datos publicados.
- Opciones de despliegue: llama.cpp (`llama-server`) con la revisión indicada; el ejemplo usa `--n-gpu-layers 99 --n-cpu-moe 6 --threads 10 --threads-batch 12 --spec-type none --jinja --reasoning off`.
- Latencia y throughput: no disponibles en la información proporcionada; los tests totalizan 1.080 peticiones de generación o herramienta y 96 observaciones de WikiText, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-StructuredOutput-Lite (esta ficha) | 35B totales / 3B activos, 192 expertos | No disponible (tests a 2.048) | BFCL y Strict Schema parciales; PPL no disponible | Apache 2.0 | GGUF en Hugging Face y ModelScope |
| Qwen4-35B-A3B (original, empaquetado por Unsloth) | 35B totales / 3B activos, 256 expertos | No disponible | BFCL 48/64; Strict Schema 0/96; Exact extraction 0/64; PPL 7,60 | Apache 2.0 | GGUF UD-Q4_K_XL, 36,24 GB |
| Qwen4-35B-A3B-StructuredOutput-Lite variante E | Igual que esta ficha | No disponible | No disponible (con gramática) | Apache 2.0 | Misma base de pesos con generación restringida |

La comparativa con otras familias de modelos (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La poda reduce la cobertura de expertos: aunque la mediana es del 99,2%, la capa más baja retiene el 96,9%, lo que puede degradar tareas no cubiertas por la calibración (extracción, herramientas, JSON y lenguaje general).
- Los benchmarks publicados son parciales: el Strict Schema del original es 0/96 y no se publican los resultados de la variante C en BFCL, Strict Schema ni extracción exacta, por lo que no se puede confirmar la mejora frente al original.
- El modelo solo declara soporte de chino e inglés; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card recomienda validar los valores de los campos contra la fuente y manejar truncamientos, timeouts y fallos de parseo.
- En tool calling, hay que validar el nombre de la función, los argumentos y los permisos antes de ejecutar cualquier herramienta.
- La decodificación especulativa está deshabilitada y la capa MTP usa un conjunto fijo de índices de expertos, lo que puede afectar al rendimiento frente al original.
- El contexto probado es de solo 2.048 tokens; no hay datos sobre contextos mayores ni sobre la longitud máxima soportada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base; conviene verificar la integridad de los shards contra el manifiesto SHA-256 antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero al ser una modificación de pesos de terceros conviene revisar los términos del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/gong0907/Qwen4-35B-A3B-StructuredOutput-Lite-GGUF
- ModelScope: https://modelscope.cn/models/gongfan990/Qwen4-35B-A3B-StructuredOutput-Lite-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c
- Revision de llama.cpp usada en los tests: https://github.com/ggml-org/llama.cpp/commit/d2640767401fd480bd939b18209b460b57a648a4
- Informe completo de benchmarks: benchmark_report.md (referenciado en la model card)
- Manifiesto SHA-256: sha256s.json (referenciado en la model card)
- Manifiesto del dataset de calibracion: dataset_manifest.json (referenciado en la model card)
- Mapa de expertos retenidos: expert_selection_192E.json (referenciado en la model card)
- Informe de integridad: integrity.json (referenciado en la model card)
- Mapa de calor de enrutamiento: expert_heatmap.png (referenciado en la model card)
