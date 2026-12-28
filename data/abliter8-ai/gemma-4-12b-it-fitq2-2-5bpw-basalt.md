# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-BASALT

## Resumen

Gemma-4-12B-it-FITQ2-2.5bpw-BASALT es un paquete cuantizado del modelo Google Gemma 4 12B instruction-tuned, publicado por abliter8-ai para su motor de inferencia Basalt. El modelo original tiene 11,96 mil millones de parámetros, acepta texto, imagen y audio como entrada, y dispone de una ventana de contexto de 262.144 tokens. Este repositorio concreto contiene los pesos en formato FITQ 2.0 con una tasa de compresión extrema de 2,5 bits por peso (bpw).

El pack está diseñado para ejecutarse en GPUs de consumo de 16 GB, como la RTX 5060 Ti y la RTX 5070 Ti, y en plataformas como DGX Spark GB10. Incluye un contenedor único `.basalt` de 6,67 GB que empaqueta embeddings mapeados en BF16 y un drafter auxiliar de 4 capas en `F8_E4M3` para decodificación especulativa.

Su relevancia radica en demostrar que un modelo multimodal de 12B con 256K de contexto puede ejecutarse a velocidades superiores a 90 tok/s en una GPU consumer de 16 GB. No obstante, la cuantización a 2,5 bpw introduce una degradación notable: el KLD medio asciende a 0,6411 frente a 0,0703 a 4,5 bpw, y la puntuación en tareas de razonamiento cae al 32,5 % (13 de 40), por lo que el autor recomienda el nivel de 4,5 bpw para tareas sensibles a la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (texto, imagen y audio como entrada) |
| Parametros totales | 11,96 mil millones (modelo base `google/gemma-4-12B-it`) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens en el modelo base (ejecutado con 8.192 en los tests registrados) |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bpw (328 matrices); codes predominantes `fitq_fq2` (184), `fitq_q2k3p5` (46), `fitq_fq3` (44) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 en el repositorio (el modelo base enlaza a la licencia de Gemma 4 de Google) |
| Formato de pesos | Contenedor nativo `.basalt` (FITQ 2.0); incluye embeddings BF16 y drafter de 4 capas `F8_E4M3` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un transformer multimodal de 12B parámetros deGoogle que procesa texto, imagen y audio. El repositorio no documenta detalles sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO), por lo que esa información no está disponible. La tarjeta indica únicamente que se trata del checkpoint estándar no abliterado.

La innovación técnica del pack reside en la cuantización FITQ 2.0 con asignación Trellis: 328 matrices cuantizadas a 2,5 bpw en total, con distintos códigos de cuantización (`fitq_fq2`, `fitq_q2k3p5`, `fitq_fq3`). El contenedor `.basalt` integra un drafter auxiliar de 4 capas en `F8_E4M3` que habilita decodificación especulativa, lo que eleva el throughput en GPUs con menos ancho de banda de memoria. Los resultados de fidelidad reportados frente a la referencia BF16 son: PPL 25,6430 (frente a 20,8800), KLD medio 0,6411, KLD mediano 0,3382 y p90 de 1,5514.

## Capacidades

- Generación de texto y conversación multi-turno con hasta 262.144 tokens de contexto.
- Comprensión multimodal: entrada de texto, imagen y audio (pipeline `image-text-to-text`).
- Arranque de tareas de razonamiento matemático y de código, aunque con puntuación reducida en esta tasa de compresión: MATH 3/10, MMLU 4/10, IFEval 4/10 y LCB 2/10.
- Decodificación especulativa mediante el drafter de 4 capas incluido en el contenedor.
- No se documenta soporte explícito de tool calling, function calling ni modo agente en la información disponible.
- No se documentan etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en GPU consumer de 16 GB: el pack ocupa 6,21 GiB en disco y está diseñado para RTX 5060 Ti y RTX 5070 Ti, lo que permite ejecutar un modelo multimodal de 12B en equipos domésticos.
- Procesamiento de documentos largos con multimodalidad: la ventana de 262K tokens del modelo base admite analizar contratos o informes extensos junto con imágenes y audio, siempre que la precisión exigida tolere la degradación de la cuantización.
- Prototipado rápido de aplicaciones vision-language: el pipeline `image-text-to-text` permite iterar en tareas de descripción de imágenes con alta velocidad (91 tok/s en RTX 5070 Ti) para experimentación y desarrollo.
- Investigación sobre cuantización extrema: el pack sirve como referencia para evaluar la relación entre bpw, KLD y rendimiento en tareas concretas, con datos comparativos a 4,5 bpw ya publicados.
- Transcripción y comprensión de audio en local: la capacidad de entrada de audio del modelo base, combinada con el tamaño reducido en VRAM, facilita prototipos de asistencia por voz en hardware no servidor.
- Evaluación comparativa de motores de inferencia: el contenedor `.basalt` está probado con builds concretos (`basalt-fitq2-707b68c4`) en Linux x86_64, útil para benchmarks de throughput y latencia entre GPUs.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PPL (vs BF16 ref 20,8800) | 25,6430 |
| KLD medio | 0,6411 |
| KLD mediano | 0,3382 |
| KLD p90 | 1,5514 |
| Evaluacion uniforme 4K (base model) | 32,5 % (13/40): LCB 2/10, MATH 3/10, MMLU 4/10, IFEval 4/10 |
| Decode RTX 5070 Ti (`s8`) | 91,0 tok/s prosa / 112,1 tok/s codigo |
| Decode RTX 5060 Ti (`s8`) | 54,9 / 67,7 tok/s |
| DGX Spark GB10 (2,5bpw) | 51,3 / 59,9 tok/s (`s8`), C12 146,6, 1.615 pp/s |
| Opt2 kernel | 1.283,0 GB/s |
| Comparativa 4,5 bpw | KLD 0,0703, 80,0 % (82,5 % en variante Heretic) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible más allá de las puntuaciones internas de evaluación uniforme 4K citadas arriba.

