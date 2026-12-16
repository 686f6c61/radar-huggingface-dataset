# jesdga/Qwen3.8-Flash-Next-Basalt

## Resumen

Qwen3.8-Flash-Next-Basalt es un paquete de pesos cuantizados del modelo Qwen/Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos (MoE) de la familia Qwen, publicados por el usuario jesdga para su uso con Basalt, un motor de inferencia local desarrollado por el mismo autor. El repositorio no contiene un modelo nuevo, sino conversiones a un formato propio (`.basalt`, version 2) que empaqueta pesos, tokenizador, un drafter MTP, el proyector de vision y una tabla de hiperconexiones en int8 en un unico fichero autocontenido.

El objetivo del proyecto es ofrecer inferencia de alta velocidad de este MoE en GPU NVIDIA Blackwell (sm_120) bajo Linux, con la posibilidad de usar una segunda GPU como nivel de expertos y de mantener en RAM del sistema los expertos que no caben en VRAM. El repositorio incluye once variantes de cuantizacion (desde IQ1_S hasta Q8_0, ademas de dos packs NVFP4 de NVIDIA) y datos medidos de velocidad y de fidelidad frente a precision completa.

Su relevancia practica radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo de gama alta (RTX 5090 mas una RTX 5060 Ti como peer), con tasas de 300 a 763 tokens/s en un solo flujo segun el pack, y con una API compatible con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base Qwen/Qwen3.8-Flash-Next |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Unsloth UD (IQ1_S, IQ1_M, IQ2_XS, IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q6_K_XL), Q8_0 y NVIDIA NVFP4 (con proyecciones densas en Q6_K o Q8_0) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | qwen-community-1.0 (identificada como "other" con nombre qwen-community-1.0) |
| Formato de pesos | `.basalt` version 2 (autocontenido: pesos, tokenizador, drafter MTP, proyector de vision y tabla de hiperconexiones int8) |
| Tamano del repositorio | 2569,7 GB |
| Tamano de fichero por pack | De 65,6 GiB (UD-IQ1_S) a 178,3 GiB (Q8_0) |
| Libreria | basalt |
| Modelo base | Qwen/Qwen3.8-Flash-Next (relacion: quantized) |
| Fecha de creacion | 2026-10-06 |
| Ultima actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer de mezcla de expertos. La informacion disponible no detalla el numero de capas, el numero de expertos ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF o DPO), por lo que estos datos deben considerarse no disponibles.

Lo que si se detalla es la capa de conversion que anade este repositorio. Cada fichero `.basalt` de version 2 incluye los pesos cuantizados, el tokenizador, un drafter MTP (multi-token prediction) para decodificacion especulativa, el proyector de vision y la tabla de hiperconexiones en int8 que el motor lee al arrancar. Respecto a la version 1, se elimina la politica del motor del propio pack (el perfil de expertos residentes pasa a distribuirse con el motor) y se almacena la tabla de hiperconexiones para evitar reconstruirla en cada inicio; los pesos no cambian y la salida es identica.

Un detalle tecnico relevante: los packs UD-IQ1_S, UD-IQ1_M, UD-IQ2_XS, UD-IQ3_XXS, UD-IQ4_XS y NVFP4 incorporan una capa MTP auto-destilada (`convert/mtp/rt/dense.bin`) para aumentar la tasa de aceptacion del borrador; el resto conserva la original. Los dos packs NVFP4 mantienen los expertos NVFP4 de NVIDIA bit a bit, con cabeza y embeddings en Q8_0, y difieren en el formato de las proyecciones densas (Q6_K frente a Q8_0). El directorio `convert/` permite convertir cualquier cuantizacion GGUF de este modelo a `.basalt`.

## Capacidades

