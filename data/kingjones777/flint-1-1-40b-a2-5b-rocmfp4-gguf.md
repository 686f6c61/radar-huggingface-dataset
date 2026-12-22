# kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 1.1 40B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por RecursiveSI, con 39,8 mil millones de parametros totales y aproximadamente 2,5 mil millones de parametros activos por token. Esta orientado a tareas de programacion, uso de herramientas (tool calling) y flujos agente, y su arquitectura combina capas de atencion completa sin codificacion posicional con capas de atencion de ventana deslizante de 513 tokens y RoPE, ademas de 256 expertos enrutados por sigmoide con un experto compartido sin compuerta.

La ficha corresponde a una cuantizacion GGUF de 4 bits en formato ROCmFP4 (4,5 bits con doble escala), publicada por el usuario kingjones777 el 7 de diciembre de 2026 y actualizada el 21 de diciembre de 2026. El archivo ocupa 23,43 GB y esta pensado para ejecutarse en hardware AMD, concretamente en el chip Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con 128 GiB de memoria unificada, mediante el motor de inferencia Super ROC.

Su relevancia radica en que demuestra que un MoE de casi 40B puede ejecutarse en una APU de consumo con memoria unificada a velocidades de generacion superiores a 100 tokens por segundo, gracias a la combinacion de cuantizacion ROCmFP4, decodificacion especulativa con un drafter DFlash2 y una receta de prompt optimizada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con 49 capas: 14 capas de atencion completa sin codificacion posicional y 35 capas de atencion de ventana deslizante de 513 tokens con RoPE; attention sinks aprendidos en todas las capas; 256 expertos enrutados por sigmoide mas un experto compartido sin compuerta |
| Parametros totales | 39.785.299.488 (~39,8B) |
| Parametros activos | ~2,5B |
| Longitud de contexto | 65.536 tokens (configurado con `--context 65536` en el ejemplo de despliegue) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits, doble escala) para expertos; Q8_0 para embedding, salida, atencion, capas 0-1 y expertos compartidos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo: `Flint-1.1-40B-A2.5B-Q4_0-ROCmFP4-COHERENT-PAS.gguf`, 23,43 GB) |

## Arquitectura y entrenamiento

El modelo base es RecursiveSI/flint-v1.1 (revision `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469`), un MoE de 39,8B totales y ~2,5B activos orientado a agentes de programacion. La arquitectura, identificada como `flint` en el campo `general.architecture` del GGUF, consta de 49 capas: 14 capas de atencion completa sin codificacion posicional y 35 capas de atencion de ventana deslizante de 513 tokens con RoPE. Todas las capas incorporan attention sinks aprendidos, y el bloque MoE utiliza 256 expertos enrutados por funcion sigmoide junto con un experto compartido sin compuerta.

Esta publicacion es una cuantizacion de la revision citada, no un modelo entrenado desde cero. La model card indica que comparte arquitectura y base preentrenada con Flint 1.0 y que ha sido reentrenado en la fase de post-entrenamiento, aplicando la misma receta COHERENT-PAS que el archivo de Flint 1.0. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La innovacion tecnica destacable de esta publicacion es el formato de tensor ROCmFP4 (tipos de tensor con identificador >= 100) y la receta de prompt `--recipe tuned`, que requiere un motor de inferencia compatible (Super ROC) y no funciona en llama.cpp estandar.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Programacion y asistencia de codigo (tags `coding`).
- Uso de herramientas y llamada a funciones (tag `tool-calling`).
- Flujos agente y razonamiento multi-paso (tag `agent`).
- Razonamiento de tipo MoE con activacion dispersa: solo ~2,5B parametros activos por token.
- Decodificacion especulativa compatible con el drafter Flint DFlash2 (`Flint-DFlash2-Q8_0.gguf`), con verificacion de cada token propuesto contra el siguiente token del modelo.
- Ventana de contexto de hasta 65.536 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion local en estacion de trabajo AMD: el modelo puede atender peticiones de codigo con contexto de hasta 65.536 tokens y una generacion de 106,1 tok/s en Ryzen AI Max+ 395, lo que permite ciclos de edicion y revision interactivos sin depender de la nube.
- Agente de desarrollo con tool calling: los tags `agent` y `tool-calling` indican soporte para llamada a funciones; puede integrarse en un bucle de agente que invoque herramientas (ejecucion de tests, lectura de ficheros, consultas a APIs) y razone en varios pasos sobre los resultados.
- Procesamiento de prompts largos en local: con 3.318 tok/s de prompt processing en un prompt de 2.020 tokens y 2.767 tok/s en prompts de 13.600 a 19.600 tokens, es adecuado para analizar repositorios, documentacion extensa o historiales de conversacion largos antes de generar la respuesta.
- Automatizacion de revision de codigo en pipelines: el modelo puede recibir un diff o varios ficheros como prompt y devolver comentarios de revision, aprovechando la ventana de 65.536 tokens para incluir contexto del repositorio.
- Chat multi-turno con contexto persistente: la cache de prefijo de Super ROC permite reutilizar el prefijo de conversaciones largas; aunque la model card advierte que una continuacion desde prefijo cacheado no es bit-igual a un servicio en frio, ambas respuestas son validas y una repeticion del mismo prompt es identica.
- Despliegue en portatil o mini-PC con Ryzen AI Max+ 395: al caber en 128 GiB de memoria unificada con un archivo de 23,43 GB, permite ejecutar un MoE de casi 40B en hardware de consumo sin GPU dedicada de gran VRAM.
- Generacion de codigo asistida por decodificacion especulativa: con el drafter DFlash2 y `--recipe tuned`, las respuestas greedy son identicas al servicio sin drafter (12 de 12 peticiones verificadas), por lo que puede usarse en produccion donde se exige determinismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de velocidad en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB):

