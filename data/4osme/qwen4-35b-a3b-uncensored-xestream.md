# 4osme/Qwen4-35B-A3B-Uncensored-XeStream

## Resumen

Qwen4-35B-A3B-Uncensored-XeStream es un repositorio unificado de packs cuantizados de forma nativa para las GPU Intel Arc Battlemage (Xe2), derivados del modelo base OpenUncensored/Qwen4-35B-A3B, a su vez un fine-tune sin censura de Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario 4osme dentro del proyecto project-maya-xestream y su objetivo es hacer viable la ejecución de un modelo MoE de 35B parámetros totales y 3B activos en hardware Intel Arc de gama consumer (12 GB y 32 GB de VRAM) mediante cuantización específica para las unidades XMX y SYCL.

El repositorio no contiene un único modelo, sino cuatro tiers de cuantización (XeStream-M, XeStream-S, XeStream-XS y XeStream-L en preparación) que comparten los assets grandes en la raíz —tabla PLE N-gram de 39 GB, encoder de visión BF16, sidecars MTP y tokenizador— de modo que el usuario descarga esos ficheros una sola vez y elige el subdirectorio de pesos. La propuesta técnica más destacable es XeStream-XS, que con 9,83 GiB de pesos y cuantización vectorial 4D en espacio Hadamard consigue meter el modelo completo en una sola Arc B580 de 12 GB con 64K de contexto en int8 o 128K en int4.

Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse íntegramente en VRAM en una GPU consumer Intel con decodificación especulativa MTP, alcanzando velocidades de 92,8 tok/s en serie y hasta 206,5 tok/s con MTP, y manteniendo el 100% del rendimiento del base BF16 en AIME25 con el tier M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención QSA, Hyper-Connections, GDN y MTP; cuantización en espacio Hadamard |
| Parámetros totales | 35B (según nombre del modelo y base Qwen4-35B-A3B) |
| Parámetros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | Hasta 128K con KV en int4 (verificado en XeStream-XS); 64K con KV en int8 |
| Tipos de cuantización | Routed INT4 / Non-Routed INT8 (M); Routed INT4 + GDN/Shared INT4 + QSA/HC/Head INT8 (S); Routed INT2 VQ4D 2.00 bpw + GDN/Shared INT4 + QSA/HC/Head INT8 (XS); Hot Experts INT8 / resto INT4 (L) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` propietario (packs XeStream) + sidecars `mtp_{w4,w8,bf16}.bin`, `vision_bf16.bin`, `ple_ngram.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parámetros totales con 3B activos por token, e incorpora componentes específicos que el repositorio cuantiza por separado: atención QSA, Hyper-Connections, capas GDN (qkv/z/o), expertos compartidos, `lm_head` y un encoder de visión BF16. El repositorio añade además una tabla PLE N-gram de 39 GB y sidecars MTP oficiales (versión 1207, commit `e45bb95`) para decodificación especulativa.

La innovación técnica principal es la cuantización en espacio Hadamard con dos esquemas: `H + MSE-clip` para el tier M y `H + GPTQ` para el tier S. El tier XS emplea cuantización vectorial 4D directa con LUT `int8` (`i2_grid=vq4d`, 2,00 bpw exactos) más Block-GPTQ 4D en espacio Hadamard: cada vector de 4 pesos se mapea a un índice de 1 byte en un codebook `int8×4` de 1024 bytes residente en SLM, alimentando directamente las instrucciones XMX DPAS (`Precision::s8`) y `es::dp4a` sin deserialización a coma flotante en el bucle K. El repositorio no documenta datos de entrenamiento ni proceso de RLHF/DPO del modelo base; el fine-tune sin censura proviene de OpenUncensored/Qwen4-35B-A3B-Uncensored.

## Capacidades

