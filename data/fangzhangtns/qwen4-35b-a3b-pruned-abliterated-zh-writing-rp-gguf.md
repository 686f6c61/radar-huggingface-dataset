# FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF

## Resumen

Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF es una distribucion cuantizada en formato GGUF de un modelo derivado de la familia Qwen4, concretamente del checkpoint huihui-ai/Huihui-Qwen4-35B-A3B-abliterated. Lo publica el usuario FangZhangTNS y esta orientado a escritura creativa en chino y a roleplay en entornos como SillyTavern, sobre hardware de consumo. La innovacion principal es un proceso de poda de expertos (expert pruning) que reduce los 256 expertos enrutados por capa a 160, manteniendo top-8 en la activacion, con el objetivo de que el modelo quepa en equipos con 8 GB de VRAM y entre 16 y 32 GB de RAM.

El modelo parte de una arquitectura MoE con 40 capas de atencion lineal hibrida (GDN) y 10 capas de atencion completa (QSA), ademas de una tabla de embeddings de vocabulario (PLE) que se distribuye en un segundo shard compartido entre todas las cuantizaciones. Segun la model card, la poda elimina de forma selectiva expertos asociados a programacion y a idiomas distintos del chino, preservando con alta precision las capas no expertas (atencion, enrutado, expertos compartidos y PLE). El resultado se ofrece en dos cuantizaciones, Q4_K_M y Q3_K_M, con un shard PLE comun de tipo IQ4_NL.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de poda de expertos aplicada a un MoE grande para hacerlo viable en GPUs de consumo; por otro, sirve como ejemplo de publicacion con estrategia de pesos abiertos pero proceso de poda y conjunto de evaluacion cerrados. La licencia declarada es Apache 2.0, aunque conviene revisar las condiciones del modelo base y del checkpoint abliterated del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas de atencion lineal GDN + 10 capas de atencion completa QSA, con tabla PLE de embeddings de vocabulario |
| Parametros totales | 35B nominales (denominacion del modelo base); no se detalla el recuento exacto tras la poda |
| Parametros activos | top-8 expertos por token (A3B en la denominacion del modelo base) |
| Longitud de contexto | Hasta 512K tokens en configuraciones de 32 GB RAM + 8 GB VRAM; 262K en 16-24 GB RAM + 8 GB VRAM; hasta 1M con penalizacion severa por volcado a disco |
| Tipos de cuantizacion | Q4_K_M (nucleo 14,08 GiB), Q3_K_M (nucleo 11,64 GiB); shard PLE en IQ4_NL (10,73 GiB) |
| Idiomas soportados | Chino (zh); capacidades en otros idiomas y programacion deliberadamente reducidas por la poda |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: nucleo cuantizado + shard PLE IQ4_NL) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combinan atencion lineal GDN (Gated Delta Network o similar) con 10 capas de atencion completa QSA, disenada para soportar contextos largos de forma nativa. Cada capa contiene 256 expertos enrutados con activacion top-8, ademas de expertos compartidos y una tabla PLE de embeddings de vocabulario que en esta distribucion se separa en un segundo shard GGUF de 10,73 GiB, identico entre cuantizaciones y reutilizable.

La intervencion de FangZhangTNS consiste en una poda de expertos por capa del 37,5 %, pasando de 256 a 160 expertos, guiada por el dominio objetivo: se eliminan expertos asociados a programacion y a idiomas no chinos, mientras que las capas no expertas (atencion, hiperconexiones, enrutado, expertos compartidos y PLE) se conservan en alta precision. El checkpoint de partida es la version abliterated de huihui-ai, que elimina los mecanismos de rechazo del modelo original. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales tras la poda; la model card indica explicitamente que el proceso de poda y el conjunto de evaluacion son cerrados. Como innovaciones tecnicas destacan la decodificacion especulativa DFlash2 (variante selq4, con unos 449 MiB de VRAM) y el modo de lectura directa de PLE desde NVMe (--ple-io direct), que evita cargar esa tabla en memoria del sistema.

