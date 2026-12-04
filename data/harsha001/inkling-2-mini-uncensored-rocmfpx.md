# Harsha001/Inkling-2-Mini-Uncensored-ROCmFPX

## Resumen

Inkling-2-Mini-Uncensored-ROCmFPX es una cuantizacion GGUF del modelo Inkling 2 Mini de Thinking Machines, adaptada por Harsha001 para GPUs AMD mediante el fork ROCmFPX de llama.cpp. El modelo base es un transformer de mezcla de expertos (MoE) de 26.065.943.137 parametros totales, con 24 capas y 128 expertos por capa de los que se activan 8 por token (aproximadamente 3.1B parametros activos por pasada de capa). Es un modelo "looped": las capas 6 a 17 se ejecutan tres veces por token, de modo que cada token atraviesa 48 capas efectivas.

La particularidad de esta publicacion es doble. Por un lado, incorpora la edicion "uncensored" de AtomicChat, una LoRA de rango 1 aplicada sobre la salida de atencion y los expertos enrutados de las 24 capas mas el token embedding, que elimina la direccion de rechazo de cada capa. Por otro, emplea formatos de peso propios (ROCmFPX y ROCmFP4) afinados para GPUs AMD y para el APU Strix Halo (Radeon 8060S), con backend Vulkan y ROCm.

Es relevante ahora porque ofrece una via practica de ejecutar un MoE de 26B en hardware AMD de consumo y en Strix Halo, con tres niveles de cuantizacion (8, 6 y 4 bits) y mediciones de divergencia KL frente al modelo de referencia en precision completa. No es una publicacion oficial: los creditos del modelo corresponden a Thinking Machines y los de la edicion sin censura a AtomicChat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (looped): 24 capas, 128 expertos por capa, 8 activos por token; capas 6-17 ejecutadas 3 veces por token (48 capas efectivas) |
| Parametros totales | 26.065.943.137 |
| Parametros activos | Aproximadamente 3.1B por pasada de capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_K_ROCMFPX (expertos 6 bits, resto 8 bits), Q4_0_ROCMFP4_STRIX_O8 (expertos ROCmFP4, resto 8 bits); formatos ROCmFPX/ROCmFP4, requieren el fork ROCmFPX |
| Idiomas soportados | no disponible (la model card cita pruebas de rechazo en ingles y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX y ROCmFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas y 128 expertos por capa, de los que 8 se activan por token, lo que da unos 3.1B parametros activos por pasada. La innovacion estructural es el esquema "looped": las capas 6 a 17 se ejecutan tres veces por token, por lo que un token atraviesa 48 capas aunque solo existan 24 conjuntos de pesos. Esta publicacion es solo texto: no incluye el codificador de vision ni el drafter de prediccion multi-token del modelo original.

Sobre el entrenamiento del modelo base no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). La edicion de esta version es una LoRA de rango 1 de AtomicChat aplicada sobre la salida de atencion y los expertos enrutados de las 24 capas mas el token embedding, que en cada capa elimina la direccion de rechazo. El adaptador se fusiona a fuerza 1 en el checkpoint original en precision completa, y ese modelo fusionado sirve de referencia para las mediciones de calidad. La cuantizacion usa un fichero imatrix y los formatos de peso del fork ROCmFPX.

## Capacidades

- Generacion de texto conversacional en formato chat, con parser del formato de chat de Inkling portado desde llama.cpp upstream.
- Modo de razonamiento: con `--jinja` el contenido de razonamiento se devuelve separado de la respuesta (etiquetas think).
- Tool calling / function calling: el parser del fork reconoce y procesa las llamadas a herramientas.
- Razonamiento multi-paso y uso como agente conversacional.
- Capacidades multilingues: no documentadas; la model card solo cita pruebas en ingles y ruso.
- Modelo sin censura: responde a peticiones que el modelo original rechaza.
- Sin vision ni audio: el codificador de vision y el drafter de prediccion multi-token no estan incluidos.

## Casos de uso

- Asistente conversacional local en Strix Halo: con el fichero Q4_0 (15.5 GB) cabe en el APU con espacio para contexto largo, y el Q8_0 (26.9 GB) aprovecha los 32 GB de memoria unificada para maxima calidad.
- Agente con herramientas en estaciones de trabajo AMD: el parser de tool calling del fork permite integrar el modelo en flujos de function calling sobre GPUs Radeon con backend ROCm o Vulkan.
- Razonamiento con separacion de traza: el modo `--jinja` separa el razonamiento de la respuesta final, util para pipelines que auditan o filtran la cadena de pensamiento.
- Evaluacion de cuantizaciones de bajo bit: los ficheros ROCmFP4 sirven para medir el impacto de la cuantizacion en perplexidad y divergencia KL frente a la referencia en precision completa.
- Investigacion sobre alineacion y rechazo: la edicion de AtomicChat permite estudiar el comportamiento del modelo sin la direccion de rechazo, con datos de MMLU (79.15% frente a 80.65% del original) y de XSTest.
- Despliegue en hardware de consumo AMD: los tres tamanos (26.9, 21.6 y 15.5 GB) permiten elegir entre GPUs de 24 y 32 GB segun la memoria disponible.
- Generacion de texto por lotes en servidor con Vulkan: el fork reporta en una prueba densa de 4B unas 1734 tok/s de prompt y 88.7 tok/s de generacion con el formato de 2 bits, como referencia de rendimiento del backend.

