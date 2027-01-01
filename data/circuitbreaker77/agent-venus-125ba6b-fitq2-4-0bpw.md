# circuitbreaker77/Agent-Venus-125BA6B-FITQ2-4.0bpw

## Resumen

Agent-Venus-125BA6B-FITQ2-4.0bpw es una cuantizacion de 4,00 bits por peso (bpw) del modelo multimodal y orientado a agentes `inclusionAI/Agent-Venus-125BA6B`, desarrollado por el equipo Venus de Ant Group sobre `Qwen/Qwen3.8-Flash-Next`. La cuantizacion la firma el usuario `circuitbreaker77` con el formato propietario FITQ 2.0 y su objetivo es reducir el peso en disco de unos pesos originales de 70.837.447.812 parametros a 119,70 GB repartidos en 31 shards de safetensors, manteniendo el comportamiento del BF16 de referencia.

El interés practico esta en que incluye pesos de texto (60,96 GiB), vision (0,32 GiB en `fq6`) y un drafter MTP (1,85 GiB en `fq6`), y deja la tabla n-gram en host (`int8row`, 48,28 GiB) fuera de la GPU, de modo que el conjunto cabe en una unica A100 de 80 GB con ventana de 262.144 tokens. Es una cuantizacion de 8 bits activos por bloque-128 (`A8`), pensada para servir el modelo con `vllm-fitq-a100`, un plugin de vLLM para A100.

No hay informacion sobre el proceso de entrenamiento del modelo base en la model card proporcionada; esta ficha se centra en la cuantizacion y en los datos de calidad y rendimiento medidos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con drafter MTP y tabla n-gram; modelo base `inclusionAI/Agent-Venus-125BA6B` derivado de `Qwen/Qwen3.8-Flash-Next` |
| Parametros totales | 70.837.447.812 (metadatos Hub); 60,96 GiB de pesos de texto en GPU + 0,32 GiB vision + 1,85 GiB drafter MTP |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (`--max-model-len 262144` recomendado) |
| Tipos de cuantizacion | FITQ 2.0 a 4,00 bpw efectivos; mezcla de `fq2p5` (2,50 bpw), `fq3` (3,00), `fq3p5` (3,50), `fq4` (4,00, 51,1% de los pesos), `fq4p5` (4,50), `fq5` (5,00), `fq6` (6,00) y `plain8` (8,00). Cuantizacion de activaciones `A8` dinamica por bloque-128. Tabla n-gram en `int8row` |
| Idiomas soportados | no disponibles (la evaluacion incluye un dominio `multilingual` sin detallar idiomas) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (31 shards FITQ 2.0); tamano total en disco 111,47 GiB / 119,70 GB; repo 119,7 GB |

Datos adicionales de la cuantizacion:

