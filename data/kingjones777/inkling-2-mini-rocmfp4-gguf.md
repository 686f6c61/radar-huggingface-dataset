# kingjones777/Inkling-2-Mini-ROCmFP4-GGUF

## Resumen

Inkling-2-Mini-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario kingjones777. El modelo base es un mixture-of-experts con visión de unos 26.400 millones de parámetros totales y aproximadamente 3.400 millones de parámetros activos, con arquitectura de mezcla de expertos con bucles (looped MoE). Esta variante emplea un tipo de tensor propietario denominado ROCmFP4 (A4H8X), orientado específicamente a hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151).

El motivo de esta publicación es ofrecer una versión optimizada para el motor Super Roc, un runtime de inferencia para GPUs AMD con soporte de decodificación especulativa mediante drafters DFlash2 y DSpark. Según la model card, el modelo alcanza entre 42,4 y 55,5 tok/s de generación tras prompts de 1.600 a 29.000 tokens, y 68,7 tok/s en tareas de código, con un procesamiento de prompt de entre 1.880 y 1.986 tok/s en el hardware citado.

La relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 26B con contexto declarado de 131.072 tokens en un único sistema AMD Strix Halo con 128 GB de memoria unificada, un nicho de hardware con soporte de software tradicionalmente limitado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con bucles (looped MoE) y soporte de visión |
| Parametros totales | 26.070.385.152 (metadatos del Hub; la model card indica 26,4B) |
| Parametros activos | Aproximadamente 3,4B |
| Longitud de contexto | Hasta 131.072 tokens en la configuración de ejemplo con Super Roc 0.26.0 |
| Tipos de cuantizacion | ROCmFP4 (A4H8X) para expertos y proyecciones de atención; Q8_0 para embeddings, cabeza de salida y proyecciones pequeñas; F32 para controladores de bucle, router y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 15,26 GB, sha256 a0e30fb56ca742a32413832316c53497676018ff4cd9e6463f365d4c0fee66e4) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con bucles (looped MoE), según la descripción de la model card. El checkpoint cuantizado mantiene los expertos y las proyecciones de atención en ROCmFP4, mientras que los embeddings de tokens, la cabeza de salida y las proyecciones pequeñas se conservan en Q8_0, y los controladores de bucle, el router y las normalizaciones permanecen en F32. Esta distribución busca minimizar la pérdida de calidad en los componentes sensibles a la precisión mientras se reduce el peso de las capas de mayor tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta cuantización no detalla el proceso de entrenamiento del modelo base. La innovación técnica destacable de esta publicación es el tipo de tensor ROCmFP4, propietario de Super Roc, y el soporte de decodificación especulativa con drafters DFlash2 y DSpark, que según las mediciones incrementan la velocidad de generación entre un 15% y un 34% en los escenarios reportados.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes mediante un proyector de visión separado (mmproj-F16.gguf, 639.348.160 bytes).
- Razonamiento con nivel de esfuerzo configurable mediante el parámetro reasoning_strength del chat template.
- Soporte de tool calling: la model card reporta que las llamadas a herramientas fueron correctas en 6 de 8 casos en las pruebas de la versión 0.26.0.
- Conversaciones multi-turno con reutilización de caché de prompt (en las pruebas, el segundo turno reutilizó 3.411 de 3.428 tokens de prompt).
- Contexto largo de hasta 131.072 tokens en la configuración de referencia.
- Decodificación especulativa compatible con drafters DFlash2 y DSpark.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local con imágenes: el modelo acepta entrada de imagen mediante el proyector F16 y mantiene conversaciones multi-turno con caché de prompt, lo que permite reutilizar el contexto en turnos sucesivos y reducir el coste de procesamiento en un sistema Strix Halo.
- Generación de código asistida en estación de trabajo: la model card reporta 68,7 tok/s en seis prompts de código con el drafter DFlash2, lo que lo hace adecuado para autocompletado y generación de funciones en un entorno de desarrollo local sin dependencia de la nube.
- Análisis de documentos largos: con contexto de hasta 131.072 tokens y un procesamiento de prompt de aproximadamente 1.900 tok/s, el modelo puede resumir o responder preguntas sobre documentos extensos en una sola pasada.
- Agentes con tool calling: el soporte de function calling y la capacidad de razonamiento multi-paso permiten integrarlo en flujos de agente que consultan herramientas externas, aunque la tasa de acierto reportada (6 de 8) exige validación en producción.
- Procesamiento por lotes en hardware AMD: el motor Super Roc y el formato ROCmFP4 están orientados a GPUs gfx1151, por lo que el modelo sirve para despliegues en infraestructura AMD Ryzen AI Max+ 395 donde no hay acceso a GPUs NVIDIA.
- Investigación sobre cuantización de precisión mixta: la combinación ROCmFP4/Q8_0/F32 y su impacto en perplejidad (ratios de 0,9997 y 1,0004 en dos textos de 4K) lo convierten en un caso de estudio para evaluar esquemas de cuantización en modelos MoE.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad de inferencia en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, temperatura 0, caché de prompt fría, una petición a la vez:

