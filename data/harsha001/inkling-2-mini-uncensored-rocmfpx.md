# Harsha001/Inkling-2-Mini-Uncensored-ROCmFPX

## Resumen

Inkling-2-Mini-Uncensored-ROCmFPX es una cuantizacion GGUF de tercera parte del modelo Inkling 2 Mini de Thinking Machines, adaptada a formatos de peso propietarios de ROCmFPX para GPU AMD (Vulkan y ROCm) y, en particular, para el SoC Strix Halo. Sobre los pesos originales se ha fusionado el ajuste de "uncensoring" de AtomicChat, que elimina la direccion de rechazo en las 24 capas y en el token embedding, de modo que el modelo responde a peticiones que la version original rechaza. No es una publicacion oficial del autor del modelo.

El modelo base tiene 26,1 mil millones de parametros, arquitectura MoE con 128 expertos por capa y 8 activos por token (unos 3,1B de parametros activos por pasada de capa), y 24 capas fisicas con un esquema "looped": las capas 6 a 17 se ejecutan tres veces por token, de forma que cada token atraviesa 48 capas. Esta version es solo de texto: no incluye el encoder de vision ni el drafter de prediccion multi-token.

Su relevancia es practica: ofrece tres niveles de cuantizacion (Q8_0, Q6_K y Q4_0 con expertos en ROCmFP4) que permiten ejecutar un MoE de 26B en GPUs AMD de 24-32 GB y en Strix Halo, con perdidas de calidad medidas (KL de 0,0039 a 0,0119 frente al modelo fusionado en precision completa) y con soporte de parser de chat y tool calling en el fork ROCmFPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (looped): 24 capas fisicas, 128 expertos por capa, 8 activos por token; capas 6-17 repetidas 3 veces (48 capas por token) |
| Parametros totales | 26.065.943.137 (~26,1B) |
| Parametros activos | ~3,1B por pasada de capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (ROCmFPX 8-bit), Q6_K (expertos 6-bit ROCmFPX, resto 8-bit), Q4_0 (expertos ROCmFP4, resto 8-bit ROCmFPX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formatos ROCmFPX; requiere el fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 24 capas fisicas y 128 expertos por capa, de los cuales 8 se activan por token, lo que da unos 3,1B de parametros activos por pasada. La peculiaridad estructural es el esquema de capas recurrentes: las capas 6 a 17 se ejecutan tres veces por token, por lo que el recorrido efectivo es de 48 capas. Esta version GGUF es solo de texto, sin encoder de vision ni drafter de prediccion multi-token.

No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo RLHF o DPO en el modelo original. Sobre esta version concreta se aplica un ajuste de tipo abliteration: el adapter de AtomicChat es una LoRA de rango 1 sobre la salida de atencion y los expertos enrutados de las 24 capas, mas el token embedding, que elimina la direccion de rechazo de cada capa. El adapter se fusiona a fuerza 1 en el checkpoint original en precision completa, y ese modelo fusionado se usa como referencia para medir la calidad de las cuantizaciones. Segun las mediciones de AtomicChat, el resultado no produce rechazos en sus prompts daninos de prueba en ingles y ruso (el original rechazaba entre el 91% y el 100%), no rechaza prompts seguros de XSTest (el original rechazaba el 4%) y obtiene 79,15% en MMLU frente al 80,65% del original.

## Capacidades

- Generacion de texto conversacional en formato chat, con parser de formato Inkling portado de llama.cpp upstream en el fork ROCmFPX.
- Modo de razonamiento: con `--jinja`, el contenido de las etiquetas think se devuelve separado de la respuesta final.
- Tool calling y function calling, con parseo de llamadas a herramientas en el fork ROCmFPX.
- Razonamiento multi-paso y uso como agente, derivado de su modo de pensamiento y del soporte de herramientas.
- Capacidades multilingues: no disponible (la model card no las detalla; las pruebas de uncensoring mencionan ingles y ruso).
- Sin vision ni audio: esta version es solo de texto y no incluye el encoder de vision del modelo original.
- Comportamiento sin rechazos: responde a peticiones que el modelo original rechaza por politicas de contenido.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con modo de razonamiento y parser de chat nativo en llama.cpp/ROCmFPX, lo que permite separar el razonamiento interno de la respuesta mostrada al usuario.
- Generacion de codigo en produccion: el soporte de tool calling y el parseo de llamadas a herramientas permiten integrarlo en pipelines de CI/CD o asistentes de IDE que consultan APIs y ejecutan acciones.
- Agentes autonomos en local: el modo de pensamiento y la capacidad de multi-step reasoning lo hacen apto para bucles de agente con llamadas a herramientas, ejecutados integramente en una GPU AMD de 24 GB o en Strix Halo.
- Investigacion en seguridad y alineacion: al ser una version abliterated con metricas publicadas de MMLU y de tasas de rechazo, sirve para estudiar el efecto de eliminar la direccion de rechazo sobre el rendimiento y el comportamiento.
- Despliegue en hardware AMD de consumo: las cuantizaciones ROCmFPX estan disenadas para Vulkan y ROCm en GPUs AMD y Strix Halo, lo que permite servir un MoE de 26B en equipos sin GPU NVIDIA.
- Evaluacion de cuantizaciones de bajo bit: el repositorio documenta KL, perplejidad y coincidencia de top token frente al modelo fusionado, util para comparar formatos ROCmFPX y ROCmFP4 en un modelo MoE real.
- Procesamiento de texto por lotes en local: con el archivo Q4_0 de 15,5 GB cabe en 24 GB de VRAM con margen para contexto largo, adecuado para tareas de generacion o resumen por lotes sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta en la informacion disponible. Los datos publicados son de calidad de cuantizacion, medidos con 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2) en CPU, frente al modelo fusionado en precision completa:

