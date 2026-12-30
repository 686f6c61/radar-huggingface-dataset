# mhndayesh/Muse-Glimmer-1.5-30B-OctaQuanta-Strata

## Resumen

Muse-Glimmer-1.5-30B-OctaQuanta-Strata es una cuantización experimental del modelo denso meta-models/Muse-Glimmer-1.5-30B (27,85B parámetros) publicada por el usuario mhndayesh. No es un modelo original, sino una conversión a formatos propietarios de cuantización de bajo bit (2, 3 y 4 bits) empaquetados en el formato nativo `.strata v2` (schema_version=2) del motor OctaQuanta/Strata, con codecs propietarios como E8P12, S4_K, QTIP-3.0, QTIP-2.5 y una mezcla QTIP-2.5/3.0.

El interés del artefacto está en que reduce un modelo de ~28B parámetros a ficheros de entre 9,11 GiB y 14,92 GiB según la variante, permitiendo su inferencia en GPUs de consumo como la AMD Radeon RX 9070 XT de 16 GB. La model card reporta que la variante S4_K obtiene una perplejidad de 6,7648 en WikiText-2 (60×512), ligeramente mejor que la referencia oficial de Meta en BF16 (6,6908 ± 0,1397) según la propia card, y cifras de 715,8 tok/s de prefill y hasta 35,2 tok/s de decodificación en esa GPU.

