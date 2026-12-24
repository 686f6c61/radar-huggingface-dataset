# gizai/Qwen3.8-Flash-Next-gizstack

## Resumen

Qwen3.8-Flash-Next-gizstack es un paquete multimodal preconvertido del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario gizai bajo el formato de pesos Vok (quant_method gizstack) y derivado de la version cuantizada NVFP4 de NVIDIA (nvidia/Qwen3.8-Flash-Next-NVFP4). Se trata de un modelo MoE de 125 000 millones de parametros totales con 6 000 millones activos por token, repartidos en 512 expertos por capa, al que se suman una tabla de n-gramas hasheados de 51 000 millones de parametros, un drafter MTP nativo de 4 000 millones y una torre de vision.

El modelo resuelve el despliegue de inferencia multimodal de gran escala en hardware acotado: puede ejecutarse integramente en VRAM en una unica GPU RTX PRO 6000 de 96 GB con decodificacion especulativa MTP activa (hasta 255 tok/s en solitario segun el autor), o en modo estratificado en una RTX 5090 de 32 GB con 128 GB de RAM del sistema. Su relevancia actual radica en que combina vision-lenguaje, MoE de activacion dispersa, cuantizacion FP4 (E2M1 con escalas de bloque E4M3) y endpoints compatibles con OpenAI, Anthropic y MCP, todo empaquetado en un unico repositorio de 103,3 GB.

Es importante senalar que no es un modelo cargable con transformers, vLLM, SGLang ni llama.cpp: requiere el runtime vok (version >= 0.4.6, Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (vision-language), 512 expertos por capa, con drafter MTP nativo (1 capa MoE + hyper-connection) y tabla de n-gramas hasheados |
| Parametros totales | 125 000 millones (125B) en el modelo base; adicionalmente 51B en la tabla de n-gramas hasheados, 4B en el drafter MTP y torre de vision aparte |
| Parametros activos | 6 000 millones (6B) por token |
| Longitud de contexto | Hasta 65 536 tokens configurada en los ejemplos de despliegue (32 768 en modo estratificado 32 GB) |
| Tipos de cuantizacion | Vok FP4 (E2M1 con escalas de bloque E4M3) en expertos y capas lineales enrutadas; Q4_0 para los n-gramas hasheados; KV cache en Q8 o Q4 segun configuracion |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko), japones (ja) y multilingue |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 para los pesos; runtime vok bajo Apache-2.0 |
| Formato de pesos | Safetensors con layout Vok (rama `fp4`, equivalente a `main`); ficheros separados `visual.safetensors` para vision; no compatible con transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 512 expertos por capa y 6 000 millones de parametros activos sobre un total de 125 000 millones, disenado para activacion dispersa de alta granularidad. Sobre esa base se anaden tres componentes diferenciados: una tabla de n-gramas hasheados de 51 000 millones de parametros (cuantizada a Q4_0 y mapeada para acceso desde GPU), un drafter MTP (multi-token prediction) nativo de 4 000 millones de parametros que consta de una capa MoE con hyper-connection y se emplea para decodificacion especulativa, y una torre de vision que habilita el procesamiento de imagen y texto de forma conjunta.

