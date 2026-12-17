# bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt

## Resumen

ThinkingCap-Qwen4-35B-A3B-Basalt es una cuantización en formato Basalt del modelo ThinkingCap-Qwen4-35B-A3B, un finetune de Qwen4-35B-A3B (Qwen Team, 2026) desarrollado por BottleCap AI. El modelo base es una arquitectura MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, y ThinkingCap es un ajuste fino orientado a reducir la verbosidad del modo de razonamiento: según la model card, recorta la salida en un 29% de media manteniendo una precisión media del 76,7% frente al 77,9% del modelo base (medido en bf16).

Esta variante concreta empaqueta los pesos en un único archivo `.basalt` de 34,4 GB (frente a 113,7 GB en bf16) con cuantización NVFP4 para los expertos enrutados, int8 por filas para atención y expertos compartidos, FP8 para hyper-connections y BF16 para el router y la torre de visión. Incluye dos drafters de decodificación especulativa (MTP propio y DFlash 2) y está pensada exclusivamente para el motor de inferencia Basalt 0.8.0 o superior sobre GPUs NVIDIA Blackwell (`sm_120`: RTX PRO 6000, RTX 5090).

Su relevancia radica en hacer viable la inferencia local de un MoE de 35B con capacidad de visión y razonamiento eficiente en GPUs de consumo de gama alta, reduciendo el peso del checkpoint en más de un 70% respecto a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atención lineal y hyper-connections, según la model card) |
| Parametros totales | 35B (nombre del modelo; cifra exacta no disponible) |
| Parametros activos | 3B (nombre del modelo; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 por filas (atención, atención lineal, expertos compartidos, cabeza de salida), FP8 E4M3 (hyper-connections), Q8_0 (embeddings), IQ4_NL (tabla n-gram por capa), BF16 (router y torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (archivo único `.basalt`, 34,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención lineal y hyper-connections, según los componentes citados en la model card (matrices de atención, atención lineal, expertos compartidos, hyper-connections y router). ThinkingCap es un finetune de ese modelo base orientado a "efficient thinking" y "token efficiency": la model card reporta una reducción del 29% en tokens de salida con una caída de precisión de 1,2 puntos (76,7% frente a 77,9% en bf16). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La cuantización Basalt se construye con el conversor de Basalt 0.8.0 y la receta propia del proyecto para Qwen4-35B-A3B, partiendo del checkpoint bf16. Además de los pesos, el archivo incluye tokenizer, protocolo de chat, torre de visión en BF16 y dos drafters para decodificación especulativa: la propia capa MTP del modelo (cabeza actualizada de Qwen del 2026-12-07) con vocabulario de borrador, y DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2 (Apache-2.0). La tabla n-gram por capa se almacena en IQ4_NL y puede leerse desde SSD o desde RAM con `--ple-io ram`.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con etiquetas think y un modo de pensamiento optimizado para consumir menos tokens de salida.
- Capacidad multimodal: el archivo incluye torre de visión en BF16, por lo que el modelo soporta entrada de imágenes.
- Decodificación especulativa integrada mediante dos drafters (MTP propio y DFlash 2), lo que acelera la generación en el motor Basalt.
- Razonamiento multi-paso y cadenas de pensamiento eficientes (el objetivo declarado del finetune es reducir tokens sin perder precisión).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de razonamiento en estación de trabajo: con 34,4 GB de pesos y cuantización NVFP4, el modelo cabe en una RTX PRO 6000 o RTX 5090 y permite ejecutar un MoE de 35B con modo thinking en local, sin depender de API externa.
- Asistentes de código con presupuesto de tokens ajustado: el finetune recorta un 29% los tokens de salida manteniendo ~76,7% de precisión media, lo que reduce coste y latencia en tareas de generación de código y explicaciones largas.
- Análisis de documentos con imágenes: la torre de visión en BF16 incluida en el archivo permite tareas de VQA y extracción de información de capturas o PDFs renderizados en un único despliegue.
- Pipelines de razonamiento por lotes en Blackwell: la decodificación especulativa con MTP y DFlash 2 acelera la generación en el motor Basalt, adecuada para procesar colas de prompts de razonamiento en servidores con RTX PRO 6000.
- Evaluación comparativa de cuantizaciones: al existir builds bf16, FP8, NVFP4, GGUF y Basalt del mismo modelo, este repo sirve para medir la degradación real de NVFP4 frente a bf16 en tareas de conocimiento y razonamiento.
- Prototipado de agentes con memoria de contexto largo: aunque la longitud de contexto no está publicada, la arquitectura incluye atención lineal y una tabla n-gram por capa (PLE) que sugiere soporte para contextos extensos; conviene validar el límite real antes de producción.
- Despliegue en entornos con restricciones de licencia: al ser Apache-2.0, puede integrarse en productos comerciales sin restricciones de uso, a diferencia de modelos con licencias comunitarias.

## Benchmarks y rendimiento

La model card incluye una tabla de precisión y tokens de salida por benchmark, pero el contenido proporcionado está truncado (solo se ve el encabezado "Knowledge & rea..."). Los únicos datos completos disponibles son los agregados:

| Metrica | ThinkingCap bf16 | Basalt | Cambio |
|---|---|---|---|
| Precisión media | 76,7% | no disponible (tabla truncada) | no disponible |
| Tokens de salida | referencia | no disponible | -29% frente al modelo base Qwen4-35B-A3B (dato del finetune, no de la cuantización) |
| Precisión media del modelo base Qwen4-35B-A3B | 77,9% | — | -1,2 puntos frente al base |

No se han publicado en la información disponible resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) ni la comparación numérica Basalt frente a bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 34,4 GB; con overhead de KV cache, activaciones y drafters, se necesita una GPU con al menos ~40-48 GB de VRAM para carga completa en memoria.
- GPUs soportadas: exclusivamente NVIDIA Blackwell `sm_120`, es decir, RTX PRO 6000, RTX 5090 y modelos equivalentes de esa generación. No funciona en Ampere, Ada ni Hopper con este formato.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) solo si el runtime permite descargar parte de los pesos o la tabla n-gram a SSD/RAM; en RTX PRO 6000 (96 GB) cabe con holgura. La model card indica que se probó en ambas.
- Opciones de despliegue: motor Basalt 0.8.0 o superior (requisito obligatorio para el formato `.basalt`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato; para esos motores existen los builds GGUF, FP8 y NVFP4 del mismo modelo.
- Latencia y throughput: no disponibles. La decodificación especulativa con dos drafters (MTP y DFlash 2) está diseñada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión media | Licencia | Formato / motor |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Basalt (este) | 35B totales / 3B activos | no disponible | 76,7% (bf16; Basalt no publicado) | Apache-2.0 | Basalt, solo Blackwell |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 35B / 3B | no disponible | 76,7% | Apache-2.0 | safetensors, 113,7 GB |
| ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B / 3B | no disponible | no disponible | Apache-2.0 | NVFP4 |
| ThinkingCap-Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | no disponible | Apache-2.0 | GGUF (llama.cpp y compatibles) |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | 77,9% | no disponible | safetensors |

No se dispone de datos de modelos de otros fabricantes para comparar en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato `.basalt` solo funciona con el motor Basalt 0.8.0+ y GPUs NVIDIA Blackwell `sm_120`. No es portable a otros runtimes ni a generaciones anteriores de GPU.
- Degradación por cuantización: la precisión del build Basalt no está publicada en la información disponible (la tabla de benchmarks está truncada); hay que asumir una pérdida adicional frente al 76,7% del bf16 y validarla antes de producción.
- Dependencia de almacenamiento: la tabla n-gram por capa en IQ4_NL se lee de SSD por defecto, lo que puede introducir latencia de I/O; se recomienda `--ple-io ram` si hay memoria suficiente.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación; el modo thinking reducido puede aumentar el riesgo en tareas que requieren cadenas de razonamiento largas.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe sin evaluación propia.
- Longitud de contexto: no disponible; la presencia de atención lineal y PLE sugiere contextos largos, pero el límite efectivo debe verificarse empíricamente.
- Licencia: Apache-2.0 permite uso comercial sin restricciones, pero el drafter DFlash 2 proviene de un tercero (RadixArk, también Apache-2.0); conviene revisar sus términos si se redistribuye el archivo.
- Fecha de publicación: el repositorio está fechado en diciembre de 2026 y tiene 0 descargas y 1 like en el momento de la consulta; es un build muy reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo base (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Build FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Build NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Build GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta de cuantización Qwen4-35B-A3B en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Web de BottleCap AI: https://www.bottlecapai.com/