Se trata de un artefacto estrictamente experimental: no es compatible con `llama.cpp` estándar, Strata aguas arriba ni LM Studio, y exige el fork `octaquanta-Strata` (rama `odce8-q4lite`, v0.5.0 o superior). El modelo base es un LM de texto denso en inglés, sin ningún dato de arquitectura interna, entrenamiento ni capacidades publicado en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (según la model card, "dense text LM"); detalles concretos no disponibles |
| Parámetros totales | 27,85B (modelo base Muse-Glimmer-1.5-30B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2-bit (E8P12), 4-bit (S4_K), 3-bit (QTIP-3.0), QTIP-2.5, mezcla QTIP-2.5/3.0; embed y lm_head en S8_K |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v2 (schema_version=2), nativo de OctaQuanta-Strata; existe una versión companion en GGUF en otro repo |
| Tamaño por variante | 9,11 GiB (E8P12) / 10,56 GiB (QTIP-2.5) / 11,33 GiB (QTIP mix) / 12,01 GiB (QTIP-3.0) / 14,92 GiB (S4_K) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tags destacados | experimental, quantized, rocm, cuda, sycl, metal, conversational, text-generation |

## Arquitectura y entrenamiento

No hay información sobre el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset, si hubo RLHF, DPO u otra fase de alineamiento. La model card del repositorio base no se incluye en la información proporcionada.

Las innovaciones documentadas corresponden a la capa de cuantización e inferencia de OctaQuanta, no al modelo en sí:

- Transformada de Hadamard aleatorizada por bloques de 256 elementos (Block-256 RHT).
- Embeddings y `lm_head` cuantizados en `S8_K`.
- Prefill INT8 denso con WMMA para RDNA3/RDNA4 (hasta 48,4 TFLOPS declarados).
- Prefill GQA con `BK=16` y bloques tileados.
- FFN denso fusionado (`k_odce8_v2_dense_act_rht_q8`).
- Decode GEMV directo sin uso de LDS.
- Caché persistente de AutoTune v3 y captura de grafos HIP/CUDA (paridad de grafo reportada como `5/5 graph_parity_64: True`).
- KV cache configurable en int8 o fp16.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Plantilla de chat incluida (`chat_template.jinja`, `tokenizer_config.json`, `generation_config.json`).
- Prefill y decodificación en GPU mediante kernels INT8/WMMA en AMD RDNA3/4.
- Ejecución sobre cuatro vendors: AMD (live-verified en RDNA4 gfx1201), NVIDIA CUDA (IMMA sm_75+, emulado y verificado en paridad matemática), Intel Arc SYCL y Apple Silicon Metal (standalone `strata-v2-metal`).
- Servido local mediante el protocolo stdio del motor `strata-q4-lite --serve`.
- No se documentan capacidades de razonamiento extendido, tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Experimentación en cuantización extrema: sirve para evaluar la degradación de perplejidad de un LM de 28B al bajarlo a 2, 3 y 4 bits con los codecs E8P12, QTIP y S4_K, comparando directamente en WikiText-2 contra la referencia BF16.
- Inferencia local en GPU de consumo AMD: el bloque E8P12 de 9,11 GiB cabe en una RX 9070 XT de 16 GB y ofrece 715,8 tok/s de prefill y 35,2 tok/s de decode con KV cache en int8, útil para prototipado de chat local.
- Investigación de formatos nativos: sirve para trabajar directamente con el formato `.strata v2`, QA de paridad numérica contra BF16 y desarrollo de kernels o plugins del motor `strata-q4-lite` en las ramas experimentales.
- Benchmarking y caracterización de hardware: sirve para medir latencia y throughput de kernels INT8 WMMA y de GEMV directo sin LDS en distintos vendors (ROCm, CUDA, SYCL, Metal) con el mismo conjunto de pesos.
- Integración en aplicaciones de chat en inglés: el repo incluye tokenizer, plantilla de chat y generación por defecto, por lo que un servicio local puede arrancar el modelo y exponerlo mediante stdio con `--serve`, siempre que se disponga de GPU AMD RDNA4 validada.
- Soporte a validación comunitaria multi-vendor: el repositorio está preparado para que terceros verifiquen los backends CUDA, Intel Arc SYCL y Apple Silicon Metal, que de momento solo tienen verificación por emulación de paridad matemática en host.

## Benchmarks y rendimiento

Medidas sobre una AMD Radeon RX 9070 XT (16 GB, gfx1201), `strata-q4-lite` v0.5.0, AutoTune v3 y KV cache int8/fp16. Perplejidad en WikiText-2 (60×512) con embed/lm_head `S8_K`. La referencia oficial BF16 del modelo base, según la card, es 6,6908 ± 0,1397.

| Variante | Codec | Tamaño (GB / GiB) | PPL WikiText-2 | pp512 (tok/s) | pp2048 (tok/s) | tg128 (tok/s) | Paridad de grafo |
|---|---|---|---|---|---|---|---|
| muse15_e8p12.strata | E8P12 (2-bit) | 9,78 / 9,11 | 8,0604 | 715,8 | 595,3 | 35,2 | 64/64 PASS |
| muse15_s4k.strata | S4_K (4-bit) | 16,02 / 14,92 | 6,7648 | 682,4 | 571,1 | 30,2 | 64/64 PASS |
| muse15_qtip30.strata | QTIP-3.0 | 12,90 / 12,01 | 6,9349 | 638,5 | 544,8 | 20,8 | 64/64 PASS |
| muse15_qtip_mix.strata | QTIP-2.5/3.0 Mix | 12,17 / 11,33 | 7,0264 | 618,3 | 530,5 | 21,3 | 64/64 PASS |
| muse15_qtip25.strata | QTIP-2.5 | 11,34 / 10,56 | 7,2371 | 580,5 | 518,1 | 22,0 | 64/64 PASS |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VVRAM ocupada por peso: entre 9,11 GiB (E8P12) y 14,92 GiB (S4_K); el repo completo ocupa 62,2 GB, así que no es necesario descargarlo entero.
- GPU validada en hardware: AMD RDNA4, en concreto RX 9070 XT (16 GB, gfx1201). Las cifras de rendimiento son exclusivamente de esa GPU.
- GPUs NVIDIA: soporte CUDA INT8 IMMA (`sm_75+`) declarado, pero verificado por emulación en host; no hay medidas de rendimiento en A100, H100 ni RTX 4090.
- GPUs Intel Arc: backend SYCL (`q4_sy_v2.cpp`) en estado de verificación por emulación; sin rendimiento publicado.
- Apple Silicon: ejecutable `strata-v2-metal` con `v2_odce8.metal`, sin `metal-cpp`; sin rendimiento publicado.
- Despliegue: únicamente `octaquanta-Strata` (rama `odce8-q4lite`, v0.5.0 o superior) con binarios `strata-q4-lite` (build Windows). También existe una versión GGUF en `mhndayesh/Muse-Glimmer-1.5-30B-OctaQuanta-GGUF` para el ecosistema GGUF.
- Compatibilidad: no funciona con `llama.cpp` estándar, ni con Strata aguas arriba, ni con LM Studio.
- Configuración de ejecución: `--kv int8` o `fp16`; AutoTune v3 almacena perfiles en `%LOCALAPPDATA%\OctaQuanta\cache` (Windows) o `$XDG_CACHE_HOME/octaquanta` (Linux/macOS); variables `STRATA_V2_AUTOTUNE`, `STRATA_V2_CUDA_IMMA`, `STRATA_V2_NO_GRAPH`, `OCTAQUANTA_CACHE_DIR`.
- Throughput medido (RX 9070 XT): hasta 715,8 tok/s de prefill y hasta 35,2 tok/s de decode en la variante E8P12; 20,8 tok/s en QTIP-3.0.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos de la misma categoría en la información proporcionada. La única referencia interna es la del propio modelo base en BF16 (PPL 6,6908 en WikiText-2) frente a las variantes cuantizadas de esta ficha.

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base, BF16) | 27,85B denso | No disponible | 6,6908 ± 0,1397 | Apache 2.0 | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B`) |
| OctaQuanta E8P12 (2-bit) | 27,85B denso | No disponible | 8,0604 | Apache 2.0 | Repo actual |
| OctaQuanta S4_K (4-bit) | 27,85B denso | No disponible | 6,7648 | Apache 2.0 | Repo actual |
| OctaQuanta QTIP-3.0 | 27,85B denso | No disponible | 6,9349 | Apache 2.0 | Repo actual |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto marcado como experimental: el autor no lo presenta como listo para producción.
- Incompatibilidad total con herramientas estándar: `.strata v2` solo funciona con el fork `octaquanta-Strata` (rama `odce8-q4lite`, v0.5.0+); no sirve `llama.cpp` oficial ni LM Studio.
- Verificación limitada a una GPU: solo AMD RDNA4 (`gfx1201`, RX 9070 XT) está verificada en hardware real; CUDA, Intel Arc SYCL y Apple Silicon Metal están verificados solo por paridad matemática emulada en host y pendientes de validación comunitaria.
- Solo inglés: el campo `language` del repositorio declara únicamente `en`; el rendimiento en castellano o en otros idiomas no está evaluado.
- Sin datos de seguridad ni de alineamiento: no se documenta si el modelo base tiene filtros, guías de contenido o entrenamiento de seguridad, por lo que el riesgo de alucinación y de sesgos no es cuantificable con la información disponible.
- Sin datos de contexto: la longitud máxima de contexto no está publicada; el uso en conversaciones multi-turno largas es arriesgado sin verificación previa.
- El base model ("meta-models/Muse-Glimmer-1.5-30B") y la licencia Apache 2.0 figuran según la ficha de Hugging Face; conviene verificar la licencia del modelo base de forma independiente antes de un uso comercial.
- Calidad medida solo con perplejidad en WikiText-2 y en configuraciones concretas (`S8_K` embed/lm_head, `60×512`); no hay benchmarks de tareas que respalden la calidad en razonamiento, código o matemáticas.
- Los ficheros son de 9,11 a 14,92 GiB cada uno; el repo completo pesa 62,2 GB, por lo que se recomienda descargar variantes individuales con `--include`.
- No se proporcionan resultados para NVIDIA o Apple con hardware real, así que los tiempos de ejecución en esos backends son desconocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mhndayesh/Muse-Glimmer-1.5-30B-OctaQuanta-Strata
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión GGUF: https://huggingface.co/mhndayesh/Muse-Glimmer-1.5-30B-OctaQuanta-GGUF
- Colección OctaQuanta: https://huggingface.co/collections/mhndayesh/octaquanta
- GitHub OctaQuanta: https://github.com/mhndayesh/OctaQuanta
- GitHub octaquanta-Strata: https://github.com/mhndayesh/octaquanta-Strata
- GitHub octaquanta-llama.cpp: https://github.com/mhndayesh/octaquanta-llama.cpp
- Informe técnico T031: https://github.com/mhndayesh/OctaQuanta/blob/main/benchmarks/T031_MUSE15_REPORT.md
- Release v0.5.0 de octaquanta-Strata: https://github.com/mhndayesh/octaquanta-Strata/releases/tag/v0.5.0
- Guía de configuración automática para agentes: https://github.com/mhndayesh/octaquanta-Strata/blob/odce8-q4lite/AGENT_SETUP.md
