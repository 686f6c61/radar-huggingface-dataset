# ktquant/nemotron-3.5-embed-8b-ktq

## Resumen

Nemotron 3.5 Embed 8B (KTQ-v1) es la version cuantizada en formato `.rad` del modelo de embeddings nvidia/Nemotron-3.5-Embed-8B-BF16, publicada por KTQuant. No es un modelo base nuevo, sino una reedicion de pesos optimizada para el runtime Radiance 2.13.0+ mediante el plugin radiance-ktq (r0.7.9+) y el esquema de cuantizacion propietario KTQ-v1 (Knapsack Trellis Quant). El objetivo es reducir drasticamente la huella de memoria del modelo original (15,61 GiB en BF16) sin degradar de forma apreciable la calidad de recuperacion, permitiendo ejecutarlo en GPU de consumo y RDNA4 (AMD Radeon AI PRO R9700, `gfx1201`).

El modelo cubre tanto embeddings de texto como embeddings de imagen (pipeline `visual-document-retrieval`), con una torre de vision Pixtral de 24 capas que se mantiene integra en BF16 en las tres variantes publicadas. Se distribuye en tres niveles con asignacion de 0,125 bits por capa: `m650` (7,42 GiB, similitud coseno 0,999600 frente a BF16), `m588` (6,88 GiB, 0,999235) y `m488` (6,02 GiB, 0,997228), todos con un 100,0 % de coincidencia Top-1 en recuperacion. Es relevante ahora porque permite co-residir este modelo junto a otros modelos de 8B (Rerank 8B, Decision 8B) en una sola tarjeta, algo inviable con el BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de vision Pixtral de 24 capas (modelo de embeddings multimodal) |
| Parametros totales | 8B (segun el nombre del modelo; la model card no desglosa el conteo) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 32.768 tokens (configuracion recomendada `max-model-len: 32768`; verificado con YaRN a 24K) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant), codebooks trellis hibridos `cub` + `mad`, asignacion de 0,125 bits por capa; tres niveles: `m650`, `m588`, `m488` |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | `.rad` (formato nativo de Radiance); repo de 21,8 GB en total |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un modelo de embeddings bifuncional (texto + imagen) construido sobre un transformer de 8B parametros con una torre de vision Pixtral de 24 capas, heredada del modelo base nvidia/Nemotron-3.5-Embed-8B-BF16. En las tres variantes KTQ-v1, los embeddings de tokens (`embed_tokens`), las capas de normalizacion y la torre de vision completa se conservan en BF16, de modo que la cuantizacion se aplica unicamente a los pesos del transformer principal mediante codebooks trellis hibridos `cub` + `mad` con asignacion de 0,125 bits por capa.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base. La innovacion destacable del modelo publicado es la propia cuantizacion KTQ-v1 junto con la aceleracion `RADIANCE_KTQ_PREFILL=i8g128` del runtime Radiance, que sustenta las tasas de prefill reportadas y el soporte de contexto largo con YaRN (verificado a 24K sin errores en tiempo de ejecucion).

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion.
- Generacion de embeddings de imagen mediante la torre de vision Pixtral de 24 capas, manteniendo coherencia multimodal.
- Recuperacion de documentos visuales (pipeline `visual-document-retrieval`), es decir, consultas textuales frente a documentos con contenido visual.
- Soporte de contexto largo de hasta 32.768 tokens, con validacion a 24K mediante YaRN.
- Fidelidad de recuperacion practicamente identica al BF16: 100,0 % de coincidencia Top-1 y similitud coseno entre 0,997228 y 0,999600 segun nivel de cuantizacion.
- No se mencionan capacidades de tool calling, function calling, razonamiento agente ni modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Busqueda semantica en corpus de texto: usar las variantes como modelo de embeddings de recovery, con hasta 32K tokens de contexto por fragmento, para indexar documentos extensos y recuperar pasajes por similitud coseno.
- Recuperacion de documentos visuales: gracias a la torre Pixtral, permite buscar PDFs escaneados, capturas o tabletas por consulta textual, un caso tipico de `visual-document-retrieval`.
- Sistemas RAG en produccion: el formato `.rad` de 6-7 GiB permite desplegar el embedder en un servidor con una sola GPU de 24-32 GB junto a un modelo de generacion, reduciendo costes de infraestructura.
- Recuperacion multimodal en catalogos: indexar imagenes de producto (capturas, diagramas) y recibir consultas en lenguaje natural sin cambiar de modelo.
- Co-residencia de modelos en una tarjeta: la variante `m488` (6,02 GiB) esta pensada para convivir en una sola tarjeta con Rerank 8B y Decision 8B, lo que permite pipelines de reordenacion y toma de decisiones sin cambiar de hardware.
- Evaluacion y prototipado en GPU de consumo: al ejecutarse sobre RDNA4 (Radeon AI PRO R9700) con prefill de unos 7.000-7.200 tok/s, sirve para iterar en local sin acceso a clústeres de A100/H100.
- Motor de busqueda interna: sustituir soluciones basadas en modelos mas pequeños de embeddings con un 8B cuantizado que mantiene 100 % de coincidencia Top-1 frente a BF16.