La cuantizacion procede de la version NVFP4 de NVIDIA, reconvertida al layout Vok con cuantizacion FP4 E2M1 y escalas de bloque E4M3 en expertos y lineales enrutadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, ya que la documentacion disponible corresponde solo al paquete convertido y no al modelo base.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text), con torre de vision cargada bajo demanda y opcion `--no-vision` para uso solo textual.
- Decodificacion especulativa mediante drafter MTP nativo (`--draft mtp` en modo residente en 96 GB; `--drafts 0` en modo estratificado).
- Soporte multilingue en ingles, chino, coreano y japones.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`).
- Compatibilidad con la API nativa de Anthropic (`/v1/messages`), con integracion para Claude Code mediante `vok connect claude`.
- Soporte MCP (`/mcp`) para integracion con herramientas y agentes.
- Gestion de memoria en tiempo de ejecucion: liberacion y reactivacion de VRAM (`POST /v1/sleep` y `/v1/wake` en Linux CUDA; `/api/models/unload` en cualquier sistema).
- Endpoint local `/monitor` para supervision del servicio.
- Modo por turnos con slots configurables (hasta 32 slots en 96 GB, 16 en 32 GB estratificado).

## Casos de uso

- Atencion al cliente automatizada: con 65 536 tokens de contexto y 32 slots concurrentes, el modelo puede mantener conversaciones multi-turno largas con historial extenso y atender a decenas de usuarios en paralelo en una sola GPU.
- Asistentes de codigo integrados en IDE: la compatibilidad con la API de Anthropic y el comando `vok connect claude` permiten enchufarlo directamente a Claude Code; sus 255 tok/s en carga de codigo reducen la latencia percibida en autocompletado y refactorizacion.
- Analisis de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas y documentos escaneados, con el resultado integrado en un pipeline de texto.
- Agentes autonomos con herramientas: el soporte MCP y los endpoints compatibles permiten orquestar flujos multi-paso donde el modelo invoca herramientas externas y razona sobre las respuestas.
- Procesamiento por lotes de alto rendimiento: en modo 32x paralelo el autor reporta 1 253 tok/s agregados (2 608 tok/s de pico), adecuado para clasificacion, resumen o extraccion a gran escala.
- Despliegue en estacion de trabajo con GPU de consumo: el modo estratificado en RTX 5090 de 32 GB con 128 GB de RAM habilita entornos de desarrollo o prototipado sin necesidad de GPU de centro de datos.
- Servicio multi-tenant con liberacion de memoria: los endpoints `/v1/sleep` y `/v1/wake` permiten compartir una GPU entre varios modelos descargando y recargando pesos bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de rendimiento del runtime en VokBench, todas superando las tres puertas de correccion dinamica (`exact_pass=1`: aritmetica, JSON estricto y recuperacion de aguja a 15K tokens).

**1x RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7, residente en VRAM + MTP)**

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | Prefill tok/s | TTFT (p50) | Potencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1x Code | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms | 296 W |
| 1x JSON | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms | 284 W |
| 1x Prose | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms | 299 W |
| 1x Chat | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms | 304 W |
| Prefill 2K | 1 | 163,6 | 163,6 | 163,6 | 6 753 | 408 ms (86 ms en caliente) | 255 W |
| Prefill 16K | 1 | 141,6 | 141,6 | 141,6 | 8 317 | 2 692 ms (137 ms en caliente) | 297 W |
| 4x Parallel | 4 | 102,5 | 409,9 | 462 | — | 99 ms | 365 W |
| 8x Parallel | 8 | 74,7 | 597,8 | 818 | — | 93 ms | 329 W |
| 16x Parallel | 16 | 32,6 | 522,1 | 1 238 | — | 123 ms | 327 W |
| 32x Parallel (warm swarm) | 32 | 39,2 | 1 253 | 2 608 | — | 208 ms | 374 W |
| 32x Agents | 32 | 11,1 | 356,0 | 1 852 | — | 434 ms | 298 W |

Los datos de la prueba en RTX 5090 estratificada figuran truncados en la informacion disponible, por lo que no se reproducen cifras de esa configuracion.

## Requisitos de hardware

- VRAM estimada: 96 GB para ejecucion 100 % residente con MTP; 32 GB de VRAM mas 128 GB de RAM del sistema (minimo 96 GB) para el modo estratificado automatico.
- GPU recomendada: RTX PRO 6000 Blackwell Server Edition de 96 GB (configuracion verificada por el autor).
- GPU de consumo compatible: RTX 5090 de 32 GB en modo estratificado, con 128 GB de RAM del sistema; el autor valida tambien contexto de 65 536 tokens en esa misma tarjeta.
- Reparto de pesos descargados (103,3 GB / 96,2 GiB): 72,09 GB de modelo, 28,80 GB de n-gramas Q4_0, 1,51 GB de MTP y 898 MB de vision.
- Opciones de despliegue: exclusivamente el runtime vok (>= 0.4.6, Apache-2.0), disponible para Linux x86-64 y ARM64, macOS Apple Silicon e Intel, y Windows x64. No es cargable en vLLM, SGLang, llama.cpp ni transformers.
- Comandos de arranque verificados: `vok serve vok-sh/Qwen3.8-Flash-Next-Vok --slots 32 --context 65536 --kv 8 --no-vision --draft mtp` en 96 GB; `--slots 16 --context 32768 --kv 4 --no-vision --drafts 0` en 32 GB estratificado.
- Latencia y throughput: segun los datos de VokBench, TTFT p50 entre 64 y 138 ms en solitario y throughput de 229,6 a 255,2 tok/s segun carga; hasta 1 253 tok/s agregados con 32 peticiones paralelas.
- Instalacion del runtime: `curl -fsSL https://vok.sh/install | sh -s -- --profile ai` en Linux y macOS; en Windows PowerShell con `$env:VOK_INSTALL_PROFILE='ai'; irm https://vok.sh/install.ps1 | iex`. Descarga previa con `vok pull` y chat interactivo con `vok chat`.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gizai/Qwen3.8-Flash-Next-gizstack | 125B / 6B (+51B n-gramas, +4B MTP) | 65 536 | Safetensors Vok FP4, solo runtime vok | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face, 93 descargas |
| Qwen/Qwen3.8-Flash-Next | 125B / 6B | no disponible | Safetensors, ecosistema estandar | Qwen Community License 1.0 | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B / 6B | no disponible | NVFP4, orientado a NVIDIA TensorRT-LLM | NVIDIA Open Model License | Hugging Face |

