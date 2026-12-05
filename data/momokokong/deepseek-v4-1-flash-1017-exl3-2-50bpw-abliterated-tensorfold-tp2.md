# momokokong/DeepSeek-V4.1-Flash-1017-EXL3-2.50bpw-Abliterated-TensorFold-TP2

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-2.50bpw-Abliterated-TensorFold-TP2 es un paquete de pesos cuantizados de tipo delta para desplegar una version modificada ("abliterated" o sin censura) del modelo DeepSeek-V4.1-Flash-1017 en configuraciones de doble nodo NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno). No es un modelo entrenado desde cero por el autor, sino un ensamblaje de tensores procedentes de cuatro repositorios distintos, empaquetado por el usuario momokokong para su uso con el motor de inferencia TensorFold en modo tensor-parallel 2 (TP=2).

El paquete incluye unicamente dos de los quince shards del modelo completo (12,74 GiB de un total de 167,99 GiB), junto con el indice de safetensors y la configuracion compatible con EXL3. Los shards restantes (155,25 GiB) se enlazan mediante hardlinks desde el repositorio vcruz305/DSV4.1-Flash-1017-DERISKED-EXL3-2.50bpw. La cuantizacion EXL3 a 2,50 bits por peso reduce el footprint por nodo a unos 84,72 GiB de cache de rangos, liberando entre 16,5 y 17,5 GiB de memoria disponible por nodo.

El interes de esta ficha radica en que documenta un caso practico de despliegue de un modelo multimodal de gran tamano (image-text-to-text) en hardware de consumo profesional (DGX Spark), con decodificacion especulativa, vision y contexto largo (hasta 250.000 tokens), a cambio de asumir una cuantizacion muy agresiva y la perdida de las salvaguardas originales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabecera MTP (multi-token prediction) y modulo engram; inferencia via motor TensorFold |
| Parametros totales | no disponible (el repo completo indexa 167,99 GiB en 15 shards; el numero de parametros no se declara) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 250.000 tokens (configuracion CONTEXT=250000 documentada) |
| Tipos de cuantizacion | EXL3 a 2,50 bits por peso (bpw); tensores no-experto y de vision en EXL3, con algunos tensores en BF16/F16 y F32 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con config.json, tokenizer y chat_template.jinja; indice de 15 shards |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo DeepSeek-V4.1-Flash-1017, un transformer multimodal de tipo image-text-to-text. El paquete incorpora elementos estructurales especificos: una cabecera MTP (multi-token prediction) con `markov_head` en BF16/F16, modulos `engram` con pesos `q`/`k` ensanchados a F32 en las capas 1 y 14, y 43 sesgos de enrutamiento de vision (`ffn.gate.bias_vl`). La cuantizacion EXL3 se aplica a los tensores no-expertos (3.571 tensores) y a los expertos enrutados (8.519 tensores), con los tensores incompatibles en FP8 eliminados del shard de origen.

No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. La modificacion "abliterated" consiste en el injerto de 104 tensores `layers.10..35.attn.wo_b` (651 MiB) procedentes de un repositorio sin censura, lo que altera el comportamiento de las capas de atencion para reducir los rechazos. La innovacion tecnica destacable es el motor TensorFold con decodificacion especulativa y cache de rangos por nodo, que permite ejecutar el modelo en TP=2 sobre dos DGX Spark.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 250.000 tokens.
- Procesamiento multimodal image-text-to-text (entrada de imagenes junto con texto).
- Decodificacion especulativa (cabecera MTP) para acelerar la generacion.
- Generacion de codigo (rendimiento superior documentado: hasta 90,51 tok/s en generacion de codigo).
- Generacion estructurada (hasta 153,58 tok/s en generacion estructurada a 4 vias).
- Recuperacion en contexto largo (needle in a haystack al 100% en 32K y 78K).
- Comportamiento sin censura ("abliterated"/"uncensored") por la sustitucion de tensores de atencion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada (aunque la model card menciona co-locacion de "Agent Gateways").

## Casos de uso

- Despliegue en laboratorio con doble DGX Spark: el paquete esta disenado especificamente para TP=2 sobre 2x GB10, con un tiempo de arranque en frio de 33,7 s y cache de expertos de 81,2 GiB leida en 16,2 s, lo que lo hace adecuado para entornos de investigacion con este hardware concreto.
- Procesamiento de documentos largos con vision: al soportar image-text-to-text y contexto de 250.000 tokens, permite analizar informes escaneados, contratos o articulos cientificos con figuras en una sola pasada.
- Generacion de codigo en pipelines internos: el rendimiento de hasta 90,51 tok/s en generacion de codigo y la decodificacion especulativa lo hacen viable para asistentes de programacion autoalojados.
- Generacion estructurada por lotes: con 153,58 tok/s a 4 vias en generacion estructurada, es adecuado para extraccion de datos, clasificacion y rellenado de plantillas a escala.
- Recuperacion aumentada (RAG) con contexto largo: la ventana de 250.000 tokens y el 100% de acierto en needle in a haystack a 32K y 78K permiten inyectar grandes volumenes de documentacion sin chunking agresivo.
- Investigacion sobre alineacion y censura: al ser una version "abliterated", sirve para estudiar el efecto de la eliminacion de salvaguardas en modelos multimodales, comparando con el modelo base original.
- Co-locacion de servicios auxiliares: los 16,5-17,5 GiB libres por nodo permiten ejecutar simultaneamente servidores de embeddings, rerankers o ComfyUI junto al modelo principal sin OOM.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento de inferencia del propio autor (no benchmarks academicos estandar):

