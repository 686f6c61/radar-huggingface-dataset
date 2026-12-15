# kineticforge/Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF

## Resumen

Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF es una cuantizacion GGUF experimental del modelo Qwen4-35B-A3B de Qwen, publicada por kineticforge bajo licencia Apache 2.0. El archivo principal ocupa 12,63 GB y esta disenado para ejecutarse en Macs con 16 GB de memoria unificada mediante llama.cpp con Metal, ahorrando un 64 % de espacio en disco respecto a la cuantizacion Q4_K_M de Unsloth (35,18 GB).

El modelo base es un Mixture-of-Experts (MoE) de 35B parametros totales con 3B activos por token, segun la nomenclatura del identificador. La cuantizacion emplea un esquema IQ1_S combinado con una tabla de busqueda (PLE, probablemente "per-layer embedding" o lookup table) que reduce drasticamente el peso en disco a costa de calidad en tareas de codigo, especialmente Python.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en hardware consumer con 16 GB de RAM unificada, algo imposible con cuantizaciones convencionales de 4 bits. Los datos de la model card muestran que el modelo es viable para tareas de recuperacion de contexto largo y generacion de texto general, pero con degradacion notable en razonamiento de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (inferido del tag `mixture-of-experts`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el identificador indica 35B-A3B |
| Parametros activos | 3B (segun el identificador `Qwen4-35B-A3B`) |
| Longitud de contexto | Hasta 65.536 tokens en configuracion de llama.cpp (probado con ~53K tokens de entrada; ventana completa no verificada) |
| Tipos de cuantizacion | IQ1_S con tabla PLE (formato de lookup propio del autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12,63 GB), con tabla de busqueda embebida |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repo | 12,6 GB |
| Descargas | 1005 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35B parametros totales y 3B activos por token, segun la nomenclatura del identificador. Los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, una cifra superior a los 35B del nombre, lo que sugiere que el checkpoint original incluye componentes adicionales (posiblemente cabezas de vision o embeddings extendidos). El checkpoint BF16 original ocupa 113,65 GB en safetensors.

La cuantizacion realizada por kineticforge aplica IQ1_S (1 bit por peso con escala inteligente) junto con una tabla de busqueda PLE (probablemente "per-layer embedding" o lookup table) que sustituye parte de los pesos por referencias a una tabla compartida. Esta tecnica reduce el tamano a 12,63 GB, un 64 % menos que la cuantizacion Q4_K_M de Unsloth. La model card indica que la tabla PLE esta embebida en el archivo GGUF, y que el formato de lookup es distinto al de la cuantizacion IQ1_S original de Unsloth (21,27 GB).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base. La model card menciona que el modelo soporta un cabezal de prediccion multi-token (draft head) integrado que puede activarse con `--spec-type draft-mtp --spec-draft-n-max 3` en llama.cpp b12977, lo que sugiere que el modelo base incorpora decodificacion especulativa nativa.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento con modo "thinking" configurable mediante `reasoning_effort` y `preserve_thinking` en la plantilla de chat.
- Recuperacion de contexto largo: probado con ~53K tokens de entrada y 65.536 tokens de ventana configurada.
- Generacion de codigo (Python), aunque con degradacion significativa en esta cuantizacion IQ1_S.
- Prediccion multi-token (MTP) opcional para acelerar la generacion.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla Jinja con `--jinja` en llama.cpp.
- No se dispone de informacion sobre tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- **Procesamiento de documentos largos en Mac de 16 GB**: el modelo puede cargar un documento de ~53K tokens y responder preguntas sobre el. En la prueba del autor, la carga y primera respuesta tardaron 224 segundos, y las respuestas posteriores con el documento en cache bajaron a 2,64 segundos. Es adecuado cuando el servidor puede permanecer encendido entre preguntas.
- **Chat local en Mac con memoria unificada limitada**: con llama-server y Metal, el modelo alcanza 35 tokens/s en generacion calida con prompts cortos y sin razonamiento, con un pico de RSS de 9,54 GiB y sin swap. Apto para asistentes conversacionales locales en equipos de 16 GB.
- **Generacion de JSON estructurado en tareas simples**: en 50 tareas JSON cortas, el modelo devolvio la estructura y valores exactos en 31/50 casos. Util para extraccion de campos en pipelines ligeros, aunque con tasa de fallo no despreciable.
- **Prototipado y experimentacion con MoE cuantizado**: el archivo permite probar un MoE de 35B en hardware consumer sin necesidad de GPU dedicada, util para investigacion sobre cuantizacion extrema y tecnicas PLE.
- **Aceleracion con prediccion multi-token**: activando el draft head integrado, la generacion sube de 35,5 a 42,0 tokens/s en tareas JSON cortas, con un aumento minimo de memoria (10,13 a 10,30 GiB). Util para reducir latencia en servidores locales.
- **Despliegue en LM Studio o llama.cpp**: el GGUF es compatible directamente con LM Studio y llama.cpp, lo que facilita su integracion en flujos de trabajo existentes sin conversiones adicionales.
- **No recomendado para codigo Python en produccion**: la model card advierte explicitamente que para codigo Python conviene usar Particle IQ2 o Q4, ya que el build IQ1_S agoto el limite de salida en 15 de 50 problemas frente a 3 en Q4.

## Benchmarks y rendimiento

Datos de la model card del autor, evaluados en una RTX 5090 con 50 preguntas por tarea y limite de 10.000 tokens incluyendo razonamiento:

| Build | Descarga | Ahorro vs Q4 | MMLU-Pro | LiveCodeBench Python | Tiempo Python por solucion |
|---|---:|---:|---:|---:|---:|
| Particle IQ1_S (este) | 12,63 GB | 64 % | 38/50 | 27/50 | 35,43 s |
| Particle IQ2_M | 17,97 GB | 49 % | 36/50 | 34/50 | 25,59 s |
| Unsloth UD-Q4_K_M | 35,18 GB | — | 40/50 | 41/50 | 12,96 s |

Rendimiento en M4 Mac mini de 16 GB (llama.cpp b12977 con Metal, contexto 2K, decodificacion greedy, prompts cortos sin razonamiento):

| Metrica | llama.cpp b12977 (Metal) | MLX Node 0.0.33 |
|---|---:|---:|
| Primera pasada por tres prompts (sin arranque) | 3,41 s | 10,10 s |
| Respuesta calida a la misma pregunta de ordenacion | 0,94 s | 1,79 s |
| Generacion calida en explicacion de dos frases | 35,0 tokens/s | 17,7 tokens/s |
| Pico de RSS muestreado | 9,54 GiB | 5,66 GiB |
| Incremento de swap | Ninguno | Ninguno |

Nota: la comparativa GGUF vs MLX se realizo con el GGUF IQ1_S original de Unsloth (21,27 GB), no con el archivo de 12,63 GB de este repo, que usa un formato de lookup distinto.

Prueba de contexto largo en M4 de 16 GB: solicitud de 10.245 tokens en 40,85 s (37,81 s procesando entrada); seguimiento de 10.377 tokens reutilizando 10.346 en 2,20 s. Pico de RSS: 10,15 GiB, sin swap.

Prueba de MTP (prediccion multi-token) en 50 tareas JSON cortas en M4 de 16 GB: generacion de 35,5 a 42,0 tokens/s; tiempo total de 131 a 118 s; pico de memoria de 10,13 a 10,30 GiB; mismo texto generado en ambas ejecuciones.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: ~10,15 GiB de RSS en M4 de 16 GB con contexto de 16K; ~11,38 GiB con contexto de 53K. El archivo en disco ocupa 12,63 GB.
- **GPU recomendadas**: Apple Silicon M4 (probado en Mac mini de 16 GB con Metal). El autor menciona pruebas en RTX 5090 para benchmarks, aunque no detalla requisitos de VRAM para esa GPU.
- **Cabe en consumer GPU**: si, en Macs de 16 GB de memoria unificada. No se dispone de datos para GPUs consumer NVIDIA con VRAM limitada.
- **Opciones de despliegue**: llama.cpp (b12977 con Metal), LM Studio. Compatible con `llama-server` y plantilla Jinja.
- **Latencia y throughput**: 35,0 tokens/s en generacion calida con prompts cortos; 42,0 tokens/s con MTP activado en tareas JSON; primera respuesta a documento de 53K tokens en 224 s, respuestas posteriores en 2,64 s.
- **Contexto**: configuracion recomendada `-c 16384`; para documentos largos `-c 65536` (ventana completa no probada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | LiveCodeBench Python | Licencia | Tamano |
|---|---|---|---:|---:|---|---:|
| Particle IQ1_S (este) | 35B-A3B MoE | 65.536 (configurado) | 38/50 | 27/50 | Apache 2.0 | 12,63 GB |
| Particle IQ2_M | 35B-A3B MoE | no disponible | 36/50 | 34/50 | Apache 2.0 | 17,97 GB |
| Unsloth UD-Q4_K_M | 35B-A3B MoE | no disponible | 40/50 | 41/50 | Apache 2.0 | 35,18 GB |

Los tres builds derivan del mismo modelo base Qwen4-35B-A3B. La comparativa se limita a variantes de cuantizacion del mismo modelo; no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- **Degradacion en codigo Python**: la cuantizacion IQ1_S agoto el limite de salida en 15 de 50 problemas frente a 3 en Q4, y resolvio 27/50 frente a 41/50 en LiveCodeBench Python. El autor recomienda IQ2 o Q4 para codigo.
- **Formato de lookup propietario**: el archivo usa una tabla PLE distinta a la del GGUF IQ1_S de Unsloth; las comparativas de rendimiento entre ambos no son directamente equivalentes.
- **Ventana de contexto completa no verificada**: se probo hasta ~53K tokens de entrada con `-c 65536`; la ventana completa de 65.536 tokens no ha sido validada.
- **Formato JSON no perfecto**: en 50 tareas JSON cortas, solo 31/50 devolvieron la estructura exacta; el modelo a veces envuelve una lista solicitada en un objeto.
- **Sesgos conocidos**: no disponible.
- **Riesgo de alucinacion**: no disponible; al ser una cuantizacion extrema de 1 bit, es previsible una mayor tasa de error en razonamiento, pero no hay datos especificos.
- **Idiomas**: no disponible; no se especifican idiomas soportados.
- **Licencia**: Apache 2.0, permite uso comercial con atribucion. El modelo base Qwen4-35B-A3B tambien es Apache 2.0 segun los metadatos.
- **Hardware**: disenado y probado para Macs de 16 GB; el comportamiento en otras plataformas no esta documentado.
- **MTP opcional**: el draft head integrado no es el modo por defecto; los resultados con razonamiento activado o respuestas largas pueden diferir.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Particle IQ2_M: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Particle IQ1_S para Mac de 16 GB: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF
- Unsloth UD-Q4_K_M: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q4_K_M
- llama.cpp release b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
- Script run-mac.sh: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/raw/main/run-mac.sh