## Capacidades

- Generacion de texto en chino con enfasis en escritura literaria y creativa.
- Roleplay multi-turno orientado a SillyTavern y frontends similares.
- Razonamiento logico cotidiano y conocimiento del mundo en chino.
- Plantilla de conversacion en chino embebida en los metadatos del GGUF.
- Protocolo reasoning_effort nativo, con guia hacia el razonamiento interno en chino (etiquetas think).
- Decodificacion especulativa mediante DFlash2 para acelerar la generacion.
- Compatibilidad con Strata, llama.cpp, LM Studio y koboldcpp.
- Capacidades de programacion y multilingues fuera del chino reducidas de forma deliberada por la poda de expertos; no deben asumirse como disponibles.

## Casos de uso

- Roleplay en local con SillyTavern: el modelo mantiene conversaciones multi-turno con contexto de hasta 262K-512K tokens, lo que permite conservar el historial completo de una partida larga sin resumir, sobre un equipo de 24-32 GB de RAM y 8 GB de VRAM.
- Escritura de novela y ficcion larga en chino: con 512K tokens de contexto en la configuracion de 32 GB RAM, se puede mantener un manuscrito extenso como referencia y generar continuaciones coherentes con el estilo y la trama previos.
- Asistente de narrativa interactiva en un juego de PC: integrado mediante llama.cpp o Strata, el modelo puede generar dialogos y descripciones en tiempo real a 90-130 tok/s en GPUs de 16 GB, suficiente para experiencias conversacionales fluidas.
- Prototipado de personajes conversacionales: la version abliterated evita rechazos en temas sensibles de ficcion, lo que facilita probar personajes con registros variados sin bloqueos del modelo base.
- Despliegue en equipos modestos: con Q3_K_M y 16 GB de RAM + 8 GB de VRAM se obtienen unos 103 tok/s de generacion y 3.600 tok/s de prefill, lo que permite usar el modelo como motor de escritura en un PC de gama media sin volcado de expertos a disco.
- Investigacion sobre poda de expertos: el checkpoint sirve como referencia practica para estudiar el impacto de reducir el numero de expertos en un MoE manteniendo top-8, comparando las dos cuantizaciones y el shard PLE compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta mediciones de velocidad y uso de recursos en Windows 11 con Strata q4_lite, con KV k8v4 y perfil de expertos expert-profile-zh-k160.bin:

| Configuracion | Cuantizacion | Contexto | Prefill 4K (tok/s) | Generacion T=0.7 (tok/s) | VRAM neta / working set |
|---|---|---:|---:|---:|---|
| Simulado 16 GB RAM + 8 GB VRAM | Q3_K_M | 262K | 3.623,3 | 103,1 | 6,86 GiB / 9,37 GiB |
| Simulado 24 GB RAM + 8 GB VRAM | Q4_K_M | 262K | 4.451,6 | 96,2 | 6,87 GiB / 11,99 GiB |
| Simulado 32 GB RAM + 8 GB VRAM | Q4_K_M | 512K | 3.211,3 | 90,0 | 6,90 GiB / 11,95 GiB |
| 16 GB VRAM nativa | Q4_K_M | 262K | 4.793,1 | 121,6 | 13,29 GiB / 5,31 GiB |
| 16 GB VRAM nativa | Q3_K_M | 262K | 3.784,7 | 125,8 | 12,59 GiB / 12,21 GiB |
| 8 GB VRAM forzando 1M (fuera de rango) | Q4_K_M | 1M | 663,9 | 46,3-66,1 | 7,15-9,24 GiB, con 42.000 lecturas a disco |

Las cifras de 8 GB VRAM son simulaciones sobre una RTX 5070 Ti con DDR5; la propia model card advierte que GPUs de arquitectura anterior (RTX 3060 Ti, 3070, 4060) y plataformas DDR4 rendiran por debajo, estimandose 35-65 tok/s en generacion.

## Requisitos de hardware