| Propiedad | Valor |
|---|---|
| Formato | FITQ 2.0 (31 shards) |
| Pesos de texto en GPU | 60,96 GiB |
| Pesos totales en GPU | 63,12 GiB (0,32 GiB vision `fq6` + 1,85 GiB drafter MTP `fq6`) |
| Tablas en host | 48,28 GiB (`int8row`), no requieren memoria GPU |
| Compatibilidad TP nativa | TP=1 |
| Tensores sin cuantizar | expertos compartidos, residual mixers, proyecciones n-gram, routers, norms y K y V de atencion completa (BF16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base mas alla de su caracter multimodal (pipeline `image-text-to-text`) y de la presencia de componentes compatibles con un esquema de expertos: menciona "expertos compartidos", "residual mixers", "proyecciones n-gram", "routers" y "atencion completa", lo que sugiere un diseno hibrido con atencion y mecanismos de memoria/engram. El nombre del modelo (`125BA6B`) indica un modelo de tipo MoE, pero la informacion proporcionada no confirma numero de parametros activos ni detalles del entrenamiento.

La cuantizacion se realizo con `fitq` 2.0.6 usando sus textos de calibracion, redondeo bidireccional y asignacion de anchos por sensibilidad medida, sin datos personales. El autor advierte de un fallo del planificador y el conversor de 2.0.6 en relacion con ciertos tensores pequenos: la conversion se detiene y el mapa de anchos se completo marcando esos tensores como `exact`, tal como los contabilizaba el planificador. Se incluye un drafter MTP para decodificacion especulativa con 3 tokens de borrador.

## Capacidades

- Generacion de texto y conversacion multiturno, con modo de razonamiento configurable (`reasoning_effort`, por defecto `xhigh`; `medium` lo acorta).
- Razonamiento de varios pasos y comportamiento de agente, con soporte de tool calling y function calling (parsers `qwen3` y `qwen3_coder` en vLLM).
- Entrada de imagenes (vision en `fq6`, 0,32 GiB) dentro de un pipeline `image-text-to-text`.
- Codigo y texto estructurado (JSON) a alta velocidad de generacion segun las mediciones del autor.
- Contexto largo: probado con prompts de 130.000 tokens con dos palabras clave.
- Multilingue: la evaluacion incluye un dominio `multilingual`, pero no se enumeran los idiomas soportados.
- Decodificacion especulativa integrada mediante drafter MTP (3 tokens de borrador).
- No se documenta soporte de audio ni de salida de imagen.

## Casos de uso

- Atencion al cliente automatizada: gestion de conversaciones multiturno con contexto muy largo (hasta 262.144 tokens) y modo de razonamiento ajustable para equilibrar coste y precision.
- Agentes con herramientas en produccion: integracion via vLLM con `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder` para llamadas a APIs, ejecucion de acciones y bucles de varios pasos.
- Generacion de codigo y JSON a gran velocidad: 203 tok/s en codigo y 196 tok/s en JSON medidos en una A100 80GB, adecuado para autocompletado y transformacion de datos.
- Analisis de documentos largos con imagen: lectura a 3.638-4.111 tok/s con prompt de 27.000 tokens y soporte de entrada de imagen, util para extraccion de informacion de PDFs e informes.
- Despliegue en una sola GPU de 80 GB: el modelo cabe completo (pesos, vision y drafter) en una A100 con 65,17 GiB de memoria de pesos, lo que permite servir con 8 usuarios concurrentes segun el autor.
- Busqueda y recuperacion sobre contexto extenso: las tablas n-gram en host/SSD permiten mantener ventanas de hasta 277.401 tokens de chat en una A100 con `--gpu-memory-utilization 0.96`.
- Evaluacion de cuantizacion para investigacion: al publicar metricas KL y acuerdos top-1/top-5 frente a BF16, sirve como referencia para estudios de compresion de modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que los benchmarks de agente del modelo original no se repitieron con este archivo.

Si se publican metricas de fidelidad de la cuantizacion frente a BF16 exacto (`84` documentos, `8` dominios, `72` de 4K y `12` de 16K, 94.417 tokens evaluados, `batch_size=1`):

| Metrica | Valor |
|---|---|
| Domain Geometric Mean KL | 0,00995 |
| Pooled Forward KL | 0,01303 (Doc macro 0,01249, Domain macro 0,01198) |
| Pooled Reverse KL | 0,01316 |
| Top-1 Token Agreement | 96,49% |
| Top-5 Token Agreement | 99,95% |
| High-Confidence Flips (p >= 0,90) | 8 / 60.725 (0,013%) |
| Perplexity (BF16 -> FITQ 2.0) | 2,180 -> 2,183 (+0,13%) |

Desglose por dominio:

| Dominio | Docs | Forward KL | Reverse KL | Top-1 | Top-5 | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| `structured` | 10 | 0,00414 | 0,00416 | 98,48% | 100,00% | +0,14% |
| `code` | 10 | 0,00440 | 0,00446 | 98,73% | 100,00% | +0,08% |
| `stem` | 10 | 0,00749 | 0,00739 | 98,14% | 100,00% | +0,04% |
| `agentic` | 11 | 0,00924 | 0,00914 | 97,22% | 99,97% | +0,10% |
| `long_context` (16K) | 12 | 0,01236 | 0,01236 | 96,31% | 99,94% | +0,41% |
| `multilingual` | 10 | 0,01275 | 0,01299 | 96,59% | 99,98% | +0,24% |
| `chat` | 11 | 0,01685 | 0,01690 | 94,49% | 99,98% | +0,55% |
| `raw_anchor` | 10 | 0,02859 | 0,02930 | 93,26% | 99,78% | -0,24% |

Distribucion de codigos de cuantizacion:

| Codigo | Bits por peso | Tensores | Peso |
|---|---:|---:|---:|
| `fq2p5` | 2,50 | 205 | 0,5% |
| `fq3` | 3,00 | 1.872 | 4,3% |
| `fq3p5` | 3,50 | 10.208 | 20,6% |
| `fq4` | 4,00 | 26.666 | 51,1% |
| `fq4p5` | 4,50 | 9.992 | 18,1% |
| `fq5` | 5,00 | 209 | 0,3% |
| `fq6` | 6,00 | 1.217 | 3,5% |
| `plain8` | 8,00 | 64 | 1,4% |

Rendimiento medido por el autor con `vllm-fitq-a100` en una A100 80GB PCIe a 175 W, tabla n-gram en NVMe SSD, drafter MTP de 3 tokens y una sola peticion:

| Medicion | Valor |
|---|---:|
| Escritura (ensayo / codigo / JSON) | 161 / 203 / 196 tok/s |
| Lectura (prompt de 27K tokens) | 3.638-4.111 tok/s |
| Memoria GPU para pesos (con vision y drafter) | 65,17 GiB |
| Espacio para chats con `--gpu-memory-utilization 0.96` | 277.401 tokens |

El autor tambien verifico tool calls, entrada de imagen, un prompt de 130K tokens y ocho usuarios concurrentes.

## Requisitos de hardware

- VRAM estimada: 65,17 GiB para pesos (63,12 GiB de pesos GPU mas margen de runtime) segun la medicion del autor; con `--gpu-memory-utilization 0.96` en 80 GB quedan 277.401 tokens para contexto y batch.
- GPU recomendada: NVIDIA A100 80GB, que es la unica configuracion validada y donde el autor proporciona el plugin `vllm-fitq-a100`. No se han probado otras GPUs.
- GPU de consumo: no cabe en GPUs de consumo. El repositorio ocupa 119,7 GB en disco y exige al menos 65 GiB de VRAM solo para pesos; ninguna RTX (incluidas 4090 de 24 GB) es suficiente.
- Almacenamiento: los pesos suman 111,47 GiB; anadir espacio para la tabla n-gram de 48,28 GiB en NVMe SSD o RAM de host.
- Opciones de despliegue: vLLM con `vllm-fitq-a100` (comando documentado con `--quantization fitq --load-format fitq --dtype bfloat16`, `--speculative-config` con metodo MTP, `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`). Otros motores (llama.cpp, Ollama, TGI) no fueron probados y el formato FITQ 2.0 no esta soportado de forma estandar, por lo que no se recomienda su uso sin adaptacion.
- Latencia y throughput: 161-203 tok/s de generacion y 3.638-4.111 tok/s de prefill a 27K tokens en A100 80GB con batch 1. No se informan latencias p50/p99 ni throughput con carga real.
- Configuracion de muestreo recomendada: `temperature=1.0`, `top_p=0.95`, `top_k=20`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la informacion proporcionada. La unica comparativa documentada es frente al modelo base sin cuantizar, `inclusionAI/Agent-Venus-125BA6B` en BF16:

| Aspecto | Agent-Venus-125BA6B (BF16, referencia) | Agent-Venus-125BA6B-FITQ2-4.0bpw |
|---|---|---|
| Precision | BF16 | FITQ 2.0, 4,00 bpw (mezcla de 2,50 a 8,00 bpw) |
| Tamano en disco | no disponible | 111,47 GiB (119,70 GB), 31 shards |
| Repo | no disponible | 119,7 GB |
| Perplexity (evaluacion del autor) | 2,180 | 2,183 (+0,13%) |
| Top-1 / Top-5 agreement frente a BF16 | 100% / 100% | 96,49% / 99,95% |
| Licencia | Qwen Community License 1.0 | Qwen Community License 1.0 |
| Capacidad en una GPU | no disponible | 65,17 GiB en A100 80GB |

Alternativas de la misma categoria (otros modelos MoE multimodales de gran tamano o cuantizaciones del mismo modelo base): no disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de agente, MMLU, HumanEval o GSM8K; las unicas metricas son de fidelidad de cuantizacion (KL, acuerdo de tokens, perplexity) medidas en un set de evaluacion propio del autor.
- Los datos de rendimiento (tok/s, VRAM, 8 usuarios concurrentes) proceden de una unica configuracion: A100 80GB PCIe a 175 W, una peticion, `batch_size=1` y tabla n-gram en NVMe SSD. No hay mediciones con otros modelos de GPU ni con carga alta sostenida.
- La licencia es Qwen Community License 1.0, no una licencia permisiva estandar: hay que revisar el texto de la licencia para uso comercial y redistribucion antes de desplegar en produccion.
- El fallo conocido del planificador y conversor de `fitq` 2.0.6 obligo a marcar como `exact` los tensores pequenos discrepantes; conviene recalcular o verificar con `fitq verify .` antes de redistribuir.
- La tabla n-gram de 48,28 GiB requiere tambien 48,28 GiB de almacenamiento en host (NVMe o RAM); su ausencia o una E/S lenta degrada el contexto largo y el rendimiento.
- La conversion no cuantiza expertos compartidos, circulos residuales, routers, normas ni K y V de atencion completa, que quedan en BF16 y consumen la mayor parte de los 60,96 GiB.
- Los dominios `chat`, `multilingual` y `raw_anchor` presentan mayor deriva que `structured` y `code` (Top-1 93,26% en `raw_anchor`, 8 flips de alta confianza de 60.725 en total); el comportamiento conversacional es el mas afectado por la cuantizacion.
- No se enumeran los idiomas soportados ni los sesgos del modelo base; se recomienda validar el dominio `multilingual` con datos propios.
- Riesgo de alucinacion: no se dispone de datos especificos, pero el modelo base y la cuantizacion de 4 bpw mantienen el comportamiento de un LLM; el modo de razonamiento por defecto es `xhigh`, lo que eleva el coste de tokens si no se reduce con `reasoning_effort: medium`.
- La cuantizacion solo se ha probado con vLLM y el plugin del autor; no hay garantia de compatibilidad con llama.cpp, Ollama, TGI ni de otros backends.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/circuitbreaker77/Agent-Venus-125BA6B-FITQ2-4.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo sobre el que se construye el base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Plugin de vLLM para A100: https://github.com/circuitbreaker77/vllm-fitq-a100
- FITQ: https://github.com/Morrowmake/fitq
- Licencia: archivo `LICENSE` en el repositorio (Qwen Community License 1.0)
