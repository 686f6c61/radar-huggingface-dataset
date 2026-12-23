# gizai/Qwen3.8-Flash-Next-GizStack

## Resumen

Qwen3.8-Flash-Next-GizStack es un paquete multimodal preconvertido del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario gizai en formato Vok (etiqueta `quant_method: gizstack` en el config.json publicado). Se trata de un modelo de mezcla de expertos (MoE) con 125.000 millones de parametros totales y 6.000 millones activos, repartidos en 512 expertos por capa, acompanado de una tabla de n-gramas con hash de 51.000 millones de parametros, un drafter MTP nativo de 4.000 millones y una torre de vision. El paquete deriva de la version cuantizada en NVFP4 de NVIDIA (nvidia/Qwen3.8-Flash-Next-NVFP4).

El modelo resuelve el problema de servir un MoE multimodal de gran tamano en hardware de gama alta pero no de centro de datos: segun la model card, funciona al 100 % residente en VRAM en una unica RTX PRO 6000 de 96 GB con decodificacion especulativa MTP, o en modo escalonado (tiered) en una RTX 5090 de 32 GB mas 128 GB de RAM del sistema. Es relevante ahora porque combina cuantizacion FP4 de expertos enrutados, n-gramas cuantizados Q4_0 y decodificacion especulativa nativa en un unico paquete de 103,3 GB, con endpoints compatibles con OpenAI, Anthropic y MCP.

Hay que destacar que este repositorio no es directamente cargable por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`: requiere el runtime Vok (version >= 0.4.6, licencia Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con torre de vision; 512 expertos por capa; drafter MTP nativo de 1 capa MoE con hyper-connection |
| Parametros totales | 125.000 millones (125B) en el modelo base; el paquete incluye ademas 51.000 millones de parametros en tabla de n-gramas con hash y 4.000 millones en drafter MTP |
| Parametros activos | 6.000 millones (6B) |
| Longitud de contexto | 65.536 tokens en configuracion residente (96 GB); 32.768 o 65.536 en configuracion escalonada (32 GB + RAM) |
| Tipos de cuantizacion | Vok FP4 (E2M1 con escalas de bloque E4M3) en expertos enrutados y lineales; Q4_0 en n-gramas con hash; KV cache Q8 o Q4 configurable |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | Pesos: NVIDIA Open Model License + Qwen Community License 1.0; runtime Vok: Apache-2.0 |
| Formato de pesos | Safetensors con layout Vok (`quant_method: gizstack`; `vok convert` escribe `vok`); rama `fp4` (main) |

Datos adicionales del paquete: tamano de descarga de 103,3 GB (96,2 GiB), desglosado en 72,09 GB de modelo, 28,80 GB de n-gramas Q4_0, 1,51 GB de MTP y 898 MB de vision. Tamano del repo en Hugging Face: 103,3 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de gran escala: 125B parametros totales con solo 6B activos por token, distribuidos en 512 expertos por capa. Sobre el modelo base se anaden tres componentes: una tabla de n-gramas con hash de 51B parametros (cuantizada a Q4_0) que actua como memoria de recuperacion de secuencias, un drafter MTP (multi-token prediction) nativo de 4B con una capa MoE y hyper-connection para decodificacion especulativa, y una torre de vision cargada bajo demanda desde `visual.safetensors`.

La innovacion tecnica principal del paquete es la cuantizacion combinada: los expertos enrutados y las capas lineales usan FP4 con escalas de bloque E4M3, mientras que la tabla de n-gramas usa Q4_0. Esto permite que el modelo completo quepa en una GPU de 96 GB o se reparta entre VRAM y RAM del host de forma automatica. El drafter MTP aporta decodificacion especulativa sin modelo auxiliar externo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`); la torre de vision se puede desactivar con `--no-vision` para modo solo texto.
- Decodificacion especulativa nativa mediante drafter MTP (`--draft mtp` en configuracion residente; `--drafts 0` en escalonada).
- Soporte de agentes y razonamiento multi-paso: la model card reporta pruebas con 32 agentes en paralelo.
- Compatibilidad de API con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), Anthropic nativo (`/v1/messages`, con conexion a Claude Code via `vok connect claude`) y MCP (`/mcp`).
- Capacidades multilingues en ingles, chino, coreano, japones y otros idiomas.
- Gestion de VRAM en caliente: `/v1/sleep` y `/v1/wake` en Linux CUDA, `/api/models/unload` en cualquier sistema operativo.
- Endpoint local de monitorizacion (`/monitor`) y pool de KV cache configurable (Q8 o Q4).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto en configuracion residente, con TTFT p50 de 64 ms en carga de chat y 229,6 tok/s en modo individual, adecuado para interaccion en tiempo real con muchos usuarios concurrentes (hasta 32 slots).
- Generacion de codigo en produccion: los endpoints compatibles con OpenAI y Anthropic permiten integrarlo en pipelines de CI/CD y asistentes de codigo existentes; la model card reporta 255,2 tok/s en carga de codigo y 247,6 tok/s en salida JSON estricta.
- Agentes autonomos multi-paso: con soporte MCP y hasta 32 agentes en paralelo (356 tok/s agregados, TTFT p50 de 434 ms en la prueba de 32 agentes), es apto para orquestacion de herramientas y flujos de razonamiento encadenado.
- Analisis de documentos e imagenes: la pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas; la prueba de recuperacion de aguja en 15.000 tokens valida el manejo de contexto largo.
- Despliegue en estacion de trabajo con una sola GPU de consumo: en una RTX 5090 de 32 GB con 128 GB de RAM, el modo escalonado automatico permite servir el modelo sin infraestructura de centro de datos.
- Servicio de inferencia de alto rendimiento en un solo nodo: en una RTX PRO 6000 de 96 GB se alcanzan 1.253 tok/s agregados con 32 peticiones en paralelo (pico de 2.608 tok/s) y 8.317 tok/s de prefill en contexto de 16K.
- Integracion con Claude Code y herramientas compatibles con Anthropic: el endpoint nativo `/v1/messages` permite sustituir el backend de asistentes de programacion sin cambiar el cliente.

