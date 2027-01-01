# ktquant/gemma4-31b-ktq

## Resumen

ktquant/gemma4-31b-ktq es un conjunto de contenedores cuantizados en formato KTQ-v1 (Knapsack Trellis Quant, esquema hibrido `cub` + `mad` con pasos fraccionales de 1/8 bpp) del modelo multimodal google/gemma-4-31B-it, publicados por el usuario ktquant para su uso con el runtime Radiance 2.14.0+ y el plugin radiance-ktq. El modelo base es un modelo de imagen-texto-a-texto de 31.000 millones de parametros de Google, con torres de vision y video, y estas cuantizaciones comprimen los pesos a tamanos que van de 17,40 GiB (tier `m362`) a 28,92 GiB (tier `m687`), frente a los 58,47 GiB del modelo BF16 de referencia.

El paquete es relevante porque ofrece seis niveles de calidad/tamano calibrados para hardware AMD (tag `rocm`, `rdna4`), permitiendo ejecutar un modelo de 31B multimodal en configuraciones de 1x24 GiB o 2x16 GiB (tier compacto) hasta 2x32 GiB en tensor paralelo. Todas las variantes conservan las torres de vision y video en BF16, el embedder de tokens sin perdida y el cabezal LM en orden natural, asi como el borrador especulativo MTP de 4 capas de Google.

La model card reporta metricas de fidelidad frente al BF16 de referencia (KLD y Top-1 sobre `eval160_v2` y `wikitext-2`) y del rendimiento en prefill en 2x Radeon AI PRO R9700. El modelo esta licenciado bajo terminos Gemma y su uso requiere el runtime Radiance con el plugin radiance-ktq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torres de vision y video, cabezal LM con softcap=30.0 y borrador especulativo Assistant MTP de 4 capas |
| Parametros totales | 31B (modelo base google/gemma-4-31B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card cita evaluacion con needle de 114.004 tokens y prefill medido hasta 64K tokens, pero no declara la ventana maxima oficial) |
| Tipos de cuantizacion | KTQ-v1 hibrido `cub` + `mad` (a8g128 sobre FFN, cub FP16 o K6.5-K8.0 sobre atencion y LM head), seis tiers: m687, m658, m575, m487, m425, m362 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | Contenedores `.rad` para Radiance (no safetensors ni GGUF) |

Tamanos por tier segun la model card:

| Tier | Tamano exacto |
|---|---|
| m687 | 28,92 GiB |
| m658 | 27,91 GiB |
| m575 | 24,87 GiB |
| m487 | 21,77 GiB |
| m425 | 19,53 GiB |
| m362 | 17,40 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 31B de Google, con torre de vision y torre de video. La cuantizacion KTQ-v1 utiliza un esquema hibrido que combina `mad` (matrices cuantizadas con activacion INT8 y grupo 128, orientadas a WMMA de RDNA 4 en prefill) con `cub` (formato trellis de alta precision), con pasos fraccionales de 1/8 bit por peso. En los tiers de rendimiento (`m658`, `m575`, `m487`, `m425`, `m362`), el 99,4%-100% de las proyecciones FFN usan `mad <= K6.0`, mientras que las proyecciones de atencion y el cabezal LM mantienen `cub` en FP16 sin perdida (K6.5-K8.0); el tier `m687` es puramente `cub` FP16.

Cada contenedor preserva integras las torres de vision y video en BF16, el embedder `token_embd` sin perdida, un cabezal LM en orden natural `cub + hout` con `softcap=30.0` y el borrador especulativo Assistant MTP de 4 capas de Google. No se detalla la composicion del dataset ni si hubo RLHF/DPO en la cuantizacion; esos detalles corresponden al modelo base google/gemma-4-31B-it y no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto e inferencia multimodal de imagen-texto-a-texto (pipeline `image-text-to-text`).
- Entrada de vision (imagenes) y video con torres dedicadas en BF16.
- Razonamiento con modo Thinking activable/desactivable ("Thinking ON/OFF" verificado en las pruebas de silicio).
- Llamada a herramientas estructurada (structured tool call verificado).
- Decodificacion especulativa mediante el borrador MTP de 4 capas incluido en el contenedor.
- Manejo de contextos largos: verificado con needle de 114.004 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede combinar texto e imagenes (capturas, fotos de producto) en conversaciones multi-turno; la verificacion con needle de 114.004 tokens soporta historiales largos.
- Analisis de documentos con OCR: la torre de vision en BF16 se valido con OCR de PNG, permitiendo extraer texto de imagenes y razonar sobre el en pipelines de back office.
- Procesamiento de video: la torre de video incluida permite clasificacion y descripcion de clips en tareas de monitorizacion o catalogacion de contenido.
- Agentes con tool calling: la llamada a herramientas estructurada verificada permite integrar el modelo como planificador en agentes que invocan APIs y ejecutan pasos multiples.
- Despliegue en estaciones de trabajo AMD: los tiers `m425` (19,53 GiB) y `m362` (17,40 GiB) permiten ejecutar el modelo en una sola GPU de 24-32 GiB, util para prototipado local sin infraestructura en la nube.
- Servicio de alto throughput en prefill: el tier `m658` en TP2 sobre 2x R9700 alcanza 2.869 tok/s en prefill a 16K y 491,7 tok/s con concurrencia c=8, adecuado para servir cargas de contexto largo.
- Razonamiento en produccion con calidad maxima: el tier `m687` (28,92 GiB, cub FP16) ofrece el menor KLD frente a BF16 (0,166680 en eval160) para aplicaciones donde la fidelidad prima sobre la velocidad de prefill.

