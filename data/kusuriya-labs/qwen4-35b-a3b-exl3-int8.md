# kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8

## Resumen

Qwen4-35B-A3B-EXL3-INT8 es un repositorio de pesos cuantizados del modelo Qwen/Qwen4-35B-A3B, publicado por kusuriya-labs. No se trata de un modelo entrenado desde cero, sino de una distribucion de cuantizaciones en formato EXL3-INT8 (4 bpw) junto con tablas PLE (Per-Layer Embedding) basadas en N-gram, pensadas para ser ejecutadas con el motor propio `shelf` de kusuriya-labs. El modelo base es un MoE de 35B parametros totales con aproximadamente 3B parametros activos por token, segun la nomenclatura A3B.

El repositorio organiza los artefactos en ramas Git independientes: la rama `main` solo contiene documentacion y licencia, mientras que las ramas `4bpw`, `ple-ngram4`, `ple-ngram6` y `ple-ngram8` alojan los pesos del cuerpo y las tablas PLE complementarias. El cuerpo cuantizado ocupa 18,32 GiB en formato 4 bpw con capas QSA a 6 bpw, y las tablas PLE van desde 9,83 GiB (ngram4) hasta 19,37 GiB (ngram8).

La relevancia de esta publicacion es doble: por un lado ofrece una via para ejecutar un MoE de 35B en hardware mas modesto gracias a la cuantizacion agresiva; por otro, incorpora tablas PLE con cuantizacion especifica (`ngram-q` v1) que anaden capacidad de memoria de n-gramas por capa. La contrapartida es que estos pesos no son cargables por Transformers estandar, vLLM ni ExLlamaV3 upstream: requieren el motor `shelf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen4-35B-A3B); cuantizacion EXL3-INT8 con soporte PLE N-gram |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 4 bpw (cuerpo, media 4,01 bpw); LM head 6 bpw; Vision 6 bpw; MTP 4 bpw; `embed_tokens` Int8W32; tablas PLE en `ngram-q` v1 (4-bit Lloyd-Max, 6-bit block group_size=32, 8-bit row-wise) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3-INT8 (`mul1 = 0x00DCD12D`) y `ngram-q` v1; no compatible con Transformers, vLLM ni ExLlamaV3 estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts, con 35B parametros totales y aproximadamente 3B activos por token. El repositorio no entrena el modelo: parte de la revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d` del modelo oficial Qwen (que incluye la version actualizada con MTP) y aplica cuantizacion EXL3-INT8 con un esquema mixto de precision: 4 bpw en el tronco principal, 6 bpw en las proyecciones `k/v/o_proj` de 10 capas QSA, 6 bpw en LM head y en el modulo de vision, 4 bpw en MTP y `Int8W32` en `embed_tokens`.

La innovacion tecnica diferencial es el sistema PLE (Per-Layer Embedding) con tablas N-gram de 16 cabezas × 128 dimensiones y 160.003.086 filas, cuantizadas mediante `ngram-q` v1 en tres perfiles: `ngram4` (4-bit Lloyd-Max con escala FP16 por fila, error relativo L2 no reportado), `ngram6` (6-bit block con group_size=32 y escala FP16, error relativo L2 muestral del 2,19%) y `ngram8` (8-bit row-wise con escala FP16, error relativo L2 muestral del 0,65%). Estas tablas se despliegan en el mismo directorio que los pesos del cuerpo y se validan con ficheros `SHA256SUMS.ngramX.txt` independientes. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text: el pipeline declarado es `image-text-to-text` y el cuerpo incluye modulo de vision cuantizado a 6 bpw.
- Soporte multilingue limitado a ingles y japones segun los metadatos de idioma.
- Memoria N-gram por capa mediante tablas PLE, que anaden contexto estadistico local al modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue de un MoE de 35B en hardware con VRAM limitada: la cuantizacion 4 bpw reduce el cuerpo a 18,32 GiB, lo que permite ejecutar el modelo en GPUs de 24 GB o 48 GB segun la tabla PLE elegida y el margen de contexto.
- Procesamiento de imagenes y texto en un solo pipeline: al declarar `image-text-to-text`, el modelo sirve para tareas de captioning, VQA o extraccion de informacion de documentos escaneados combinando el modulo de vision a 6 bpw.
- Aplicaciones en japones e ingles: el soporte declarado de estos dos idiomas lo hace adecuado para asistentes o sistemas de documentacion bilingues en esos mercados.
- Investigacion sobre cuantizacion extrema: las tres variantes PLE (ngram4, ngram6, ngram8) con errores L2 medidos permiten estudiar el compromiso entre tamano y fidelidad en tablas de embedding de n-gramas.
- Experimentacion con memorizacion N-gram: las tablas PLE de 160 millones de filas y 16 cabezas permiten explorar tecnicas de recuperacion estadistica local en tareas de continuacion de texto o dominio especifico.
- Entornos ROCm: el tag `rocm` indica que el stack `shelf` esta orientado a GPUs AMD, por lo que encaja en infraestructura con Instinct MI200/MI300 o Radeon compatibles.
- Verificacion de integridad en pipelines MLOps: los ficheros `SHA256SUMS` por rama permiten validar artefactos antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa reportada es el error relativo L2 muestral de las tablas PLE: 2,19% para `ngram6` y 0,65% para `ngram8` (el valor de `ngram4` no se especifica).

## Requisitos de hardware

- VRAM estimada para inferencia: cuerpo 4 bpw ~18,32 GiB; sumar tabla PLE elegida (9,83 GiB para ngram4, 15,50 GiB para ngram6, 19,37 GiB para ngram8) y overhead de contexto y cache KV. El total por combinacion supera los 28 GiB en el caso mas ligero.
- GPU recomendadas: no disponibles de forma explicita; el tag `rocm` sugiere GPUs AMD con soporte ROCm (Instinct o Radeon profesionales). No se confirma soporte CUDA.
- Cabe en consumer GPU: la combinacion cuerpo + ngram4 (~28 GiB) no cabe en GPUs de 24 GB; requeriria 32 GB o mas, o descarga parcial de capas si el motor lo permite.
- Opciones de despliegue: exclusivamente `shelf` (`./build/shelf-server --model-dir ... --port 8080`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-INT8 (este) | 35B totales / ~3B activos | no disponible | EXL3-INT8 4 bpw + PLE N-gram | apache-2.0 | shelf (exclusivo) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | bf16/fp16 original | apache-2.0 | Transformers, vLLM, etc. |
| Otras cuantizaciones del mismo base | 35B totales / ~3B activos | no disponible | GGUF, AWQ, GPTQ (segun comunidad) | apache-2.0 | llama.cpp, vLLM, etc. |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 upstream; solo funcionan con `shelf`.
- Dependencia de un motor de terceros: el mantenimiento, la seguridad y el soporte de `shelf` recaen en kusuriya-labs, no en el equipo de Qwen.
- Idiomas limitados: solo ingles y japones declarados; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion 4 bpw puede incrementarlo en tareas de razonamiento largo.
- Perdida por cuantizacion: el cuerpo a 4 bpw y las tablas PLE introducen degradacion medible (2,19% L2 en ngram6, 0,65% en ngram8); ngram4 no reporta metrica.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar empiricamente.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la obligacion de usar `shelf` puede condicionar la viabilidad en produccion.
- Las ramas `5bpw` y `6bpw` estan reservadas pero no publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio del motor shelf: https://github.com/kusuriya-labs/shelf
- Documentacion de cuantizacion N-gram: https://github.com/kusuriya-labs/shelf/blob/main/docs/developer/ngram_quantization.md
