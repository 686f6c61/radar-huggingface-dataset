# jesdga/Qwen3.8-Flash-Next-Basalt

## Resumen

Qwen3.8-Flash-Next-Basalt es un repositorio de pesos cuantizados del modelo Qwen3.8-Flash-Next (arquitectura mixture-of-experts) empaquetados en el formato propietario `.basalt` (versión 2) para el motor de inferencia local Basalt, desarrollado por jesdga. No es un modelo nuevo: es una redistribución cuantizada del modelo base de Qwen, con 11 variantes de pack que cubren desde cuantizaciones de 1 bit (IQ1_S) hasta Q8_0, además de dos packs NVFP4 con expertos en formato nativo de NVIDIA Blackwell.

El valor del repositorio está en la combinación de cuantizaciones agresivas con un motor diseñado específicamente para ejecutar MoE grande en GPUs Blackwell consumer, descargando expertos no residentes a RAM del sistema y usando una segunda GPU como tier de expertos peer. El autor publica métricas de velocidad (hasta 763 tokens/s en salida estructurada con IQ1_S) y de fidelidad frente a BF16 (KLD, acuerdo top-1 y perplejidad) para cada pack, lo que permite elegir el compromiso calidad/velocidad con datos medidos.

El repositorio acumula más de 8 millones de descargas y 208 likes, con un tamaño total de 2.569,7 GB. La licencia aplicable es `qwen-community-1.0`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) del modelo base Qwen3.8-Flash-Next; pesos empaquetados en formato `.basalt` v2 |
| Parametros totales | No disponible de forma explícita; el pack Q8_0 ocupa 178,3 GiB en disco, lo que sitúa el orden de magnitud en el rango de cientos de miles de millones de parámetros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unsloth UD: IQ1_S, IQ1_M, IQ2_XS, IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q6_K_XL; Q8_0; NVIDIA NVFP4 (con proyecciones densas en Q6_K o Q8_0) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | `qwen-community-1.0` (campo `license: other` en la model card) |
| Formato de pesos | `.basalt` versión 2 (requiere Basalt 0.2.0 o superior); kit de conversión desde GGUF en `convert/` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer con arquitectura mixture-of-experts. Basalt no modifica los pesos: los repaqueta en archivos `.basalt` autocontenidos que incluyen pesos, tokenizador, drafter MTP, proyector de visión y una tabla int8 de hyper-connection que el motor lee al arrancar. La versión 2 del formato elimina datos de política del motor del pack (el perfil de expertos ahora se distribuye con el motor) y almacena la tabla int8, evitando reconstruirla en cada inicio; los pesos y la salida son idénticos a la versión 1.

En los packs UD-IQ1_S, UD-IQ1_M, UD-IQ2_XS, UD-IQ3_XXS, UD-IQ4_XS y NVFP4 se incluye una capa MTP autodestilada (`convert/mtp/rt/dense.bin`) para mejorar la aceptación del borrador en decodificación especulativa; el resto conserva la capa MTP original. Los packs NVFP4 mantienen los expertos NVFP4 de NVIDIA bit a bit y cuantizan la cabeza y el embedding a Q8_0; el sufijo `D` indica el formato de las proyecciones densas (Q6_K o Q8_0). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-Flash-Next.
- Decodificación especulativa mediante capa MTP, con variantes autodestiladas en parte de los packs.
- Soporte de visión: el pack incluye proyector de visión, por lo que el modelo puede procesar entradas multimodales.
- API compatible con OpenAI y Anthropic expuesta por el servidor Basalt, lo que facilita integrar tool calling y function calling estándar.
- Ejecución de MoE con expertos residentes en VRAM y expertos no residentes en RAM del sistema, más un segundo tier de expertos en una GPU peer.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en estación de trabajo con GPU Blackwell consumer: con un pack como UD-IQ1_S (65,6 GiB de archivo, 31,1 GiB de expertos) el modelo cabe en una RTX 5090 más una RTX 5060 Ti como tier peer, y el motor mueve el resto de expertos a RAM del sistema.
- Servicio de chat de baja latencia en local: el pack NVFP4-DQ6_K alcanza 601 tokens/s en salida estructurada y 335 tokens/s en chat sobre RTX 5090 + RTX 5060 Ti, adecuado para asistentes interactivos con múltiples usuarios concurrentes en un servidor propio.
- Generación estructurada (JSON, extracción de campos, clasificación con esquema): los packs de baja precisión rinden entre 641 y 763 tokens/s en modo estructurado, lo que permite procesar lotes grandes de documentos en pipelines de ETL o extracción de datos.
- Sustitución de API en la nube por compatibilidad OpenAI/Anthropic: el servidor Basalt expone endpoints compatibles, de modo que aplicaciones existentes que llaman a esas APIs pueden redirigirse a la instancia local sin reescribir el cliente.
- Despliegue con presupuesto de VRAM ajustado: los packs IQ1_S e IQ1_M mantienen un acuerdo top-1 con BF16 del 82,76 % y 83,19 % respectivamente, aceptables para tareas de chat o resumen donde prima la velocidad y no la fidelidad exacta.
- Tareas que exigen alta fidelidad al modelo original: los packs UD-Q6_K_XL y Q8_0 alcanzan un 95,22 % y 95,34 % de acuerdo top-1 con KLD de 0,0209 y 0,0200, adecuados para evaluación de calidad o generación sensible a matices.
- Análisis de imágenes con el proyector de visión incluido en cada pack, útil en aplicaciones de inspección visual o extracción de información de documentos escaneados.

