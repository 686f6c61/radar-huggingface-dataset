# dangermoose/Qwen4-35B-A3B-HX6

## Resumen

Qwen4-35B-A3B-HX6 es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario dangermoose bajo licencia Apache 2.0. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 30.650.804.883 parametros totales almacenados en safetensors, del cual solo una fraccion se activa por token gracias al enrutamiento top_k=8 sobre 256 expertos. El checkpoint incorpora ademas una torre de vision de 27 capas y una tabla de embeddings N-gram por capa (PLE) de 20,48B de parametros, lo que explica que el repositorio ocupe 52,2 GB pese a que el nucleo activo en GPU se reduce a unos 30 GB.

El problema que aborda es el del tramo de 6-8 bits, donde el autor sostiene que el ecosistema no ha evolucionado mucho: FP8 (E4M3) y MXFP8 gastan 4 de sus 8 bits en exponente y dejan solo 3 bits de mantisa, con un techo de SQNR de pesos de aproximadamente 31,5 dB, y presentan peculiaridades de hardware en Ada (SM89) y Blackwell consumer (SM120). La propuesta es HexInt6 (HX6), un codebook entero simetrico de 6 bits en [-31, 31] combinado con rotacion Hadamard block-diagonal offline (RHT-128) y clipping mse_grid, sin calibracion.