- Generacion de texto en modo prosa, salida estructurada y conversacion (las tres metricas de velocidad se reportan por separado).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8-Flash-Next, aunque no se documentan resultados especificos en la informacion disponible.
- Vision: los packs incluyen el proyector de vision empaquetado, lo que indica soporte multimodal de imagen.
- Decodificacion especulativa mediante capa MTP, con drafter auto-destilado en determinados packs.
- Servidor con API compatible con OpenAI y Anthropic, lo que habilita integracion directa con clientes y frameworks existentes.
- Ejecucion distribuida: una segunda GPU puede actuar como nivel de expertos peer y los expertos que no caben en VRAM permanecen en RAM del sistema.
- Soporte de KV cache en int8 (configurable en `basalt_config.json`).
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de alta velocidad en estacion de trabajo: con un pack UD-IQ3_XXS o UD-IQ1_S en una RTX 5090 y una RTX 5060 Ti como peer se obtienen entre 342 y 763 tokens/s en un solo flujo, suficiente para asistentes interactivos con latencia percibida muy baja.
- Servidor de chat compatible con OpenAI: el motor expone una API compatible con OpenAI y Anthropic, de modo que puede sustituir a un endpoint remoto en herramientas que ya hablan ese protocolo sin cambiar el codigo cliente.
- Procesamiento por lotes de texto estructurado: los packs rinden entre 601 y 763 tokens/s en salida estructurada, lo que los hace adecuados para extraccion de campos, generacion de JSON y tareas de clasificacion masiva en local.
- Analisis de documentos con imagenes: al incluir el proyector de vision en el mismo fichero, el pack puede alimentar pipelines de extraccion de informacion de PDF escaneados o capturas sin depender de un servicio externo.
- Despliegue con memoria limitada: los packs IQ1_S e IQ1_M ocupan 65,6 y 67,1 GiB respectivamente y solo 31,1 y 32,4 GiB de expertos, permitiendo ejecutar el modelo con parte de los expertos en RAM del sistema en equipos con VRAM inferior al total del modelo.
- Entornos con requisitos de soberania de datos: al ejecutarse integramente en local sobre Linux y GPU Blackwell, el modelo evita el envio de datos a terceros, algo relevante en sectores regulados.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KLD y acuerdo top-1 frente a BF16 para once packs, lo que permite elegir el punto de equilibrio entre calidad y velocidad con datos medidos en lugar de estimaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos publicados son de velocidad de decodificacion y de fidelidad de cuantizacion.

Velocidad medida en un solo flujo, RTX 5090 a 400 W mas RTX 5060 Ti a 180 W (tokens/s):

| Pack | Prosa | Estructurado | Chat |
|---|---:|---:|---:|
| NVFP4-DQ6_K | 307 | 601 | 335 |
| UD-IQ3_XXS | 342 | 658 | 399 |
| UD-IQ4_XS | 300 | 608 | 363 |
| UD-IQ2_XS | 345 | 641 | 396 |
| UD-IQ1_S | 389 | 763 | 457 |
| UD-IQ1_M | 364 | 732 | 434 |
| Q8_0 | 112 | 166 | 101 |

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 de 512 tokens, con KV en int8, frente a una referencia BF16 en llama.cpp (PPL de referencia 3,273):

| Pack | Origen | Fichero | Expertos | PPL | KLD media | Mismo top-1 |
|---|---|---:|---:|---:|---:|---:|
| UD-IQ1_S | Unsloth | 65,6 GiB | 31,1 GiB | 3,405 | 0,2676 | 82,76% |
| UD-IQ1_M | Unsloth | 67,1 GiB | 32,4 GiB | 3,379 | 0,2560 | 83,19% |
| UD-IQ2_XS | Unsloth | 74,4 GiB | 39,4 GiB | 3,289 | 0,1829 | 86,21% |
| UD-IQ3_XXS | Unsloth | 81,6 GiB | 46,8 GiB | 3,242 | 0,1188 | 88,67% |
| UD-IQ4_XS | Unsloth | 90,9 GiB | 56,2 GiB | 3,231 | 0,0818 | 90,52% |
| UD-Q4_K_XL | Unsloth | 106,7 GiB | 71,7 GiB | 3,321 | 0,0496 | 92,63% |
| NVFP4-DQ6_K | NVIDIA | 122,0 GiB | 63,3 GiB | 3,304 | 0,0624 | 91,65% |
| NVFP4-DQ8 | NVIDIA | 123,3 GiB | 63,3 GiB | 3,297 | 0,0561 | 92,25% |
| UD-Q5_K_XL | Unsloth | 150,5 GiB | 91,6 GiB | 3,293 | 0,0255 | 94,82% |
| UD-Q6_K_XL | Unsloth | 160,6 GiB | 101,7 GiB | 3,283 | 0,0209 | 95,22% |
| Q8_0 | Unsloth | 178,3 GiB | 119,5 GiB | 3,279 | 0,0200 | 95,34% |

