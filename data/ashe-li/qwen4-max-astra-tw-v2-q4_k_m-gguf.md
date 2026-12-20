# ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF

## Resumen

Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF es una cuantización comunitaria en formato GGUF de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) derivado de la familia Qwen4, adaptada específicamente para chino tradicional (zh-tw). El autor, ashe-li, ha fusionado cinco LoRA sobre el modelo base `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` siguiendo la receta v2.0.0 del proyecto Qwen4-Max-Astra de chang416, y ha publicado el resultado como un único archivo GGUF de 36,08 GB listo para usar con llama.cpp.

El modelo está pensado para ejecutarse en hardware de consumo mediante inferencia híbrida CPU/GPU: el autor documenta pruebas en una RTX 4070 SUPER de 12 GB con 64 GB de RAM, donde los expertos MoE se reparten entre memoria principal y caché de GPU. Destaca por incluir mediciones reproducibles de rendimiento (tokens/s, VRAM, RAM) y por ofrecer presets de configuración para equilibrar velocidad y uso de memoria.

Es relevante ahora porque demuestra que un modelo MoE de ~56.000 millones de parámetros totales puede ejecutarse de forma interactiva en una GPU de gama media-alta de consumo, con velocidades de entre 35 y 90 tokens/s según la configuración, algo impensable hace unos años para modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo transformer, con capas de expertos enrutados y tabla PLE (per-layer token embedding) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~35B-A3B, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 16.384 tokens (configuración de prueba documentada; no se ha verificado contexto extremo) |
| Tipos de cuantizacion | Q4_K_M (GGUF); KV cache opcional en Q8_0 |
| Idiomas soportados | zh (chino tradicional, zh-tw), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 36,08 GB / 33,60 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K_M de un modelo base MoE de la familia Qwen4 con aproximadamente 56.000 millones de parámetros totales. La arquitectura emplea capas de expertos enrutados (MoE) con 40 capas de expertos según la documentación de configuración de llama.cpp (`--n-cpu-moe 40`), además de una tabla PLE (per-layer token embedding) que se descarga a CPU mediante `-ot per_layer_token_embd=CPU`. El modelo base es `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, sobre el que se han fusionado cinco LoRA siguiendo la receta del proyecto Qwen4-Max-Astra (versión v2.0.0) de chang416.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otras técnicas de alineación. El autor indica que esta es una versión no oficial de la comunidad y que no incluye componentes adicionales del proyecto original como Basalt, STQ-2.85-Apex, Cognition 3.5, proyecciones de visión ni herramientas de red. Tampoco se documenta el proceso de cuantización más allá de que produce un archivo Q4_K_M compatible con llama.cpp b13385 o superior (que soporte la arquitectura `qwen4exp`).

## Capacidades

- Generación de texto conversacional en chino tradicional (zh-tw) e inglés.
- Razonamiento y generación de código (el autor incluye pruebas de generación de Python y de un algoritmo de deduplicación de enteros).
- Redacción de prosa y respuestas cortas en chino tradicional.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Modo de razonamiento desactivable mediante `--reasoning off` (etiquetas think).
- Decodificación especulativa mediante MTP (Multi-Token Prediction) con `--spec-type draft-mtp`, que acelera la generación de código (hasta ~79 tokens/s en Python con 2 tokens de borrador).
- Ejecución híbrida CPU/GPU con caché de expertos MoE configurable (`--moe-cache-mib`).
- No incluye visión, audio, tool calling verificado ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Asistente conversacional local en chino tradicional: el modelo puede gestionar diálogos multi-turno con una ventana de 16.384 tokens, ejecutándose en una GPU de 12 GB con RAM suficiente (64 GB), lo que lo hace adecuado para usuarios que quieren un asistente privado sin depender de la nube.
- Generación de código en Python en entornos locales: las pruebas del autor muestran velocidades de 37-79 tokens/s en generación de código, con soporte de decodificación especulativa MTP que acelera especialmente este tipo de tareas.
- Prototipado de aplicaciones de texto en chino tradicional: ideal para desarrolladores que necesitan un modelo que responda correctamente en zh-tw sin recurrir a APIs externas, con licencia Apache 2.0 permisiva.
- Investigación sobre inferencia híbrida MoE: el modelo sirve como banco de pruebas reproducible para estudiar el reparto de expertos entre CPU y GPU, con datos de benchmark públicos (JSON de mediciones incluidos en el repo).
- Despliegue en estaciones de trabajo con GPU de gama media: la configuración documentada (RTX 4070 SUPER 12 GB + 64 GB RAM) permite servir un modelo de ~56B parámetros con latencias de primer token de ~0,5-0,9 segundos.
- Evaluación de cuantizaciones Q4_K_M: útil para comparar la pérdida de calidad de la cuantización frente al modelo base en BF16, aunque el autor no publica comparativas de calidad.
- Servidor local de chat con llama-server: el autor documenta el arranque con `llama-server.exe` y una página de chat local en `http://127.0.0.1:28100/`, adecuado para uso personal en red local.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (no de calidad) en una RTX 4070 SUPER 12 GB + Ryzen 7 5700X3D + 64 GB RAM, con llama.cpp b13385 en Windows 10, contexto 16K, temperatura 0, semilla 42:

