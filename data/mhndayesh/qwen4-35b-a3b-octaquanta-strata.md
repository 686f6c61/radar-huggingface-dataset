# mhndayesh/Qwen4-35B-A3B-OctaQuanta-Strata

## Resumen

Qwen4-35B-A3B-OctaQuanta-Strata es una cuantizacion experimental del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario mhndayesh. Emplea el esquema propietario OctaQuanta (ODCE8), una cuantizacion vectorial basada en la retícula E8 de Voronoi con codigos de 2 y 3 bits (ODCE8_2B y ODCE8_3B) y rotacion Kronecker RHT, empaquetada en el formato binario nativo `.strata v1.1`. El objetivo es reducir un MoE de 35B parametros totales (3B activos) a tamanos de 13-16 GB que quepan en una GPU consumer de 16 GB, manteniendo la calidad del modelo original.

El repositorio incluye cinco variantes OQ (una mixta 2/3 bits y cuatro de 3 bits completos), una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla PLE/Engram compartida en GGUF Q4_0 que se mapea en RAM. Su relevancia es doble: por un lado, demuestra una via de compresion sub-3-bit para modelos MoE grandes; por otro, es un artefacto de investigacion con ecosistema propio y **no es compatible con llama.cpp, LM Studio ni Strata upstream**, lo que limita drasticamente su adopcion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de Qwen4-35B-A3B) con cuantizacion vectorial ODCE8 sobre reticula E8 |
| Parametros totales | 35B nominales; 20.480.458.752 parametros segun metadatos del Hub |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ODCE8_2B (2 bits), ODCE8_3B (3 bits), mixta 2/3 bits (OQ2_3_Compact), PLE/Engram en Q4_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata v1.1` nativo, mas tabla PLE/Engram en GGUF (QRQ_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token. Sobre esa arquitectura, la cuantizacion OctaQuanta sustituye los pesos por vectores codificados en una reticula E8 de Voronoi (ODCE8), con dos niveles: ODCE8_2B (codigo `9`) y ODCE8_3B (codigo `10`), combinados con una rotacion Kronecker RHT para mejorar el conditioning de la cuantizacion. El artefacto mantiene una cabeza MTP (Multi-Token Prediction) nativa de Qwen4, que actua como draft head para decodificacion especulativa, y delega la tabla PLE/Engram a un archivo GGUF Q4_0 compartido que se mmap-ea en RAM.

El formateo de los ficheros es propio: los pesos activos residen en ficheros `.strata` de 13,36 GB (OQ2_3_Compact) o 15,89 GB (variantes OQ3_*), con una cabeza MTP de 0,53 GB y una tabla PLE de 11,52 GB. No se documenta el proceso de entrenamiento, el dataset, ni si hubo RLHF o DPO posterior al modelo base; toda la informacion disponible se refiere a la cuantizacion y al runtime.

## Capacidades

- Generacion de texto en ingles y chino, con soporte multilingue heredado del modelo base.
- Razonamiento y resolucion de problemas logicos y matematicos (se menciona una suite de smoke tests con prompts de codigo, matematicas, logica y SQL).
- Generacion de codigo y consultas SQL.
- Decodificacion especulativa mediante la cabeza MTP (2 tokens de draft en las pruebas publicadas).
- Cache opcional de expertos calientes en VRAM a 5 bits (`STRATA_ODCE8_HOT_BITS=5`), que acelera la decodificacion.
- Soporte de tool calling y agentes: no documentado explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- **Investigacion de cuantizacion sub-3-bit**: el artefacto permite reproducir y comparar variantes ODCE8_2B y ODCE8_3B sobre un mismo MoE, midiendo perplexity en WikiText-2 y GSM8K contra el modelo base. Su publicacion oficial apunta a un fork propio, lo que lo convierte en un banco de pruebas controlado.
- **Inferencia en una GPU consumer de 16 GB**: la variante OQ2_3_Compact (13,36 GB) cabe en una unica RX 9070 XT o equivalente, permitiendo ejecutar un MoE de 35B en hardware domestico.
- **Decodificacion especulativa experimental**: la cabeza MTP incluida (0,53 GB) permite hasta 121-128 tok/s de decode en una GPU y hasta 105-109 tok/s en dos, frente a los 76-87 tok/s sin MTP.
- **Generacion de codigo y SQL en entornos de bajos recursos**: el modelo mantiene la capacidad de codigo y SQL del base, con throughput de decodificacion de 60-120 tok/s en las pruebas publicadas.
- **Despliegue en AMD ROCm de gama prosumer**: es el backend verificado en vivo (gfx1030, gfx1100, gfx1151, gfx1201), con soporte adicional CI-ready para CUDA, Intel SYCL y Apple Metal.
- **Validacion de formatos `.strata v1.1`**: util para desarrolladores interesados en el estandar ODCE8 y en su toolchain de exportacion (OctaQuanta).

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad (doble RX 9070 XT de 16 GB, ROCm en Windows) pero **no publica resultados de calidad** (perplexity, MMLU, HumanEval, GSM8K) en la informacion proporcionada; remite al repositorio hermano GGUF para esas comparativas. Los datos de throughput disponibles:

| Variante | GPUs | Modo | Prefill (`pp512`, tok/s) | Decode (`tg128`, tok/s) |
|---|---:|---|---:|---:|
| OQ2_3_Compact | 1 | hot5 + MTP(2) Q4-MALL | 1.824 | 121,4 (pico 153,1) |
| OQ2_3_Compact | 1 | hot5 plain | 1.833 | 87,4 |
| OQ3_HQ | 2 (split=24) | hot5 + MTP(2) Q4-MALL | 1.760 | 105,3 (pico 116,4) |
| OQ3_HQ | 2 (split=24) | hot5 plain | 1.783 | 76,5 |
| OQ3_HQ | 1 | STRATA_Q4_TRUNK_COMPACT=gdn_s4 | 1.801 | 84,9 |
| OQ3_Balanced / Light / UltraSmall | 2 (split=30) | plain | 1.760-1.768 | 73,7-74,3 |
| OQ3_* (todas) | 1 (WDDM) | STRP host offload | 388-405 | 60-69 |

Nota de la model card: la ejecucion OQ3_HQ con 2 GPUs + hot5 + MTP(2) fue verificada como identica bit a bit (3.133/3.133 tokens) frente a decodificacion 2-GPU sin MTP. Todas las filas superaron 16/16 en la suite de smoke tests con 0 loops.

## Requisitos de hardware

- **VRAM estimada**: OQ2_3_Compact ~13,4 GB (cabe en 16 GB); OQ3_* ~15,9 GB (justo en 16 GB, con host offload si falta margen); MTP 0,53 GB; tabla PLE 11,5 GB en RAM via mmap.
- **GPUs recomendadas**: AMD RX 9070 XT (gfx1201) verificada en produccion; arquitecturas gfx1030, gfx1100 y gfx1151 soportadas via ROCm/HIP; NVIDIA sm_60 a sm_120 (CUDA 12.9/13.0) en estado CI-ready; Intel Arc BMG g31 via SYCL y Apple Silicon via Metal, ambos CI-ready.
- **Cabe en consumer GPU**: si, en una unica GPU de 16 GB para OQ2_3_Compact; las OQ3_* requieren 16 GB con offload a host o dos GPUs de 16 GB con split=24-30.
- **Opciones de despliegue**: unicamente el fork `octaquanta-Strata` (rama `odce8-q4lite`); para GGUF existe un fork `octaquanta-llama.cpp` con releases precompilados. **No es compatible con llama.cpp upstream, LM Studio ni Strata upstream**.
- **Latencia y throughput**: segun la tabla anterior; entre 60 y 121 tok/s de decode y 1.760-1.833 tok/s de prefill en configuraciones de 1-2 GPUs, y 388-405 tok/s de prefill con host offload (WDDM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OctaQuanta-Strata | 35B totales / 3B activos, 20,48B en metadatos | no disponible | ODCE8 2/3 bits + PLE Q4_0 | Apache 2.0 | solo fork OctaQuanta-Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | pesos originales | Apache 2.0 | vLLM, TGI, llama.cpp, etc. |
| Qwen4-35B-A3B-OctaQuanta-GGUF (hermano) | 35B / 3B activos | no disponible | ODCE8 en GGUF | Apache 2.0 | fork octaquanta-llama.cpp |
| Otras cuantizaciones 2/3-bit del mismo base (p. ej. estandares tipo GGUF Q2/Q3) | 35B / 3B activos | no disponible | 2/3 bits estandar | Apache 2.0 | llama.cpp, Ollama, LM Studio |

## Limitaciones y advertencias

- **Estado experimental**: la propia model card advierte que los layouts `.strata v1.1`, los flags de runtime y los benchmarks pueden cambiar sin aviso.
- **Compatibilidad rota**: los ficheros solo funcionan con el fork `mhndayesh/octaquanta-Strata` (rama `odce8-q4lite`); no cargan en llama.cpp, LM Studio ni Strata upstream. Para esos entornos hay que usar el repo GGUF hermano.
- **Trafico de descarga elevado**: el repo ocupa 25,4 GB segun metadatos del Hub, aunque la model card describe 88,97 GB / 82,86 GiB totales en el conjunto de ficheros; hay que descargar la variante elegida, el MTP y la tabla PLE por separado.
- **Cuantizacion agresiva**: 2 y 3 bits implican perdida de calidad no cuantificada en esta ficha (sin perplexity ni benchmarks publicados aqui); el autor remite a la repo GGUF para esas cifras.
- **Idiomas**: solo ingles y chino; no hay soporte declarado de espanol ni de otros idiomas.
- **Alucinacion y sesgos**: no documentados en la informacion disponible; se heredan los del modelo base Qwen4-35B-A3B.
- **Hardware**: el soporte CUDA, SYCL y Metal es CI-ready pero no verificado en vivo segun la model card (solo ROCm esta verificado).
- **Uso comercial**: la licencia Apache 2.0 lo permite, pero el valor practico depende del fork de inferencia, cuya madurez no se garantiza en la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo GGUF hermano: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF
- Fork de inferencia Strata: https://github.com/mhndayesh/octaquanta-Strata (rama `odce8-q4lite`)
- Fork de llama.cpp: https://github.com/mhndayesh/octaquanta-llama.cpp
- Toolkit de cuantizacion y exportacion: https://github.com/mhndayesh/OctaQuanta
- Coleccion OctaQuanta: https://huggingface.co/collections/mhndayesh/octaquanta
- Paper y repositorio de investigacion: https://github.com/mhndayesh/AtomODM-on-demand-construct
- Especificacion ODCE8: https://github.com/mhndayesh/octaquanta-Strata/blob/odce8-q4lite/docs/ODCE8_STANDARD.md
