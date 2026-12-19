# Harsha001/Inkling-2-Mini-Uncensored-ROCmFPX

## Resumen
Inkling-2-Mini-Uncensored-ROCmFPX es una cuantizacion GGUF de la variante sin censura del modelo Inkling 2 Mini de Thinking Machines, publicada por el usuario Harsha001. El modelo base es un transformer de mezcla de expertos (MoE) con 26,1 mil millones de parametros totales y aproximadamente 3,1 mil millones activos por token, disenado para generacion de texto y con un patron de capas repetidas (looped) que ejecuta las capas 6 a 17 tres veces por token.

La relevancia de esta ficha radica en dos factores: por un lado, los pesos han sido editados mediante un LoRA de rango 1 de AtomicChat que elimina la direccion de rechazo de cada capa, de modo que el modelo responde a solicitudes que el original rechaza; por otro, los archivos emplean los formatos de pesos ROCmFPX (ROCmFP8 y ROCmFP4) del fork de llama.cpp del mismo autor, optimizados para GPUs AMD y para el APU Strix Halo (Radeon 8060S) en Vulkan y ROCm.

El repositorio ocupa 106,4 GB e incluye tres archivos GGUF de 26,9 GB, 21,6 GB y 15,5 GB, pensados para ejecutarse en equipos con 24 a 32 GB de VRAM o memoria unificada. Es una publicacion no oficial: el credito del modelo corresponde a Thinking Machines y el de la edicion sin censura a AtomicChat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (looped): 24 capas, 128 expertos por capa, 8 activos por token; las capas 6 a 17 se ejecutan tres veces por token (48 capas efectivas) |
| Parametros totales | 26.065.943.137 (26,1B) |
| Parametros activos | Aproximadamente 3,1B por pasada de capa |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX: Q8_0_ROCMFPX (todo 8-bit, embedding Q8_0), Q6_K_ROCMFPX (expertos 6-bit, resto 8-bit), Q4_0_ROCMFP4_STRIX_O8 (expertos ROCmFP4, resto 8-bit). El fork tambien define ROCMIQ2_XXS (2,06 bits) y ROCMIQ1_S (1,56 bits), aunque este repositorio aun no incluye archivo ROCmIQ |
| Idiomas soportados | No disponible (la model card cita pruebas en ingles y ruso del LoRA de AtomicChat, pero no declara una lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con formatos de pesos ROCmFPX (requiere el fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos con 24 capas, 128 expertos por capa y 8 expertos activos por token, lo que da unos 3,1B de parametros activos sobre 26,1B totales. Su rasgo estructural mas destacable es que es un modelo looped: las capas 6 a 17 se ejecutan tres veces por token, de modo que un token atraviesa 48 capas efectivas. Esta publicacion es solo de texto: no incluye el codificador de vision ni el drafter de prediccion multi-token del modelo original.

El repositorio no contiene el entrenamiento original de Thinking Machines, sino una cuantizacion de la version editada por AtomicChat. Esa edicion es un LoRA de rango 1 aplicado a la salida de atencion y a los expertos enrutados de las 24 capas, ademas del embedding de tokens, que elimina en cada capa su direccion de rechazo. El adaptador (`Inkling-2-Mini-Uncensored-LoRA.gguf`, revision `40886ab6`) se fusiona a fuerza 1 sobre el checkpoint original en precision completa y ese modelo fusionado sirve de referencia para medir la calidad de las cuantizaciones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en formato de chat, con parser de formato Inkling portado desde llama.cpp: con `--jinja` el razonamiento se devuelve separado de la respuesta.
- Razonamiento con modo de pensamiento (etiquetas think) y soporte de tool calling / function calling cuando se usa el parser de chat del fork.
- Razonamiento multi-paso y uso en agentes, gracias al soporte de llamadas a herramientas.
- Capacidades multilingues: no declaradas oficialmente; las mediciones del LoRA de AtomicChat cubren ingles y ruso.
- Modelo sin censura: responde a solicitudes que el Inkling 2 Mini original rechaza.
- Sin vision ni audio: esta cuantizacion es solo de texto y excluye el codificador de vision del modelo base.
- Ejecucion en GPUs AMD mediante Vulkan o ROCm y en APUs Strix Halo con memoria unificada.

## Casos de uso
- Asistente conversacional local en un APU Strix Halo o en una GPU AMD de 24 a 32 GB: el archivo Q4_0_ROCMFP4_STRIX_O8 (15,5 GB) deja margen para contexto largo en memoria unificada, y el Q6_K (21,6 GB) ofrece mas calidad en el mismo rango de memoria.
- Agente con llamadas a herramientas en un pipeline propio: el parser de formato Inkling del fork ROCmFPX separa el razonamiento de la respuesta y analiza las tool calls con `--jinja`, lo que permite integrar el modelo en flujos de automatizacion con funciones externas.
- Evaluacion de seguridad y red teaming: al ser una version sin censura con MMLU de 79,15% frente a 80,65% del original, sirve para estudiar comportamiento de rechazo, sesgos y robustez en entornos controlados.
- Generacion de codigo y tareas tecnicas en local: con 3,1B de parametros activos por token, la generacion es rapida en hardware de consumo AMD y no requiere conexion a la nube.
- Prototipado de cuantizaciones de bajo bit: el repositorio y el fork ROCmFPX documentan el procedimiento (`llama-quantize --imatrix` con `LLAMA_ROCMFPX_TENSOR_SCALE=1` y `llama-bench`) para medir perplejidad y velocidad de nuevos formatos en modelos MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre Vulkan o ROCm, los datos no salen del equipo, algo relevante para documentacion interna o analisis de textos confidenciales.
- Comparacion de calidad entre cuantizaciones: las metricas de perplejidad y divergencia KL publicadas (Q8_0: 6,758 y KL 0,0039; Q6_K: 6,777 y KL 0,0046 frente a la referencia fusionada de 6,775) permiten elegir el archivo segun el presupuesto de memoria.

## Benchmarks y rendimiento

Calidad de las cuantizaciones frente al modelo fusionado en precision completa (40 fragmentos de 512 tokens de Wikipedia en ingles, wikitext-2, en CPU; menor es mejor):

| Build | Tamano | Perplejidad | KL a la referencia | Mismo token top |
|---|---:|---:|---:|---:|
| Referencia fusionada (no publicada) | 50,5 GB | 6,775 | - | - |
| Modelo original, comparacion (no publicado) | 22,9 GB | 6,743 | - | - |
| Q8_0_ROCMFPX | 26,9 GB | 6,758 | 0,0039 | 97,4% |
| Q6_K_ROCMFPX | 21,6 GB | 6,777 | 0,0046 | 96,9% |
| Q4_0_ROCMFP4_STRIX_O8 | 15,5 GB | No disponible | No disponible | No disponible |

Metricas del LoRA de des-censura de AtomicChat citadas en la model card: sin rechazos en sus prompts daninos de prueba en ingles y ruso (el original rechazaba entre el 91% y el 100%), sin rechazos en los prompts seguros de XSTest (el original rechazaba el 4%) y MMLU de 79,15% frente a 80,65% del original.

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 26,9 GB para Q8_0_ROCMFPX, 21,6 GB para Q6_K_ROCMFPX y 15,5 GB para Q4_0_ROCMFP4_STRIX_O8, mas el espacio adicional para la cache KV segun la longitud de contexto.
- GPU recomendadas: APU AMD Strix Halo (Radeon 8060S) con 24 a 32 GB de memoria unificada, y GPUs AMD de 24 a 32 GB. El Q8_0 esta indicado para Strix Halo y GPUs AMD de 32 GB; el Q6_K para Strix Halo y GPUs AMD de 24 a 32 GB; el Q4_0 es la opcion mas pequena para GPUs AMD de 24 GB y para Strix Halo con contexto largo.
- Cabe en GPU de consumo: si, en GPUs AMD con 24 GB o mas; no hay datos sobre GPUs NVIDIA porque los formatos ROCmFPX estan pensados para AMD (Vulkan y ROCm).
- Opciones de despliegue: fork ROCmFPX de llama.cpp (rama `main`), compilado con Vulkan o ROCm. No se mencionan vLLM, Ollama ni TGI para estos formatos.
- Latencia y throughput: no se publican cifras para este modelo concreto. Como referencia del fork, en un modelo denso de prueba de 4B en Strix Halo con Vulkan, ROCMIQ2_XXS (1,35 GB) dio 1734 tok/s de prompt y 88,7 tok/s de generacion, con una perplejidad de 49,6 frente a 96,7 del IQ2_XXS estandar (1,33 GB, 1846 tok/s de prompt y 95,4 tok/s de generacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-ROCmFPX (este) | 26,1B totales, ~3,1B activos | No disponible | Perplejidad 6,758-6,777 en wikitext-2 segun cuantizacion; MMLU 79,15% del LoRA | Apache 2.0 | GGUF ROCmFPX en Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | 26,1B totales, ~3,1B activos | No disponible | MMLU 80,65%; rechaza entre el 91% y el 100% de los prompts daninos de prueba | No disponible en la informacion | Hugging Face |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | 26,1B totales, ~3,1B activos | No disponible | Mismo LoRA de des-censura; MMLU 79,15% | No disponible en la informacion | GGUF en Hugging Face |
| Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF | No disponible | No disponible | No disponible; segun el autor, aun no probado en GPU Strix Halo | No disponible en la informacion | GGUF para Strix Halo de 128 GB |

## Limitaciones y advertencias
- Modelo sin censura: responde a solicitudes que el original rechaza. El uso y las consecuencias son responsabilidad del usuario; no es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; como cualquier modelo de 3,1B activos, puede generar contenido incorrecto con apariencia de certeza.
- Perdida de calidad por la edicion: el MMLU baja de 80,65% a 79,15% tras el LoRA de des-censura, y la cuantizacion introduce una divergencia KL adicional de 0,0039 a 0,0046 respecto a la referencia fusionada.
- Limitaciones de idioma y contexto: no se declara lista de idiomas ni longitud de contexto; las pruebas del LoRA se limitaron a ingles y ruso.
- Solo texto: no incluye el codificador de vision ni el drafter de prediccion multi-token del modelo original, por lo que no hay capacidades multimodales ni aceleracion por decodificacion especulativa.
- Dependencia de un fork: los archivos no funcionan con llama.cpp estandar; requieren el fork ROCmFPX (rama `main`) y estan orientados a AMD (Vulkan o ROCm). En el momento de la publicacion no habia archivo ROCmIQ para este modelo MoE, ya que estaba en verificacion.
- Licencia: Apache 2.0 permite uso comercial, pero la publicacion no es oficial y el credito del modelo y de la edicion corresponde a Thinking Machines y AtomicChat respectivamente.
- El nombre de archivo empieza por tipos estandar (Q8_0, Q6_K, Q4_0) solo para ordenar por ancho de bits; los pesos reales son formatos ROCmFPX.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Inkling-2-Mini-Uncensored-ROCmFPX
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edicion sin censura de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Modelo DeepSeek-V4.1-Flash-1214 para Strix Halo del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
