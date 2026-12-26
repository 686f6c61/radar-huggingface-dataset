# JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy

## Resumen

NemoChonk-Nano-95B-A7B-Superalloy es una conversión ("ingot") nativa en Metal 4 / MSL 4.1 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por JMNI-Labs para ejecutarse sobre Apple Silicon, concretamente en un Mac Studio con M5 Ultra y al menos 96 GB de memoria unificada. El modelo base es un Transformer híbrido de tipo MoE con 95.000 millones de parámetros totales y 7.000 millones activos por token, con una ventana de contexto declarada de 1 millón de tokens y arquitectura de tres bloques diferenciados (Gated DeltaProduct, MQA/DSA con atención dispersa y Shortcut Latent MoE).

El paquete "Superalloy" no redistribuye pesos en formato estándar (safetensors o GGUF), sino un ingot con 229 scripts de metal (PSO) precompilados sin compilación JIT en tiempo de ejecución, cuantización empaquetada PQA8 (grupo 64) para los expertos enrutados y W8A8 INT8 por canal para las proyecciones densas, con un total de 51,12 GiB de pesos. Incorpora además decodificación especulativa mediante MTP de profundidad 3, dispatch indirecto de MoE en GPU y estado KV reducido a 15,09 MiB por petición, lo que permite sostener alrededor de 2,93 millones de tokens KV vivos con un límite de memoria de 74 GB.