## Benchmarks y rendimiento

Los datos publicados en la model card son de rendimiento de inferencia (VokBench), no de benchmarks academicos como MMLU o HumanEval. Todos los runs superaron las tres puertas de correccion dinamica de VokBench (aritmetica, esquema JSON estricto y recuperacion de aguja en 15K tokens).

Rendimiento en 1x RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7, residente en VRAM + MTP, contexto 65.536, KV Q8):

| Carga de trabajo | Concurrencia | tok/s individual | tok/s agregados | Pico tok/s | Prefill tok/s | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Code | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms | 296 W |
| JSON | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms | 284 W |
| Prose | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms | 299 W |
| Chat | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms | 304 W |
| Prefill 2K | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms (86 ms en caliente) | 255 W |
| Prefill 16K | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms (137 ms en caliente) | 297 W |
| Paralelo 4x | 4 | 102,5 | 409,9 | 462 | — | 99 ms | 365 W |
| Paralelo 8x | 8 | 74,7 | 597,8 | 818 | — | 93 ms | 329 W |
| Paralelo 16x | 16 | 32,6 | 522,1 | 1.238 | — | 123 ms | 327 W |
| Paralelo 32x (warm swarm) | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms | 374 W |
| 32x Agents | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms | 298 W |

Los datos de la RTX 5090 (32 GB + 108 GB RAM, modo escalonado, contexto 32.768, KV Q4) aparecen truncados en la informacion proporcionada; no se dispone de la tabla completa. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 96 GB para ejecucion 100 % residente con MTP; alternativa escalonada con 32 GB de VRAM y 128 GB de RAM del sistema (minimo 96 GB de RAM, escalonado automatico).
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition de 96 GB GDDR7 (configuracion verificada residente); RTX 5090 de 32 GB GDDR7 (configuracion verificada escalonada). No hay datos de soporte en A100, H100 ni otras GPU en la informacion proporcionada.
- GPU de consumo: si, cabe en una RTX 5090 de 32 GB en modo escalonado con RAM del host; no cabe en GPU de consumo con menos de 32 GB.
- Opciones de despliegue: exclusivamente runtime Vok >= 0.4.6 (Apache-2.0); no es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`. Instalacion via script oficial (Linux x86-64/ARM64, macOS Apple Silicon/Intel, Windows x64), con comandos `vok serve`, `vok pull` y `vok chat`.
- Latencia y throughput: en RTX PRO 6000 residente, TTFT p50 de 64-138 ms en modo individual y 229,6-255,2 tok/s segun carga; 1.253 tok/s agregados con 32 peticiones en paralelo; prefill de 6.753-8.317 tok/s. Consumo de 255-374 W segun carga.
- Tamano de descarga: 103,3 GB (72,09 GB modelo + 28,80 GB n-gramas Q4_0 + 1,51 GB MTP + 898 MB vision).

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. La model card solo referencia los modelos de los que deriva este paquete:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-Flash-Next | Modelo base | 125B totales / 6B activos (MoE) | no disponible | Qwen Community License 1.0 | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | Base cuantizado del que deriva el paquete | 125B totales / 6B activos (MoE) | no disponible | NVIDIA Open Model License | Hugging Face |
| gizai/Qwen3.8-Flash-Next-GizStack | Este paquete (Vok FP4 + Q4_0 n-gramas + MTP) | 125B totales / 6B activos + 51B n-gramas + 4B MTP | 65.536 (residente) | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face (87 descargas, 0 likes) |

No hay datos de benchmarks ni de modelos alternativos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato Vok (`quant_method: gizstack`) no es cargable por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; obliga a usar el runtime Vok >= 0.4.6, lo que limita la portabilidad frente a otros ecosistemas de inferencia.
- Licencia dual y restrictiva: los pesos estan sujetos a la NVIDIA Open Model License y a la Qwen Community License 1.0; es necesario revisar ambas antes de cualquier uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM; los datos de hardware provienen de la model card del autor.
- El paquete tiene un tamano de descarga de 103,3 GB, lo que exige almacenamiento y ancho de banda considerables; el modo escalonado necesita al menos 96 GB de RAM del host.
- La decodificacion especulativa MTP solo esta disponible en la configuracion residente de 96 GB (`--draft mtp`); en la configuracion escalonada de 32 GB se desactiva (`--drafts 0`).
- La torre de vision se carga bajo demanda y las pruebas de rendimiento publicadas se ejecutaron con `--no-vision`, por lo que el rendimiento en modo multimodal no esta cuantificado en la informacion disponible.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones academicas del modelo base en la informacion proporcionada.
- El numero de descargas (87) y likes (0) indica un modelo recien publicado (creado en diciembre de 2026) con poca validacion de la comunidad; conviene evaluar su calidad antes de llevarlo a produccion.
- El endpoint de liberacion de VRAM (`/v1/sleep`, `/v1/wake`) solo funciona en Linux CUDA; en otros sistemas operativos depende de `/api/models/unload`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-GizStack
- Rama fp4 (main): https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok/tree/fp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base cuantizado NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Documentacion del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalacion de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- VokBench del modelo: https://bench.vok.sh/models/qwen3.8-flash-next
- Resultados de busqueda web (no relacionados tecnicamente con el modelo): https://www.giz.ai/ai-video-generator/ y https://www.gizai.com/