## Benchmarks y rendimiento

| Modelo | Tamano | Cos. Sim vs BF16 | Top-1 Match | Prefill (1x R9700) |
|---|---:|---:|---:|---:|
| Nemotron-3.5-Embed-8B BF16 | 15,61 GiB | 1,000000 | 100,0 % | - |
| KTQ-v1 `m650` | 7,42 GiB | 0,999600 | 100,0 % | 7.102 tok/s |
| KTQ-v1 `m588` | 6,88 GiB | 0,999235 | 100,0 % | 7.108 tok/s |
| KTQ-v1 `m488` | 6,02 GiB | 0,997228 | 100,0 % | 7.211 tok/s |

Las tres variantes pasan las comprobaciones de embeddings de imagen Pixtral y de contexto largo YaRN a 24K sin errores en tiempo de ejecucion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, BEIR, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 6,02 y 7,42 GiB de pesos segun nivel (`m488` / `m588` / `m650`), mas la memoria de activaciones y buffer KV para el contexto configurado (hasta 32.768 tokens).
- GPU recomendadas: AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4) con TP1 es el hardware validado oficialmente; el BF16 de referencia ocupa 15,61 GiB.
- GPU de consumo: cabe en tarjetas con 8 GB o mas para `m488` y `m650` en inferencia con contexto moderado; para contexto largo o co-residencia, se recomiendan 16-24 GB.
- Opciones de despliegue: exclusivamente Radiance 2.13.0+ con el plugin radiance-ktq r0.7.9+ (`RADIANCE_KTQ_PREFILL=i8g128`, `tp: 1`, `max-model-len: 32768`, `max-num-batched-tokens: 32768`). No hay versiones GGUF ni safetensors de la version cuantizada; para vLLM, Ollama o llama.cpp habria que usar el BF16 original.
- Ahorro de memoria opcional: en cargas solo de texto se puede fijar `embedding-placement: ram` y `vision-tower-placement: ram` para descargar esas tablas a RAM.
- Latencia y throughput: prefill medido en 7.102-7.211 tok/s en 1x Radeon AI PRO R9700; no se reportan datos de decodificacion (no aplica a un embedder) ni latencias por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTQ-v1 `m650` (este) | 8B | 32.768 | `.rad` | OpenMDW 1.1 | Hugging Face, solo Radiance |
| Nemotron-3.5-Embed-8B BF16 | 8B | 32.768 | BF16 (safetensors) | OpenMDW 1.1 | Hugging Face, amplio soporte |
| KTQ-v1 `m488` | 8B | 32.768 | `.rad` | OpenMDW 1.1 | Hugging Face, solo Radiance |
| Rerank 8B / Decision 8B (mencionados por el autor) | 8B | no disponible | `.rad` | no disponible | no disponible |

La comparativa natural es contra el propio modelo base BF16: KTQ-v1 reduce el peso de 15,61 GiB a 6,02-7,42 GiB (un 52-61 % menos) con un 100 % de coincidencia Top-1. No se dispone de datos de modelos de embeddings alternativos (por ejemplo, E5, BGE o GTE) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo es ejecutable en Radiance 2.13.0+ con radiance-ktq r0.7.9+; no hay conversion a GGUF ni a safetensors, lo que limita severamente la portabilidad frente a alternativas como vLLM, llama.cpp, Ollama o TGI.
- La cuantizacion introduce una degradacion pequeña pero medible: similitud coseno 0,997228 en `m488` frente a 1,000000 en BF16; para tareas sensibles a ranking fino conviene `m650`.
- El autor recomienda `m488` para co-residencia, no para maxima calidad; conviene validar sobre el dominio concreto antes de produccion.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion; al ser un modelo de embeddings, el riesgo se traslada a la recuperacion de documentos irrelevantes, no a texto generado.
- La licencia OpenMDW 1.1 es de tipo `other`: hay que revisar sus terminos antes de uso comercial, especialmente en lo relativo a redistribucion de pesos derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio pesa 21,8 GB (incluye las tres variantes); conviene auditar el origen y los checksums antes de desplegarlo en infraestructura de produccion.
- La ventana de 32.768 tokens es la recomendada en la configuracion, pero la verificacion publicada solo alcanza 24K con YaRN; no se garantiza el rendimiento en el extremo superior.
- El registro de creado/modificado es del 27 de diciembre de 2026; no hay historial de mantenimiento publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ktquant/nemotron-3.5-embed-8b-ktq
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Repositorio Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Contacto: mail@ktquant.org
