# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3 es una cuantizacion EXL3 (`mul1` codebook) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario joaosump. Se trata de una cuantizacion altamente agresiva, con un presupuesto efectivo de 2.244 bpw en losExpertos enrutados (152,5 GB) y anchos por experto variables entre 1,5 y 3 bits, disenada para ejecutarse con todos los expertos residentes en 56 GB de VRAM mas 110 GB de RAM, sin lecturas NVMe incluso a 1M de contexto. El modelo es multimodal (image-text-to-text) y de arquitectura MoE, con 80.534.106.480 parametros totales segun metadatos del Hub.

La relevancia de esta publicacion radica en la mejora respecto a la version v2 del mismo autor: reduce la divergencia KL top-256 respecto al modelo original de 0,0816 a 0,0768 (−6%), a costa de una penalizacion de velocidad de decodificacion de aproximadamente el 3-4% (74,1 tok/s frente a 77,2 tok/s en condiciones medidas). La cuantizacion mantiene en 6 bpw la atencion, expertos compartidos y LM head, asi como el tower de vision en BF16, y reasigna bits segun la sensibilidad y la frecuencia de enrutado de cada experto.

La licencia es MIT, heredada del modelo base, y el formato de pesos es safetensors con la libreria exllamav3. El repo ocupa 161,2 GB e incluye el tokenizador, plantilla de chat y ficheros de configuracion de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del tipo deepseek_v41, con tower de vision BF16 |
| Parametros totales | 80.534.106.480 (metadatos del Hub) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | hasta 1M de contexto en la configuracion medida por el autor |
| Tipos de cuantizacion | EXL3 (`mul1` codebook): 1,5 bpw / 2 bpw / 2,5 bpw / 3 bpw por matriz de experto; 6 bpw en atencion, expertos compartidos y LM head; embedding, router y normas sin cuantizar; tower de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (42 shards de `model-00001-of-00042` a `model-00042-of-00042`, mas dos shards Engram externos) |
| Presupuesto efectivo expertos enrutados | 2,244 bpw |
| Tamano del repo | 161,2 GB |
| Libreria | exllamav3 (validado en Luma del autor; no probado end-to-end en ExLlamaV3 ni TabbyAPI por el autor) |
| Pipeline | image-text-to-text |
| Descargas / likes | 84 descargas / 0 likes |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura deepseek_v41, un transformer con capas MoE enroutadas y expertos compartidos. La cuantizacion EXL3 `mul1` aplica un presupuesto global por experto: el planificador que asigna bits usa la fraccion de enrutado, la sensibilidad medida por capa y el error de cada candidato, permitiendo hasta dos pares de anchos por capa. El reparto resultante es heterogeneo: 5.330 expertos en 3/3 bpw (capas 7-38), 4.485 en 2/2 bpw (capas 8-15, 17, 19 y 23-33), 3.359 en 1,5/1,5 bpw (capas 0, 2-6, 20-22 y 34-39), 1.273 en 1,5/2 bpw, 607 en 2/3 bpw, 211 con gate/up a 2,5 bpw y down a 3 bpw, y algunos expertos tomados byte-identicos de v1 y lucataco.