- VRAM: aproximadamente 6,9 GiB netos para las configuraciones de 8 GB con Q3_K_M o Q4_K_M y KV k8v4 con --kv-resident 20480; unos 13 GiB para Q4_K_M en 16 GB VRAM.
- RAM del sistema: 16 GB minimo para Q3_K_M con 262K de contexto; 24 GB para Q4_K_M con 262K; 32 GB para Q4_K_M con 512K. El shard PLE de 10,73 GiB se descarga una sola vez y puede leerse desde NVMe sin ocupar RAM.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB, RTX 5070 Ti para la configuracion nativa de 16 GB; RTX 3060 Ti, 3070 o 4060 de 8 GB como minimo con Q3_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB de VRAM combinadas con 16-32 GB de RAM, siempre que se acepten las cuantizaciones Q3_K_M o Q4_K_M.
- Opciones de despliegue: Strata (q4_lite 0.1.77 o superior, con --ple-io direct y --kv k8v4), llama.cpp, LM Studio y koboldcpp.
- Latencia y throughput: prefill de 3.200-4.800 tok/s y generacion de 90-132 tok/s en las configuraciones probadas; en hardware antiguo se estima 35-65 tok/s. El uso de DFlash2 anade unos 449 MiB de VRAM y mejora la decodificacion frente a MTP nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP (este) | 35B nominales, 160 expertos por capa, top-8 | 262K-512K | Q4_K_M, Q3_K_M + PLE IQ4_NL | Apache 2.0 | Podado para chino y roleplay; 8 GB VRAM viable |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (base) | 35B, 256 expertos, top-8 | Contexto nativo del Qwen4 base | Multiples (incluye UD-Q4_K_M de 22 GiB) | Apache 2.0 | Sin poda; requiere mas RAM/VRAM para contexto largo |
| Qwen3.8-Flash-Next REAP V2 ZH (mismo autor) | No disponible | No disponible | GGUF | No disponible | Pensado para equipos de 32-64 GB RAM; mayor escala |
| Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP (mismo autor) | 35B nominales, podado | No disponible | GGUF | Apache 2.0 | Variante en ingles del mismo proceso de poda |

## Limitaciones y advertencias

- La poda elimina expertos de programacion e idiomas no chinos: el rendimiento en codigo y en lenguas distintas del chino sera notablemente inferior al del modelo base y no debe evaluarse con los estandares del Qwen4 original.
- El checkpoint es abliterated, lo que elimina los rechazos del modelo alineado; en produccion implica riesgo de generar contenido inapropiado y requiere filtros externos si se expone a usuarios.
- Riesgo de alucinacion propio de un modelo de 35B con contexto muy largo: a mayor ventana, mayor probabilidad de perder detalles del historial.
- Las cifras de velocidad para 8 GB VRAM son simulaciones sobre una RTX 5070 Ti; en GPUs mas antiguas y DDR4 el rendimiento real sera inferior al reportado.
- Forzar 1M de contexto en 8 GB de VRAM provoca volcado de expertos a disco (decenas de miles de lecturas) y degrada la generacion a 46-66 tok/s.
- El proceso de poda y el conjunto de evaluacion son cerrados; no es posible reproducir la seleccion de expertos ni auditar la calidad con benchmarks publicos.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base Qwen4 y del checkpoint huihui-ai antes de un uso comercial.
- El modelo esta pensado para un solo idioma y un dominio concreto; su uso como modelo generalista no esta respaldado por la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Repositorio GitHub: https://github.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP
- Variante en ingles: https://github.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP
- Coleccion de modelos en HF: https://huggingface.co/collections/FangZhangTNS/qwen4-35b-a3b-pruned-writing-and-rp-16g-24g-32g8g-6b1de9b398d9f84219c4c726
- ModelScope: https://modelscope.cn/models/FangZhangTNS/Qwen4-35B-A3B-ZH-Writing-RP-GGUF
- Espejo HF-Mirror: https://hf-mirror.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF
- Serie REAP V2 para equipos de 32-64 GB: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2