Es relevante ahora porque propone una vía alternativa de despliegue para modelos de escala 95B-A7B fuera de CUDA: el autor reporta 9.481–10.731 tok/s en prefill frío hasta 128K de contexto y 1.155,6 tok/s agregados con 32 peticiones concurrentes en un M5 Ultra de 96 GB, con paridad del 100 % en pruebas de aguja y de protocolo API. La ficha se basa únicamente en la model card y los metadatos públicos; el recuento de parámetros no está verificado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 bloques Gated DeltaProduct (H=3), 8 bloques NoPE FP8 block-128 Sparse MQA/DSA, 28 bloques Shortcut Latent MoE con 512 expertos enrutados; MTP de profundidad 3 |
| Parametros totales | 95B (95.000 millones, según el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B |
| Longitud de contexto | 1M de tokens declarados; la model card reporta verificación de hasta 128K con 9,56M tok/s de prefill y 2,93M de tokens KV vivos |
| Tipos de cuantizacion | PQA8 empaquetado (grupo 64) en expertos MoE enrutados; W8A8 INT8 por canal en proyecciones densas; Q8_0 en lm_head; MXFP4 en draft_lm_head; BF16 en almacenamiento S_t de GDP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | Ingot Superalloy con 229 PSOs MSL 4.1 precompilados (Metal 4, Apple Silicon); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida poco convencional: 32 bloques de Gated DeltaProduct (GDP) con H=3 como mecanismo de recurrencia, 8 bloques de atención dispersa MQA/DSA sin codificación posicional (NoPE) con cuantización FP8 y bloque de 128, y 28 bloques MoE de tipo Shortcut Latent con 512 expertos enrutados. Sobre esa pila se añade MTP (multi-token prediction) de profundidad 3, usado como borrador para decodificación especulativa. El modelo base declara 95B de parámetros totales y 7B activos.

La model card no documenta los datos de entrenamiento: no se indica número de tokens, composición del dataset ni si se utilizó RLHF, DPO o SFT posterior. Las innovaciones descritas corresponden fundamentalmente a la implementación Superalloy: empaquetado bit-exacto PQA8 con cero ULP (W_sz = (z2 << 4) | (s2 - 1)) para los 1,46M de entradas de escala de MoE, proyecciones densas INT8 por canal compartidas entre prefill y decode, despacho indirecto de MoE en GPU sin threadgroups vacíos, GDP con almacenamiento BF16 del estado S_t y recurrencia en FP32, y conducción en dos etapas de Metal 4 con dos operaciones en vuelo simultáneamente (inflight == 2).

## Capacidades

- Generación de texto en streaming con decodificación especulativa mediante MTP (profundidad 3) y modo no especulativo mediante `--mtp-draft-tokens 0`.
- Ventana de contexto de hasta 1 millón de tokens declarados, con verificación de aguja (needles) del 512 a 128K con 16/16 aciertos y pruebas a ~135K con 4/4.
- Servidor compatible con APIs de OpenAI (Chat y Completions), Anthropic Messages y Responses API, con 19/19 pruebas de protocolo superadas.
- Llamadas a herramientas (tool calls), salida restringida con `json_schema`, secuencias de parada, determinismo por semilla y cancelación con recuperación de KV.
- Concurrencia de hasta 32 peticiones simultáneas con modo agregado sostenido (1.155,6 tok/s agregados, 36,3 tok/s por petición).
- Flujos de agente de varios pasos habilitados por la combinación de tool calling, contexto largo y concurrencia.
- Capacidades multilingües y multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios o documentación extensa: con 1M de tokens de contexto declarados y prefill frío de 9.562 tok/s a 128K, el modelo puede ingerir varios ficheros de código o un corpus documental completo en una sola petición y responder sobre él.
- Servicio de chat multi-turno de alta concurrencia: con 32 peticiones simultáneas y 1.155,6 tok/s agregados, es adecuado para atender a decenas de usuarios en un único Mac Studio M5 Ultra sin clúster GPU.
- Agentes con tool calling y salidas JSON restringidas: el soporte de `json_schema`, tool calls y API estilo OpenAI permite integrarlo como backend de agentes que encadenan llamadas a funciones sobre datos estructurados.
- Razonamiento sobre trazas o registros largos: las pruebas de aguja a ~135K (estonia) y el test needle-checksum con 100 % de acierto lo orientan a tareas de recuperación de detalle en contextos muy largos.
- Generación asistida de código en el puesto de trabajo de desarrollo: 119–180 tok/s por petición en modo single-user (C=1) resulta utilizable para autocompletado y refactorización interactiva en local.
- Prototipado local sobre Apple Silicon sin infraestructura CUDA: el paquete precompilado con 229 PSO y 9 s de arranque permite levantar un servidor de inferencia en macOS 27.x sin compilación adicional.
- Evaluación comparativa de cuantización: los pesos empaquetados PQA8/INT8 y un estado KV de 15,09 MiB por petición facilitan experimentos de recuperación de memoria y calidad (0-ULP) en condiciones reproducibles.

## Benchmarks y rendimiento

Datos divulgados por el autor en un Mac Studio M5 Ultra (80 núcleos GPU, límite de memoria 74 GB, crecimiento de swap 0,00 MB):

| Contexto | Prefill frio | TTFT | Decode en contexto profundo (C=1, MTP-3) |
|---|---:|---:|---:|
| 4K | 9.481 tok/s | 433,1 ms | — |
| 8K | 10.439 tok/s | 786,0 ms | 175,8–188,7 tok/s |
| 16K | 10.731 tok/s | 1,53 s | — |
| 32K | 10.552 tok/s | 3,11 s | 180,1 tok/s |
| 64K | 10.249 tok/s | 6,39 s | 174,0 tok/s |
| 128K | 9.562 tok/s | 13,71 s | 160,2 tok/s |

| Concurrencia | Throughput agregado | Por peticion | ITL mediano (p50) |
|---|---:|---:|---:|
| C=1 (sin especulativo) | 119,3–122,1 tok/s | 119–122 tok/s | 8,2–8,4 ms |
| C=1 (MTP-3 adaptativo) | 171–180,2 tok/s | 171–180 tok/s | 13,7 ms |
| C=2 (spec_b2_d3) | 283,3 tok/s | 142,9 tok/s | 16,3 ms |
| C=4 (spec_b4_d3) | 419,6–429,6 tok/s | 110–113 tok/s | 20,9 ms |
| C=8 (spec_b8_d2/d3) | 615,7 tok/s | 78,8–82,1 tok/s | 25,0 ms |
| C=16 (decode_b16) | 807,8 tok/s | 50,8 tok/s | 19,0 ms |
| C=32 (decode_b32) | 1.155,6 tok/s | 36,3 tok/s | 26,4 ms |
| C=32 mixto (96 eventos) | 402,5 tok/s | 96/96 ok | p95 211,6 ms |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos indicadores de calidad son pruebas internas del autor: 16/16 en agujas de 512 a 128K, 4/4 en needle-checksum (α = 3,02) y 4/4 en estonia a ~135K (α = 2,83).

## Requisitos de hardware

- Memoria: 51,12 GiB de pesos totales; el autor indica un mínimo de 96 GB de memoria unificada y recomienda elevar `iogpu.wired_limit_mb=90112` (88 GiB) y operar con `--memory-limit 74G`.
- GPU recomendadas: Apple Silicon M5 Ultra con Apple10 NAX y macOS 27.x. No hay soporte declarado para CUDA ni otras GPU, ni para Apple Silicon de gama inferior.
- Cabe en GPU consumer: solo en configuraciones Apple con al menos 96 GB de memoria unificada (Mac Studio M5 Ultra). No hay datos para RTX 4090, A100 u H100.
- Despliegue: exclusivamente mediante el runtime Superalloy (`superalloy run`), con ingot firmado y fichero `publisher.json`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Estado KV: 15,09 MiB por petición con GDP dividido; ~2,93M de tokens KV vivos a C=32 con 74G, y ~3,01M con `--max-concurrency 16`.
- Latencia y arranque: 9 s de arranque de 229 PSO; TTFT de 433 ms a 4K y 13,71 s a 128K; ITL mediano entre 8,2 ms (C=1 sin especulativo) y 26,4 ms (C=32).
- Otros ajustes: `ulimit -n 8192` recomendado para ingots de directorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy | 95B totales / 7B activos | 1M declarados | mistral-5-ecosystem-open-weight-license | Ingot Metal 4, solo Apple Silicon | 51,12 GiB, 229 PSO, benchmarks solo en M5 Ultra |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos | No disponible | No disponible | Repositorio de referencia | Runtime y formatos no disponibles en la información |
| Alternativas de ~95B-A7B en GPU CUDA | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos comparativos |

No se dispone de información sobre modelos equivalentes en la documentación proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Dependencia total de Apple Silicon M5 Ultra con macOS 27.x y al menos 96 GB de memoria unificada; no hay soporte declarado para CUDA ni para Apple Silicon inferior.
- El modelo se distribuye como ingot Metal 4 con archivos PSO precompilados y verificación por `publisher.json`; el uso fuera del runtime Superalloy no está documentado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de validación independiente de las cifras del autor.
- El recuento de parámetros (95B/7B) no está verificado en el repositorio y procede del nombre del modelo.
- Licencia `mistral-5-ecosystem-open-weight-license` con etiqueta `license: other`: las restricciones concretas de uso comercial no se detallan en la información disponible; deben revisarse en `LICENSE.md`.
- Idiomas soportados no disponibles: que un modelo funcione en castellano u otros idiomas no está garantizado por la documentación.
- Los benchmarks presentados no incluyen suites académicas (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de referencia; solo prueban throughput, latencia y aciertos en pruebas de aguja y de protocolo.
- Riesgo de alucinación inherente a modelos generativos de esta escala: no hay evaluación publicada de fidelidad factual.
- El límite de memoria de 74 GB en un equipo de 96 GB deja 8 GB para el sistema operativo; subir concurrencia o contexto por encima de lo documentado puede provocar presión de memoria y swap.
- Las etiquetas de think no aparecen documentadas en la información disponible; no se garantiza modo de razonamiento explícito.
- La cuantización PQA8/INT8 reduce precisión respecto a BF16: aunque el autor afirma 0-ULP en el empaquetado y 100 % de paridad en pruebas de aguja, no hay estudio publicado de degradación de calidad frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Superalloy: https://github.com/nero-/superalloy
- Licencia: LICENSE.md en el repositorio del modelo
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