- Generación de texto y razonamiento avanzado, con modo de esfuerzo de razonamiento configurable (`reasoning_effort=xhigh`) y etiquetas think.
- Razonamiento matemático de alto nivel: 95,33% en AIME25 con el tier M, igualando al base BF16.
- Capacidades de visión mediante el encoder BF16 compartido (`vision_bf16.bin`, 852 MiB), desactivable con `--no-vision`.
- Decodificación especulativa MTP con sidecars en tres precisiones (w4, w8, bf16) y aceptación medida del 65,5% en XS.
- Contexto largo: hasta 64K con KV int8 o 128K con KV int4 en el tier XS.
- Soporte de atención QSA y Hyper-Connections heredado del modelo base.
- Fine-tune sin censura orientado a reducir rechazos en consultas que el modelo base filtraría.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Inferencia local en GPU Intel Arc consumer: el tier XS permite ejecutar el modelo completo en una Arc B580 de 12 GB con `cold_dma=0 B`, ideal para desarrolladores que quieren un MoE de 35B en un equipo de sobremesa sin GPU NVIDIA.
- Estaciones de trabajo con Arc Pro B70 de 32 GB: el tier M alcanza 6.206 tok/s de prefill a 2K y 111,3 tok/s de decodificación en serie, adecuado para asistentes de código interactivos con prompts largos.
- Portátiles Windows con 32 GB de memoria unificada: el tier XS cabe en memoria compartida WDDM, permitiendo razonamiento matemático de nivel AIME sin conexión a la nube.
- Razonamiento matemático y científico offline: el tier M mantiene el 100% del rendimiento del base BF16 en AIME25 (95,33%), útil para evaluación de problemas competitivos en entornos aislados.
- Generación de código con prompts largos: el prefill de 7.826 tok/s a 4K en B70 y la ventana de 64K-128K permiten analizar repositorios completos en una sola pasada.
- Investigación sobre cuantización extrema: el esquema VQ4D con LUT en SLM y Block-GPTQ 4D es un caso de estudio reproducible para quienes investigan cuantización sub-3 bits en hardware con unidades enteras.
- Despliegue con decodificación especulativa: los sidecars MTP permiten hasta 206,5 tok/s en XS y 192,8 tok/s en M sobre B70, útil en servicios de chat de baja latencia.
- Evaluación de modelos sin censura en entornos controlados: el fine-tune de OpenUncensored permite estudiar comportamientos de modelos sin filtros de rechazo en investigación de seguridad.

## Benchmarks y rendimiento

| Tier | AIME25 (avg@10, xhigh) | 4-Task Eval (1.470Q) | MMLU 5-shot | MMLU chat | ARC-Challenge | HellaSwag |
|---|---|---|---|---|---|---|
| Base BF16 (69,06 GB) | 95,33% (286/300) | No disponible | No disponible | No disponible | No disponible | No disponible |
| XeStream-M (17,86 GiB) | 95,33% (286/300) | 84,42% | 83,33% | 83,33% | 94,00% | 77,00% |
| XeStream-S (17,33 GiB) | 93,67% (281/300) | No disponible | No disponible | No disponible | No disponible | No disponible |
| XeStream-XS (9,83 GiB) | 92,22% interino (83/90, 9/30 problemas) | No disponible | No disponible | No disponible | No disponible | No disponible |
| XeStream-L (21,61 GiB) | En evaluación | 84,04% | No disponible | No disponible | No disponible | No disponible |

Throughput verificado (workload de código, 57 tokens de prompt Python + etiquetas think, visión BF16 activada):

| Tier | Hardware | Prefill 2K | Prefill 4K | Decode serie (0K/8K) | MTP w4 mejor |
|---|---|---|---|---|---|
| XeStream-M | Arc Pro B70 32GB | 6.206,5 tok/s | 7.826,4 tok/s | 111,3 / 105,9 tok/s | 192,8 tok/s (s2) |
| XeStream-M | Arc B580 12GB (CPUMoE) | 1.436,3 tok/s | 1.991,5 tok/s | 59,8 / 51,5 tok/s | 85,5 tok/s (s2) |
| XeStream-S | Arc Pro B70 32GB | 6.282,9 tok/s | 8.020,6 tok/s | 115,7 / 106,2 tok/s | 180,8 tok/s (w8 s2) |
| XeStream-S | Arc B580 12GB (CPUMoE) | 1.510,4 tok/s | 2.069,7 tok/s | 65,1 / 55,3 tok/s | 105,9 tok/s (w4 s2) |

