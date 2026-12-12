# 4osme/Qwen4-35B-A3B-Uncensored-XeStream

## Resumen

Qwen4-35B-A3B-Uncensored-XeStream es un paquete de cuantizacion nativo para GPU Intel Arc Battlemage (arquitectura Xe2) del modelo Qwen4-35B-A3B-Uncensored, un derivado sin censura del Qwen4-35B-A3B de Alibaba. Lo publica el usuario 4osme como parte del proyecto project-maya-xestream, un runtime SYCL/oneAPI orientado especificamente a hardware Intel Arc. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3 000 millones activos por token, segun la nomenclatura A3B.

El repositorio no contiene pesos en formato estandar (safetensors o GGUF), sino packs propietarios del runtime Maya: ficheros `weights.bin` con layouts de precision mixta (INT4/INT8), junto con sidecars compartidos como la tabla N-gram PLE de 39 GB, el codificador de vision en BF16, los ficheros MTP de decodificacion especulativa y un mapa de expertos calientes (`hot_experts.json`). El objetivo es ejecutar un MoE de 35B en GPUs de consumo Intel (Arc B580 de 12 GB) o profesionales (Arc Pro B70 de 32 GB) con tecnicas de offload a CPU y decodificacion especulativa.

Su relevancia es doble: por un lado demuestra que un MoE de 35B puede correr en 12 GB de VRAM con calidad cercana al BF16 original (95,33 % en AIME25 frente al 95,33 % del base, segun el autor); por otro, es un ejemplo de cuantizacion especifica de hardware que no es portable a CUDA ni a llama.cpp. La licencia declarada es Apache 2.0, aunque el modelo base sin censura plantea consideraciones adicionales de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion QSA, Hyper-Connections, GDN (gated delta net) y capa PLE N-gram; decodificacion especulativa MTP |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) por token |
| Longitud de contexto | 131 072 tokens (configurado en el servidor de ejemplo) |
| Tipos de cuantizacion | Routed INT4 / Non-Routed INT8 (tier M, `H + MSE-clip`); Routed INT4 + GDN y Shared INT4 / QSA, HC y Head INT8 (tier S, `H + GPTQ`); Hot Experts INT8 / 75 % INT4 (tier L, hibrido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` propietario del runtime Maya (no safetensors ni GGUF); sidecars `ple_ngram.bin`, `vision_bf16.bin`, `mtp_w4.bin`/`mtp_w8.bin`/`mtp_bf16.bin`, `hot_experts.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos. La model card menciona componentes arquitectonicos especificos: atencion QSA (query-sparse attention, presumiblemente), Hyper-Connections (HC), capas GDN (gated delta net, un mecanismo de estado recurrente) y una capa PLE (probablemente "parametric language embedding" o similar) con tabla N-gram de 39 GB. Incorpora ademas un modulo MTP (multi-token prediction) para decodificacion especulativa, con sidecars oficiales actualizados (`e45bb95`).

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en el modelo base ni en la variante sin censura. La model card se centra exclusivamente en el proceso de cuantizacion: calibracion Hadamard + MSE-clip para el tier M, calibracion GPTQ en espacio Hadamard para el tier S, y un esquema hibrido de expertos calientes en INT8 para el tier L. El tier S cuantiza a INT4 los pesos GDN (`qkv/z/o`) y el experto compartido, manteniendo QSA, Hyper-Connections y `lm_head` en INT8, lo que libera unos 640 MiB de VRAM.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento configurable (`reasoning_effort` hasta `xhigh`).
- Razonamiento matematico de competicion: 95,33 % en AIME25 (avg@10, `xhigh`) para el tier M, segun el autor.
- Razonamiento de sentido comun y conocimiento general: 84,42 % en una evaluacion de 4 tareas (MMLU 5-shot, MMLU chat, ARC-Challenge, HellaSwag).
- Generacion de codigo: la model card reporta throughput en una carga de "coding workload" con prompt Python de 57 tokens y etiquetas think.
- Vision: incluye codificador de vision BF16 (`vision_bf16.bin`, 852 MiB), por lo que el modelo base es multimodal.
- Decodificacion especulativa MTP con aceptacion alta (hasta 255,9 tok/s en B70 con `mtp_steps=3`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico y cientifico en local: el tier M alcanza el 95,33 % de AIME25 del base BF16 ocupando 17,86 GiB, lo que permite ejecutar problemas de competicion en una Arc Pro B70 de 32 GB sin depender de la nube.
- Asistente de codigo en estaciones de trabajo Intel: con 6 206 tok/s de prefill a 2K y 111 tok/s de decodificacion serial en B70, es viable como copiloto interactivo en un IDE para autocompletado y generacion de funciones.
- Despliegue en GPU de consumo de 12 GB: el tier S (17,33 GiB) con CPUMoE y `hot_experts.json` permite correr el modelo en una Arc B580 de 12 GB a 65 tok/s serial y 105,9 tok/s con MTP, adecuado para prototipado y demos.
- Procesamiento de documentos largos con vision: el contexto de 131 072 tokens y el codificador de vision BF16 permiten resumir o extraer informacion de PDFs e imagenes en un solo paso.
- Generacion de contenido sin restricciones de censura: al estar basado en una variante "uncensored", se orienta a investigacion sobre alineamiento, red teaming y generacion creativa sin filtros, siempre con supervision humana.
- Evaluacion de cuantizacion en hardware Intel: util como banco de pruebas para medir el impacto de INT4/INT8 en calidad (AIME25) y throughput en arquitecturas Xe2, comparando tiers M, S y L.
- Servicio de inferencia en intranet: el servidor `qwen4_sycl_server.py` expone una API HTTP en el puerto 8080, lo que permite integrarlo en herramientas internas sin salida a internet.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | XeStream-M | XeStream-S | Base BF16 (referencia) |
|---|---|---|---|
| AIME25 (avg@10, xhigh) | 95,33 % (286/300) | 93,67 % (281/300) | 95,33 % |
| MMLU 5-shot | 83,33 % | no disponible | no disponible |
| MMLU chat | 83,33 % | no disponible | no disponible |
| ARC-Challenge | 94,00 % | no disponible | no disponible |
| HellaSwag | 77,00 % | no disponible | no disponible |
| Evaluacion 4 tareas (1 470 preguntas) | 84,42 % | no disponible | no disponible |

Throughput verificado (AOT completo, vision BF16 activa):

| Tier | Hardware | Prefill 2K | Prefill 4K | Decodificacion serial (0K / 8K) | MTP w4 (mejor) |
|---|---|---|---|---|---|
| M | Arc Pro B70 32 GB | 6 206,5 tok/s | 7 826,4 tok/s | 111,3 / 105,9 tok/s | 192,8 tok/s |
| M | Arc B580 12 GB (CPUMoE) | 1 436,3 tok/s | 1 991,5 tok/s | 59,8 / 51,5 tok/s | 85,5 tok/s |
| S | Arc Pro B70 32 GB | 6 282,9 tok/s | 8 020,6 tok/s | 115,7 / 106,2 tok/s | 177,7 tok/s |
| S | Arc B580 12 GB (CPUMoE) | 1 510,4 tok/s | 2 069,7 tok/s | 65,1 / 55,3 tok/s | 105,9 tok/s |

## Requisitos de hardware

- VRAM estimada: tier M 17,86 GiB de pesos + sidecars (vision 852 MiB, MTP 510 MiB en w4); tier S 17,33 GiB; tier L 21,61 GiB. La tabla PLE N-gram de 39 GB puede residir en RAM del sistema con `--ple-ram` en hosts con 64 GB o mas.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB (tier M y S sin offload) e Intel Arc B580 de 12 GB (tier S con CPUMoE y `--allow-ram-offload --cpu-cold-experts auto`).
- Cabe en GPU de consumo: si, en Arc B580 de 12 GB con offload a CPU; no esta pensado para GPUs NVIDIA o AMD, ya que el runtime es SYCL/oneAPI y los pesos `weights.bin` son propietarios.
- Opciones de despliegue: `maya-qwen4-sycl` y `serve/qwen4_sycl_server.py` del proyecto project-maya-xestream, con imagen Podman `localhost/maya-arc-xmx:latest`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion serial de 111,3 a 126,7 tok/s en B70 y de 59,8 a 68,4 tok/s en B580; con MTP `w4` y `s3` se alcanzan 255,9 tok/s en B70 (prompt corto de 15 tokens, 64 de generacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-XeStream (este) | 35B totales / 3B activos | 131 072 | Apache 2.0 | `weights.bin` Maya | Intel Arc Battlemage (Xe2) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors (presumible) | GPU genericas (CUDA/ROCm) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base sin cuantizar) | 35B totales / 3B activos | no disponible | no disponible | safetensors (presumible) | GPU genericas |
| Versiones GGUF de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | GGUF | CPU + GPU via llama.cpp |

No se dispone de datos de benchmarks de los modelos base ni de otras cuantizaciones en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a la referencia BF16 incluida en la propia model card.

## Limitaciones y advertencias

- No es portable: los pesos `weights.bin` y los sidecars solo funcionan con el runtime Maya en GPUs Intel Arc Battlemage. No se pueden cargar en vLLM, llama.cpp, Ollama, TGI ni en GPUs NVIDIA o AMD.
- Modelo sin censura: al derivar de una variante "uncensored", puede generar contenido ofensivo, ilegal o danino. Requiere filtros externos y supervision humana en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de calibracion.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue, lo que impide garantizar calidad fuera del ingles o el chino.
- Sin datos de sesgos: la model card no documenta evaluaciones de sesgo, toxicidad ni seguridad.
- Benchmarks no verificados: los resultados de AIME25 y de las 4 tareas los reporta el autor; no hay replicacion independiente.
- Repositorio sin descargas ni likes: el modelo se publico en diciembre de 2026 y no tiene traccion, por lo que el soporte de la comunidad es practicamente nulo.
- Requiere 64 GB o mas de RAM para `--ple-ram`; sin esa opcion, la tabla PLE de 39 GB debe residir en VRAM o gestionarse de otro modo.
- El tier L aparece como "coming soon" y su evaluacion AIME25 esta pendiente; no debe usarse en produccion.
- Licencia Apache 2.0 declarada, pero conviene revisar la licencia del modelo base sin censura antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4osme/Qwen4-35B-A3B-Uncensored-XeStream
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto de runtime: https://github.com/4osme/project-maya-xestream