| Metrica | Version | Valor |
|---|---|---|
| Prompt processing (prompt de 2.020 tokens) | Super Roc 0.26.6, receta `tuned`, drafter DFlash2 | 3.318 tok/s (mediana de 3) |
| Generacion | Super Roc 0.26.6, Lemonade, primera peticion sin cache | 106,1 tok/s (mediana de 3) |
| Prompt processing (prompts de 13.600-19.600 tokens) | Super Roc 0.26.6, Lemonade | 2.767 tok/s |
| Prompt processing (release 0.22.5) | Super Roc 0.22.5 | 2.567 tok/s |
| Generacion (release 0.22.5) | Super Roc 0.22.5 | 70,6 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 23,43 GB; se necesita memoria suficiente para el archivo mas la cache KV del contexto configurado. En la medicion de referencia se uso un Ryzen AI Max+ 395 con 128 GiB de memoria unificada.
- GPU recomendadas: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo principal y el unico con velocidades publicadas. Existe un build de vista previa (AMD Preview 1) para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU de consumo: cabe en el Ryzen AI Max+ 395 con 128 GiB de memoria unificada. En GPUs con menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a menor velocidad. No hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: Super ROC 0.22.7 o posterior (motor open source para gfx1151). llama.cpp estandar no soporta la arquitectura `flint` ni los tipos de tensor ROCmFP4 (>= 100). Ejemplo de comando: `GPU_MAX_HW_QUEUES=2 superroc serve llm -m Flint-1.1-40B-A2.5B-Q4_0-ROCmFP4-COHERENT-PAS.gguf --context 65536 --recipe tuned --speculative dflash2 --dflash-model Flint-DFlash2-Q8_0.gguf --draft-policy fixed -d 3 --prompt-lookup`.
- Latencia y throughput: generacion de 106,1 tok/s y prompt processing de 3.318 tok/s en Ryzen AI Max+ 395 con Super Roc 0.26.6; 70,6 tok/s y 2.567 tok/s con Super Roc 0.22.5. Sin drafter, el uso del drafter con `--recipe tuned` es mas lento que el servicio plano tras un prompt de 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 40B-A2.5B ROCmFP4 (esta ficha) | 39,8B totales / ~2,5B activos | 65.536 | 106,1 tok/s gen. en Ryzen AI Max+ 395 (Super Roc 0.26.6) | Apache 2.0 | GGUF ROCmFP4, requiere Super ROC |
| Flint 1.0 40B-A2.5B ROCmFP4 (`kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF`) | 39,8B totales / ~2,5B activos | no disponible | no disponible en esta ficha | Apache 2.0 | GGUF ROCmFP4 |
| RecursiveSI/flint-v1.1 (modelo base) | 39,8B totales / ~2,5B activos | no disponible | no disponible | no disponible | checkpoint original en Hugging Face |

No se dispone de datos de benchmarks de calidad ni de velocidades de los modelos comparados en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Requiere un motor de inferencia especifico: Super ROC 0.22.7 o posterior. llama.cpp estandar no reconoce la arquitectura `flint` ni los tipos de tensor ROCmFP4.
- Las versiones anteriores a 0.22.6 podian calcular mal parte de un prompt con `--recipe tuned` si otro programa usaba la GPU al mismo tiempo; las anteriores a 0.22.7 devolvian logits no finitos en algunos prompts largos con `--recipe tuned` (sin esa receta eran correctas, con prompt processing mas lento).
- En una capa, los productos de expertos enrutados de Flint 1.1 alcanzan 1,2 millones, fuera del rango F16 del camino de prompt optimizado; Super ROC 0.22.0 detecta esa llamada y la repite con un desplazamiento de escala mayor.
- Una continuacion desde un prefijo cacheado no es bit-igual a un servicio en frio del mismo prompt completo, porque el prefijo reutilizado mueve el punto de corte del prompt y ambos redondean de forma distinta; ambas respuestas son validas y una repeticion del mismo prompt es identica.
- El drafter DFlash2 solo es mas rapido que el servicio plano con `--recipe tuned`; sin esa receta es mas lento tras un prompt de 32K.
- En GPUs con menos memoria que el modelo, parte de las capas puede quedar en memoria del sistema a menor velocidad.
- No hay velocidades publicadas para RDNA 3, RDNA 3.5 distinto de gfx1151 ni RDNA 4.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Flint 1.0 ROCmFP4 GGUF: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Drafter Flint DFlash2 GGUF: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Motor de inferencia Super ROC: https://github.com/kingjones30/superroc
- Releases de Super ROC: https://github.com/kingjones30/superroc/releases
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para GPUs AMD adicionales: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF/resolve/main/media/flint-1.1-40b-a2.5b.mp4