## Benchmarks y rendimiento

Velocidad medida en un solo stream sobre RTX 5090 a 400 W con RTX 5060 Ti peer a 180 W (tokens/s):

| Pack | Prosa | Estructurado | Chat |
|---|---:|---:|---:|
| NVFP4-DQ6_K | 307 | 601 | 335 |
| UD-IQ3_XXS | 342 | 658 | 399 |
| UD-IQ4_XS | 300 | 608 | 363 |
| UD-IQ2_XS | 345 | 641 | 396 |
| UD-IQ1_S | 389 | 763 | 457 |
| UD-IQ1_M | 364 | 732 | 434 |
| Q8_0 | 112 | 166 | 101 |

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 de 512 tokens, comparando contra una referencia BF16 en llama.cpp (perplejidad de referencia 3,273), con KV en int8:

| Pack | Archivo | Expertos | PPL | KLD medio | Top-1 igual |
|---|---:|---:|---:|---:|---:|
| UD-IQ1_S | 65,6 GiB | 31,1 GiB | 3,405 | 0,2676 | 82,76 % |
| UD-IQ1_M | 67,1 GiB | 32,4 GiB | 3,379 | 0,2560 | 83,19 % |
| UD-IQ2_XS | 74,4 GiB | 39,4 GiB | 3,289 | 0,1829 | 86,21 % |
| UD-IQ3_XXS | 81,6 GiB | 46,8 GiB | 3,242 | 0,1188 | 88,67 % |
| UD-IQ4_XS | 90,9 GiB | 56,2 GiB | 3,231 | 0,0818 | 90,52 % |
| UD-Q4_K_XL | 106,7 GiB | 71,7 GiB | 3,321 | 0,0496 | 92,63 % |
| NVFP4-DQ6_K | 122,0 GiB | 63,3 GiB | 3,304 | 0,0624 | 91,65 % |
| NVFP4-DQ8 | 123,3 GiB | 63,3 GiB | 3,297 | 0,0561 | 92,25 % |
| UD-Q5_K_XL | 150,5 GiB | 91,6 GiB | 3,293 | 0,0255 | 94,82 % |
| UD-Q6_K_XL | 160,6 GiB | 101,7 GiB | 3,283 | 0,0209 | 95,22 % |
| Q8_0 | 178,3 GiB | 119,5 GiB | 3,279 | 0,0200 | 95,34 % |

