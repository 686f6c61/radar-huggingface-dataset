# matheusbgodoi/Qwen4-35B-A3B-Q4X-GGUF

## Resumen

Qwen4-35B-A3B-Q4X-GGUF es una cuantizacion comunitaria, no oficial, del modelo Qwen/Qwen4-35B-A3B publicada por el usuario matheusbgodoi. Se trata de un archivo GGUF de precision mixta (receta `Q4X-r4`, combinacion de IQ3_S e IQ4_XS por experto) pensado para ejecutar el modelo completo, incluyendo la cabeza MTP (multi-token prediction) y el proyector de vision, en una unica GPU de 24 GB (RTX 3090/4090) con una ventana de contexto de 262.144 tokens y KV cache en q8_0.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text) y decodificacion especulativa mediante MTP. El repo incluye tres archivos GGUF: los pesos principales (19,17 GB), una tabla "engram" por capa en Q8_0 (21,76 GB, mapeada en RAM del sistema) y el proyector de vision en F16 (0,9 GB, ejecutado en CPU). La motivacion declarada del autor es que ninguna de las cuantizaciones listas para usar que midio cabia completa en 24 GB con contexto de 262K, KV q8_0 y MTP activo.

Es relevante para desarrolladores con hardware de consumo que quieran desplegar un MoE multimodal de contexto largo con aceleracion por decodificacion especulativa sin recurrir a offloading de expertos a CPU (`--n-cpu-moe`). Requiere llama.cpp b12973 o superior (soporte Qwen4, flag `--ple` y `draft-mtp`). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP y vision (image-text-to-text); 40 capas + blk.40 (MTP) |
| Parametros totales | 20.480.458.752 (~20,5 B, dato safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 262.144 tokens (configurado en el comando de produccion) |
| Tipos de cuantizacion | GGUF Q4X-r4 (mixta IQ3_S/IQ4_XS por experto); engram Q8_0; mmproj F16 |
| Idiomas soportados | en, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y una cabeza MTP adicional (blk.40) que permite decodificacion especulativa nativa. La cuantizacion conserva los pesos y la alineacion originales del modelo base, e incluye una tabla "engram" por capa (`per_layer_token_embd`) en Q8_0 que se carga con `--ple` y se mantiene en RAM del sistema mediante mmap. El proyector de vision (mmproj) va en F16 y se ejecuta en CPU con `--no-mmproj-offload`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es la receta de cuantizacion mixta por experto, que reduce el peso en GPU a 17.941 MiB (frente a los 19.222 MiB de UD-IQ4_XS de Unsloth y los ~22.700 MiB de UD-Q4_K_XL), permitiendo mantener todas las capas repetidas en GPU. Ademas, integra MTP con n-gram modificado (`ngram-mod`) para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en ingles y portugues.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante proyector de vision F16.
- Contexto largo de hasta 262.144 tokens, verificado con needle-in-a-haystack.
- Decodificacion especulativa mediante MTP (multi-token prediction) y n-gram modificado.
- Soporte de plantillas Jinja (`--jinja`) para chat y tool calling segun el modelo base.
- Compatible con llama.cpp y llama-server, incluyendo metricas (`--metrics`).
- No se confirma en la informacion disponible soporte explicito de audio ni modo thinking.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 262.144 tokens en una sola pasada, lo que permite resumir o extraer informacion de libros tecnicos, expedientes o bases de codigo completas sin fragmentacion.
- Asistente multimodal local: con el proyector de vision en F16, se pueden enviar imagenes junto a texto para descripcion, extraccion de datos de capturas o soporte a tareas de documentacion visual, todo en una unica RTX 3090.
- Despliegue en estacion de trabajo con GPU de consumo: al caber en 24 GB con KV q8_0 y MTP, es adecuado para entornos de desarrollo donde no hay acceso a A100/H100 y se necesita un servidor OpenAI-compatible local (llama-server).
- Generacion de codigo y asistencia en IDE: el contexto largo permite incluir repositorios completos en el prompt, y la decodificacion especulativa con MTP acelera la generacion de tokens en tareas interactivas.
- Procesamiento de conversaciones multi-turno en portugues e ingles: el soporte de ambos idiomas y la ventana de contexto permiten mantener historiales largos de atencion al cliente o soporte tecnico sin truncar.
- Evaluacion e investigacion de tecnicas de decodificacion especulativa: el repo documenta comandos y resultados de MTP y ngram-mod, lo que lo hace util como banco de pruebas reproducible para medir latencia y throughput en hardware de consumo.
- Pipelines de analisis de imagenes por lotes: el proyector de vision en CPU libera VRAM para los pesos del modelo, permitiendo procesar lotes de imagenes con contexto de texto asociado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX 3090 a 350 W, WSL2, llama.cpp b12973 con CUDA 13.3, escritorio activo):