La calibracion del cuantizador ExLlamaV3 1.7.4 empleo 229.264 tokens con la mezcla por defecto de ExLlamaV3 mas conversaciones de codigo agentico. Respecto a v2, se anadieron 3.315 expertos en 1,5 bpw en capas donde el planificador obtuvo mayor ganancia por experto, y los bytes liberados se destinaron a proyectores down a 3 tpw en 6.190 expertos (frente a 4.003 en v2). Atencion, expertos compartidos, LM head (6 bpw), embedding, router, normas y tower de vision (BF16) son byte-identicos a v1 y v2.

Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. Las tablas Engram se mantienen externas y deben descargarse del modelo original de DeepSeek.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con soporte de contexto muy largo (hasta 1M de tokens segun la medicion del autor).
- Capacidades multimodal image-text-to-text, con tower de vision en BF16 sin cuantizar.
- Generacion de codigo y conversaciones de programacion agentica; el autor reporta 48/48 ejecuciones superadas en una suite de 12 tareas agenticas a traves del servidor (62,4 tok/s).
- Soporte de pensamiento agentico multi-paso implicito en las conversaciones de codigo agentico usadas para calibrar y evaluar.
- Capacidades indicadas en los tags de Hugging Face: `conversational`, `image-text-to-text`.
- No se documenta tool calling / function calling en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de codigo agentico en produccion: el modelo puede mantener conversaciones de programacion de varios turnos con prompts de 15K+ tokens y encadenar tareas multi-paso, con una decodificacion de 74,7 tok/s medida en conversaciones reales de codigo. Es adecuado por su calidad de generacion tras cuantizacion agresiva y porque agrupa los expertos mas enrutados con 3 bits.
- Despliegue en contexto largo (1M tokens): el diseno "sin lecturas NVMe" con 56 GB de VRAM y 110 GB de RAM permite atender consultas sobre documentos extensos sin penalizacion de disco, apto para analisis de repositorios o corpus largos.
- Atencion al cliente multimodal: al soportar image-text-to-text y conversaciones multi-turno con contexto largo, puede gestionar casos donde el cliente adjunta capturas o imagenes junto con texto.
- Inferencia en hardware mixto de consumo: la combinacion RTX 5090 + RTX 3090 + DDR5 indica que el modelo cabe en un equipo de escritorio con mucha RAM, util para researchers que no tienen un cluster de A100/H100.
- Evaluacion e investigacion de tecnicas de cuantizacion: los ficheros `expert_map.json`, `quantization_config.json` y las tablas de error por experto permiten reproducir y analizar el impacto de anchos variables por experto, valido como referencia metodologica.
- Servidor de inferencia local para agentes autonomos: el autor reporta una suite de 12 tareas agenticas servidas por Luma con 48/48 ejecuciones pasadas, lo que lo hace candidato para entornos de automatizacion local con presupuesto de VRAM limitado.
- Analisis de imagenes y documentos tecnicos: el tower de vision BF16 sin cuantizar conserva la calidad de percepcion visual y puede combinarse con el contexto largo para revision de diagramas y documentacion.

## Benchmarks y rendimiento

El autor publica metricas de calidad y velocidad comparando v3 con v2 y con el modelo MXFP4 sin perdida, medidas en Luma sobre RTX 5090 (32 GB) + RTX 3090 (24 GB) + 128 GB DDR5:

| Metrica | v2 | v3 (este repo) |
|---|---:|---:|
| Lucebox KL (top-256) frente a MXFP4 original | 0,0816 | 0,0768 |
| Perplejidad, conversaciones reales de codigo (64 × 2.048 tokens) | 9,672 | 9,549 |
| Perplejidad, conjunto agentico (16 × 1.024 tokens) | 5,200 | 5,265 |
| Expertos en NVMe | 0 | 0 |
| Decodificacion agentica en caliente | 77,2 tok/s | 74,1 tok/s |
| Decodificacion en conversaciones reales de codigo tras prompts de 15K | 77,4 tok/s | 74,7 tok/s |
| Suite agentica via servidor (12 tareas) | 64,5 tok/s | 62,4 tok/s, 48/48 ejecuciones pasadas |

Error medio de salida por experto en sus tokens enrutados, relativo a los expertos MXFP4 oficiales (menor es mejor, media sobre 32 expertos muestreados por capa):