La relevancia actual radica en que ofrece, segun el autor, una fidelidad cercana a BF16 con un nucleo en GPU de 27,90 GiB (29,96 GB), un 57,8% menor que BF16 y un 22,3% menor que MXFP8, manteniendo la torre de vision intacta y habilitando decodificacion especulativa mediante una capa MTP en BF16 exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion QSA, capas GDN, shared experts, hyper-connections y torre de vision ViT de 27 capas; incluye capa MTP para decodificacion especulativa |
| Parametros totales | 30.650.804.883 (segun safetensors); el autor desglosa 32,21B en expertos enrutados, 1,27B en columna densa L4-39, 0,86B en capa MTP y 20,48B en tabla PLE |
| Parametros activos | 256 expertos con top_k=8 (3,125% de expertos enrutados leidos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HexInt6 (HX6) en expertos MoE enrutados (6,125 bpw); HexInt8 (HX8) en columna densa L4-39 (8,125 bpw); BF16 exacto en nucleo sensible y vision; FP8 E4M3 en tabla PLE; BF16 en capa MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (49 shards, 48,61 GiB / 52,20 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas, 256 expertos enrutados y top_k=8, que combina atencion QSA con capas GDN y shared experts en la columna densa de las capas L4-39. Incorpora hyper-connections y una torre de vision de 27 capas en BF16, ademas de una capa MTP (Multi-Token Prediction) de 0,86B en BF16 exacto que actua como draft para decodificacion especulativa. La tabla PLE de la capa 1 contiene 20,48B de parametros en FP8 E4M3 y puede residir en RAM de host o en disco.

La cuantizacion es el elemento diferenciador. HexInt6 sustituye los bits de exponente de FP8 por un codebook entero simetrico de 6 bits en [-31, 31], empaquetado como 16 valores de 6 bits en 3 uint32 mas una escala FP16 por bloque de 128 pesos (6,125 bpw). Antes de cuantizar se aplica una rotacion Hadamard block-diagonal RHT-128 con vector de signos Rademacher determinista, que reparte los outliers de cola pesada en bloques gaussianos y es invariante a tensor parallelism sin colectivos extra. El escalado se obtiene con un grid de clipping mse_grid de 8 puntos (r en [0,72, 1,00]) optimizado por MSE por bloque, en lugar del amax/31 naive. Las capas densas L4-39 se cuantizan a HexInt8 (INT8 g128 + RHT-128 + mse_grid, 8,125 bpw, 43,93 dB de SQNR agregado) porque se leen en el 100% de los tokens. Los pesos empaquetados se descomprimen sin ramas a s8 para prefill INT8 a INT32 en tensor cores (W6A8) y se ensanchan a FP32 para FMA contra activaciones BF16 en decode limitado por ancho de banda (W6A16). El autor indica que probo 16 familias de formato en 55 ejecuciones completas de 40 capas contra el profesor BF16 antes de fijar el diseno.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text: la torre de vision de 27 capas se conserva en BF16 exacto, por lo que las capacidades multimodales no se degradan por la cuantizacion.
- Razonamiento de varios pasos y soporte de agentes, segun las capacidades del modelo base (no detalladas en la informacion disponible).
- Tool calling y function calling: no confirmado explicitamente en la informacion proporcionada; depende del modelo base.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante la capa MTP en BF16 exacto incluida en el checkpoint.
- Ejecucion dual W6A8 (prefill en tensor cores INT8) y W6A16 (decode en FMA FP32), seleccionable por el motor de inferencia.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en dos RTX 4090 D: el nucleo en GPU de 27,90 GiB permite servir el modelo con TP2 en 48 GB de VRAM por GPU, manteniendo vision activa y una capacidad de KV en VRAM de 2,38M tokens, adecuado para asistentes que procesan imagenes y texto en conversaciones largas.
- Atencion al cliente con documentos escaneados: la torre de vision en BF16 exacto y el contexto extenso permiten ingerir capturas, facturas o formularios junto al historial de conversacion sin degradar la lectura de texto en imagen.
- Prefill intensivo en servidor: el modo W6A8 ejecuta GEMMs en tensor cores INT8 a INT32, lo que resulta adecuado para pipelines de resumen o clasificacion por lotes donde domina el coste de prefill.
- Decodificacion de baja latencia en consumer: el modo W6A16 y la capa MTP permiten generar texto a velocidades superiores a MXFP8 (1,35x-1,37x M1 y 1,18x-1,23x M8 en SM121) en estaciones con una sola GPU, util para prototipado interactivo.
- Investigacion en cuantizacion: el formato HexInt6 esta completamente especificado y es calibration-free, por lo que sirve como banco de pruebas para implementar el esquema en vLLM, SGLang, llama.cpp o TensorRT-LLM y comparar SQNR y KLD contra FP8 y MXFP8.
- Razonamiento agentico con herramientas sobre imagenes: combinando vision, contexto largo y la capa MTP para acelerar la generacion de planes intermedios en bucles de agente.
- Evaluacion de fidelidad frente a BF16: el checkpoint incluye metricas de KLD etapa 0 (0,0284-0,0299 frente a 0,0211 del profesor) y Vision 24/24, lo que permite usarlo como referencia en estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

| Formato | Nucleo GPU | vs BF16 | vs MXFP8 | KLD etapa 0 vs BF16 | Vision (4 brazos SM89) | Velocidad decode |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (profesor) | 66,09 GiB (71,0 GB) | — | +30,20 GiB | 0,0211 (suelo B=1) | — | 1,00x |
| MXFP8 (eidonix) | 35,89 GiB (38,5 GB) | -45,7% | — | 0,0414 (59,6% VisMatch) | 23/24 | 1,00x base MXFP8 |
| HexInt6 (HX6/HX8) | 27,90 GiB (30,0 GB) | -57,8% | -7,99 GiB (-22,3%) | 0,0284-0,0299 (-28% a -32%) | 24/24 (6/6 todos los brazos) | 1,35x-1,37x M1 / 1,18x-1,23x M8 SM121 MoE; +0,9% a +17,3% en 16/16 metricas SM89 TP2 |

Datos adicionales aportados por el autor: capacidad KV en VRAM con 2x RTX 4090 D 48 GB en TP2 de 1,94M (MXFP8) a 2,38M tokens (+22,4%), o 2,36M con offload a RAM y NVMe. Throughput SM89 TP2 en prosa de 264 tok/s (cifra truncada en la informacion disponible). SQNR medido: 31,62 dB en expertos HX6, 43,93 dB en columna densa HX8 y 31,57 dB en la tabla PLE en FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: 27,90 GiB (29,96 GB) para el nucleo en GPU; la tabla PLE de 19,07 GiB puede residir en RAM de host o en disco, y la capa MTP anade 1,60 GiB en BF16.
- Configuracion de referencia del autor: dos RTX 4090 D de 48 GB en TP2 (SM89), con capacidad KV de 2,38M tokens solo en VRAM.
- Variante en desarrollo para una unica DGX Spark (SM121).
- Cabe en GPU consumer de gama alta: el nucleo de 30 GB encaja en una RTX 5090 de 32 GB o en dos RTX 4090 de 24 GB con TP2, aunque la PLE requiere offload.
- Opciones de despliegue: las ramas de referencia Flare / CUDA del autor; el formato esta pensado para implementarse en vLLM, SGLang, llama.cpp, TensorRT-LLM o motores propios. No se confirma soporte nativo en Ollama ni TGI.
- Latencia y throughput: 264 tok/s en prosa sobre SM89 TP2 (dato truncado); en SM121 se reporta 1,35x-1,37x (M1) y 1,18x-1,23x (M8) frente a la base MXFP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nucleo en GPU | KLD vs BF16 | Vision | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B-HX6 | 30,65B (activos top_k=8 de 256 expertos) | no disponible | 27,90 GiB | 0,0284-0,0299 | 24/24 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | 30,65B | no disponible | 66,09 GiB | 0,0211 (suelo) | referencia | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MXFP8 (eidonix) | 30,65B | no disponible | 35,89 GiB | 0,0414 | 23/24 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor; no se dispone de datos de otros modelos de tamano o tarea comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- El autor reconoce que su stack de serving es solo un punto de partida; el soporte en vLLM, SGLang, llama.cpp o TensorRT-LLM no esta confirmado y requiere implementar el formato HexInt6.
- La variante para DGX Spark (SM121) esta en desarrollo activo, no finalizada.
- La tabla PLE de 19,07 GiB en FP8 necesita RAM de host o disco, lo que anade latencia y complejidad operativa frente a un checkpoint puramente en VRAM.
- KLD etapa 0 de 0,0284-0,0299 frente al suelo de 0,0211 del profesor BF16: existe degradacion medible, aunque menor que la de MXFP8 (0,0414).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan del modelo base Qwen4-35B-A3B.
- Idiomas soportados no declarados en la model card ni en los metadatos.
- Longitud de contexto no especificada, lo que impide planificar cargas de contexto largo con precision.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado; conviene validar la fidelidad en el dominio de produccion antes de desplegar.
- Las cifras de rendimiento proceden del propio autor y de hardware especifico (SM89 y SM121); no se han replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dangermoose/Qwen4-35B-A3B-HX6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Comparativa MXFP8: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
- Paper referenciado en los tags: arxiv:2510.25602 (https://arxiv.org/abs/2510.25602)