| Metrica | Valor |
|---|---|
| Tiempo de arranque en frio | 33,7 s (lectura de cache de expertos de 81,2 GiB en 16,2 s) |
| Decodificacion mono-flujo (mediana) | 64,25 tok/s |
| Decodificacion mono-flujo (generacion de codigo) | hasta 90,51 tok/s |
| Decodificacion concurrente a 4 vias | 124,62 tok/s |
| Decodificacion concurrente a 4 vias (generacion estructurada) | hasta 153,58 tok/s |
| Prefill en frio (cached=0) a 8K | 2.134,8 tok/s |
| Prefill en frio (cached=0) a 32K | 2.184,4 tok/s |
| Prefill en frio (cached=0) a 78K | 2.152,0 tok/s |
| Needle in a haystack (32K y 78K, profundidades 0,25/0,50/0,75) | 6/6 (100% correcto) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 84,72 GiB de cache de rangos por nodo (footprint residente total de 89,92 GiB por nodo), sobre 128 GB de memoria unificada GB10.
- Hardware objetivo: 2x NVIDIA DGX Spark (GB10, 128 GB cada uno) en configuracion TP=2; el paquete esta disenado para este hardware concreto.
- GPU consumer: no cabe en GPU consumer convencional (RTX 4090, etc.) por el tamano total del modelo (167,99 GiB indexados) y la necesidad de doble nodo.
- Opciones de despliegue: motor TensorFold nativo (con script `download_and_build.sh`, servicio systemd y scripts watchdog del repositorio GitHub); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (64,25 tok/s mono-flujo, 124,62 tok/s a 4 vias, prefill ~2.150 tok/s).
- Memoria libre: 16,5-17,5 GiB de MemAvailable por nodo incluso con CONTEXT=250000, POOL=524288 y PARALLEL=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (TP2, 2,50 bpw) | no disponible (167,99 GiB indexados) | 250.000 | EXL3 2,50 bpw | MIT | Hugging Face + GitHub |
| vcruz305/DSV4.1-Flash-1017-DERISKED-EXL3-2.50bpw | mismo base | no disponible | EXL3 2,50 bpw | no disponible | Hugging Face |
| bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-2.5bpw | mismo base | no disponible | EXL3 2,5 bpw | no disponible | Hugging Face |
| drowzeys/keys-DeepSeek-V4.1-Flash-1017-Abliterated | mismo base | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los repositorios de origen del propio paquete, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada. La diferencia principal frente a la version de 2,9 bpw es el ahorro de unos 14 GiB de memoria unificada por nodo.

## Limitaciones y advertencias

- Cuantizacion muy agresiva (2,50 bpw): la perdida de calidad frente al modelo en BF16 no esta cuantificada en la informacion disponible.
- Version "abliterated"/"uncensored": se han sustituido tensores de atencion para eliminar rechazos, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apta para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; el contexto largo (250.000 tokens) puede aumentar la confusion si se inyecta informacion irrelevante.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Dependencia de hardware muy especifico: solo se documenta el despliegue en 2x DGX Spark (GB10) con el motor TensorFold; no hay soporte documentado para vLLM, llama.cpp u otros.
- Empaquetado parcial: el repositorio contiene solo 2 de 15 shards; el resto depende de hardlinks a otro repositorio, lo que puede romper la reproducibilidad si el repositorio de origen cambia o se elimina.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las licencias de los repositorios de origen (base_model) y las implicaciones legales de distribuir un modelo sin salvaguardas.
- Sin datos de benchmarks academicos: no se puede comparar su calidad con modelos similares de forma objetiva.
- Fecha de creacion futura (2026-11-09): los metadatos indican una fecha posterior a la actual, lo que sugiere posible manipulacion o error en los metadatos; conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/momokokong/DeepSeek-V4.1-Flash-1017-EXL3-2.50bpw-Abliterated-TensorFold-TP2
- GitHub (receta de despliegue y scripts): https://github.com/momokokong/DeepSeek-V4.1-Flash-1017-EXL3-2.50bpw-Abliterated-TensorFold-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de shards restantes: https://huggingface.co/vcruz305/DSV4.1-Flash-1017-DERISKED-EXL3-2.50bpw
- Repositorio de tensores no-expertos: https://huggingface.co/bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-2.5bpw
- Repositorio de tensores abliterated: https://huggingface.co/drowzeys/keys-DeepSeek-V4.1-Flash-1017-Abliterated
