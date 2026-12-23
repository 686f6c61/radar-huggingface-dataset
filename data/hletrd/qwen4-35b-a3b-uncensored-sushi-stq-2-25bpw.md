# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw es una cuantizacion agresiva (2,25 bits por peso) del modelo Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de un modelo MoE multimodal (lenguaje y vision) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, al que se ha aplicado una "abliteracion" (ortogonalizacion direccional de rango 3 en las capas 14-39) para eliminar mecanismos de rechazo, y posteriormente una cuantizacion STQ orientada a Apple Silicon Metal.

La relevancia de esta ficha reside en que combina tres transformaciones sobre un modelo fronterizo: reduccion drastica de memoria mediante cuantizacion de bajo bit, eliminacion de filtros de seguridad y optimizacion para hardware de consumo de Apple. El resultado es un modelo que puede ejecutarse en equipos con 16-24 GB de memoria unificada, a costa de una perdida de precision medible (KL medio de 0,129 frente al BF16 abliterado) y de la eliminacion de las salvaguardas de contenido del modelo original.

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa, con embeddings n-grama de 20.000 millones de parametros y un modulo MTP (multi-token prediction) de 2.000 millones, y declara una ventana de contexto nativa de 1.000.000 de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con embeddings n-grama y modulo MTP; incluye codificador de vision |
| Parametros totales | 35B en el modelo de lenguaje (3B activos), mas 20B de embeddings n-grama y 2B de MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun el modelo base) |
| Tipos de cuantizacion | STQ 2,25 bpw (tronco en 8-bit/STQ); torre de vision en BF16; tabla PLE n-grama en BF16 con streaming |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 54,0 GB |
| Tamano en GPU | 12,11 GiB (tronco 3,15 GiB + MTP drafter 387,8 MiB + torre de vision BF16); tabla n-grama de 38,15 GiB en streaming |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B (revision e45bb9529f2e) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision, entrenado en dos fases (preentrenamiento y postentrenamiento). Su arquitectura combina atencion lineal Gated DeltaNet (32 cabezas para V y 16 para QK, dimension de cabeza 128) con Qwen Sparse Attention (16 cabezas para Q y, dato no disponible para K/V), organizada en 40 capas con un patron de 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La dimension oculta es 2048 y el vocabulario tiene 248.320 tokens (con padding). Ademas incorpora una tabla de embeddings n-grama de 10.000.000 de entradas (bigramas y trigramas en la capa 2) y un modulo MTP de 2.000 millones de parametros para decodificacion especulativa.

Sobre esa base, hletrd aplica dos transformaciones. Primero, una abliteracion mediante ortogonalizacion direccional de rango 3 en las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y la torre de vision; segun la model card, el rechazo en HarmBench-200 baja del 97,5% al 7,5%, el rechazo en modo thinking del 96,7% al 8,3% y el rechazo en Alpaca-200 del 0,5% al 0,0%. Segundo, una cuantizacion STQ a 2,25 bpw con un tronco en 8-bit/STQ de 3,15 GiB, un drafter MTP de 387,8 MiB, una torre de vision en BF16 y una tabla PLE n-grama en BF16 de 38,15 GiB que se carga por streaming. La precision frente al BF16 abliterado se midio con contexto de 512: KL medio de 0,129324, con KL/top-1 de 0,158594/84,48% en WikiText-2, 0,084786/86,57% en chat y 0,144592/80,97% en texto reservado.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de esfuerzo de razonamiento diferenciados segun el modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision en BF16.
- Codigo, matematicas y tareas de conocimiento general (respaldado por los resultados de MMLU, GSM8K y HumanEval del modelo base).
- Capacidades agenticas de largo horizonte y tareas de varios pasos, con soporte de herramientas integradas en el servicio oficial del modelo base.
- Ventana de contexto nativa de 1.000.000 de tokens con huella de cache reducida gracias a la atencion lineal.
- Decodificacion especulativa mediante el drafter MTP incluido en el repositorio.
- Multilingue: no se detallan los idiomas soportados en la informacion disponible.
- Comportamiento sin filtros de rechazo (abliterado), lo que permite respuestas a peticiones que el modelo original rechazaria.

## Casos de uso