El pack NVFP4-DQ8 reduce el KLD en 0,0059 respecto a NVFP4-DQ6_K (el redondeo de las densas a BF16 restante supondría 0,003 adicionales) a cambio de un 7 % menos de velocidad en prosa y un 3 % menos en salida estructurada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del pack. Los expertos residentes van de 31,1 GiB (UD-IQ1_S) a 119,5 GiB (Q8_0); el archivo completo va de 65,6 GiB a 178,3 GiB. Con `resident-experts: true` los expertos no residentes se sirven desde RAM del sistema.
- GPU soportadas: cualquier NVIDIA Blackwell con capacidad de cómputo sm_120 (RTX 5090, RTX 5060 Ti y familia). No hay soporte indicado para Ampere, Ada ni GPUs de centro de datos no Blackwell.
- Configuración de referencia del autor: RTX 5090 a 400 W como GPU principal y RTX 5060 Ti a 180 W como peer de expertos.
- Cabe en GPU consumer: sí, en Blackwell consumer; no se indica compatibilidad con GPUs consumer de generaciones anteriores.
- Opciones de despliegue: motor Basalt (versión 0.2.0 o superior) en Linux, con servidor compatible OpenAI y Anthropic. Los packs se generan desde GGUF de Unsloth o NVFP4 de NVIDIA mediante `tools/convert/convert.py`; también existe un script de migración v1 a v2 que no recuantiza.
- Latencia y throughput: ver tabla de velocidad; entre 101 y 457 tokens/s en chat según pack, y entre 166 y 763 tokens/s en salida estructurada.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-Flash-Next-Basalt | Qwen3.8-Flash-Next-GGUF (Unsloth) | Qwen3.8-Flash-Next-NVFP4 (NVIDIA) |
|---|---|---|---|
| Formato | `.basalt` v2 | GGUF | NVFP4 (safetensors) |
| Packs disponibles | 11 (IQ1_S a Q8_0, NVFP4 DQ6_K/DQ8) | Cuantizaciones UD y Q8_0 | NVFP4 con densas Q6_K o Q8_0 |
| Motor | Basalt (Blackwell, sm_120) | llama.cpp y derivados | Motores con soporte NVFP4 |
| Velocidad publicada | Hasta 763 tokens/s estructurado | No disponible | No disponible |
| MTP autodestilado | Sí en IQ1_S, IQ1_M, IQ2_XS, IQ3_XXS, IQ4_XS y NVFP4 | No disponible | No disponible |
| Licencia | qwen-community-1.0 | qwen-community-1.0 | qwen-community-1.0 |

Los tres repositorios comparten el mismo modelo base y licencia; la diferencia está en el formato, el motor y los packs. Basalt añade decodificación especulativa con MTP autodestilado y gestión de expertos entre VRAM y RAM, pero restringe el despliegue a GPUs Blackwell y a su propio motor.

## Limitaciones y advertencias

- Restricción de hardware severa: solo funciona en NVIDIA Blackwell (sm_120) sobre Linux; no hay soporte para otras arquitecturas ni sistemas operativos.
- Dependencia del motor Basalt 0.2.0 o superior: los archivos v2 no cargan en versiones anteriores; la migración v1 a v2 requiere re-descarga o el script de conversión con numpy y espacio para una segunda copia.
- Los packs de baja precisión (IQ1_S, IQ1_M, IQ2_XS) degradan notablemente la fidelidad: acuerdo top-1 con BF16 de 82,76 % a 86,21 % y KLD de 0,18 a 0,27, lo que puede afectar a tareas sensibles a matices.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación ni de tareas de razonamiento del modelo base en la información disponible.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con condiciones específicas; conviene revisar el archivo LICENSE antes de uso comercial.
- Idiomas soportados no documentados en el repositorio; no se puede garantizar cobertura multilingüe sin consultar la model card del modelo base.
- El repositorio pesa 2.569,7 GB en total; descargar todos los packs es inviable en la mayoría de entornos, por lo que hay que seleccionar un archivo concreto.
- Los datos de velocidad y calidad provienen del propio autor y de un único hardware de referencia; no hay verificación independiente publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Sitio web de Basalt: https://basaltllm.com
- Changelog del formato `.basalt`: https://github.com/jesdga95/basalt/blob/main/docs/basalt-file-changelog.md
- Documentación del formato de modelo: https://github.com/jesdga95/basalt/blob/main/docs/model-file.md
- Documentación de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision
- GGUF de Unsloth (fuente de los packs UD): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- NVFP4 de NVIDIA (fuente de los packs NVFP4): https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