| Cuantizacion | 1,5-bit | 2-bit | 3-bit |
|---|---:|---:|---:|
| Este repo | 7,08 | 3,25 | 0,74 |
| lucataco 2.9bpw (ExLlamaV3 por defecto, 512K tokens) | - | 3,42 | 0,90 |
| LibertAIDAI 2.9bpw | - | 3,65 | 0,95 |
| Avifenesh 2.8bpw | - | 3,77 | 0,95 |
| v1 (cuenta del autor, affinity-weighted) | - | 4,16 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 56 GB de VRAM para mantener todos los expertos residentes, mas 110 GB de RAM adicional (arena). En la medicion del autor, 3.719 expertos se colocan en VRAM (mas 488 prestados entre prompts) y 11.641 en una arena de 109,5 GB de RAM.
- GPU recomendadas segun la configuracion medida: RTX 5090 (32 GB) + RTX 3090 (24 GB) con 128 GB DDR5 es el setup de referencia. Tambien se cita en el ecosistema la configuracion dual RTX PRO 6000 (modelo `diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000`).
- Cabe en GPU de consumo si se combina con RAM del sistema abundante: dos GPUs de consumo con 56 GB combinados y 128 GB DDR5. No cabe en una unica GPU de consumo.
- Opciones de despliegue: Luma (motor del autor, donde se validaron las cifras); exllamav3 1.7.4 (formato compatible, no probado end-to-end por el autor); TabbyAPI (no probado por el autor).
- Rendimiento: 74,1 tok/s en decodificacion agentica en caliente, 74,7 tok/s tras prompts de 15K tokens, 62,4 tok/s de media en suite agentica de 12 tareas via servidor.
- Nota: los shards Engram `model-00047-of-00048` y `model-00048-of-00048` deben descargarse aparte del modelo base de DeepSeek y colocarse junto a los shards.

## Comparativa con modelos similares

| Modelo | Parametros/BPW | Contexto | Calidad (KL top-256 o error experto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (v3 EXL3 2.25bpw) | 80,5B totales, 2,244 bpw efectivos | 1M | KL 0,0768; error 2-bit 3,25 | MIT | Hugging Face (exllamav3) |
| v2 del mismo autor | mismos totales, mismo tamano | 1M | KL 0,0816; error 2-bit no disponible | MIT | Hugging Face |
| lucataco DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw | 2,9 bpw | no disponible | error 2-bit 3,42; 3-bit 0,90 | MIT | Hugging Face |
| diffbot DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 | 3 bpw | no disponible | referencia (3-bit) | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (original MXFP4) | 80,5B totales, MXFP4 | no disponible | referencia sin perdida | MIT | Hugging Face |

## Limitaciones y advertencias

- Cuantizacion muy agresiva: los expertos en 1,5 bpw tienen un error de salida de 7,08 frente a los 0,74 de los de 3 bpw, segun la metrica interna del autor; puede degradar tareas que dependan de esos expertos.
- La perplejidad en el conjunto agentico empeora ligeramente respecto a v2 (5,265 frente a 5,200), aunque mejora en conversaciones reales de codigo (9,549 frente a 9,672).
- Velocidad aproximadamente 3-4% inferior a v2 por mayor tamano de los expertos en 3 bits y menor numero de ellos en VRAM.
- Validacion limitada: solo se ha validado end-to-end en Luma (motor del autor); no esta probado en ExLlamaV3 ni TabbyAPI, lo que reduce la garantia para despliegues en otros stacks.
- Dependencia de ficheros externos: los shards Engram deben descargarse del modelo base de DeepSeek; sin ellos la carga falla.
- Requisitos de hardware muy altos en RAM (110 GB de arena) y VRAM (56 GB), no aptos para equipos modestos.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; son los heredados del modelo base de DeepSeek, no analizados por el autor.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT heredada: permite uso comercial, pero el usuario debe respetar las condiciones del modelo base de DeepSeek.
- Integridad de tensores: algunos expertos provienen byte-identicos de v1 y lucataco, no regenerados por el autor; el `expert_map.json` documenta la procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision del modelo base citada: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Version anterior (v2): https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v2
- v1: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw
- Motor Luma: https://github.com/joaosump/luma
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Cuantizacion comparable de lucataco: https://huggingface.co/lucataco/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Cuantizacion comparable de diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