## Benchmarks y rendimiento

Calidad de las cuantizaciones frente al modelo fusionado en precision completa (divergencia KL sobre 40 fragmentos de 512 tokens de wikitext-2, CPU):

| Build | Tamano | Perplexidad | KL a la referencia | Mismo token top |
|---|---:|---:|---:|---:|
| Referencia fusionada (no publicada) | 50.5 GB | 6.775 | - | - |
| Modelo original, comparacion (no publicado) | 22.9 GB | 6.743 | - | - |
| Q8_0_ROCMFPX | 26.9 GB | 6.758 | 0.0039 | 97.4% |
| Q6_K_ROCMFPX | 21.6 GB | 6.777 | 0.0046 | 96.9% |
| Q4_0_ROCMFP4_STRIX_O8 | 15.5 GB | 6.799 | 0.0119 | 95.2% |

La edicion sin censura eleva la perplexidad de wikitext en torno a un 0.5% (6.743 a 6.775). Segun AtomicChat, MMLU pasa de 80.65% (original) a 79.15% (sin censura), sin rechazos en sus prompts daninos de prueba en ingles y ruso (el original rechazaba entre el 91 y el 100%) y sin rechazos en los prompts seguros de XSTest (el original rechazaba el 4%).

Rendimiento del formato ROCmIQ2_XXS en una prueba densa de 4B sobre Strix Halo con Vulkan (referencia del backend, no de este modelo):

| Build de 2 bits | Tamano | Perplexidad | Prompt tok/s | Generacion tok/s |
|---|---:|---:|---:|---:|
| IQ2_XXS estandar | 1.33 GB | 96.7 | 1846 | 95.4 |
| ROCMIQ2_XXS | 1.35 GB | 49.6 | 1734 | 88.7 |

No se han publicado resultados de benchmarks especificos de este modelo (MMLU, HumanEval, GSM8K) mas alla de los datos de MMLU citados de AtomicChat.

## Requisitos de hardware

- VRAM estimada: 26.9 GB (Q8_0), 21.6 GB (Q6_K) y 15.5 GB (Q4_0), segun los tamanos de fichero publicados.
- GPUs recomendadas: Strix Halo (Radeon 8060S) y GPUs AMD de 24 a 32 GB; el Q8_0 apunta a 32 GB, el Q6_K a 24-32 GB y el Q4_0 a 24 GB.
- Cabe en GPU de consumo AMD de 24 GB con el fichero de 4 bits; en 32 GB con el de 8 bits.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (ramas `inkling2-mini` y `rocmfpx-sub2`), con backend Vulkan o ROCm. Los ficheros no son compatibles con llama.cpp estandar ni con vLLM, TGI u Ollama sin ese fork.
- Latencia y throughput: no hay mediciones publicadas para este modelo concreto; las cifras del fork (1734 tok/s de prompt y 88.7 tok/s de generacion) corresponden a un modelo denso de 4B y no son extrapolables.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-ROCmFPX (este) | 26.1B | ~3.1B | no disponible | Apache 2.0 | GGUF ROCmFPX/ROCmFP4, solo fork ROCmFPX, sin censura |
| thinkingmachines/Inkling-2-Mini (original) | 26.1B | ~3.1B | no disponible | no disponible | Modelo base oficial, con rechazos, incluye vision y drafter |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | 26.1B | ~3.1B | no disponible | Apache 2.0 | Misma edicion sin censura en GGUF estandar, sin formatos ROCmFPX |

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el original rechaza; la responsabilidad de uso recae en el usuario.
- Degradacion medible: la edicion sube la perplexidad de wikitext en torno al 0.5% y baja MMLU de 80.65% a 79.15%.
- La cuantizacion de 4 bits eleva la divergencia KL a 0.0119 y baja el acierto de token top al 95.2%.
- Dependencia estricta del fork ROCmFPX: los pesos no cargan en llama.cpp upstream ni en otros motores de inferencia.
- Solo texto: no incluye el codificador de vision ni el drafter de prediccion multi-token del modelo original.
- Idiomas soportados no documentados; las pruebas de la edicion se limitan a ingles y ruso.
- Longitud de contexto no disponible en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la model card.
- Sesgos conocidos no documentados; al tratarse de una edicion abliterated, el filtrado de contenido danino es practicamente inexistente.
- Publicacion no oficial: los creditos del modelo son de Thinking Machines y los de la edicion de AtomicChat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Inkling-2-Mini-Uncensored-ROCmFPX
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edicion sin censura de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Fork ROCmFPX (rama inkling2-mini): https://github.com/HarshaVardhan3002/ROCmFPX/tree/inkling2-mini
- Rama rocmfpx-sub2 del fork: https://github.com/HarshaVardhan3002/ROCmFPX/tree/rocmfpx-sub2
