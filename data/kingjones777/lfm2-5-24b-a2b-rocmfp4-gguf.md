# kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF

## Resumen

LFM2.5-24B-A2B-ROCmFP4-GGUF es una cuantización de 4 bits en formato GGUF del modelo LiquidAI/LFM2.5-24B-A2B, un modelo de mezcla de expertos (MoE) desarrollado por Liquid AI. La cuantización la publica el usuario kingjones777 y está específicamente optimizada para hardware AMD Strix Halo (gfx1151), en concreto el Ryzen AI Max+ 395 con GPU integrada Radeon 8060S. El objetivo es hacer viable la inferencia local de un modelo de casi 24.000 millones de parámetros en un equipo con memoria unificada de 128 GB.

El modelo base emplea una arquitectura híbrida poco convencional: 40 capas, de las cuales 30 son capas de convolución corta con doble compuerta (short-convolution) y 10 son capas de atención con consultas agrupadas (GQA), más 2 capas densas iniciales. Es un MoE con 64 expertos y enrutamiento top-4. El contexto nativo es de 131.000 tokens y el vocabulario de 128.000 entradas con embeddings atados.

La relevancia de esta ficha es doble: por un lado documenta el modelo base de Liquid AI; por otro, describe una receta de cuantización propietaria (ROCmFP4, tipos de tensor 100 y superiores) que no carga en llama.cpp estándar y requiere el runtime Super ROC del propio autor. Los pesos ocupan 13,58 GB y ofrecen una perplejidad de 14,2330 en wikitext-2, mejor que el Q4_K_M estándar (15,3536).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas de convolución corta con doble compuerta + 10 capas de atención GQA + 2 capas densas iniciales; 64 expertos, top-4 |
| Parametros totales | 23.971.587.712 (23,97 B) |
| Parametros activos | no disponible (top-4 de 64 expertos, cifra exacta no publicada en la información disponible) |
| Longitud de contexto | 131.000 tokens nativos (la receta de servicio de ejemplo usa 32.768) |
| Tipos de cuantizacion | Q4_0_ROCMFP4 para expertos, atención, convoluciones y FFN densa; Q6_K para embeddings/token_embd; F32 para routers, normas, exp_probs_b y estado de convolución corta; 4,53 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other), enlace a la licencia del modelo base |
| Formato de pesos | GGUF (tipos de tensor ROCmFP4, IDs 100+) |
| Tamano del fichero | 13.578.191.040 bytes (13,58 GB) |
| Tensores | 428 |
| Vocabulario | 128.000 entradas, embeddings atados |
| Tamano oculto | 2.048 |
| Cabeza MTP | no incluida |

## Arquitectura y entrenamiento

El modelo base es un MoE con 64 expertos y activación top-4 sobre una columna de 40 capas. La mayor parte de la profundidad (30 capas) usa convolución corta con doble compuerta en lugar de atención, y solo 10 capas emplean atención con consultas agrupadas (GQA). Las dos primeras capas son densas. El tamaño oculto es de 2.048 y el vocabulario de 128.000 tokens con embeddings atados a la cabeza de salida. Esta combinación híbrida busca reducir el coste de atención en contextos largos manteniendo capacidad de modelado local.

Sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información en los datos proporcionados. La model card de esta cuantización tampoco detalla el proceso de alineación. Lo que sí documenta es la receta de cuantización: se parte del fichero QAD (quantization-aware) Q4_0 del proveedor, se reconvierte a F16 y se recuantiza con la herramienta `superroc-quant` aplicando el preset de protección `lfm2moe-v0`, que mantiene el tensor `token_embd.weight` en Q6_K. El autor justifica construir desde el fichero QAD y no desde BF16: la misma receta LEAN sobre BF16 da perplejidad 16,0320, mientras que sobre el QAD da 14,2330.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento multi-paso y uso de herramientas: la model card reporta 7/7 llamadas correctas con `tool_choice=required` y 6/7 con `tool_choice=auto`.
- Formato de tool calling propio de tipo pythonic, con soporte de llamadas requeridas, nombradas, paralelas y en streaming.
- Generación de código: medida específica de generación de código a 101,8 tok/s de media en 6 prompts.
- Soporte de prompt caching: un prompt repetido de 2.412 tokens alcanza el primer token en 2,2 ms.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles; la información no los menciona.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD Strix Halo: con 13,58 GB de pesos y 128 GB de memoria unificada, el modelo cabe holgadamente y permite conversaciones multi-turno con contexto de hasta 32.768 tokens en la configuración de ejemplo, sin depender de la nube.
- Agente con tool calling en producción interna: el modelo ejecuta llamadas a funciones en formato pythonic con acierto 7/7 en modo requerido, lo que lo hace apto para orquestar APIs, consultas a bases de datos o automatizaciones de escritorio en un pipeline de agentes.
- Generación de código asistida en el IDE: a ~102 tok/s de generación en la Radeon 8060S, es viable para autocompletado y generación de funciones en un flujo de desarrollo local, integrándolo vía endpoint compatible con la API de OpenAI.
- Procesamiento de documentos largos: el contexto nativo de 131.000 tokens permite resumir o extraer información de contratos, informes o expedientes completos en una sola pasada, algo que modelos de 7-8 B con contexto de 8-32 K no cubren.
- Servicio de inferencia autoalojado para equipos pequeños: con `superroc serve` se expone un endpoint compatible con clientes OpenAI; el prompt cache reduce la latencia en cargas repetitivas (sistemas de prompt fijos, plantillas).
- Prototipado e investigación en hardware consumer de gama alta: permite evaluar un MoE de 24 B con contexto de 128 K en una máquina de sobremesa con memoria unificada, sin GPU dedicada de datacenter.
- Clasificación y extracción de entidades sobre lotes de texto: el procesamiento de prompt a 2.459 tok/s en prefill hace rentable procesar lotes grandes de documentos cortos.

