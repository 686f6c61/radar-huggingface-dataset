# ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt es una cuantizacion EXL3 de 5.05 bits por peso (bpw) del modelo Qwen4-35B-A3B-Unbound, un derivado descensurado (uncensored) del Qwen4-35B-A3B original de Alibaba Qwen. La publica el usuario ncls-p empaquetada como un unico fichero autocontenido `.basalt` para el motor de inferencia Basalt (jesdga95/basalt v0.7.1+), orientado a GPU Blackwell como la RTX 5090.

El modelo base es un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con capacidades multimodales (imagen, video y texto) y protocolo de chat nativo Qwen4. Esta version cuantizada mantiene los 256 expertos enrutados de las 40 capas completamente residentes en 32 GB de VRAM (21,1 GiB de huella GPU), dejando unos 10 GiB libres para cache KV int8 de hasta 1M de contexto y 16 slots concurrentes.

La relevancia de esta ficha radica en que combina cuantizacion de alta fidelidad (SQNR medio de 55,12 dB, similitud coseno de 0,999955) con decodificacion especulativa dual integrada (DFlash 2 de RadixArk y MTP 1207 de Qwen), alcanzando hasta 1.042 tok/s en generacion estructurada sobre una RTX 5090. Es una opcion practica para desplegar un MoE multimodal de 35B en hardware de consumo con latencia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDN/QSA, hyper-connections y torre de vision (qwen3vl_merger) |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo base) |
| Longitud de contexto | Hasta 1M con cache KV int8 en 32 GB VRAM; benchmarkeado a 131.072 tokens |
| Tipos de cuantizacion | EXL3 5.05 bpw (expertos enrutados, codebook mul1), int8 per-row (dense, lm_head), FP8 E4M3 (hyper-connections), Q8_0 (PLE n-gram table y token_embd) |
| Idiomas soportados | No disponible (el modelo base hereda el soporte multilingue de Qwen4; incluye correccion nativa de Hanzi) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor unico autocontenido, 46,79 GB / 43,58 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa. Incorpora atencion con mecanismos GDN y QSA, hyper-connections, un modulo PLE (probablemente positional/lookup embedding) con tabla n-gram de 128 dimensiones, y una torre de vision y video (qwen3vl_merger) que le otorga capacidades multimodales nativas. El protocolo de chat es el nativo de Qwen4, con niveles de esfuerzo de razonamiento (xhigh, high, low, off) y soporte de tool calling.

Esta version cuantizada se genera con ExLlamaV3 1.7.0 (dev) en una sola pasada desde el checkpoint BF16 verificado (`--one-copy`), evitando doble redondeo. Los 30.973 tensores cuantizados se calibran con 512K tokens (250 x 2048) y Hessianos de afinidad MoE por experto. El paquete incluye dos drafters especulativos embebidos: DFlash 2 de RadixArk (proyecciones Q8_0, conv/selector BF16) y el MTP 1207 de Qwen con draft_vocab. La tabla PLE n-gram Q8_0 (20,3 GiB) reside en RAM del host o se transmite desde NVMe, no en VRAM.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno con contexto largo (hasta 1M tokens con cache KV int8).
- Capacidades multimodales: entrada de imagen y video mediante la torre de vision qwen3vl_merger.
- Tool calling / function calling segun el protocolo nativo de chat Qwen4.
- Razonamiento multi-paso con niveles de esfuerzo configurables (xhigh, high, low, off).
- Decodificacion especulativa integrada con DFlash 2 y MTP 1207 para acelerar generacion.
- Capacidades multilingues heredadas del modelo base, con correccion nativa de Hanzi preservada en el lm_head.
- Comportamiento descensurado: sigue instrucciones que el Qwen4-35B-A3B original rechaza, sin capa de seguridad anadida.

## Casos de uso