Los tres modelos comparten base (el paquete de gizai es una conversion del NVFP4 de NVIDIA, que a su vez deriva del modelo de Qwen). La diferencia practica esta en el runtime y el formato: el original de Qwen y la version NVFP4 son utilizables con pilas estandar, mientras que este paquete exige vok y anade el drafter MTP, la tabla de n-gramas y la gestion de slots y de memoria por peticiones. No se dispone de datos de rendimiento de los otros dos modelos en la informacion proporcionada, por lo que no se puede comparar su calidad ni su throughput.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos no son cargables por transformers, vLLM, SGLang ni llama.cpp; cualquier integracion debe pasar por el runtime vok, lo que limita el ecosistema de herramientas disponibles.
- Licencia: los pesos estan bajo NVIDIA Open Model License mas Qwen Community License 1.0; hay que revisar ambas condiciones antes de un uso comercial, en especial las clausulas de la licencia comunitaria de Qwen.
- Contexto maximo: los ejemplos verificados llegan a 65 536 tokens; no se documenta una ventana superior.
- Idiomas: solo se declaran ingles, chino, coreano y japones; el rendimiento en castellano no esta documentado y debe validarse empiricamente.
- Alucinacion y sesgos: no hay informacion sobre evaluaciones de sesgo, seguridad o tasas de alucinacion del modelo base ni del paquete convertido.
- Requisito de version: se exige `vok >= 0.4.6`; versiones anteriores pueden no interpretar correctamente el layout de pesos ni los n-gramas.
- Modo estratificado: con 32 GB de VRAM y 128 GB de RAM la inferencia depende del ancho de banda de memoria del sistema; el propio autor desactiva el drafter MTP en esa configuracion (`--drafts 0`) por razones de presupuesto de memoria.
- Procedencia: el repositorio es una conversion de terceros (usuario gizai) y no una publicacion oficial de Qwen ni de NVIDIA; conviene mantener registro de los hashes y la licencia al distribuir derivados.
- Metadatos: la ficha de Hugging Face declara un recuento de parametros sin verificar, por lo que las cifras de tamano deben tomarse de la model card y del tamano del repositorio (103,3 GB), no del campo de parametros de la plataforma.
- Los nombres de modelo en los comandos del autor (`vok-sh/Qwen3.8-Flash-Next-Vok`) difieren del ID del repositorio (`gizai/Qwen3.8-Flash-Next-gizstack`); debe ajustarse el argumento al identificador correcto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-gizstack
- Rama `fp4` (identica a `main`): https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok/tree/fp4
- Modelo base (NVFP4): https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalador de vok: https://vok.sh/install
- Repositorio del runtime vok: https://github.com/vok-sh/vok/releases/latest
- Paquetes de vok: https://vok.sh/packages
- Resultados VokBench: https://bench.vok.sh/models/qwen3.8-flash-next