## Benchmarks y rendimiento

Perplejidad en wikitext-2 test (contexto de 512 tokens, 320 fragmentos), menor es mejor:

| Build | Perplejidad | Ratio vs stock Q4_K_M |
|---|---|---|
| Vendor QAD-Q4_0 | 13,9774 | 0,910 |
| Este fichero (LEAN desde QAD) | 14,2330 | 0,927 |
| Stock Q4_K_M | 15,3536 | 1,000 |
| LEAN desde BF16 | 16,0320 | 1,044 |

Rendimiento medido en Super ROC sobre Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.13.0, una petición a la vez, temperatura 0, caché de prompt fría, sin drafter:

| Medición | Resultado |
|---|---|
| Procesamiento de prompt, 1.518 tokens | 2.459,2 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 97,8 tok/s |
| Generación de código, 6 prompts, media (rango) | 101,8 tok/s (101,7-101,8) |
| Llamadas a herramienta correctas, required / auto | 7/7 / 6/7 |

En el propio runtime Super ROC, el fichero servido da 14,5655 en la ruta de decodificación y 14,5154 en prefill por lotes, frente a 14,5560 en llama.cpp (build ROCmFPX) con el mismo fichero y texto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 13,58 GB solo para los pesos; con contexto de 32.768 tokens y caché KV hay que reservar varios GB adicionales de memoria unificada o VRAM.
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151, Strix Halo), con ROCm 7.13.0. Es el hardware sobre el que se midieron los números.
- GPU de datacenter: no hay mediciones publicadas para A100, H100 u otras; los tipos de tensor ROCmFP4 requieren el runtime Super ROC, por lo que no se puede asumir compatibilidad con stacks CUDA estándar.
- Consumer GPU: no cabe en GPUs de 8-12 GB; en una RTX 4090 de 24 GB cabría por tamaño, pero la información no confirma soporte de los tipos ROCmFP4 en CUDA ni en llama.cpp estándar.
- Opciones de despliegue: `superroc serve` (runtime del autor). llama.cpp estándar no carga estos tensores (IDs 100+); se menciona una build ROCmFPX de llama.cpp para las mediciones comparativas.
- Latencia y throughput: prefill de 2.459 tok/s, generación de ~98-102 tok/s, primer token en 2,2 ms con caché de prompt repetido.
- Aceleración especulativa: el modelo no incluye cabeza MTP; los drafters DSpark funcionan de forma exacta pero a la mitad de velocidad, por lo que se recomienda servir sin drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-ROCmFP4-GGUF (esta ficha) | 23,97 B (MoE top-4) | 131 K | ROCmFP4 4,53 bpw, GGUF | lfm1.0 | Hugging Face, runtime Super ROC |
| LiquidAI/LFM2.5-24B-A2B (base) | 23,97 B (MoE top-4) | 131 K | BF16, QAD Q4_0 | lfm1.0 | Hugging Face |
| Stock Q4_K_M del mismo modelo | 23,97 B (MoE top-4) | 131 K | GGUF Q4_K_M | lfm1.0 | Requiere conversión propia |

La comparación relevante es interna al propio modelo: esta cuantización mejora un 7,3 % la perplejidad respecto al Q4_K_M estándar (14,2330 frente a 15,3536) y empeora un 1,8 % respecto al fichero QAD del proveedor (13,9774). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor ROCmFP4 (IDs 100+) no cargan en llama.cpp estándar; es necesario el runtime Super ROC. Esto limita el despliegue a entornos controlados por el autor de la cuantización.
- Licencia lfm1.0: es una licencia "other" con posibles restricciones de uso comercial; hay que revisar el texto en el enlace del modelo base antes de usarlo en producción.
- Idiomas no declarados: la información no especifica qué idiomas cubre el modelo, por lo que no se puede asumir un rendimiento multilingüe homogéneo.
- Riesgo de alucinación: no hay datos de evaluación de fidelidad factual ni de benchmarks de razonamiento en la información disponible.
- Sin cabeza MTP: no se puede usar decodificación especulativa de forma eficiente; los drafters DSpark, aunque exactos, van a la mitad de velocidad.
- Pérdida de calidad por cuantización: la perplejidad sube de 13,9774 (QAD del proveedor) a 14,2330, una degradación pequeña pero medible.
- Hardware muy específico: las mediciones solo cubren gfx1151; el rendimiento en otras GPU AMD o en NVIDIA no está verificado.
- Repositorio de bajo uso: 186 descargas y 1 like en el momento de la consulta, lo que implica poca validación comunitaria.
- Cache de prompt y contexto: la configuración de ejemplo limita el contexto a 32.768 tokens aunque el modelo soporte 131 K; usar el máximo exige más memoria y puede degradar el throughput.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Runtime Super ROC: https://github.com/kingjones30/superroc
