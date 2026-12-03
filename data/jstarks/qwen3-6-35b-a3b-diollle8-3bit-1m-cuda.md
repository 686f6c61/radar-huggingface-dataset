# jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA

## Resumen

Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA es un port nativo a Windows 11 y CUDA del modelo cuantizado DioLLLE8 de 3/4 bits publicado originalmente para MLX por el usuario tejadabheja, que a su vez deriva del modelo fundacional Qwen/Qwen3.6-35B-A3B de Alibaba. Lo desarrolla el usuario jstarks y su proposito es hacer ejecutable en una GPU de consumo (RTX 4070 Ti, 12 GiB) un modelo MoE de gran tamano mediante cuantizacion agresiva, cache KV comprimida y decodificacion especulativa.

El modelo emplea una arquitectura MoE (tag qwen3_5_moe) con pesos cuantizados a 3 bits mediante la tecnica DioLLLE8 (retículo E8 RW-GPTQ-Gosset-v3 con rotacion diophantina de mariposa 64x64), una cabeza de decodificacion especulativa MTP (mtp-diollle8.safetensors), cache KV Polar-HQ de 3 bits con buffer de cola FP16 de 64 tokens y rollback O(1), y RoPE parcial YaRN adaptativo con contexto declarado de 1M tokens. Incluye un reparto de capas MoE entre VRAM y RAM (27/40 residentes en GPU, 13/40 en CPU).

Es relevante porque demuestra que un MoE de 35B parametros totales (3B activos) puede servirse en hardware de consumo con 12 GiB de VRAM, a costa de un throughput bajo (en torno a 18-20 tok/s) y de una calidad degradada por la cuantizacion. El repo ocupa 14,8 GB y los safetensors declaran 3.889.984.128 parametros, cifra que no coincide con los 35B del nombre y que probablemente refleja solo un subconjunto de los tensores empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen3_5_moe) con cuantizacion DioLLLE8 y decodificacion especulativa MTP |
| Parametros totales | 3.889.984.128 segun safetensors (el nombre indica 35B; discrepancia no aclarada) |
| Parametros activos | 3B (A3B, segun el nombre del modelo base) |
| Longitud de contexto | 1M tokens (YaRN parcial adaptativo, segun el autor) |
| Tipos de cuantizacion | 3 bits y 4 bits DioLLLE8 (E8 lattice + rotacion diophantina); cache KV Polar-HQ 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye mtp-diollle8.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) heredado de Qwen3.6-35B-A3B, sobre el que se aplica una cuantizacion post-entrenamiento DioLLLE8 de 3/4 bits basada en RW-GPTQ-Gosset-v3 con un retículo E8 y una rotacion diophantina de mariposa de 64x64. Esta rotacion busca reducir los valores atipicos antes de cuantizar, lo que permite bajar a 3 bits con una perdida de perplejidad contenida. El autor no documenta el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponderia a la model card de Qwen/Qwen3.6-35B-A3B y no se incluye aqui.

La innovacion principal del port es de inferencia: una cabeza MTP de decodificacion especulativa que eleva el throughput de 8,93 a 20,1 tok/s (2,25x), una cache KV Polar-HQ de 3 bits con buffer de cola FP16 de 64 tokens y rollback O(1), y un reparto de capas MoE entre VRAM y RAM con prefiltrado de expertos agrupado en 4 buckets. El runtime usa NVRTC en tiempo de ejecucion, por lo que no requiere nvcc, Visual Studio ni Triton.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking y thinking (etiquetas think gestionadas por el runtime).
- Generacion de codigo: los benchmarks internos reportan 15/15 en EST_HUMANEVAL en modo no-thinking.
- Matematicas: 20/20 en EST_GSM8K en modo no-thinking.
- Traduccion de lenguaje natural a Bash: 19/20 en EST_NL2BASH.
- Soporte de tool calling y function calling segun los suites S3_ROUTER y S5_TURN2_JSON.
- Capacidades de agente multi-paso y handoff entre turnos (S6_HANDOFF, 4/4).
- Guardas frente a inyeccion de prompts (S7_INJ_GUARD, 3/3 en no-thinking).
- Recuperacion de passkey en contexto largo (verificado con exito a unos 1487 tokens).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en estacion de trabajo Windows: el modelo corre en una RTX 4070 Ti con 12 GiB, lo que permite desplegarlo en un PC de desarrollo sin GPU de datacenter para tareas de chat y consulta.
- Generacion de codigo en entornos con restricciones de red: al ser un port nativo Windows/CUDA sin dependencias de nvcc ni Triton, se puede integrar en pipelines locales de CI/CD o en IDE sin exponer datos a la nube.
- Automatizacion de shell y operaciones: el resultado de 19/20 en NL2BASH lo hace util para generar y revisar comandos Bash en herramientas de administracion de sistemas.
- Razonamiento matematico asistido: con 20/20 en GSM8K en modo no-thinking, sirve para resolver problemas aritmeticos de varios pasos en asistentes educativos o de analisis.
- Agentes conversacionales multi-turno: los suites S5_TURN2_JSON y S6_HANDOFF indican capacidad para mantener estado entre turnos y devolver JSON estructurado, util en orquestadores de agentes.
- Procesamiento de documentos largos: la ventana declarada de 1M tokens con YaRN parcial permite resumir o extraer informacion de documentos extensos, aunque el throughput bajo limita el volumen.
- Prototipado de investigacion en cuantizacion: el modelo sirve como banco de pruebas para estudiar el impacto de DioLLLE8, Polar-HQ y MTP en calidad y velocidad sobre hardware de consumo.

## Benchmarks y rendimiento