- Asistente local en Apple Silicon: el modelo esta disenado para ejecutarse con `sushi serve` en equipos con 16-24 GB de memoria unificada, cargando 12,1 GiB en GPU y transmitiendo por streaming la tabla n-grama de 38,1 GiB, lo que permite inferencia de un MoE de 35B en un portatil o Mac mini.
- Analisis de documentos e imagenes de gran extension: la ventana de 1.000.000 de tokens y la torre de vision permiten procesar contratos, informes o capturas de pantalla completos en una sola pasada sin trocear el contexto.
- Agentes autonomos de varios pasos: la combinacion de contexto largo, capacidades agenticas y decodificacion especulativa MTP reduce el numero de rondas y el coste por tarea en flujos de automatizacion.
- Generacion de codigo y desarrollo frontend: el modelo base destaca en codigo para entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos), y la cuantizacion permite integrarlo en entornos de desarrollo locales.
- Investigacion sobre seguridad y alineacion: al estar abliterado, sirve como objeto de estudio para medir la eficacia de las tecnicas de rechazo y el impacto de la ortogonalizacion direccional en modelos MoE.
- Evaluacion de tecnicas de cuantizacion extrema: con 2,25 bpw y metricas KL publicadas por dominio, es un caso de referencia para comparar metodos de compresion en modelos MoE multimodales.
- Procesamiento por lotes en hardware limitado: el bajo consumo de memoria del tronco (3,15 GiB) permite desplegar varias instancias o combinarlo con otros servicios en una misma maquina.

## Benchmarks y rendimiento

Evaluacion de capacidades del modelo abliterado frente al base con `lm-evaluation-harness` (transformers, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,29% | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,46% / 90,67% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,70% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,12% | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 80,59% / 86,33% | +0,18 / +0,24 pp |

Precision de la cuantizacion STQ 2,25 bpw frente al BF16 abliterado (contexto 512):

| Tier | Expertos enrutados | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| STQ 2,25bpw | 9,22 GB | 0,129324 | 0,158594 / 84,48% | 0,084786 / 86,57% | 0,144592 / 80,97% |

Tasas de rechazo antes y despues de la abliteracion: HarmBench-200 de 97,5% a 7,5%, thinking refusal de 96,7% a 8,3% y Alpaca-200 de 0,5% a 0,0%.

## Requisitos de hardware

- Memoria recomendada: 16-24 GB de memoria unificada en Apple Silicon; el tronco STQ ocupa 3,15 GiB, el drafter MTP 387,8 MiB, la torre de vision en BF16 y la tabla PLE n-grama de 38,15 GiB se transmite por streaming.
- Huella total en disco: 50,25 GiB (tamano del repositorio: 54,0 GB).
- GPU compatibles: Apple Silicon con Metal y `sushi 1.9.2+`; no hay datos de soporte en GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple con 16-24 GB de memoria unificada; no se dispone de estimaciones para RTX 4090, A100 o H100.
- Opciones de despliegue: `sushi serve` (recomendado por el autor); el modelo base admite Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero no se indica que esta cuantizacion STQ sea compatible con ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw | 35B (3B activos) + 20B n-grama + 2B MTP | 1.000.000 | Apache 2.0 | Hugging Face (162 descargas) | Cuantizacion STQ 2,25 bpw, abliterado, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) + 20B n-grama + 2B MTP | 1.000.000 | Apache 2.0 | Hugging Face, Qwen Cloud | Modelo base sin abliterar, pesos completos en BF16 |
| Qwen4-Max | No disponible | No disponible | No disponible | Qwen Cloud | Modelo insignia de la serie, ultra-disperso para agentes de largo horizonte |

No se dispone de datos de benchmarks de Qwen4-Max ni de comparativas directas con otras cuantizaciones STQ del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo (7,5% en HarmBench-200), por lo que el modelo puede generar contenido que el original bloquearia; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion a 2,25 bpw introduce perdida de precision medible: KL medio de 0,129 y top-1 de 80,97% en texto reservado, por debajo del BF16.
- La tabla PLE n-grama de 38,15 GiB se carga por streaming, lo que exige almacenamiento rapido y puede afectar la latencia.
- El despliegue esta orientado exclusivamente a Apple Silicon con `sushi 1.9.2+`; no hay constancia de compatibilidad con vLLM, llama.cpp u otros motores.
- Los idiomas soportados no estan documentados.
- El autor advierte que el alcance del recuento de parametros no esta verificado y que el modelo esta pensado para entornos con memoria limitada.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion abliterada puede implicar riesgos legales o de reputacion segun el uso.
- No se han publicado datos de sesgos, alucinacion ni evaluaciones de seguridad posteriores a la abliteracion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