## Benchmarks y rendimiento

La model card reporta fidelidad frente al BF16 de referencia (58,47 GiB) en dos corpus, medido en 2x AMD Radeon AI PRO R9700 (TP2, KV BF16, spec=0):

`eval160_v2` (160 documentos, 267.823 posiciones evaluadas, PPL de referencia BF16: 544,9321):

| Tier | Tamano | KLD medio | Top-1 | PPL |
|---|---:|---:|---:|---:|
| m687 | 28,92 GiB | 0,166680 | 92,80% | 544,4916 |
| m658 | 27,91 GiB | 0,170461 | 92,13% | 552,8740 |
| m575 | 24,87 GiB | 0,199191 | 91,33% | 550,1091 |
| m487 | 21,77 GiB | 0,281208 | 89,28% | 548,1177 |
| m425 | 19,53 GiB | 0,375083 | 86,87% | 572,8174 |
| m362 | 17,40 GiB | 0,512548 | 83,53% | 599,1442 |

`wikitext-2-raw-v1` (488 documentos, 292.281 posiciones, PPL de referencia BF16: 9060,9248):

| Tier | Tamano | KLD medio | Top-1 | PPL |
|---|---:|---:|---:|---:|
| m658 | 27,91 GiB | 0,157232 | 91,11% | 9134,8574 |
| m575 | 24,87 GiB | 0,190078 | 89,96% | 9009,5529 |
| m687 | 28,92 GiB | 0,261159 | 91,56% | 9694,5389 |
| m487 | 21,77 GiB | 0,275293 | 87,00% | 9345,2288 |
| m425 | 19,53 GiB | 0,382530 | 84,05% | no disponible (dato truncado en la card) |
| m362 | 17,40 GiB | 0,564119 | 79,64% | no disponible (dato truncado en la card) |

Rendimiento de prefill del tier `m658` en 2x R9700 (TP2): 2.784 tok/s a 2K, 2.869 tok/s a 16K y 2.229 tok/s a 64K, con 491,7 tok/s a c=8; frente a `m687` supone +24,8% en 2K, +22,2% en 16K y +16,8% en 64K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM segun tier: de 17,40 GiB (`m362`) a 28,92 GiB (`m687`); sumar overhead de KV cache BF16 y buffers del runtime.
- GPU objetivo: AMD Radeon con RDNA 4 (tag `rdna4`, arquitectura `gfx1201`), validado en AMD Radeon AI PRO R9700 de 32 GiB.
- Configuraciones soportadas segun la card: 1x24 GiB o 2x16 GiB (`m362`); 1x32 GiB con vision en RAM (`m425`); 2x16-32 GiB TP2 (`m487`); 2x24-32 GiB TP2 (`m575`); 2x32 GiB TP2 (`m658` y `m687`).
- Despliegue: exclusivamente via runtime Radiance 2.14.0+ con el plugin radiance-ktq r0.7.18+ (imagen oficial `stilldeadcode/radiance:2.14.0`); no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en 2x R9700 para `m658`: 2.784 tok/s (2K), 2.869 tok/s (16K), 2.229 tok/s (64K) en prefill y 491,7 tok/s a c=8. La latencia de decodificacion no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| ktquant/gemma4-31b-ktq (m658) | 31B | 27,91 GiB | no disponible | gemma | Radiance + radiance-ktq |
| google/gemma-4-31B-it (BF16) | 31B | 58,47 GiB | no disponible | gemma | Radiance y otros |
| ktquant/gemma4-31b-ktq (m362) | 31B | 17,40 GiB | no disponible | gemma | Radiance + radiance-ktq |

La comparativa con modelos de otros autores no disponible en la informacion proporcionada. Frente al BF16 del mismo modelo base, el tier `m658` reduce el tamano un 52,3% (27,91 vs 58,47 GiB) con un KLD medio de 0,170461 en eval160; el tier `m362` reduce el tamano un 70,2% con KLD de 0,512548.

## Limitaciones y advertencias

- Dependencia total del runtime Radiance y del plugin radiance-ktq: los contenedores `.rad` no son compatibles con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Hardware restringido: las optimizaciones `a8g128` estan orientadas a WMMA de RDNA 4 (AMD); no se reportan resultados en GPU NVIDIA ni en CPU.
- Perdida de calidad creciente en tiers pequenos: KLD de 0,512548 y Top-1 de 83,53% en `m362` frente a BF16 en eval160 (-16,47 pp), con p99 de KLD de 10,2577; riesgos de degradacion en tareas sensibles.
- En `wikitext-2`, `m687` obtiene peor KLD (0,261159) que `m658` (0,157232), por lo que "quality-first" no implica dominancia en todas las metricas.
- La validacion de silicio (Thinking ON/OFF, tool call, needle de 114.004 tokens, OCR de vision) se realizo solo en 2x R9700; no hay datos de otras configuraciones.
- Licencia Gemma: sujeta a los terminos de uso de Google para el modelo base; revisar restricciones de uso comercial y redistribucion antes de desplegar.
- La ficha no confirma idiomas soportados ni la ventana de contexto oficial; deben consultarse en la model card del modelo base.
- El repo ocupa 479,0 GB porque incluye todos los tiers; es necesario descargar solo el contenedor elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ktquant/gemma4-31b-ktq
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Runtime Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Releases del plugin: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- Configuracion TP2 de ejemplo: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/gemma4-31b-tp2.yaml
- Checksums: https://huggingface.co/ktquant/gemma4-31b-ktq/blob/main/SHA256SUMS