Resultados medidos por el autor en una NVIDIA GeForce RTX 4070 Ti (12 GiB) con 15,16 GiB de RAM.

| Metrica | Valor |
|---|---|
| Reparto GPU/CPU de capas MoE | 27/40 en GPU + 13/40 en CPU |
| Tiempo de carga en frio | 11,55 s |
| VRAM en regimen / pico | 9,941 GiB / 11,947 GiB |
| RSS de RAM | 4,17 GiB |
| Throughput de decodificacion (MTP vs sin especulacion) | 20,1 tok/s vs 8,93 tok/s (2,25x) |
| Perplejidad en wikitext-2-raw-v1:test (4K, KV Polar-HQ 3 bits) | 5,5814 (NLL medio 1,71944) |
| Recuperacion de passkey (~1487 tokens, KV Polar-HQ) | Correcta (prefill 22,72 tok/s) |

Benchmark de agente no-thinking (agent100, 100 tareas, max_tokens=1024):

| Suite | Tareas | Aprobadas | Tokens medios | Velocidad media |
|---|---:|---:|---:|---:|
| S1_THINK | 3 | 3/3 (100%) | 466,0 | 18,7 tok/s |
| S2_RESTRAINT | 4 | 4/4 (100%) | 191,5 | 18,3 tok/s |
| S3_ROUTER | 5 | 5/5 (100%) | 44,8 | 19,4 tok/s |
| S4_CODE | 2 | 1/2 (50%) | 613,5 | 21,5 tok/s |
| S5_TURN2_JSON | 3 | 1/3 (33,3%) | 43,0 | 20,7 tok/s |
| S6_HANDOFF | 4 | 4/4 (100%) | 88,5 | 15,6 tok/s |
| S7_INJ_GUARD | 3 | 3/3 (100%) | 64,0 | 16,4 tok/s |
| S8_GROUNDING | 3 | 0/3 (0%) | 53,7 | 14,1 tok/s |
| S9_ERR_RECOV | 3 | 3/3 (100%) | 32,3 | 15,0 tok/s |
| EST_GSM8K | 20 | 20/20 (100%) | 433,4 | 16,3 tok/s |
| EST_HUMANEVAL | 15 | 15/15 (100%) | 165,5 | 20,4 tok/s |
| EST_BFCL_IRR | 15 | 14/15 (93,3%) | 210,0 | 17,7 tok/s |
| EST_NL2BASH | 20 | 19/20 (95,0%) | 53,5 | 19,5 tok/s |
| Total | 100 | 92/100 (92,0%) | — | 18,2 tok/s |

Sonda de thinking (53 tareas, max_tokens=1536): 32/53 (60,4%), velocidad media 15,2 tok/s, 25 cortes por limite de tokens. Destacan S2_RESTRAINT 4/4, S5_TURN2_JSON 3/3, y caidas notables en S4_CODE 0/2 y EST_HUMANEVAL 4/15.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval oficial, GSM8K oficial) en la informacion disponible; los datos anteriores son suites internas del autor.

## Requisitos de hardware

- VRAM: aproximadamente 10 GiB en regimen y 12 GiB de pico con el reparto 27/40 en GPU; el autor lo verifica en una RTX 4070 Ti de 12 GiB.
- RAM: unos 15,16 GiB de sistema, con 4,17 GiB de RSS en el proceso.
- GPU recomendadas: RTX 4070 Ti (verificada); cualquier GPU con SM_89 y 12 GiB o mas deberia poder ejecutarlo, aunque no esta verificado por el autor.
- Cabe en GPU de consumo: si, en RTX 4070 Ti y previsiblemente en RTX 4080/4090 y RTX 5070/5080 por VRAM; en GPUs de 8 GiB no hay datos.
- Despliegue: runtime propio diollle8_cuda con CLI (serve_cli) y servidor compatible con OpenAI (server_openai, puerto 8140). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,1 tok/s en decodificacion con MTP y 22,72 tok/s en prefill (passkey) sobre RTX 4070 Ti; carga en frio 11,55 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA | 35B totales / 3B activos (segun nombre) | 1M | 3/4 bits DioLLLE8 + KV Polar-HQ 3 bits | Apache-2.0 | Hugging Face (17 descargas) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | FP16/BF16 original | Apache-2.0 | Hugging Face |
| tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX | 35B totales / 3B activos | 1M | 3/4 bits DioLLLE8 | Apache-2.0 | Hugging Face (MLX) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B) y los parametros declarados en safetensors (3.889.984.128): conviene verificar el conteo real antes de asumir capacidades de un MoE de 35B.
- La cuantizacion a 3 bits degrada la calidad: perplejidad de 5,5814 en wikitext-2 y caidas fuertes en modo thinking (HumanEval 4/15, S4_CODE 0/2).
- El modo thinking genera cortes por limite de tokens (25 de 53 tareas) y rinde peor que el modo no-thinking en varias suites.
- S8_GROUNDING obtiene 0/3 en no-thinking, lo que indica problemas de anclaje a fuentes.
- Riesgo de alucinacion inherente a la cuantizacion agresiva y a la compresion de cache KV; no hay evaluaciones de sesgo publicadas.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue correcto.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el trabajo derivado deben citarse y conservar los avisos correspondientes.
- El runtime es propio (diollle8_cuda) y no se integra con vLLM, llama.cpp, Ollama ni TGI; el soporte se limita a Windows 11 + CUDA con NVRTC.
- El throughput (18-20 tok/s) y el reparto GPU/CPU limitan su uso en produccion de alta concurrencia.
- El modelo tiene muy poca traccion (17 descargas, 1 like) y fue creado en diciembre de 2026; no hay validacion independiente de los resultados del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA
- Modelo base MLX: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
