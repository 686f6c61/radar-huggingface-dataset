# dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4

## Resumen
DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4 es una cuantizacion mixta JANGHT (Trellis JANGT + Hadamard-32 JANGH) publicada por dealignai sobre el checkpoint abliterado DeepSeek-V4.1-Flash-1214-UNCENSORED. Se trata de un modelo MoE vision-language con 40 capas y 384 expertos enrutados por capa (15.360 expertos en total, sin poda), disenado para ejecutarse en memoria unificada de 128 GB con precisiones de 1 a 2.5 bits por peso en los expertos.
La release destaca por su eficiencia: el nucleo cargado ocupa 94,58 GiB (101,56 GB) a 1.430 bits/peso, con las tablas n-grama Engram (189,13 GiB) transmitidas desde SSD bajo demanda, lo que permite inferencia en un DGX Spark, una o dos RTX PRO 6000 o un Mac con 128 GB de memoria unificada. Incluye un borrador especulativo DSpark de tres etapas (2,60 GiB) que el autor cifra en mas de 100 tok/s en generacion de codigo.
Es relevante ahora porque combina contexto nativo de 1M tokens, tool calling, razonamiento multimodal con cuatro modos de esfuerzo y una cuantizacion recalibrada con 1.681 trayectorias (3,41M tokens y 78 imagenes) para reducir la perdida KL frente al modelo original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-language, 40 capas y 384 expertos enrutados por capa (15.360 expertos), con modulo Engram (tablas n-grama) |
| Parametros totales | No disponible (la model card no indica el recuento de parametros; el calculo de bpw se refiere a parametros BF16 de origen) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (nativo, etiqueta "1m-context") |
| Tipos de cuantizacion | Mixta JANGHT: expertos enrutados JANGT de 1 a 2.5 bits con rotacion Hadamard, atencion y expertos compartidos en MXFP8, embeddings y lm_head en GPTQ q6/g64, vision tower y aligner en GPTQ q6/g64 |
| Idiomas soportados | Ingles, chino, espanol, frances, ruso y tailandes |
| Licencia | dealignai-community-v0.3 |
| Formato de pesos | Safetensors (43 shards de 16 KiB alineados) con libreria mlx |

## Arquitectura y entrenamiento
El modelo es una variante MoE multimodal (pipeline image-text-to-text) con 40 capas y 384 expertos enrutados por capa, sin expertos eliminados, mas expertos compartidos y un indexador/compresor de atencion. Las proyecciones de atencion, expertos compartidos y Engram se reempaquetaron en MXFP8 sin recuantizacion; los expertos enrutados recibieron una asignacion de bits por unidad (`gate_proj`/`up_proj` con 12 expertos a 1.5 bits y 28 a 1 bit; `down_proj` con 3 a 2.5, 9 a 2, 17 a 1.5 y 11 a 1 bit) optimizada mediante programacion dinamica KL exacta. El checkpoint base fue una abliteracion del modelo DeepSeek-V4.1-Flash-1214.
La cuantizacion se recalibro con 1.681 trayectorias multidominio (3,41M tokens y 78 imagenes) que cubren seguridad ofensiva, ingenieria de software multilenguaje, diseno frontend, flujos agenticos de Terminal-Bench, matematicas de competicion y recuperacion en contexto largo, en los cuatro modos de razonamiento (`off`, `low`, `high`, `max`). Ademas se incluye un borrador especulativo DSpark de tres etapas (decodificacion MTP) y tablas Engram en FP8 E4M3/E8M0 que se transmiten desde disco. No se detalla en la informacion disponible el entrenamiento original del modelo base (tokens vistos, dataset, RLHF/DPO).

## Capacidades
- Generacion de texto, razonamiento y modo "thinking" con cuatro niveles de esfuerzo (`off`, `low`, `high`, `max`).
- Vision-language: entrada de imagenes y texto con vista de codificacion propia cuantizada en q6/g64.
- Tool calling y function calling nativo.
- Flujos agenticos multi-paso, evaluados en trayectorias de tipo Terminal-Bench.
- Contexto largo de hasta 1M tokens con recuperacion de informacion.
- Generacion de codigo multilenguaje y seguridad ofensiva/sistemas (senalo en la calibracion).
- Razonamiento matematico y diseno frontend/UI.
- Decodificacion especulativa integrada (DSpark MTP) para acelerar la inferencia.
- Soporte de seis idiomas: ingles, chino, espanol, frances, ruso y tailandes.