XeStream-XS en Arc B580 12GB (`--emb-host --no-vision`, `cold_dma=0 B`): 92,8 tok/s en serie con 64K i8; 142,9 tok/s con 64K i8 + MTP w4 s2 (aceptación 72/110, 65,5%); 128K i4 + MTP w4 s2 ocupa 11.620,9 MiB de 12.216,0 MiB.

## Requisitos de hardware

- VRAM de pesos: 9,83 GiB (XS), 17,33 GiB (S), 17,86 GiB (M), 21,61 GiB (L). A ello se suman los assets compartidos: tabla PLE de 39 GB (puede residir en RAM con `--ple-ram`), visión BF16 de 852 MiB y sidecars MTP de 510 MiB a 1,6 GiB.
- GPU recomendadas: Intel Arc B580 12 GB (tier XS completo en VRAM; tiers M y S con CPUMoE y `--allow-ram-offload --cpu-cold-experts auto`) e Intel Arc Pro B70 32 GB (tiers M y S sin offload).
- Cabe en GPU consumer: sí, en Arc B580 de 12 GB con el tier XS; no cabe sin offload en 12 GB con los tiers M o S.
- Opciones de despliegue: exclusivamente el runtime propio project-maya-xestream con backend SYCL/XMX para Intel Arc Battlemage; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el tier XS alcanza 206,5 tok/s con MTP w4 s2 y 92,8 tok/s en serie en B580; el tier M llega a 111,3 tok/s en serie en B70.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-XeStream (M) | 35B totales / 3B activos | 64K-128K (según tier) | Apache 2.0 | Intel Arc Battlemage | Hugging Face |
| Qwen4-35B-A3B (base BF16) | 35B / 3B | No disponible | No disponible | GPU con 69 GB+ | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | No disponible | No disponible | GPU genérica | Hugging Face |
| Alternativas GGUF de Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | CPU/GPU NVIDIA/AMD | No disponible en la información |

La ventaja diferencial de XeStream frente al base BF16 es la reducción de 69,06 GB a 17,86 GiB (M) o 9,83 GiB (XS) manteniendo el 100% o el 96,7% del rendimiento en AIME25, a cambio de atarse al runtime SYCL/XMX y al hardware Intel Arc Battlemage.

## Limitaciones y advertencias

- El modelo es un fine-tune sin censura: puede generar contenido que los modelos alineados rechazarían; requiere revisión y políticas de uso en producción.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados son de matemáticas y conocimiento general, no de fidelidad factual.
- Idiomas soportados no documentados; no hay garantía de rendimiento multilingüe más allá del comportamiento del base Qwen4.
- Dependencia total del runtime project-maya-xestream y del hardware Intel Arc Battlemage (Xe2) con SYCL y XMX; no hay soporte documentado para NVIDIA, AMD ni CPU pura.
- La tabla PLE N-gram de 39 GB debe residir en RAM o descargarse aparte; en equipos con poca RAM el despliegue se complica.
- El tier XS usa cuantización de 2,00 bpw en expertos enrutados, con riesgo de degradación fuera de los benchmarks publicados (solo AIME25 parcial y 4-Task Eval del tier M).
- El tier L está marcado como "Coming soon" y el tier XS tiene la evaluación AIME25 incompleta (9 de 30 problemas).
- La licencia Apache 2.0 del repositorio no necesariamente cubre las obligaciones del modelo base ni del fine-tune sin censura; conviene verificar las licencias de Qwen/Qwen4-35B-A3B y OpenUncensored/Qwen4-35B-A3B-Uncensored antes de uso comercial.
- Repositorio con 36 descargas y 0 likes: ecosistema muy incipiente, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/4osme/Qwen4-35B-A3B-Uncensored-XeStream
- Modelo base del fine-tune: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime: https://github.com/4osme/project-maya-xestream
