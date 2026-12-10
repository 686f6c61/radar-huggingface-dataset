# MagistrTheOne/NULLXES-KLAREN4E-GGUFF

## Resumen

KLAREN 4E — ORBITAL AI (edición COMPACT, distribución GGUF) es un modelo de lenguaje de arquitectura GPT-OSS MoE desarrollado por NULLXES GROUP, publicado por el usuario MagistrTheOne en Hugging Face. Se trata de la versión cuantizada del modelo base MagistrTheOne/NULLXES-KLAREN-4E, orientada a inferencia local, despliegue híbrido CPU/GPU y entornos con memoria limitada. Cuenta con 20.914.757.184 parámetros totales distribuidos en 24 capas transformer con 32 expertos por capa y 4 expertos activos por token.

El modelo conserva la arquitectura, el recuento de parámetros, los metadatos del tokenizador y la plantilla de chat Harmony del modelo original. Su contexto configurado es de 131.072 tokens con codificación posicional YaRN RoPE, y se distribuye en formato GGUF V3 con licencia Apache 2.0. Está pensado tanto para conversación como para flujos de ingeniería, y soporta únicamente ruso e inglés según los metadatos declarados.

La relevancia actual del modelo radica en su propuesta de despliegue eficiente: la variante MXFP4_MOE reduce el tamaño del archivo un 71,07 % respecto a BF16 (3,457x de compresión) manteniendo los 20,9 mil millones de parámetros y los 459 tensores GGUF, sin poda de expertos ni entrenamiento adicional. El autor publica además perfiles de inferencia híbrida con offload de expertos a CPU y caché dinámica de expertos en GPU sobre llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-OSS MoE (transformer con mezcla de expertos) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | 4 expertos de 32 por capa (por token; recuento exacto de parametros activos no disponible) |
| Longitud de contexto | 131.072 tokens (configurado, limite arquitectonico) |
| Tipos de cuantizacion | MXFP4_MOE (11,278 GiB, ~4,632 BPW), Q4_K_M (~14,720 GiB, ~6,046 BPW), BF16 master (38,986 GiB, ~16,01 BPW, no distribuido) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF V3 (llama.cpp) |

Otros datos tecnicos: 24 capas transformer, 32 expertos por capa, hidden size 2880, 64 cabezas de atencion, 8 cabezas KV, vocabulario de 201.088 tokens, posicionamiento YaRN RoPE, plantilla de chat Harmony, 459 tensores GGUF en total.

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de tipo GPT-OSS, con 24 capas, 32 expertos por capa y 4 expertos activos por token. El tamaño oculto es 2880, con 64 cabezas de atencion y 8 cabezas KV (atencion con query grouping). El vocabulario alcanza 201.088 tokens y la codificacion posicional emplea YaRN RoPE, lo que permite el contexto configurado de 131.072 tokens. La plantilla de conversacion es Harmony, propia de la familia GPT-OSS.

La distribucion GGUF conserva la estructura completa del modelo base: no hay poda de expertos ni entrenamiento adicional. La variante MXFP4_MOE aplica precision mixta sobre la maestra BF16: 72 tensores en MXFP4 para las matrices de pesos de los expertos, 98 tensores en Q8_0 para atencion y embeddings, y 289 tensores en F32 para router, normalizacion y sesgos. La variante Q4_K_M emplea formatos de reserva de mayor precision en algunos tensores porque la dimension oculta de 2880 no es divisible por el tamano de bloque de 256 de las K-quant, lo que explica que resulte mayor que MXFP4_MOE. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ruso e ingles con plantilla de chat Harmony.
- Razonamiento multi-turno con contexto largo (hasta 131.072 tokens configurados).
- Inferencia local en formato GGUF mediante llama.cpp, con soporte de aceleracion CUDA.
- Despliegue hibrido CPU/GPU: offload de expertos MoE a CPU (`--cpu-moe`, `--n-cpu-moe`), cache dinamica de expertos en GPU (`--moe-cache-mib`) y mapeo de memoria (`--load-mode mmap`).
- Compatibilidad con servidor HTTP local (`llama-server`) e interfaz web integrada.
- Soporte de plantilla Jinja (`--jinja`) para el formato de chat.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.
- Capacidades de codigo o matematicas: no documentadas especificamente en la model card.

## Casos de uso

- Asistencia conversacional local en ruso e ingles: el modelo puede mantener dialogos multi-turno con la plantilla Harmony, adecuado para entornos donde no se permite enviar datos a APIs externas.
- Despliegue en estaciones de trabajo con VRAM limitada: mediante el perfil de offload de expertos a CPU (`--cpu-moe`) y mapeo de memoria, el modelo puede ejecutarse en GPUs de consumo manteniendo los pesos de expertos en RAM del sistema.
- Prototipado de agentes conversacionales: el contexto de 131.072 tokens permite incorporar historiales largos o documentos extensos en la ventana de contexto, aunque en la practica el contexto de ejecucion dependera de la memoria disponible.
- Inferencia en servidor local con llama-server: la exposicion via HTTP en `127.0.0.1:8080` permite integrar el modelo en aplicaciones internas o pipelines de prueba sin infraestructura cloud.
- Investigacion sobre despliegue hibrido de MoE: el modelo sirve como banco de pruebas para el programa NULLXES ORBITAL MEMORY ENGINE, que estudia la colocacion de componentes entre GPU, CPU y almacenamiento mapeado en memoria.
- Evaluacion de cuantizacion MXFP4 frente a Q4_K_M: permite comparar calidad y rendimiento entre ambas variantes en el mismo hardware, util para decidir el formato de despliegue en produccion.
- Flujos de ingenieria y asistentes tecnicos en ruso: al soportar ruso de forma nativa, puede emplearse en herramientas internas de documentacion o asistencia tecnica para equipos rusoparlantes.