| Configuración (CPU expertos / caché GPU / MTP) | Zh corto tok/s | Prosa tok/s | Python tok/s | Primer token (s) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|
| 29 / 0 / 0 | 35,00 | 35,13 | 35,98 | 0,58 | 9,38 |
| 27 / 0 / 0 | 36,25 | 37,69 | 36,89 | 0,54 | 10,22 |
| 25 / 0 / 0 | 37,39 | 38,84 | 39,94 | 0,52 | 11,08 |
| 29 / 0 / 2 | 37,88 | 36,44 | 57,12 | 0,58 | 9,87 |
| 29 / 1024 / 0 | 48,96 | 59,91 | 43,10 | 0,69 | 10,42 |
| 29 / 1536 / 0 | 57,10 | 72,19 | 51,95 | 0,66 | 10,65 |
| 29 / 2048 / 0 | 62,84 | 78,24 | 57,77 | 0,64 | 11,50 |
| 40 / 2048 / 0 | 50,25 | 67,80 | 37,82 | 0,86 | 6,17 |
| 40 / 6144 / 0 | 77,04 | 90,51 | 63,23 | 0,68 | 10,17 |
| 40 / 6144 / 2 | 75,99 | 84,26 | 78,98 | 0,72 | 10,90 |

También se documentan mediciones con caché de expertos de 5 y 6 GiB, con y sin compartición de CPU (`--moe-cache-cpu-share`), y con KV cache en Q8_0. Los datos completos están en los archivos `benchmark.json` y `memory-benchmark.json` del repositorio.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 6,17 GiB (configuración mínima con 40 capas de expertos en CPU y 2048 MiB de caché) y 11,5 GiB (configuración con 29 capas en CPU y 2048 MiB de caché) en el hardware probado. El modelo completo no cabe en 12 GB de VRAM.
- RAM del sistema: el autor prueba con 64 GB; el conjunto de trabajo del servidor se mantiene en torno a 20,2 GiB. No se ha probado la RAM mínima.
- GPU recomendadas: RTX 4070 SUPER 12 GB (probada); cualquier GPU con 12 GB o más y soporte CUDA 12.4 debería funcionar con configuración similar. No se documentan pruebas en A100, H100 ni otras GPUs de datacenter.
- Almacenamiento: al menos 45 GB libres (36,08 GB del GGUF más espacio para caché de descarga y archivos temporales).
- Opciones de despliegue: llama.cpp b13385 o superior (soporte de `qwen4exp`), llama-server, y presumiblemente cualquier runtime compatible con GGUF que soporte la arquitectura (Ollama, LM Studio, etc., no verificado por el autor).
- Latencia y throughput: primer token entre 0,52 y 0,86 segundos; generación entre 35 y 90 tokens/s según configuración y tipo de tarea.
- Configuración recomendada por el autor: `-c 16384 -np 1 -ngl 99 --n-cpu-moe 40 --moe-cache-mib 6144 -ot per_layer_token_embd=CPU --jinja -t 8 --reasoning off --load-mode none` para velocidad; `--moe-cache-mib 5120 -ub 128` para menor uso de VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-Max-Astra-TW-v2 Q4_K_M (este) | ~56,4B totales (MoE) | 16K (probado) | Apache 2.0 | GGUF en HF | Versión comunitaria en chino tradicional, cuantizada Q4_K_M |
| Modelo base `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | ~35B-A3B (según nombre) | no disponible | no disponible | HF | Modelo base sin cuantizar; presumiblemente BF16 |
| Proyecto original Qwen4-Max-Astra v2.0.0 (chang416) | no disponible | no disponible | no disponible | GitHub | Incluye Basalt, STQ-2.85-Apex, Cognition 3.5, visión y herramientas |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE ~56B en chino tradicional con cuantización GGUF) para establecer una comparativa de rendimiento de calidad.

## Limitaciones y advertencias

- Es una versión no oficial de la comunidad: no está respaldada por el equipo de Qwen ni por el autor del modelo base.
- No se han publicado benchmarks de calidad; las mediciones son exclusivamente de velocidad y consumo de memoria.
- El contexto probado es de 16.384 tokens; no se ha verificado el comportamiento en contextos más largos.
- El modelo base incluye la etiqueta "Uncensored-Heretic", lo que sugiere que puede generar contenido sin los filtros de seguridad habituales; no se detalla el alcance de esta falta de censura.
- Idiomas limitados a chino tradicional e inglés; el rendimiento en otros idiomas no está documentado.
- El modo de razonamiento debe desactivarse (`--reasoning off`) durante las pruebas; el autor advierte de posibles conflictos de plantilla si un cliente externo solicita alta intensidad de razonamiento.
- No se ha verificado el soporte de tool calling ni de agentes multi-paso.
- La configuración requiere ajuste manual de parámetros de llama.cpp (`--n-cpu-moe`, `--moe-cache-mib`, `-ot`); no es un despliegue "plug and play".
- El modelo no incluye visión, audio ni herramientas de red.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene etiqueta "Uncensored-Heretic" cuyas implicaciones legales o de política de contenido no se detallan.
- El autor advierte de que las mediciones de VRAM incluyen el escritorio y otros programas, y que los resultados pueden variar según la carga del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF
- Archivo GGUF directo: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF/resolve/main/Astra-TW-v2-Q4_K_M.gguf
- Benchmarks de memoria: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF/blob/main/memory-benchmark.json
- Benchmarks de velocidad: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF/blob/main/benchmark.json
- Receta original Qwen4-Max-Astra v2.0.0: https://github.com/chang416/Qwen4-Max-Astra/blob/v2.0.0/docs/GGUF.md
- llama.cpp b13385: https://github.com/ggml-org/llama.cpp/releases/tag/b13385
- Guía de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
