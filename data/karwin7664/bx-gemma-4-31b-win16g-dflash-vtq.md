# karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ

## Resumen

BX-Gemma-4-31B-Win16G-DFlash-VTQ es un paquete GGUF cuantizado y optimizado para GPUs Blackwell de consumo (RTX 5060 Ti 16 GB y RTX 5080 16 GB) del modelo base `nvidia/Gemma-4-31B-IT-NVFP4`, a su vez derivado de `google/gemma-4-31B-it`. Lo publica el usuario `karwin7664` y combina tres componentes: el modelo principal Gemma 4 31B en cuantización VTQ, un drafter DFlash para decodificación especulativa sin pérdida y una torre de visión de 27 capas en F16.

Su relevancia radica en que consigue ejecutar un modelo denso de 31B con caché KV INT8, visión y decodificación especulativa en 16 GB de VRAM con un 0 % de offload de CPU/PCIe, algo inusual en GPUs de consumo. Está pensado para el motor propietario BlackwellXceed-Dense (`bxd` v0.3.0+), no para llama.cpp estándar. El repositorio ocupa 15,5 GB y acumula 560 descargas con 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (50 capas SWA con ventana 1024 y dimensión 256 + 10 capas globales con dimensión 512, K==V), con torre de visión de 27 capas |
| Parametros totales | 31B (metadatos del Hub: 575.743.536 tensores/entradas; el nombre del modelo indica 31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 48K en Linux 16 GB (AR puro), 32K con DFlash VTQ_T3, 24K con DFlash NVFP4; en Windows WDDM 16 GB: 32K AR, 16K con DFlash VTQ_T3, 8K con DFlash NVFP4 |
| Tipos de cuantizacion | VTQ_T3P5 (atención, FFN global y cabeza), VTQ_T3 (FFN local), NVFP4 (drafter), F16 (torre de visión), INT8 (caché KV) |
| Idiomas soportados | Inglés, coreano y multilingüe |
| Licencia | Other (heredada del modelo base; consultar términos de Gemma) |
| Formato de pesos | GGUF (4 archivos: modelo principal, dos drafters y mmproj de visión) |

## Arquitectura y entrenamiento

El modelo principal es un transformer denso de 31B con una arquitectura híbrida de atención: 50 capas de atención de ventana deslizante (SWA) con ventana de 1024 y dimensión 256, más 10 capas de atención global con dimensión 512 y K==V. La cuantización VTQ aplica 3,34 bits por peso de media (`VTQ_T3P5` en atención, FFN global y cabeza; `VTQ_T3` en FFN local), lo que reduce el modelo principal a 11,96 GiB.

El paquete incorpora decodificación especulativa con un drafter DFlash de 5 capas y tamaño de bloque B=16, disponible en dos variantes (NVFP4 de 824,2 MiB y VTQ_T3 de 572,4 MiB). La caché KV se almacena en INT8 con un coste base de 636,5 MiB más 41,25 MiB por cada 1K de contexto. La torre de visión de 27 capas se sirve en F16 (1,07 GiB) y puede operar en modo RAM-Stream consumiendo solo 153 MiB de VRAM. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas multilingües.
- Razonamiento y modo de pensamiento nativo (etiquetas think) según la documentación del servidor `bxd serve`.
- Generación de código, con benchmarks específicos de código en inglés y coreano.
- Salida JSON estructurada y guiada por esquema (json_guided).
- Tool calling y function calling nativo.
- Capacidades de visión mediante la torre de 27 capas (procesamiento de imágenes, con ejemplo de 640×480 a 225 ms).
- Decodificación especulativa sin pérdida con DFlash (hasta 14,17 tokens aceptados de media en dominios estructurados).
- Servidor HTTP/SSE compatible con la API de OpenAI.

## Casos de uso

- Atención al cliente automatizada: el modelo admite conversaciones multi-turno con hasta 32K de contexto en Linux 16 GB (16K en Windows con DFlash VTQ_T3), suficiente para mantener historial extenso de tickets y documentación de producto.
- Generación de código en producción: con tool calling nativo y 170-188 tok/s en tareas de código (EN/KO), puede integrarse en pipelines de CI/CD para autocompletado, revisión de parches o generación de tests.
- Salida JSON estructurada para integración con APIs: el modo json_guided por esquema alcanza 124-128 tok/s con 4,8-4,9× de aceleración sobre autoregresivo puro, adecuado para extracción de datos y rellenado de formularios.
- Procesamiento de documentos con visión: la torre de visión en modo RAM-Stream permite clasificar o extraer información de imágenes (640×480 en 225 ms) sin agotar la VRAM en GPUs de 16 GB.
- Asistentes locales en coreano e inglés: el modelo está optimizado para ambos idiomas con benchmarks separados (sparkDash EN y sparkDash-KO), útil para despliegues en mercados coreano-parlantes.
- Inferencia local en estaciones de trabajo con RTX 5060 Ti o RTX 5080: con 0 % de offload de CPU/PCIe, es viable ejecutar el modelo completo en una sola GPU de consumo sin depender de servidores externos.
- Razonamiento multi-paso y agentes: el modo thinking y el tool calling permiten construir agentes que planifican y ejecutan llamadas a herramientas dentro de una ventana de contexto de 16K-32K.

## Benchmarks y rendimiento

Medidos en 1× NVIDIA GeForce RTX 5060 Ti 16 GB (180 W, 448 GB/s GDDR7, `bxd` v0.3.0, T=0.0, --no-relax, best-of-3, 0 % offload):

| Dominio (sparkDash, T=0.0) | DFlash NVFP4 (E[τ]) | AR puro (M=1) | Aceleración |
|---|---:|---:|---:|
| EN structured_c1 | 249,41 tok/s (13,42) | 26,79 tok/s | 9,3× |
| EN code_c1 | 170,61 tok/s (8,79) | 26,62 tok/s | 6,4× |
| EN json_c1 (Free) | 116,46 tok/s (6,22) | 26,58 tok/s | 4,4× |
| EN json_guided_c1 (Schema) | 124,32 tok/s (6,89) | 26,16 tok/s | 4,8× |
| EN prose_c1 | 72,57 tok/s (3,49) | 26,63 tok/s | 2,7× |
| KO structured_c1 | 261,04 tok/s (14,17) | 26,56 tok/s | 9,8× |
| KO code_c1 | 188,17 tok/s (10,20) | 26,44 tok/s | 7,1× |
| KO json_c1 (Free) | 127,53 tok/s (6,89) | 26,44 tok/s | 4,8× |
| KO json_guided_c1 (Schema) | 128,67 tok/s (7,29) | 26,03 tok/s | 4,9× |
| KO prose_c1 | 51,77 tok/s (2,50) | 26,53 tok/s | 2,0× |

Otros datos medidos en la misma GPU:

| Prueba | Resultado |
|---|---|
| Prefill 4K (MXFP8 185T Strip) | 1.134,8 tok/s |
| Prefill 16K | 875,5 tok/s |
| Prefill 32K | 678,4 tok/s |
| Needles 16K (+DF NVFP4) | 811,3 tok/s PASS |
| Needles 24K (+DF VTQ_T3) | 685,9 tok/s PASS |
| Needles 32K (AR) | 733,4 tok/s PASS |
| Visión 27L RAM-Stream + DFlash NVFP4 (640×480, 266 soft tokens) | 225,0 ms, 93,72 tok/s, E[τ]=4,57 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 16 GB es el objetivo de diseño (RTX 5060 Ti 16 GB, RTX 5080 16 GB). En Windows WDDM se dispone de 14,22 GiB útiles; en Linux, 14,98 GiB.
- GPU recomendadas: RTX 5060 Ti 16 GB y RTX 5080 16 GB (sm_120a, Blackwell). Para 32 GB (RTX 5090, DGX Spark) el autor sugiere convertir a NVFP4 puro (16,10 GiB, 776,3 tok/s sin pérdida, 256K en VRAM completa). Para 12 GB (RTX 5070) existe la variante `BX-Gemma-4-31B-Win12G-DFlash-VTQ`.
- Cabe en GPU de consumo: sí, en modelos Blackwell de 16 GB con 0 % de offload.
- Opciones de despliegue: exclusivamente BlackwellXceed-Dense (`bxd` v0.3.0+). No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 26,5 tok/s en AR puro; hasta 261 tok/s en dominios estructurados en coreano con DFlash; prefill de 678-1.135 tok/s según longitud de contexto; visión en 225 ms para 640×480.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-Win16G-DFlash-VTQ | 31B denso | 8K-48K según plataforma y drafter | GGUF, `bxd` v0.3.0+ | Other | Hugging Face (560 descargas) |
| BX-Gemma-4-31B-Win12G-DFlash-VTQ | 31B denso | No disponible | GGUF, `bxd` | Other | Hugging Face |
| nvidia/Gemma-4-31B-IT-NVFP4 | 31B denso | Hasta 256K en 32 GB (según model card) | NVFP4, conversión local | Other | Hugging Face |
| google/gemma-4-31B-it | 31B denso | No disponible | Pesos originales | Gemma | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Dependencia estricta del motor propietario `bxd` v0.3.0+ y de GPUs Blackwell (sm_120a); no es un GGUF estándar utilizable en llama.cpp, Ollama o vLLM.
- La ventana de contexto efectiva varía según plataforma (Windows WDDM vs Linux) y drafter elegido: de 8K a 32K en 16 GB.
- Licencia "other" heredada del modelo base; es necesario revisar los términos de Gemma antes de uso comercial.
- La cuantización VTQ a 3,34 bpw puede degradar la calidad frente al modelo en FP16 o NVFP4 puro; el autor no publica evaluaciones de perplejidad ni benchmarks académicos.
- El drafter DFlash es específico del modelo base y no es reutilizable con otros modelos.
- Riesgo de alucinación y sesgos propios de Gemma 4 no documentados en la model card.
- El paquete no incluye pipeline declarado en el Hub (`Pipeline: no disponible`), lo que dificulta la integración con librerías estándar de Transformers.
- El autor solo reporta benchmarks en inglés y coreano; el rendimiento en otros idiomas multilingües no está medido.
- Repositorio con 0 likes y 560 descargas: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ
- Variante 12 GB: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ
- Motor BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Modelo base NVFP4: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Modelo original Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- README en coreano: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ/blob/main/README.ko.md