| Escenario | Release 0.25.0 | Release 0.26.0 |
|---|---:|---:|
| Prompt de 1.615 tokens: prompt / generación | 1.651,2 / 55,3 tok/s | 1.879,5 / 55,5 tok/s |
| Prompt de 14.255 tokens: prompt / generación | 1.992,2 / 44,1 tok/s | 1.985,6 / 45,8 tok/s |
| Prompt de 28.640 tokens: prompt / generación | 1.908,2 / 39,3 tok/s | 1.908,4 / 42,4 tok/s |
| Seis prompts de código, generación media | 66,3 tok/s | 68,7 tok/s |

Comparativa de drafters en la release 0.22.5 (media de 3 ejecuciones por petición):

| Prompts | Sin drafter | DSpark | DFlash2 |
|---|---:|---:|---:|
| Nueve prompts cortos (25-32 tokens, hasta 512 generados) | 46,8 tok/s | 56,0 tok/s | 62,7 tok/s |

Con temperatura 1,0 (120 respuestas cortas por configuración), la generación fue de 58,8 tok/s con drafter frente a 46,7 tok/s sin él, sin diferencias en la longitud de las respuestas.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF pesa 15,26 GB; el proyector de visión añade 639.348.160 bytes y el drafter DFlash2 537.695.136 bytes (o 402.278.560 bytes para DSpark). El total ronda los 16,5 GB en memoria.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada.
- GPU recomendadas: exclusivamente GPUs AMD con soporte ROCm; el formato ROCmFP4 es propietario de Super Roc y no carga en otros motores.
- Compatibilidad con GPU de consumo: sí, en el sistema Strix Halo citado; no hay datos de compatibilidad con otras GPUs de consumo AMD o NVIDIA.
- Opciones de despliegue: únicamente Super Roc (release 0.22.7 o posterior; se recomienda 0.26.0 para decodificación especulativa con peticiones muestreadas y prompt lookup). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 42,4-55,5 tok/s de generación tras prompts de 1,6K a 29K tokens; 68,7 tok/s en código; 1.880-1.986 tok/s de procesamiento de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-ROCmFP4-GGUF (esta ficha) | 26,4B totales / ~3,4B activos | Hasta 131.072 tokens | 42,4-68,7 tok/s en Strix Halo | Apache 2.0 | Solo Super Roc |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / ~3,4B activos | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | 26,4B totales / ~3,4B activos | No disponible | No disponible | Apache 2.0 | GGUF estándar, compatible con llama.cpp y motores habituales |
| loom-fun/Inkling-2-Mini-inco-dflash2-GGUF | No disponible (drafter) | No disponible | No disponible | No disponible | Drafter DFlash2 para Super Roc |

La diferencia principal frente a las otras publicaciones del mismo modelo base es el formato de cuantización: esta versión usa ROCmFP4 propietario y requiere Super Roc, mientras que la versión de unsloth emplea GGUF estándar y es portable a otros motores.

## Limitaciones y advertencias

- El archivo no carga en llama.cpp, vLLM, Ollama ni TGI; depende exclusivamente de Super Roc, lo que limita la portabilidad.
- Se requiere la release 0.22.7 o posterior de Super Roc: las versiones anteriores a 0.22.6 podían calcular incorrectamente parte de un prompt si otro programa usaba la GPU simultáneamente.
- La decodificación especulativa con peticiones muestreadas solo está disponible desde la release 0.26.0; en versiones anteriores el drafter solo actuaba a temperatura 0.
- La opción --prompt-lookup se rechaza al cargar en versiones anteriores a 0.26.0.
- Con --recipe tuned, la release 0.22.5 cambió el redondeo en la pasada de prompt, por lo que las respuestas pueden diferir respecto a 0.22.4.
- La tasa de acierto en tool calling reportada es de 6 de 8 casos, insuficiente para producción sin validación adicional.
- No hay datos sobre sesgos, idiomas soportados ni rendimiento en benchmarks de calidad.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime concreto y de hardware AMD gfx1151 condiciona el despliegue.
- El modelo base es de tipo MoE con bucles; no se detalla el impacto de la cuantización ROCmFP4 en tareas de razonamiento más allá de los ratios de perplejidad citados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Super Roc: https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Drafter DFlash2: https://huggingface.co/loom-fun/Inkling-2-Mini-inco-dflash2-GGUF
- GGUF de unsloth (incluye drafter DSpark y proyector de visión): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
