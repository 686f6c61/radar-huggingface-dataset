# FahadAlAlawi/Qwen3.8-Flash-Next-Basalt

## Resumen

Qwen3.8-Flash-Next-Basalt es un reempaquetado en formato `.basalt` (versión 2) del modelo mixto de expertos Qwen/Qwen3.8-Flash-Next, publicado por el usuario FahadAlAlawi para su uso con el motor de inferencia Basalt-RTX40, una implementación compatible con las GPU NVIDIA RTX 40-Series (`sm_89`). El repositorio no contiene un modelo nuevo ni pesos reentrenados: agrupa cuantizaciones de terceros (Unsloth y NVIDIA) junto con el tokenizador, el proyector de visión, el drafter MTP y la tabla de hyper-connections en int8, de modo que cada archivo `.basalt` sea autocontenido.

Su relevancia es de infraestructura más que de modelado: permite ejecutar un MoE de gran tamaño en GPU de consumo de la generación Ada mediante colocación flexible de expertos, manteniendo en RAM del sistema los expertos que no caben en VRAM, y expone API compatibles con OpenAI y Anthropic. El repositorio ocupa 1322,5 GB y ofrece once variantes de cuantización, desde IQ1_S (65,6 GiB de archivo) hasta Q8_0 (178,3 GiB).