- Atencion al cliente automatizada: con hasta 1M de contexto y 16 slots concurrentes, puede gestionar conversaciones multi-turno muy largas y mantener historial completo sin truncar, sobre una unica RTX 5090.
- Generacion de codigo en produccion: el modo estructurado alcanza 1.042 tok/s con DFlash 2, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generacion de tests y revision de parches con latencia baja.
- Procesamiento de documentos multimodales: la torre de vision permite extraer informacion de imagenes y videos ademas de texto, util para digitalizacion de facturas, informes escaneados o analisis de capturas.
- Agentes autonomos con tool calling: el soporte nativo de function calling y razonamiento multi-paso con esfuerzo configurable lo hace adecuado para orquestacion de tareas con llamadas a APIs externas.
- Analisis de repositorios de codigo extensos: la ventana de 1M tokens permite cargar arboles de proyecto completos para refactorizacion o auditoria sin chunking agresivo.
- Investigacion sobre alineacion y seguridad: al ser una variante descensurada, sirve para estudiar comportamientos del modelo sin capas de rechazo, siempre con moderacion externa propia.
- Despliegue en estacion de trabajo unica: el paquete autocontenido y la huella de 21,1 GiB en GPU permiten ejecutar un MoE de 35B multimodal en una sola RTX 5090 sin cluster.

## Benchmarks y rendimiento

Datos medidos en 1x NVIDIA GeForce RTX 5090 (32 GB), Intel Core Ultra 9 285K, 64 GB DDR5, Basalt v0.7.1, con cache KV int8, PLE en RAM y contexto maximo de 131.072.

| Benchmark | Sin drafter | MTP 1207 | DFlash 2 | Stock EXL3 5.05bpw con DFlash 2 |
|---|---:|---:|---:|---:|
| Decode conversacion (tg conv) | 283 t/s | 493 t/s | 504 t/s | 510 t/s |
| Decode estructurado (tg struct) | 280 t/s | 940 t/s | 1.042 t/s | 997 t/s |
| Decode prosa (tg prose) | 283 t/s | 405 t/s | No disponible | No disponible |

Fidelidad de cuantizacion EXL3 frente a BF16 (30.973 tensores, 40 capas):

| Metrica | Media | Mejor | Peor |
|---|---:|---:|---:|
| SQNR por capa | 55,12 dB | 77,56 dB | 47,96 dB |
| Similitud coseno por capa | 0,999955 | 0,999991 | 0,999909 |
| Error relativo Frobenius (RFN) | 0,00646 (0,65%) | 0,00261 (0,26%) | 0,01683 (1,68%, capa L22) |
| proxy_err por tensor (n=30.973) | 0,000389 | mediana 0,000302 | p99 0,000966 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,1 GiB de huella GPU con todos los expertos residentes; el resto hasta 32 GB queda libre para cache KV int8 y slots concurrentes.
- RAM del host: la tabla PLE n-gram Q8_0 ocupa 20,3 GiB y reside en RAM (`--ple-io ram`) o se transmite desde NVMe (`--ple-io direct`).
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) es el objetivo declarado y benchmarkeado; GPUs Blackwell en general. No se documenta soporte para A100, H100 ni otras arquitecturas en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no se garantiza en GPUs de 24 GB por la huella de 21,1 GiB mas cache KV.
- Opciones de despliegue: Basalt v0.7.1+ (jesdga95/basalt) es el unico motor soportado por el formato `.basalt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (hasta 1.042 tok/s en estructurado, 504 tok/s en conversacion con DFlash 2).
- Almacenamiento: fichero de 46,79 GB; se recomienda NVMe si se usa `--ple-io direct`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode struct) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound EXL3 5.05bpw (este) | 35B MoE (3B activos) | hasta 1M | 1.042 t/s (DFlash 2) | Apache-2.0 | Hugging Face, formato .basalt |
| Qwen4-35B-A3B-Unbound stock EXL3 5.05bpw | 35B MoE (3B activos) | hasta 1M | 997 t/s (DFlash 2) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B MoE (3B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo descensurado: sigue instrucciones que el Qwen4-35B-A3B original rechaza y no incorpora capa de seguridad; no debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de veracidad.
- Requiere el motor Basalt v0.7.1+ especificamente; no es portable a otros runtimes sin reconversion.
- La tabla PLE de 20,3 GiB debe residir en RAM o NVMe, lo que exige al menos 64 GB de RAM recomendados para evitar cuellos de botella.
- El contexto maximo de 1M depende de la cache KV int8 y de dejar ~10 GiB libres de VRAM; reducirlo afecta al numero de slots concurrentes.
- No se documentan idiomas soportados explicitamente ni evaluaciones multilingues.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento descensurado recae en el desplegador.
- Solo se ha benchmarkeado en RTX 5090; el rendimiento en otras GPUs es no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt
- Modelo base (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep: https://nokeep.ai