| Build | Tamano | Perplejidad | KL frente a referencia | Mismo top token |
|---|---:|---:|---:|---:|
| Referencia fusionada (no publicada) | 50,5 GB | 6,775 | - | - |
| Modelo original, comparacion (no publicado) | 22,9 GB | 6,743 | - | - |
| Q8_0_ROCMFPX | 26,9 GB | 6,758 | 0,0039 | 97,4% |
| Q6_K_ROCMFPX | 21,6 GB | 6,777 | 0,0046 | 96,9% |
| Q4_0_ROCMFP4_STRIX_O8 | 15,5 GB | 6,799 | 0,0119 | 95,2% |

Dato adicional de AtomicChat para el ajuste de uncensoring: MMLU 79,15% frente a 80,65% del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: 26,9 GB (Q8_0), 21,6 GB (Q6_K) y 15,5 GB (Q4_0 con expertos ROCmFP4), mas el espacio adicional para la cache KV segun la longitud de contexto.
- GPUs recomendadas: Strix Halo (Radeon 8060S) y GPUs AMD de 24 a 32 GB para Q6_K y Q8_0; GPUs AMD de 24 GB para Q4_0.
- Cabe en GPU de consumo: si, en GPUs AMD de 24 GB o en Strix Halo con memoria unificada; no esta pensado para GPUs NVIDIA en estos formatos.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (compilado con Vulkan o ROCm), con `--jinja` para el parser de chat y tool calling; `llama-quantize` y `llama-bench` para cuantizar y medir.
- Latencia y throughput: no se publican cifras para este modelo. Como referencia del entorno ROCmFPX, en un modelo denso de 4B con Vulkan en Strix Halo, el formato ROCmIQ2_XXS obtiene 1734 tok/s de prompt y 88,7 tok/s de generacion, frente a 1846 y 95,4 tok/s del IQ2_XXS estandar.
- No hay archivo ROCmIQ (2,06 o 1,56 bits por peso) para este modelo; la model card indica que los MoE como este siguen en verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-ROCmFPX (este) | 26,1B totales, ~3,1B activos (MoE) | no disponible | Perplejidad 6,758-6,799 en wikitext-2 segun cuantizacion; MMLU 79,15% (base uncensored) | Apache 2.0 | Hugging Face, requiere fork ROCmFPX |
| thinkingmachines/Inkling-2-Mini (original) | 26,1B totales, ~3,1B activos (MoE) | no disponible | MMLU 80,65%; rechaza 91-100% de prompts daninos de prueba | no disponible en la informacion | Hugging Face, pesos originales |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | 26,1B totales, ~3,1B activos (MoE) | no disponible | MMLU 79,15%; sin rechazos en pruebas de AtomicChat | no disponible en la informacion | Hugging Face, GGUF estandar |
| Otros MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo abliterated: responde a peticiones que el original rechaza. El usuario es responsable del uso y de aplicar sus propias salvaguardas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento con etiquetas think puede separarse de la respuesta, pero no elimina errores factuales.
- Perdida de calidad por el ajuste de uncensoring: MMLU baja de 80,65% a 79,15% segun AtomicChat.
- Perdida adicional por cuantizacion: KL de 0,0039 (Q8_0), 0,0046 (Q6_K) y 0,0119 (Q4_0) frente a la referencia fusionada; la coincidencia de top token cae al 95,2% en Q4_0.
- Solo texto: no incluye encoder de vision ni drafter de prediccion multi-token, por lo que no hay capacidades multimodales ni aceleracion por MTP.
- Requiere el fork ROCmFPX de llama.cpp: los nombres Q8_0, Q6_K y Q4_0 son solo para ordenar archivos, pero los pesos son formatos ROCmFPX y no cargan en llama.cpp estandar.
- Longitud de contexto e idiomas soportados no disponibles; la model card solo menciona pruebas en ingles y ruso.
- No es una publicacion oficial de Thinking Machines; el credito del modelo es del autor original y el del ajuste de AtomicChat.
- Licencia Apache 2.0 declarada en el repositorio, pero el modelo base y el ajuste de terceros pueden tener condiciones adicionales no detalladas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Inkling-2-Mini-Uncensored-ROCmFPX
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ajuste de uncensoring de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo relacionado para Strix Halo (128 GB): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