El pack NVFP4-DQ8 reduce el KLD en 0,0059 respecto al NVFP4-DQ6_K y decodifica aproximadamente un 7% mas lento en prosa y un 3% mas lento en salida estructurada.

## Requisitos de hardware

- GPU: cualquier NVIDIA Blackwell (sm_120) bajo Linux. Las mediciones publicadas se hicieron con una RTX 5090 a 400 W y una RTX 5060 Ti a 180 W como peer de expertos.
- VRAM: depende del pack. Los expertos residentes en VRAM van de 31,1 GiB (UD-IQ1_S) a 119,5 GiB (Q8_0); el fichero completo va de 65,6 GiB a 178,3 GiB. Los expertos que no caben en VRAM se mantienen en RAM del sistema.
- Cabe en GPU de consumo: si, en RTX 5090 para los packs IQ1_S, IQ1_M, IQ2_XS e IQ3_XXS con parte de los expertos en RAM; los packs Q8_0 y Q6_K_XL requieren configuraciones multi-GPU o mucho mas espacio en RAM.
- Despliegue: motor Basalt (binario `bin/basalt serve`), con API compatible con OpenAI y Anthropic. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato; el repositorio incluye utilidades de conversion desde GGUF.
- Almacenamiento: el repositorio completo ocupa 2569,7 GB, aunque basta descargar el fichero `.basalt` del pack elegido.
- Latencia y throughput: 101-763 tokens/s en un solo flujo segun pack y tipo de salida, con el hardware citado. No se publican datos de concurrencia ni de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Basalt (este) | No disponible | No disponible | 300-763 tokens/s en un flujo; KLD 0,0200-0,2676 segun pack | qwen-community-1.0 | Hugging Face, formato `.basalt` |
| Qwen/Qwen3.8-Flash-Next (original) | No disponible | No disponible | Referencia BF16 con PPL 3,273 en wikitext-2 | No disponible | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF | No disponible | No disponible | No disponible | No disponible | Hugging Face, formato GGUF |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | No disponible | No disponible | No disponible | No disponible | Hugging Face, formato NVFP4 |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye modelos de otra familia con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Los packs de baja precision (IQ1_S, IQ1_M, IQ2_XS) presentan una divergencia apreciable frente a BF16: KLD de 0,2676, 0,2560 y 0,1829, con acuerdo top-1 del 82,76%, 83,19% y 86,21%. Para tareas sensibles a la fidelidad conviene usar Q5_K_XL, Q6_K_XL o Q8_0 (KLD entre 0,0200 y 0,0255).
- La PPL de cada pack no es una medida de cercania a precision completa; hay que leerla junto con KLD y el acuerdo top-1.
- Requiere GPU NVIDIA Blackwell (sm_120) y Linux; no hay soporte documentado para GPU AMD, Apple Silicon ni Windows.
- El formato `.basalt` version 2 exige Basalt 0.2.0 o posterior; los ficheros de version 1 requieren conversion local con `basalt_v1_to_v2.py`.
- El modelo base se distribuye bajo qwen-community-1.0, una licencia "other" con terminos propios que deben revisarse antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, por lo que estos aspectos deben validarse antes de llevar el modelo a produccion.
- El rendimiento publicado corresponde a un unico flujo y a un hardware concreto; no hay datos de concurrencia, latencia de primer token ni comportamiento bajo carga.
- El repositorio ocupa 2569,7 GB en total; conviene descargar solo el pack necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Web del proyecto: https://basaltllm.com
- Changelog del formato de fichero: https://github.com/jesdga95/basalt/blob/main/docs/basalt-file-changelog.md
- Documentacion del fichero de modelo: https://github.com/jesdga95/basalt/blob/main/docs/model-file.md
- Documentacion de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Pack NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