| Metrica | Resultado |
|---|---|
| Decode con MTP n=1 + ngram-mod, salidas de 1024 tokens, 8 peticiones | mediana 115,2 tok/s; media 135,2 tok/s |
| Decode sin draft, mismas 8 peticiones | mediana 97,9 tok/s; media 97,2 tok/s |
| KLD medio frente a referencia casi-BF16 (engram Q8_0) | 0,075107; top-1 90,088% |
| Needle-in-a-haystack, 5 posiciones | 5/5 a 132.016 tokens; 5/5 a 254.319 tokens |
| VRAM perfil de produccion | 23.704 MiB cargado; 23.792 MiB tras decode (nvidia-smi) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 23,7 GB cargado y 23,8 GB tras decode en el perfil de produccion (contexto 262.144, KV q8_0, MTP).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB). No cabe en GPUs de 16 GB o menos con este perfil.
- RAM del sistema: necesaria para la tabla engram de 21,76 GB (mapeada de forma perezosa; RSS de ~10,0 GiB tras 15 minutos de estres).
- Despliegue: llama.cpp b12973 o superior (commit probado `59b716523`, compilado para sm_86 con CUDA 13.3), mediante `llama-server`. No se mencionan vLLM, TGI ni Ollama en la informacion.
- Throughput: mediana de 115,2 tok/s con MTP+ngram-mod y 97,9 tok/s sin draft en las condiciones indicadas.
- Flags clave: `-ngl 999 -fit off -fa on -c 262144 -ctk q8_0 -ctv q8_0 --spec-type draft-mtp,ngram-mod --spec-draft-n-max 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM en GPU (pesos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4X-r4 (este) | ~20,5 B | 262.144 | 17.941 MiB | Apache-2.0 | GGUF comunitario |
| Unsloth UD-IQ4_XS | no disponible | no disponible | 19.222 MiB | Apache-2.0 (heredada) | GGUF |
| Unsloth UD-Q4_K_XL | no disponible | no disponible | ~22.700 MiB | Apache-2.0 (heredada) | GGUF |

La comparativa se limita a las cuantizaciones del mismo modelo base citadas en la model card. No se dispone de datos de rendimiento de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada ni respaldada por el equipo Qwen, Unsloth ni ggml-org.
- Perdida de calidad por cuantizacion: KLD medio de 0,075107 y top-1 del 90,088% frente a la referencia casi-BF16; no es equivalente al modelo original.
- Requiere llama.cpp b12973 o superior; versiones anteriores no soportan Qwen4, `--ple` ni `draft-mtp`.
- El perfil de produccion ocupa casi toda la VRAM de una GPU de 24 GB (23,8 GB tras decode), lo que deja margen muy limitado para el escritorio u otras aplicaciones.
- La tabla engram necesita RAM del sistema (21,76 GB en disco, ~10 GiB residentes tras estres); sin suficiente RAM el rendimiento puede degradarse.
- Idiomas limitados a ingles y portugues; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la cuantizacion.
- Sesgos del modelo base no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la cuantizacion; conviene validar en produccion.
- Existe una version "uncensored" del mismo autor con la misma receta, lo que implica que esta version conserva la alineacion original del modelo base.

## Enlaces

- Repo Hugging Face: https://huggingface.co/matheusbgodoi/Qwen4-35B-A3B-Q4X-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version uncensored del mismo autor: https://huggingface.co/matheusbgodoi/Qwen4-35B-A3B-Uncensored-GGUF
- llama.cpp (PR #33626, soporte Qwen4): no disponible como enlace directo en la informacion
- Unsloth (cuantizaciones de referencia): no disponible como enlace directo en la informacion
