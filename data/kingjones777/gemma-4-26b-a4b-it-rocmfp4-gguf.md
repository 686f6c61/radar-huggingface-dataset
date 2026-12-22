# kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF

## Resumen

Gemma-4-26B-A4B-it-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF del modelo Gemma 4 26B-A4B en version instruction-tuned de Google DeepMind, adaptadas por el usuario kingjones777 para ejecutarse en hardware AMD Strix Halo (Ryzen AI Max+ 395 con grafica Radeon 8060S y 128 GB de memoria unificada, arquitectura gfx1151). Se trata de un modelo de mezcla de expertos (MoE) multimodal con unos 25.230 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, capaz de procesar texto e imagenes (pipeline image-text-to-text).

La relevancia de esta publicacion radica en que emplea tipos de tensor personalizados ROCmFP4 y ROCmFPX, disenados especificamente para el motor de computo ROCm en GPUs integradas AMD, lo que permite ejecutar un modelo de 26B en un equipo de consumo con memoria unificada a velocidades de generacion de entre 40 y 60 tokens por segundo. El repositorio incluye ademas un asistente MTP (multi-token prediction) en Q8 para decodificacion especulativa y un proyector multimodal BF16 para entrada de imagenes.

El modelo base pertenece a la familia Gemma 4 de Google y su model card upstream declara licencia Apache 2.0, aunque los metadatos del repositorio cuantizado indican licencia "gemma", lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; modelo base Gemma 4 26B-A4B |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B por token (segun model card) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de servidor usan -c 4096 y -c 10240) |
| Tipos de cuantizacion | GGUF con tipos personalizados ROCmFP4 y ROCmFPX; ficheros Q4_0 (ftype 102 y 104), Q6_0 (ftype 114), Q8_0 (ftype 111 y 115); entre 4,33 y 8,39 BPW |
| Idiomas soportados | No disponible |
| Licencia | "gemma" en metadatos del repo; la model card upstream cita Apache 2.0 (discrepancia a verificar) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 26B-A4B IT, un transformer de mezcla de expertos con aproximadamente 25.230 millones de parametros totales y unos 4.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. La variante IT (instruction-tuned) ha sido ajustada para seguir instrucciones y mantener conversaciones. El repositorio tambien incluye un proyector multimodal BF16 (mmproj-BF16.gguf) que habilita la entrada de imagenes, coherente con el pipeline image-text-to-text declarado.

Las cuantizaciones de este repositorio son post-entrenamiento sobre el checkpoint IT estandar, no sobre la version QAT de Google (que usa pesos entrenados especificamente para cuantizacion). El autor advierte de que cada modelo debe emparejarse con su asistente MTP correspondiente. Los tipos ROCmFP4 y ROCmFPX son formatos de tensor personalizados orientados a ROCm y pueden ser rechazados por cargadores GGUF genericos. El repositorio incluye un asistente MTP en Q8_0 para decodificacion especulativa, con soporte en el runtime Super Roc (fork de llama.cpp) y en llama.cpp con ROCmFPX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruction-tuned.
- Razonamiento y generacion de codigo: el autor reporta una funcion Python generada que paso 3.280 entradas de prueba.
- Entrada multimodal de imagenes mediante el proyector mmproj-BF16.gguf (pipeline image-text-to-text).
- Decodificacion especulativa con asistente MTP (multi-token prediction) para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (existen variantes etiquetadas AGENT, pero sin detalle funcional).
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en equipos AMD Strix Halo: el modelo puede servir como backend de chat en un Ryzen AI Max+ 395 aprovechando los 128 GB de memoria unificada, con velocidades de 40-60 tokens/s en cuantizacion Q4 y sin necesidad de GPU dedicada.
- Generacion de codigo en estacion de trabajo: la variante Q4 COHERENT (13,45 GiB) permite autocompletar y generar funciones en local; el autor verifico una funcion Python contra 3.280 entradas, lo que lo hace adecuado para asistencia de programacion offline.
- Procesamiento de documentos con imagenes: usando el proyector mmproj-BF16 en un servidor separado, el modelo puede describir capturas, diagramas o documentos escaneados en flujos de extraccion de informacion.
- Servidor compatible con OpenAI: los ejemplos de Super Roc exponen /v1/chat/completions en local, lo que permite integrar el modelo como sustituto de API en herramientas existentes.
- Decodificacion especulativa en produccion local: el asistente MTP Q8 reduce la latencia de generacion (de 59,85 a 69,08 tok/s en el caso de 2.048 tokens de entrada), util para aplicaciones interactivas sensibles a la latencia.
- Prototipado de agentes con variantes AGENT: las cuantizaciones Q6_0 y Q8_0 etiquetadas AGENT estan pensadas para cargas de trabajo de agente, aunque el autor no detalla el ajuste especifico.
- Evaluacion de cuantizaciones en hardware AMD: el repositorio sirve como referencia para medir el impacto de ROCmFP4/ROCmFPX frente a cuantizaciones estandar en gfx1151.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de velocidad en Super Roc (diciembre de 2026) con una sola GPU y una peticion a la vez:

| Tokens de entrada | Prefill en caliente (tok/s) | Generacion sin MTP (tok/s) | Generacion con MTP Q8 (tok/s) |
|---:|---:|---:|---:|
| 2.048 | 1.977,7 | 59,85 | 69,08 |
| 8.192 | 1.757,6 | 58,62 | 59,65 |