La información pública disponible no incluye datos de arquitectura del modelo base (número de parámetros totales y activos, longitud de contexto, idiomas), por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) del modelo base Qwen3.8-Flash-Next; detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unsloth UD (IQ1_S, IQ1_M, IQ2_XS, IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q6_K_XL), Q8_0 y NVIDIA NVFP4 (con proyecciones densas en Q6_K o Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.basalt` versión 2 (requiere Basalt-RTX40 0.2.0 o superior); incluye directorio `convert/` |
| Libreria | basalt |
| Tamano del repositorio | 1322,5 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer de tipo mixture-of-experts según las etiquetas del repositorio (`moe`). No se han publicado en la información disponible el número de parámetros totales ni los activos por token, la composición del dataset de entrenamiento, el volumen de tokens ni si hubo fases de RLHF o DPO.

La innovación de este repositorio es el formato de empaquetado. Cada archivo `.basalt` v2 integra pesos, tokenizador, drafter MTP, proyector de visión y la tabla de hyper-connections en int8 que el motor lee al arrancar, evitando reconstruirla en cada inicio. La versión 2 elimina los datos de política del motor del paquete (el perfil de expertos ahora se distribuye con el motor) sin modificar los pesos, de modo que la salida es idéntica. Existe un script de migración local (`tools/migrations/basalt_v1_to_v2.py`) que convierte archivos v1 sin recuantizar. Los packs IQ1_S, IQ1_M, IQ2_XS, IQ3_XXS, IQ4_XS y NVFP4 incorporan una capa MTP autodestilada (`convert/mtp/rt/dense.bin`) para aumentar la aceptación del borrador en decodificación especulativa; el resto conserva la original.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI y Anthropic.
- Razonamiento y salida estructurada: el benchmark del autor mide por separado "prose", "structured" y "chat", lo que indica soporte de formatos estructurados.
- Capacidad de visión: cada pack incluye proyector de visión, por lo que el modelo base es multimodal.
- Decodificación especulativa mediante capa MTP (drafter) para reducir latencia.
- Colocación flexible de expertos: los expertos que no caben en VRAM permanecen en RAM del sistema.
- Ejecución local en GPU RTX 40-Series (`sm_89`) y en configuraciones multi-GPU (el autor mide con RTX 5090 + RTX 5060 Ti).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en estaciones de trabajo con RTX 40-Series: el motor coloca en RAM los expertos que no caben en VRAM, lo que permite ejecutar packs de 65-180 GiB en equipos con 24-48 GB de VRAM a costa de latencia en los expertos descargados.
- Sustitución de API en la nube por endpoint local compatible con OpenAI: el motor expone API OpenAI-compatible, de modo que aplicaciones existentes pueden apuntar a `localhost` sin reescribir el cliente.
- Integración con clientes Anthropic-compatible: útil para pipelines o agentes escritos contra la API de Anthropic que se quieran ejecutar en local.
- Evaluación de calidad de cuantizaciones antes de desplegar: el repositorio publica PPL, KLD y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el pack según la tolerancia a degradación (por ejemplo, UD-IQ4_XS con KLD 0.0818 y 90,52 % de acuerdo top-1 frente a Q8_0 con KLD 0.0200 y 95,34 %).
- Despliegue con requisitos de memoria ajustados: los packs IQ1_S (65,6 GiB de archivo, 31,1 GiB de expertos) reducen la huella a cambio de un acuerdo top-1 del 82,76 %, adecuado para prototipado o entornos con poca memoria.
- Procesamiento de documentos con imágenes: al incluir proyector de visión, el modelo puede atender tareas multimodal en local sin enviar datos a servicios externos.
- Servicio de chat de baja latencia en una sola GPU: los packs NVFP4 mantienen los expertos NVFP4 de NVIDIA bit a bit y alcanzan 335 tokens/s en chat (medido en RTX 5090 a 400 W con peer RTX 5060 Ti).

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality`: 100 fragmentos de wikitext-2 de 512 tokens, evaluados en la ruta de decodificación contra una referencia BF16 del modelo original (PPL de referencia 3,273 en las filas evaluadas). KV en int8, RTX 5090 a 400 W + RTX 5060 Ti a 180 W.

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

Velocidad (mejor medición, un solo flujo, RTX 5090 a 400 W + RTX 5060 Ti a 180 W, tokens/s). El autor advierte de que son resultados del pack de modelo, no mediciones en RTX 40-Series:

| Pack | Prose | Structured | Chat |
|---|---|---|---|
| NVFP4-DQ6_K | 307 | 601 | 335 |
| UD-IQ3_XXS | 342 | 658 | 399 |
| UD-IQ4_XS | 300 | 608 | 363 |
| UD-IQ2_XS | 345 | 641 | 396 |
| UD-IQ1_S | 389 | 763 | 457 |
| UD-IQ1_M | 364 | 732 | 434 |
| Q8_0 | 112 | 166 | 101 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima: depende del pack; los expertos ocupan entre 31,1 GiB (UD-IQ1_S) y 119,5 GiB (Q8_0), pero el motor permite dejar expertos en RAM del sistema, por lo que la VRAM necesaria es configurable.
- GPU objetivo: NVIDIA RTX 40-Series (`sm_89`), tanto de escritorio como portátil. El autor mide velocidad en RTX 5090 + RTX 5060 Ti, no en RTX 40-Series.
- Cabe en GPU de consumo: sí, con colocación parcial de expertos en RAM; la penalización de latencia no está cuantificada en la información disponible.
- Despliegue: motor Basalt-RTX40 0.2.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 101-457 tokens/s según pack y tipo de tarea en la configuración multi-GPU citada.
- Almacenamiento: el repositorio completo ocupa 1322,5 GB; conviene descargar solo el pack deseado más el directorio `convert/`.
- La variante NVFP4-DQ8 decodifica aproximadamente un 7 % más lento en prosa y un 3 % más lento en salida estructurada que NVFP4-DQ6_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Basalt (UD-IQ4_XS) | No disponible | No disponible | 0,0818; 90,52 % top-1 | qwen-community-1.0 | Hugging Face, formato `.basalt` |
| Qwen3.8-Flash-Next-Basalt (Q8_0) | No disponible | No disponible | 0,0200; 95,34 % top-1 | qwen-community-1.0 | Hugging Face, formato `.basalt` |
| unsloth/Qwen3.8-Flash-Next-GGUF | No disponible | No disponible | No disponible (es el origen de los packs UD) | No disponible | Hugging Face, GGUF |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | No disponible | No disponible | No disponible (origen de los packs NVFP4) | No disponible | Hugging Face, NVFP4 |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los datos de arquitectura, contexto e idiomas del modelo base no están publicados en esta ficha; deben consultarse en la model card de Qwen/Qwen3.8-Flash-Next antes de usarlo en producción.
- Los packs de baja precisión degradan la fidelidad: UD-IQ1_S presenta KLD 0,2676 y solo un 82,76 % de acuerdo top-1 con la referencia BF16.
- Las mediciones de velocidad son del pack de modelo en RTX 5090 + RTX 5060 Ti, no en RTX 40-Series; el rendimiento real en el hardware objetivo puede diferir.
- El formato `.basalt` v2 exige Basalt-RTX40 0.2.0 o superior; los archivos v1 requieren migración local con numpy y espacio para una segunda copia.
- El repositorio ocupa 1322,5 GB; hay que seleccionar el pack concreto para no descargar todos.
- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones específicas que deben revisarse antes de uso comercial; no es una licencia permisiva estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El autor indica que los números de velocidad cambian con cada release del motor.

## Enlaces

- Hugging Face: https://huggingface.co/FahadAlAlawi/Qwen3.8-Flash-Next-Basalt
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Changelog del formato `.basalt`: https://github.com/FahadAlAlawi/Basalt-RTX40/blob/main/docs/basalt-file-changelog.md
- Documentación de precisión: https://github.com/FahadAlAlawi/Basalt-RTX40/tree/main/docs/precision
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Cuantizaciones NVIDIA NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
