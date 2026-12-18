# FahadAlAlawi/Qwen3.8-Flash-Next-Basalt-RTX40

## Resumen

Qwen3.8-Flash-Next-Basalt-RTX40 es un empaquetado de pesos cuantizados del modelo Qwen/Qwen3.8-Flash-Next (arquitectura MoE) en el formato propietario `.basalt`, publicado por FahadAlAlawi para su motor de inferencia Basalt-RTX40, orientado a GPUs NVIDIA RTX 40-Series (`sm_89`). No es un modelo nuevo ni un ajuste fino: el autor lo etiqueta explicitamente como `base_model_relation: quantized`, es decir, una redistribucion de cuantizaciones del modelo base de Qwen en un contenedor optimizado para un runtime concreto.

El problema que resuelve es el de ejecutar un modelo MoE de gran tamano en GPUs de consumo mediante colocacion flexible de expertos: los expertos que no caben en VRAM permanecen en RAM del sistema y el motor los intercambia segun necesidad. Cada archivo `.basalt` es autocontenido e incluye pesos, tokenizador, un drafter MTP para decodificacion especulativa, el proyector de vision y la tabla de hyper-connection en int8 que el motor lee al arrancar.

Su relevancia es acotada pero clara: ofrece 11 perfiles de cuantizacion (desde 65,6 GiB hasta 178,3 GiB) con mediciones publicadas de perplejidad, KLD y acuerdo top-1 frente a la referencia BF16, ademas de APIs compatibles con OpenAI y Anthropic. El repo ocupa 1322,5 GB y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental de un autor individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), modelo base Qwen/Qwen3.8-Flash-Next |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se publica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ1_M, UD-IQ2_XS, UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, Q8_0, NVFP4-DQ6_K, NVFP4-DQ8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.basalt` version 2 (requiere Basalt-RTX40 0.2.0 o superior) |
| Tamano del repositorio | 1322,5 GB |
| Libreria | basalt |
| Hardware objetivo | NVIDIA RTX 40-Series (`sm_89`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos de Qwen. Este repositorio no aporta informacion sobre el entrenamiento del modelo base: no se publican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta el numero total de parametros ni los parametros activos por token.

La innovacion tecnica relevante esta en el empaquetado y el runtime, no en el modelo. Cada archivo `.basalt` v2 incorpora pesos, tokenizador, un drafter MTP (multi-token prediction) para decodificacion especulativa, el proyector de vision y una tabla de hyper-connection en int8 que el motor lee al inicio, evitando reconstruirla en cada arranque. El perfil de expertos (que expertos se cargan inicialmente en VRAM) se distribuye con el motor, no con el archivo, de modo que una mejora del perfil no obliga a redescargar pesos. Los packs UD-IQ1_S, UD-IQ1_M, UD-IQ2_XS, UD-IQ3_XXS, UD-IQ4_XS y los NVFP4 incluyen una capa MTP autodestilada (`convert/mtp/rt/dense.bin`) para aumentar la aceptacion del borrador; el resto conserva la capa original. Los packs NVFP4 mantienen los expertos NVFP4 de NVIDIA bit a bit, con cabeza y embedding en Q8_0, y el sufijo `D` indica el formato de las proyecciones densas (Q6_K o Q8_0). Existe una herramienta de migracion local de v1 a v2 (`tools/migrations/basalt_v1_to_v2.py`) que no requiere recuantizar.

## Capacidades

- Generacion de texto y conversacion multi-turno, con APIs compatibles con OpenAI y Anthropic expuestas por el motor.
- Razonamiento y codigo: heredados del modelo base Qwen3.8-Flash-Next, aunque no se documentan capacidades concretas en la model card.
- Vision: cada pack incluye un proyector de vision, por lo que el modelo es multimodal en entrada de imagen.
- Decodificacion especulativa mediante drafter MTP, con capas autodestiladas en varios packs para mejorar la aceptacion.
- Colocacion flexible de expertos: los expertos que no caben en VRAM se mantienen en RAM del sistema.
- Soporte multilingue: no disponible (no se enumeran idiomas).
- Tool calling y uso como agente: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en estaciones de trabajo con RTX 40-Series: el motor permite cargar en VRAM solo los expertos mas usados y dejar el resto en RAM, lo que hace viable ejecutar un modelo de decenas o cientos de GiB en una GPU de consumo con suficiente memoria del sistema.
- Sustitucion de API en desarrollo de aplicaciones: al exponer APIs compatibles con OpenAI y Anthropic, el modelo puede colocarse detras de clientes y SDK ya existentes sin reescribir el codigo de integracion.
- Procesamiento de documentos con imagenes: el proyector de vision incluido en cada pack permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados, siempre que se valide la calidad frente al modelo base.
- Evaluacion comparativa de cuantizaciones: los datos publicados de PPL, KLD y acuerdo top-1 permiten elegir el pack segun el compromiso entre memoria y fidelidad; por ejemplo, UD-IQ4_XS (90,9 GiB) ofrece KLD 0,0818 y 90,52 % de acuerdo top-1, mientras que Q8_0 (178,3 GiB) baja a KLD 0,0200 y 95,34 %.
- Servicio de generacion de codigo o texto estructurado en local: los benchmarks de velocidad del autor muestran hasta 763 tokens/s en salida estructurada con UD-IQ1_S, lo que resulta adecuado para tareas de autocompletado o generacion de JSON en entornos sin conexion.
- Prototipado de agentes con decodificacion especulativa: el drafter MTP integrado acelera la generacion autoregresiva, util en bucles de razonamiento de varios pasos donde la latencia por token es critica.
- Analisis de fidelidad de cuantizaciones para investigacion: la documentacion de precision del motor mide cada redondeo introducido, lo que sirve para estudiar el impacto de IQ1/IQ2 frente a Q8_0 en un MoE real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de calidad de cuantizacion y velocidad de decodificacion.

Calidad frente a la referencia BF16 (perplejidad de referencia 3,273; 100 fragmentos de wikitext-2 de 512 tokens; KV en int8; RTX 5090 a 400 W + RTX 5060 Ti a 180 W):

| Pack | Origen | Archivo | Expertos | PPL | KLD medio | Mismo top-1 |
|---|---|---|---|---|---|---|
| UD-IQ1_S | Unsloth | 65,6 GiB | 31,1 GiB | 3,405 | 0,2676 | 82,76 % |
| UD-IQ1_M | Unsloth | 67,1 GiB | 32,4 GiB | 3,379 | 0,2560 | 83,19 % |
| UD-IQ2_XS | Unsloth | 74,4 GiB | 39,4 GiB | 3,289 | 0,1829 | 86,21 % |
| UD-IQ3_XXS | Unsloth | 81,6 GiB | 46,8 GiB | 3,242 | 0,1188 | 88,67 % |
| UD-IQ4_XS | Unsloth | 90,9 GiB | 56,2 GiB | 3,231 | 0,0818 | 90,52 % |
| UD-Q4_K_XL | Unsloth | 106,7 GiB | 71,7 GiB | 3,321 | 0,0496 | 92,63 % |
| NVFP4-DQ6_K | NVIDIA | 122,0 GiB | 63,3 GiB | 3,304 | 0,0624 | 91,65 % |
| NVFP4-DQ8 | NVIDIA | 123,3 GiB | 63,3 GiB | 3,297 | 0,0561 | 92,25 % |
| UD-Q5_K_XL | Unsloth | 150,5 GiB | 91,6 GiB | 3,293 | 0,0255 | 94,82 % |
| UD-Q6_K_XL | Unsloth | 160,6 GiB | 101,7 GiB | 3,283 | 0,0209 | 95,22 % |
| Q8_0 | Unsloth | 178,3 GiB | 119,5 GiB | 3,279 | 0,0200 | 95,34 % |

Velocidad de decodificacion (un solo flujo, RTX 5090 a 400 W + RTX 5060 Ti a 180 W, tokens/s; el autor advierte que son mediciones de los packs y no de RTX 40-Series):

| Pack | Prosa | Estructurado | Chat |
|---|---|---|---|
| NVFP4-DQ6_K | 307 | 601 | 335 |
| UD-IQ3_XXS | 342 | 658 | 399 |
| UD-IQ4_XS | 300 | 608 | 363 |
| UD-IQ2_XS | 345 | 641 | 396 |
| UD-IQ1_S | 389 | 763 | 457 |
| UD-IQ1_M | 364 | 732 | 434 |
| Q8_0 | 112 | 166 | 101 |

Segun el autor, NVFP4-DQ8 reduce el KLD en 0,0059 respecto a NVFP4-DQ6_K y decodifica aproximadamente un 7 % mas lento en prosa y un 3 % en salida estructurada.

## Requisitos de hardware

- VRAM estimada: depende del pack. Los expertos ocupan entre 31,1 GiB (UD-IQ1_S) y 119,5 GiB (Q8_0); el archivo completo va de 65,6 GiB a 178,3 GiB. Con colocacion flexible de expertos, solo la parte residente debe caber en VRAM y el resto permanece en RAM del sistema.
- GPU recomendadas: el motor esta dirigido a NVIDIA RTX 40-Series (`sm_89`), es decir, RTX 4090, RTX 4080, RTX 4070 y equivalentes de portatil. Las mediciones publicadas de velocidad se hicieron en RTX 5090 + RTX 5060 Ti, no en RTX 40-Series.
- Cabe en GPU de consumo: si, con los packs de menor tamano (UD-IQ1_S, UD-IQ1_M, UD-IQ2_XS) y siempre que la RAM del sistema cubra los expertos no residentes. Los packs Q5_K_XL, Q6_K_XL y Q8_0 requieren configuraciones multi-GPU o mucha memoria de sistema.
- Opciones de despliegue: exclusivamente Basalt-RTX40 0.2.0 o superior, con APIs compatibles con OpenAI y Anthropic. No se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 101 a 457 tokens/s en chat y 166 a 763 tokens/s en salida estructurada segun el pack, medidos en RTX 5090 + RTX 5060 Ti. No hay datos de latencia para RTX 40-Series en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Basalt-RTX40 (este) | no disponible (MoE) | no disponible | KLD 0,0200-0,2676 y 82,76-95,34 % top-1 segun pack; 101-763 tokens/s en RTX 5090 + RTX 5060 Ti | qwen-community-1.0 | Hugging Face, formato `.basalt`, solo con Basalt-RTX40 |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible (MoE) | no disponible | referencia BF16, PPL 3,273 | qwen-community-1.0 | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF | no disponible (MoE) | no disponible | cuantizaciones UD-IQ/UD-Q en GGUF; mismo origen de pesos que los packs Unsloth de este repo | qwen-community-1.0 | Hugging Face, formato GGUF |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible (MoE) | no disponible | expertos NVFP4; origen de los packs NVFP4-DQ6_K y NVFP4-DQ8 | qwen-community-1.0 | Hugging Face, formato NVFP4 |

La diferencia practica frente a las alternativas no esta en los pesos sino en el contenedor: este repositorio agrupa tokenizador, drafter MTP, proyector de vision y tabla int8 en un unico `.basalt`, a cambio de atarse a un motor concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se documenta nada sobre sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible. Los packs de menor precision (UD-IQ1_S, UD-IQ1_M) muestran un KLD de 0,2676 y 0,2560 y un acuerdo top-1 de 82,76 % y 83,19 %, lo que implica divergencia medible respecto a BF16 y puede degradar tareas sensibles a la fidelidad.
- Limitaciones de contexto e idioma: no se publica longitud de contexto ni lista de idiomas soportados.
- Restricciones de licencia: `qwen-community-1.0`, etiquetada como `other` en Hugging Face. No se detallan en la informacion disponible las condiciones de uso comercial; deben consultarse en el archivo LICENSE del repositorio.
- Dependencia total del runtime: los archivos son `.basalt` version 2 y requieren Basalt-RTX40 0.2.0 o superior; no son utilizables con vLLM, llama.cpp, Ollama ni TGI.
- Hardware objetivo restringido: el motor esta pensado para `sm_89` (RTX 40-Series); las cifras de velocidad publicadas corresponden a RTX 5090 + RTX 5060 Ti y el propio autor advierte que no son mediciones de RTX 40-Series.
- Madurez del artefacto: 0 descargas, 0 likes, autor individual y un repositorio de 1322,5 GB; el autor indica que las cifras de velocidad cambian con cada release.
- Consumo de memoria del sistema: los expertos no residentes en VRAM se alojan en RAM, por lo que el requisito real de memoria es la suma de VRAM y RAM, no solo la VRAM.
- Versionado de formato: los archivos v1 no son directamente compatibles con el motor 0.2.0 y requieren conversion local con `basalt_v1_to_v2.py`, que necesita numpy y espacio para una segunda copia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FahadAlAlawi/Qwen3.8-Flash-Next-Basalt-RTX40
- Motor Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Changelog del formato `.basalt`: https://github.com/FahadAlAlawi/Basalt-RTX40/blob/main/docs/basalt-file-changelog.md
- Documentacion de precision: https://github.com/FahadAlAlawi/Basalt-RTX40/tree/main/docs/precision
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Cuantizaciones NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
