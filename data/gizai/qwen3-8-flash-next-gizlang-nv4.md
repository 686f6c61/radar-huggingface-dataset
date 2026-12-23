# gizai/Qwen3.8-Flash-Next-Gizlang-NV4

## Resumen

Qwen3.8-Flash-Next-Gizlang-NV4 es un paquete multimodal de tipo Vok preconvertido por el usuario gizai a partir de Qwen/Qwen3.8-Flash-Next, con pesos derivados de la variante cuantizada nvidia/Qwen3.8-Flash-Next-NVFP4. El modelo base es un MoE de 125B parametros totales con 6B activos, repartidos en 512 expertos por capa, e incluye una tabla de n-gramas hasheada de 51B, un drafter MTP nativo de 4B y una torre de vision. El repo ocupa 103,3 GB (96,2 GiB) y esta pensado para ejecutarse completamente residente en VRAM en una RTX PRO 6000 de 96 GB, o en modo escalonado (tiered) en una RTX 5090 de 32 GB con 128 GB de RAM.

La relevancia de este paquete reside en el formato de pesos: usa el layout de safetensors de Vok (`quant_method: gizstack` en el `config.json` publicado, aunque un `vok convert` nuevo escribe `vok`) con cuantizacion FP4 (E2M1 con escalas de bloque E4M3) en expertos enrutados y lineales, y Q4_0 en los n-gramas hasheados. Esto permite decodificacion especulativa mediante el drafter MTP incluido y despliegue con el runtime `vok >= 0.4.6` (Apache-2.0), que expone endpoints compatibles con OpenAI, con Anthropic y con MCP. No es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto) con MTP y tabla de n-gramas hasheada |
| Parametros totales | 125B en el modelo base (6B activos); incluye 51B de tabla de n-gramas hasheada, 4B de drafter MTP y torre de vision |
| Parametros activos | 6B (MoE con 512 expertos por capa) |
| Longitud de contexto | Hasta 65.536 tokens en configuracion verificada (32.768 en modo tiered con `--context 32768`; 65.536 tambien disponible en RTX 5090) |
| Tipos de cuantizacion | Vok FP4 (E2M1 + escalas de bloque E4M3) en expertos y lineales; Q4_0 en n-gramas hasheados; KV cache Q8 o Q4 segun configuracion; tag adicional "8-bit" en los metadatos del repo |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 (pesos); runtime Vok bajo Apache-2.0 |
| Formato de pesos | Safetensors con layout Vok (`vok`/`gizstack`), mas `visual.safetensors` para la torre de vision |

## Arquitectura y entrenamiento

El modelo base es un MoE de 125B parametros totales con 6B activos y 512 expertos por capa. Ademas del backbone, incorpora una tabla de n-gramas hasheada de 51B parametros (almacenada en Q4_0, 28,80 GB), un drafter MTP (multi-token prediction) nativo de 4B con 1 capa MoE y hyper-connection, y una torre de vision de 898 MB cargada bajo demanda. La decodificacion especulativa se activa con `--draft mtp` en configuracion residente en VRAM y se desactiva con `--drafts 0` en el modo escalonado.

La cuantizacion aplicada por gizai es Vok FP4 sobre los pesos derivados de NVIDIA NVFP4, con escalas de bloque E4M3 en expertos enrutados y capas lineales, y Q4_0 para los n-gramas hasheados. El repo tiene dos ramas, `fp4` (rama `main`, pesos identicos). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multimodal (image-text-to-text) con la torre de vision activada; opcion `--no-vision` para modo solo texto.
- Razonamiento multi-paso y soporte de agentes: el modelo base combina MoE con MTP y el runtime expone `/mcp` para tool calling y flujos de agentes.
- Compatibilidad con APIs OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y Anthropic (`/v1/messages`), lo que permite conectar Claude Code mediante `vok connect claude`.
- Decodificacion especulativa nativa mediante el drafter MTP, con ganancias de throughput verificadas en VokBench.
- Multilingue: ingles, chino, coreano y japones, con soporte adicional multilingue.
- Gestion de VRAM en caliente: `POST /v1/sleep` y `/v1/wake` en Linux CUDA, y `/api/models/unload` en cualquier sistema operativo.
- Endpoint local `/monitor` para observabilidad del servidor.

## Casos de uso

- Atencion al cliente automatizada: con 65.536 tokens de contexto y KV cache Q8 de 1,30M, el modelo puede mantener conversaciones multi-turno largas con historial extenso; en RTX PRO 6000 con 32 slots concurrentes se observan 1.253 tok/s agregados en modo swarm.
- Generacion de codigo en produccion: la compatibilidad con OpenAI y Anthropic permite integrarlo en pipelines de CI/CD y en asistentes tipo Claude Code; en VokBench alcanza 255,2 tok/s en solitario en la carga `1x Code`.
- Agentes autonomos con tool calling: el endpoint `/mcp` y el soporte multi-paso permiten orquestar agentes que invocan herramientas; con 32 agentes concurrentes se miden 356 tok/s agregados y 434 ms de TTFT p50.
- Extraccion estructurada y validacion de JSON: la carga `1x JSON` rinde 247,6 tok/s en solitario y el modelo supera la puerta de correctness de esquema JSON estricto de VokBench.
- Analisis de documentos e imagenes: al ser image-text-to-text con torre de vision, es adecuado para extraer informacion de capturas, formularios o imagenes tecnicas; la recuperacion de aguja en 15K tokens pasa la puerta de correctness de VokBench.
- Despliegue en estacion de trabajo con una sola GPU consumer: en RTX 5090 de 32 GB con 128 GB de RAM y modo tiered se sirven hasta 16 slots con contexto de 32K, util para prototipado y desarrollo local.
- Servicio de inferencia de alto rendimiento en servidor: en RTX PRO 6000 de 96 GB con MTP se alcanzan 1.253 tok/s agregados con 32 peticiones concurrentes y 2.608 tok/s de pico, con consumo de 296-374 W.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos publicados son mediciones de rendimiento de VokBench, todas con `exact_pass=1` en las tres puertas de correctness (aritmetica, esquema JSON estricto y recuperacion de aguja en 15K tokens).

RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7, residente en VRAM + MTP, `--slots 32 --context 65536 --kv 8 --no-vision --draft mtp`):

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | Prefill tok/s | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `1x Code` | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms | 296 W |
| `1x JSON` | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms | 284 W |
| `1x Prose` | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms | 299 W |
| `1x Chat` | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms | 304 W |
| `Prefill 2K` | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms (86 ms en caliente) | 255 W |
| `Prefill 16K` | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms (137 ms en caliente) | 297 W |
| `4x Parallel` | 4 | 102,5 | 409,9 | 462 | — | 99 ms | 365 W |
| `8x Parallel` | 8 | 74,7 | 597,8 | 818 | — | 93 ms | 329 W |
| `16x Parallel` | 16 | 32,6 | 522,1 | 1.238 | — | 123 ms | 327 W |
| `32x Parallel` (warm swarm) | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms | 374 W |
| `32x Agents` | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms | 298 W |

RTX 5090 (32 GB GDDR7 + 108 GB RAM, tiered automatico, `--slots 16 --context 32768 --kv 4 --no-vision --drafts 0`): la model card muestra el encabezado de la tabla pero los valores no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM: 96 GB para ejecucion 100% residente con MTP en una RTX PRO 6000; alternativa de 32 GB de VRAM mas 128 GB de RAM (minimo 96 GB de RAM) en modo tiered con una RTX 5090.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7) como configuracion verificada de referencia; RTX 5090 (32 GB) como opcion consumer verificada en modo tiered.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB con al menos 96-128 GB de RAM del sistema; no cabe en GPUs de 24 GB o menos.
- Opciones de despliegue: exclusivamente el runtime `vok >= 0.4.6` (Apache-2.0), disponible para Linux x86-64 y ARM64, macOS (Apple Silicon e Intel) y Windows x64. No es compatible con `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.
- Latencia y throughput: en RTX PRO 6000, TTFT p50 de 64-138 ms en solitario y 93-434 ms con concurrencia; 229-255 tok/s en solitario y hasta 1.253 tok/s agregados con 32 peticiones. Prefill de 6.753 tok/s en 2K y 8.317 tok/s en 16K.
- Consumo: 255-374 W segun carga en la RTX PRO 6000.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas. La comparativa se limita a caracteristicas estructurales de los pesos base:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gizlang-NV4 (este repo) | 125B totales / 6B activos + 51B n-gramas + 4B MTP | 65.536 | Vok FP4 + Q4_0 n-gramas | NVIDIA Open Model License + Qwen Community License 1.0 | Vok >= 0.4.6 |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / 6B activos | no disponible | pesos originales | Qwen Community License 1.0 | `transformers`, `vLLM`, `SGLang` |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B totales / 6B activos | no disponible | NVFP4 | NVIDIA Open Model License | ecosistema NVIDIA |

## Limitaciones y advertencias

- El formato de pesos Vok (`gizstack`) no es cargable por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; el despliegue queda ligado al runtime `vok >= 0.4.6`.
- La licencia es una combinacion de NVIDIA Open Model License y Qwen Community License 1.0; es necesario revisar ambas antes de cualquier uso comercial.
- El repo tiene 87 descargas y 0 likes en el momento de la consulta, con fecha de creacion 2026-12-13; es un paquete de terceros (usuario gizai) sobre pesos de NVIDIA y Qwen, no una publicacion oficial de los autores del modelo base.
- Los metadatos declaran "8-bit" en los tags mientras la model card describe FP4 para expertos y lineales y Q4_0 para n-gramas; conviene verificar la configuracion real antes de planificar memoria.
- El alcance del recuento de parametros esta sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- En modo tiered sobre RTX 5090 se desactiva el drafter MTP (`--drafts 0`), por lo que se pierde la decodificacion especulativa y el throughput cae frente a la configuracion residente.
- Los idiomas soportados son ingles, chino, coreano y japones; no se declara soporte explicito de castellano.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de calidad en la informacion disponible.
- Las mediciones de VokBench corresponden a configuraciones con `--no-vision`; el rendimiento con la torre de vision activa no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-Gizlang-NV4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Paquete Vok de referencia: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok
- Documentacion del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalacion de Vok: https://vok.sh/install
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Paquetes de Vok: https://vok.sh/packages
- Resultados de VokBench: https://bench.vok.sh/models/qwen3.8-flash-next
- Sitio del autor (GizAI): https://www.giz.ai/ai-video-generator/ y https://www.gizai.com/