## Casos de uso
- Asistente de codigo local: se ejecuta en un Mac de 128 GB o un DGX Spark con 94,58 GiB cargados y borrador DSpark para superar los 100 tok/s en codigo segun el autor.
- Analisis de repositorios completos: el contexto nativo de 1M tokens permite procesar codebases enteras y documentacion sin trucos de RAG.
- Atencion al cliente multimodal en seis idiomas: gestiona conversaciones multi-turno con imagenes y texto en las categorias lingueisticas soportadas.
- Agentes de terminal y automatizacion: el tool calling nativo y las trayectorias de tipo Terminal-Bench lo hacen idoneo para agentes que ejecutan comandos y flujos multi-paso.
- Investigacion en seguridad ofensiva: la calibracion incluye dominios de offensive security y el checkpoint es abliterated, lo que reduce rechazos en pruebas de red team.
- Diseno de interfaces: la calibracion en frontend y UI, mas la vision, permite convertir capturas en componentes de codigo.
- Recuperacion en contexto largo: tareas de QA sobre cientos de miles de tokens con streaming de tablas Engram desde SSD.

## Benchmarks y rendimiento
La model card reporta metricas de fidelidad de la cuantizacion (KL respecto al modelo fuente sin cuantizar) sobre 206 conversaciones retenidas (312.219 tokens de asistente, 511.386 tokens puntuados, incluida VL). No se publican puntuaciones estandar tipo MMLU o HumanEval en la informacion disponible.

| Dominio retenido | Posiciones | KL medio | KL mediana | KL P95 | Top-1 | Top-5 | Delta NLL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Codigo multilenguaje | 86.398 | 0,1107 | 0,0022 | 0,5489 | 90,28 % | 99,45 % | +0,0949 |
| Seguridad ofensiva y sistemas | 108.289 | 0,1395 | 0,0215 | 0,6181 | 87,04 % | 99,12 % | +0,1354 |
| Frontend y UI | 9.681 | 0,1241 | 0,0015 | 0,6681 | 89,89 % | 99,18 % | +0,1034 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Memoria unificada / VRAM: 94,58 GiB (101,56 GB) residentes para el nucleo y el borrador DSpark, mas la cache KV.
- SSD: 283,71 GiB en disco; las tablas Engram (189,13 GiB) se transmiten desde SSD en cada token.
- GPU recomendadas: 1 o 2 RTX PRO 6000, DGX Spark de 128 GB, o Apple Silicon con 128 GB (M5 Max, M4 Max, M3 Ultra).
- Cuantizacion: 1,430 bpw en expertos y MXFP8 en atencion, lo que hace viable el despliegue en un solo nodo de 128 GB.
- Opciones de despliegue: runtime jjanght-cuda para CUDA/Blackwell y libreria MLX para Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: el autor cifra mas de 100 tok/s en codigo con el borrador DSpark (`τ = 2,933`).
- No cabe en GPU de consumo tipo RTX 4090 de 24 GB por la footprint residente.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4 | No disponible (MoE 15.360 expertos) | 1M | dealignai-community-v0.3 | Hugging Face, 1.273 descargas |
| DeepSeek-V4.1-Flash-1214-UNCENSORED (base sin cuantizar) | No disponible | No disponible | dealignai-community-v0.3 | Hugging Face (modelo base) |
| Alternativas de igual arquitectura y cuantizacion | No disponible | No disponible | No disponible | No disponible |

No hay datos de rendimiento comparativo con terceros en la informacion proporcionada.

## Limitaciones y advertencias
- Es una cuantizacion agresiva (1 a 2.5 bits en expertos) con perdida KL medible respecto al checkpoint fuente; en dominios fuera de la calibracion puede degradar mas.
- El checkpoint es "uncensored"/abliterated, lo que implica mayor probabilidad de generar contenido sensible y riesgos en despliegues publicos.
- El modelo base no se detalla; los datos de entrenamiento, sesgos y origen no estan disponibles.
- Las tablas Engram exigiran lecturas en disco por token: sin SSD rapido por NVMe los tiempos se deterioraran.
- Licencia dealignai-community-v0.3: es una licencia propia "other", no OSI; es necesario revisar terminos para uso comercial.
- Contexto de 1M tokens: la cache KV correspondiente puede ser muy grande y no se detalla su coste en memoria.
- Idioma: seis lenguas soportadas; fuera de ellas el rendimiento no esta garantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Runtime CUDA: https://github.com/jjang-ai/janght-cuda
- Web del autor: https://dealign.ai
- Hugging Face del autor: https://huggingface.co/dealignai
- X del autor: https://x.com/dealignai