## Benchmarks y rendimiento

La model card incluye un apartado de rendimiento medido, pero en la informacion proporcionada solo se detalla el entorno de benchmark (NVIDIA A100-SXM4-80GB, ~167 GiB de RAM, 12 hilos de CPU, modelo MXFP4_MOE, llama.cpp CUDA, contexto de 2048 tokens, temperatura 0.0, semilla 42) sin que se hayan incluido los resultados numericos de las pruebas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Throughput / latencia medidos | no disponibles (solo se describe el entorno de medida) |

## Requisitos de hardware

- VRAM estimada: la variante MXFP4_MOE ocupa 11,278 GiB en disco y la Q4_K_M ~14,720 GiB; a ello hay que sumar la memoria para el contexto KV (8 cabezas KV, 24 capas) y el buffer de computo. Con contexto de 2048 tokens el consumo es moderado, pero crece con la ventana configurada.
- GPU recomendadas: el benchmark del autor usa una NVIDIA A100-SXM4-80GB. Para carga completa en GPU se recomienda una GPU con al menos 16-24 GB de VRAM (RTX 4090, RTX A6000, L40S) segun contexto y variante.
- GPU de consumo: es posible con GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) usando offload de expertos a CPU (`--cpu-moe`, `--n-cpu-moe`) y mapeo de memoria, a costa de latencia.
- RAM del sistema: el offload de expertos a CPU requiere RAM suficiente para alojar los pesos no residentes en GPU; el entorno de referencia contaba con ~167 GiB, aunque el autor no fija un minimo.
- Opciones de despliegue: llama.cpp (build compatible con GPT-OSS, Harmony y MXFP4; revision de referencia `a9760f8203f648e68aa1abcbcad3529857278070`), llama-server con interfaz web, builds CUDA para Windows y Linux. Soporte en vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible; la configuracion de offload parcial con `--n-cpu-moe 16` se describe como experimental y sin benchmarks.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas en la informacion proporcionada. A modo de referencia estructural, se comparan caracteristicas declaradas con la familia GPT-OSS de la que deriva la arquitectura:

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| KLAREN 4E COMPACT (MXFP4_MOE) | 20,9 B (MoE, 4/32 activos) | 131.072 | Apache 2.0 | GGUF | no disponible |
| KLAREN 4E COMPACT (Q4_K_M) | 20,9 B (MoE, 4/32 activos) | 131.072 | Apache 2.0 | GGUF | no disponible |
| GPT-OSS (arquitectura base declarada) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Modelo base NULLXES-KLAREN-4E | 20,9 B | no disponible | Apache 2.0 | safetensors | no disponible |

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad ni informes independientes de calidad.
- Solo se declaran ruso e ingles como idiomas soportados; el rendimiento en castellano no esta documentado.
- El contexto configurado de 131.072 tokens es el limite arquitectonico, no una garantia de memoria disponible en tiempo de ejecucion; el autor lo advierte explicitamente.
- El mapeo de memoria (`--load-mode mmap`) no elimina el requisito de RAM del sistema ni garantiza streaming directo de expertos desde SSD a GPU, segun el propio autor.
- La configuracion de offload parcial con `--n-cpu-moe 16` es experimental y no ha sido evaluada con benchmarks.
- Las opciones de cache de expertos (`--moe-cache-mib`, `--moe-cache-cpu-share`) requieren una revision concreta de llama.cpp; builds sin ese soporte pueden fallar o ignorar los parametros.
- Q4_K_M resulta mayor que MXFP4_MOE por los formatos de reserva de mayor precision derivados de la dimension oculta 2880; no debe asumirse que una cuantizacion de nombre similar implica menor tamano.
- No hay informacion sobre sesgos, tasas de alucinacion, datos de entrenamiento ni evaluaciones de seguridad en la model card.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base del mismo autor conviene verificar los terminos del modelo original NULLXES-KLAREN-4E antes de desplegarlo en produccion.
- El proyecto se presenta bajo una marca (NULLXES GROUP, ORBITAL AI) sin documentacion academica ni paper asociado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagistrTheOne/NULLXES-KLAREN4E-GGUFF
- Modelo base: https://huggingface.co/MagistrTheOne/NULLXES-KLAREN-4E
- Repositorio oficial de llama.cpp: https://github.com/ggml-org/llama.cpp