## Requisitos de hardware

- VRAM estimada: los ficheros suman 6,21 GiB de descarga; a eso hay que añadir la caché de contexto y los buffers de trabajo del motor. El autor indica que si hay unos 8,6 GiB disponibles conviene elegir la versión de 4,5 bpw.
- GPUs probadas: NVIDIA GeForce RTX 5060 Ti (16 GB GDDR7) y RTX 5070 Ti (16 GB GDDR7), Linux x86_64, build `basalt-fitq2-707b68c4`; DGX Spark GB10 con CUDA `.so` opt.
- Cabe en GPU consumer de 16 GB: sí, con las dos RTX mencionadas como combinaciones testadas. Hardware no listado no está probado, no descartado.
- Opciones de despliegue: exclusivamente el motor Basalt nativo (repositorio github.com/abliter8-ai/basalt). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 112,1 tok/s en RTX 5070 Ti (código), 67,7 tok/s en RTX 5060 Ti y 59,9 tok/s en GB10, con 1.615 pp/s (prefill) en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-2.5bpw-BASALT (este) | 12B (2,5 bpw) | 262.144 | KLD 0,6411; 32,5 % (13/40) | Apache 2.0 en repo; base Gemma 4 | HF, motor Basalt |
| Gemma-4-12B-it-FITQ2-4.5bpw | 12B (4,5 bpw) | 262.144 | KLD 0,0703; 80,0 % | Apache 2.0 en repo; base Gemma 4 | HF, ~8,6 GiB VRAM |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 12B (4,5 bpw) | 262.144 | 82,5 % | Apache 2.0 en repo; base Gemma 4 | HF |
| google/gemma-4-12B-it (BF16) | 11,96B | 262.144 | Referencia PPL 20,8800 | Licencia Gemma 4 | HF |

Los dos primeros son variantes de cuantización del mismo modelo base; el modelo original en BF16 es la referencia de calidad pero exige mucha más memoria.

## Limitaciones y advertencias

- Degradación severa por cuantización: KLD medio de 0,6411 frente a 0,0703 a 4,5 bpw; la evaluación estándar cae al 32,5 %. El autor desaconseja este nivel para tareas críticas de precisión.
- Puntuaciones bajas en razonamiento matemático (MATH 3/10), código (LCB 2/10) e instrucciones (IFEval 4/10).
- Riesgo de alucinación elevado en derivación de tareas sensibles por la distorsión de pesos introducida a 2,5 bpw.
- Idiomas soportados no documentados en la información disponible.
- Licencia: el repositorio declara Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google para el modelo base; conviene revisar los términos de uso comercial que aplique la licencia base.
- Cierre de motor único: solo funciona con Basalt, sin soporte documentado en vLLM, llama.cpp ni TGI, lo que limita la portabilidad en producción.
- Solo se han registrado dos ejecuciones (RTX 5060 Ti y RTX 5070 Ti); el resto de hardware está sin probar.
- La ventana de 262K tokens es del modelo base; las pruebas registradas se hicieron con 8.192 tokens, por lo que el comportamiento real a contextos muy largos con esta cuantización no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-BASALT
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 4,5 bpw recomendada: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Colección FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
