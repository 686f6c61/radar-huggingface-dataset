# karwin7664/BX-Gemma-4-12B-it-NVFP4

## Resumen

BX-Gemma-4-12B-it-NVFP4 es una versión cuantizada de los pesos de `google/gemma-4-12B-it` (modelo denso de 11.907.350.649 parámetros) distribuida por el usuario karwin7664 bajo el formato propietario `blackwellxceed-dense` (`bxd`), con empaquetado GGUF y cuantización nativa NVFP4 (FP4 E2M1 con micro-escalas FP8 E4M3). El modelo está pensado para ejecutarse a velocidad nativa en Tensor Cores de GPU Blackwell (sm_100a/103a/120a/121a) mediante el motor CUDAXceed y sus forks por arquitectura.

El repositorio incluye además un drafter de decodificación especulativa (`z-lab/gemma4-12B-it-DFlash`, bloque de 5 capas con tamaño de bloque 16, también en NVFP4, de 390 MiB) que se distribuye junto con el modelo principal para acelerar la generación mediante verificación sin pérdida. El peso principal ocupa 6,25 GiB, lo que permite carga completa en VRAM en tarjetas de consumo de 12-16 GB como la RTX 5070 o la RTX 5060 Ti 16GB.

Su relevancia radica en la optimización de inferencia: al ser una cuantización NVFP4 orientada a Blackwell con decodificación especulativa integrada, permite desplegar un modelo de casi 12B parámetros con contexto declarado de 32.768 tokens en GPUs de gama media-alta con alta tasa de generación. La licencia heredada es `gemma`, la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-12B-it`); cuantización NVFP4 nativa para Blackwell |
| Parámetros totales | 11.907.350.649 (según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor del ejemplo de arranque del README) |
| Tipos de cuantización | NVFP4 (FP4 E2M1 con micro-escalas FP8 E4M3); GGUF cuantizado |
| Idiomas soportados | No disponible (el README menciona generación coherente en inglés y coreano en las pruebas de integridad, pero no se declara una lista oficial) |
| Licencia | Gemma |
| Formato de pesos | GGUF (repo de 7,1 GB) |
| Tamaño del peso principal | 6,25 GiB (`gemma4_12b_it_nvfp4.gguf`) |
| Drafter especulativo | 390 MiB (`gemma4_12b_it_dflash_nvfp4.gguf`), DFlash 5L, B=16, NVFP4 |
| Librería | blackwellxceed-dense (`bxd`) |
| Descargas | 2.395 |
| Fecha de creación | 21 de diciembre de 2026 |
| Última actualización | 30 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso al que el repositorio aplica una conversión a cuantización NVFP4 nativa, es decir, pesos en formato FP4 E2M1 con micro-escalas en FP8 E4M3, optimizados para las Tensor Cores de las GPU Blackwell (arquitectura `sm_100a/103a/120a/121a`). No hay información disponible sobre el entrenamiento original de `google/gemma-4-12B-it` en la información proporcionada: no se detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La principal innovación técnica del repositorio es la integración de un drafter de decodificación especulativa empaquetado junto con el modelo principal: `z-lab/gemma4-12B-it-DFlash`, un bloque de 5 capas con tamaño de bloque 16 en NVFP4, con verificación de decodificación sin pérdida verificado en hardware físico. El README informa de valores esperados de aceptación E[τ] de 8,50 en código y 10,20 en tareas estructuradas, medidos en una V100. La integridad de los artefactos se valida con checksums en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto en inglés y coreano, validada de extremo a extremo en hardware físico según el autor.
- Razonamiento y generación de código (el drafter reporta E[τ] de 8,50 en código y 10,20 en salida estructurada).
- Generación de salida estructurada (tareas de estructuras de datos, según las métricas del drafter).
- Decodificación especulativa con verificación sin pérdida mediante el drafter DFlash incluido.
- Inferencia con contexto de 32.768 tokens en el ejemplo de arranque.
- Ejecución en Tensor Cores nativas de Blackwell y puentes de compatibilidad a Ada Lovelace (NVFP4→FP8 QMMA) y Hopper (W4A8-FP8 WGMMA).
- Capacidades multilingües: no se declara más allá de la verificación en inglés y coreano indicada por el autor.
- No se declara soporte explícito de tool calling, function calling ni agentes en la información disponible.
- No se declara soporte de visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en GPU Blackwell de consumo: el peso de 6,25 GiB cabe completo en VRAM en tarjetas como RTX 5070 de 12 GB o RTX 5060 Ti 16 GB, permitiendo ejecutar un modelo denso de casi 12B con contexto de 32.768 tokens sin descarga a memoria del sistema.
- Aplicaciones de asistente técnico en inglés o coreano: el autor verifica generación coherente en ambos idiomas, adecuado para asistentes desplegados en mercados concretos donde se requiere baja latencia local.
- Generación de código asistida en entornos locales: el drafter DFlash reporta una aceptación E[τ] de 8,50 en código, lo que acelera la decodificación especulativa en herramientas de autocompletado o revisión de código que se ejecutan en la misma máquina.
- Producción de salida estructurada: con E[τ] de 10,20 en tareas estructuradas, el modelo es adecuado para pipelines que generan JSON, tablas o informes con esquema fijo en local.
- Servidores de inferencia con arranque simple: el comando `bxd serve` con puerto y contexto configurables permite levantar un endpoint HTTP en una máquina con GPU Blackwell sin infraestructura adicional.
- Prototipado y benchmarking de cuantización NVFP4: el repositorio hace de referencia reproducible (checksums, dos ficheros GGUF, benchmark declarado) para investigar el impacto de FP4 en modelos densos frente a FP8 o FP16 en el mismo hardware.
- Despliegue con puentes de compatibilidad en Ada y Hopper: en tarjetas RTX 40 o H100/H200 se puede ejecutar con las conversiones NVFP4→FP8 y W4A8-FP8 que ofrecen los forks `AdaXceed-Dense` y `HopperXceed-Dense`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente una tabla de rendimiento parcial:

| Configuración | Suite de prompts | Temp. | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| Blackwell sm_120a, NVFP4 nativo + DFlash | Full-VRAM 6,25 GiB + 390 MiB de drafter | 0,0 / 0,7 | No disponible (el README indica "Full-VRAM (RTX 5060 Ti 16G / 5070 12G / 5080 / 5090)" pero no publica cifras) | Valores esperados E[τ] = 8,50 (código) / 10,20 (estructurado), verificados en V100 |

No figuran cifras de throughput en tok/s ni comparaciones frente a modelos similares en la documentación analizada.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,25 GiB para el peso principal + 0,39 GiB para el drafter especulativo, es decir, aproximadamente 6,64 GiB sólo en pesos. A ello hay que sumar cache KV para el contexto elegido (32.768 tokens en el ejemplo). Con el margen habitual, se recomienda una GPU con 8 GB o más para 32K tokens y texto de moderada longitud.
- GPU recomendadas por el autor: RTX 5060 Ti 16 GB, RTX 5070 12 GB, RTX 5080 y RTX 5090 con carga completa en VRAM y drafter. Para arquitecturas no Blackwell, los forks `AdaXceed-Dense` (RTX 40, L40S, RTX 6000 Ada, sm_89) y `HopperXceed-Dense` (H100 SXM5, H100 PCIe, NVL, H200, GH200, sm_90a) ofrecen conversiones de ejecución (NVFP4→FP8 y W4A8-FP8 respectivamente). La familia BlackwellXceed cubre B200, B300 Ultra, RTX PRO 6000 y DGX Spark.
- ¿Cabe en GPU de consumo? Sí: en la familia RTX 50 (por ejemplo, RTX 5070 de 12 GB con margen para caché) y en RTX 5060 Ti 16 GB. En RTX 40 no se puede cargar el NVFP4 nativo y se ha de usar el fork Ada con conversión NVFP4→FP8.
- Opciones de despliegue: la única ruta documentada es el motor CUDAXceed/BlackwellXceed-Dense (`bxd`), con el comando `bxd serve --model gemma4_12b_it_nvfp4.gguf --drafter gemma4_12b_it_dflash_nvfp4.gguf --ctx 32768 --port 8080`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible, aunque el formato es GGUF.
- Latencia y throughput estimados: no disponibles en tok/s numéricos. El `E[τ]` de 8,50 en código y 10,20 en estructurado del drafter sugiere una mejora de aproximadamente 8 a 10 tokens verificados por paso en esas tareas, pero el repositorio no publica tok/s finales.

## Comparativa con modelos similares

No se dispone de datos públicos de rendimiento o cuantizaciones comparables para construir una tabla detallada. La siguiente tabla recoge únicamente lo confirmado en la información disponible:

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Notas |
|---|---|---|---|---|---|
| BX-Gemma-4-12B-it-NVFP4 | 11,9B totales (denso) | 32.768 tokens (ejemplo de arranque) | NVFP4, GGUF | Gemma | Optimizado para Blackwell con drafter DFlash; autor externo (karwin7664) |
| google/gemma-4-12B-it | 11,9B (base) | No disponible en esta ficha | Pesos originales (formato no especificado) | Gemma | Modelo oficial de Google del que deriva el repositorio |
| z-lab/gemma4-12B-it-DFlash | No disponible (drafter de 5 capas) | No disponible | NVFP4, 390 MiB | No disponible | Drafter de decodificación especulativa, incluido como archivo |
| Alternativas de 12B comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de información verificada de otros modelos en el repositorio |

## Limitaciones y advertencias

- Repositorio no oficial: `karwin7664/BX-Gemma-4-12B-it-NVFP4` es una cuantización de terceros de `google/gemma-4-12B-it`; no hay verificación independiente del autor ni de Google sobre estos pesos. El autor declara haber verificado coherencia en GPU física y checksums, pero la evidencia es proporcionada por el propio autor.
- Fuerte dependencia de hardware: el formato NVFP4 sólo se ejecuta de forma nativa en Tensor Cores Blackwell; en Ada Lovelace o Hopper requiere conversiones a FP8 que pueden alterar la precisión y el rendimiento. No hay ruta de despliegue confirmada fuera del ecosistema Xceed.
- Riesgo de alucinación: propio de todo LLM denso de 12B en producción; no se han publicado evaluaciones de fiabilidad ni de tasa de alucinación.
- Idiomas y cobertura: la verificación declarada se limita a inglés y coreano; no hay evidencia de calidad en castellano ni en otros idiomas. La lista oficial de idiomas del modelo base no aparece en la información disponible.
- Contexto: el valor de 32.768 tokens proviene del ejemplo de arranque y no de una especificación oficial del modelo base; no hay datos sobre degradación de atención en contextos largos.
- Licencia: heredada de Gemma; el uso comercial está sujeto a las condiciones de la licencia Gemma, que incluye obligaciones de uso prohibido y de atribución. Hay que revisar los términos antes de producción.
- Sin soporte declarado de tool calling, function calling, agentes o visión en la información disponible; no se recomienda integrarlo en flujos que dependan de esas capacidades sin validación empírica.
- Fechas del repositorio: creado el 21 de diciembre de 2026 y actualizado el 30 de diciembre del mismo año; el proyecto es muy reciente y no se han acumulado likes ni validación comunitaria (0 likes con 2.395 descargas).
- Metadatos incompletos: no se declara el pipeline en el Hub, no aparece el modelo base como etiqueta explícita de pipeline y no se describe la composición del dataset de entrenamiento ni el proceso de RLHF/DPO.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Motor unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork principal BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Diagrama de configuración e interacción de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-Gemma-4-12B-it-NVFP4
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y gate de hardware para la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