Resultados de desarrollo con un asistente MTP Oneiron adaptado:

| Tarea | Tokens entrada | Tokens salida | Prefill (tok/s) | Generacion (tok/s) | Extremo a extremo |
|---|---:|---:|---:|---:|---:|
| Redactar anuncio desde notas | 2.102 | 91 | 2.330,55 | 76,66 | 2,23 s |
| Explicar fases lunares | 51 | 93 | 350,96 | 81,74 | 1,30 s |
| Escribir funcion Python | 54 | 103 | 375,72 | 135,96 | 0,91 s |

Mediciones comparativas de cuantizaciones con llama.cpp ROCmFPX (ROCm 7.2.4, decodificacion de 300 tokens):

| Fichero | ftype | Tamano | BPW | Decode + MTP (tok/s) | Decode solo (tok/s) |
|---|---|---:|---:|---:|---:|
| Q4_0_ROCMFP4_COHERENT | 102 | 13,45 GiB | 4,57 | 60,11 | 54,39 |
| Q4_0_ROCMFP4_FAST_COHERENT | 104 | 12,73 GiB | 4,33 | 55,50 | 58,33 |
| Q6_0_ROCMFPX_AGENT | 114 | 21,81 GiB | 7,42 | 45,33 | 43,39 |
| Q8_0_ROCMFPX | 111 | 24,30 GiB | 8,27 | 46,50 | 41,84 |
| Q8_0_ROCMFPX_AGENT | 115 | 24,67 GiB | 8,39 | 47,58 | 41,34 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: entre 12,73 GiB (Q4_0 FAST) y 24,67 GiB (Q8_0 AGENT) para los pesos, mas el asistente MTP Q8 y el proyector BF16 en caso de vision.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) y 128 GB de memoria unificada; es el hardware para el que el autor construyo las cuantizaciones.
- GPU dedicadas: no se proporcionan datos de compatibilidad con A100, H100 ni RTX 4090; los tipos ROCmFP4/ROCmFPX estan orientados a ROCm y un cargador GGUF generico puede rechazarlos.
- Cabe en GPU de consumo: si, en equipos Strix Halo con memoria unificada; no hay confirmacion para GPUs de consumo NVIDIA o AMD discretas.
- Opciones de despliegue: Super Roc (fork de llama.cpp con soporte Gemma 4 26B-A4B, comando `superroc serve llm`) y llama.cpp con soporte ROCmFPX (`llama-server`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 1.757-2.477 tok/s y generacion de 54-81 tok/s segun cuantizacion y asistente MTP; extremo a extremo de 0,91-2,23 s en las tareas de desarrollo.
- Nota de vision: el autor recomienda ejecutar vision sin MTP porque el build ROCmFPX puede abortar al combinar entrada de imagen y drafting; conviene un servidor separado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Gemma 4 26B-A4B IT en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales y de disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-ROCmFP4-GGUF (este repo) | 25,2B totales, ~4B activos (MoE) | No disponible | 54-81 tok/s en Strix Halo | "gemma" en repo; Apache 2.0 upstream | GGUF con tipos ROCmFP4/ROCmFPX |
| google/gemma-4-26B-A4B-it (base) | 25,2B totales, ~4B activos | No disponible | No disponible | Apache 2.0 (segun model card upstream) | Checkpoint original Google DeepMind |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 25,2B totales, ~4B activos | No disponible | No disponible | No disponible | GGUF QAT de Google |
| oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF | Asistente MTP | No disponible | No disponible | No disponible | GGUF para decodificacion especulativa |

## Limitaciones y advertencias

- Los tipos de tensor ROCmFP4 y ROCmFPX son personalizados y un cargador GGUF generico puede rechazarlos; es necesario un runtime con soporte especifico (Super Roc o llama.cpp ROCmFPX).
- Discrepancia de licencia: los metadatos del repositorio indican "gemma" mientras que la model card upstream cita Apache 2.0; conviene verificar las condiciones reales antes de uso comercial.
- Las cuantizaciones son post-entrenamiento sobre el checkpoint IT, no sobre la version QAT de Google; el autor advierte de que cada modelo debe emparejarse con su asistente MTP correspondiente.
- El build ROCmFPX puede abortar cuando se combinan entrada de imagen y decodificacion especulativa; el autor recomienda ejecutar vision sin MTP y en un servidor separado.
- Las mediciones de rendimiento son de un unico autor, en hardware Strix Halo concreto, con una peticion a la vez; no hay datos de concurrencia ni de latencia bajo carga.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base en la informacion disponible.
- Los resultados de desarrollo del asistente Oneiron MTP provienen de un build distinto al asistente Q8 incluido en el repositorio.
- La cuantizacion Q4 reduce la fidelidad numerica respecto al checkpoint original; el autor denomina "COHERENT" a las variantes ajustadas para preservar calidad, pero no publica metricas de degradacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Asistente oficial de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Version QAT de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente MTP Oneiron: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF
- Herramientas ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Mediciones originales y comprobaciones de vision: https://huggingface.co/kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF/blob/48f2f3b290d121a1014f87879d02681fc944a0cf/README.md
