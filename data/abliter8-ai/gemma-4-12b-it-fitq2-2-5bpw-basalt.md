# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-BASALT

## Resumen

Gemma-4-12B-it-FITQ2-2.5bpw-BASALT es un empaquetado cuantizado en formato nativo FITQ 2.0 del modelo Google Gemma 4 12B-it, publicado por abliter8-ai con la librería Basalt. El checkpoint base tiene 11,96 mil millones de parámetros y acepta texto, imagen y audio como entrada, con una ventana de contexto de 262.144 tokens. Esta variante concreta aplica una cuantización extremadamente agresiva de 2,5 bits por peso (bpw) sobre 328 matrices.

El objetivo del paquete es permitir la ejecución del modelo completo en GPUs consumer de 16 GB de VRAM mediante inferencia con decodificación especulativa: el archivo `.basalt` incluye un drafter asistente de 4 capas en formato F8_E4M3 que acelera la generación. El compromiso es explícito y medido: frente a las 4,5 bpw (KLD media de 0,0703), las 2,5 bpw elevan la divergencia KL a 0,6411 y la perplejidad de 20,88 a 25,64, por lo que el autor desaconseja esta variante para tareas sensibles a la precisión.

Es relevante para desarrolladores que despliegan modelos multimodales en hardware limitado y aceptan una pérdida de calidad controlada a cambio de velocidad (91,0 tok/s en RTX 5070 Ti) y de una huella de 6,67 GB en un único contenedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio); detalles internos del Gemma 4 no disponibles |
| Parametros totales | 11,96 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); ejecución registrada con 8.192 |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bpw (trellis allocation sobre 328 matrices, códigos `fitq_fq2`, `fitq_q2k3p5`, `fitq_fq3`); drafter en F8_E4M3 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (enlace en la model card: licencia de Gemma 4) |
| Formato de pesos | `.basalt` nativo FITQ 2.0 (fichero único de 6,67 GB / 6,21 GiB, con Git LFS) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer con 11,96 mil millones de parámetros que procesa texto, imagen y audio con 262.144 tokens de contexto. La model card del paquete no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO: esos datos no están disponibles en la información proporcionada.

El trabajo de abliter8-ai se centra en la cuantización post-entrenamiento. FITQ 2.0 emplea trellis allocation para asignar distintos formatos de código (`fitq_fq2`: 184 matrices, `fitq_q2k3p5`: 46, `fitq_fq3`: 44) con un promedio de 2,5 bpw. El contenedor integra embeddings BF16 mapeados y un drafter asistente de 4 capas en F8_E4M3 para decodificación especulativa. El autor documenta el coste de esta compresión en la distribución de pesos: la perplejidad sube de 20,8800 (referencia BF16) a 25,6430 y la KLD media de 0,0703 (a 4,5 bpw) a 0,6411.

## Capacidades

- Generación de texto multimodal: entradas de texto, imagen y audio según el modelo base Gemma 4 12B-it.
- Razonamiento, código y matemáticas a nivel de 12B, con calidad degradada por la cuantización a 2,5 bpw (métricas del tramo uniforme 4K: LCB 2/10, MATH 3/10, MMLU 4/10, IFEval 4/10).
- Uso conversacional con plantilla instruct (`-it`) en conversaciones de varios turnos.
- Decodificación especulativa nativa mediante drafter de 4 capas incluido en el paquete.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión y audio: no detalladas de forma explícita en la model card, disponibles presumiblemente a través del modelo base, pero sin confirmación documentada en este paquete.
- Idiomas: no disponibles.

## Casos de uso

- Generación rápida multimodal en GPU de 16 GB: descripción de imágenes y resúmenes de texto en una RTX 5060 Ti o 5070 Ti, aprovechando los 91,0–112,1 tok/s registrados en la 5070 Ti para aplicaciones interactivas.
- Prototipado de asistentes de voz: el modelo base acepta audio; moderado por la cuantización, es útil para iterar sobre pipelines ASR+LLM antes de pasar a un tier de mayor precisión.
- Investigación sobre cuantización extrema: el paquete sirve como caso de estudio medido del compromiso velocidad/calidad entre 2,5 y 4,5 bpw (KLD 0,6411 frente a 0,0703), útil para comparar marcos de cuantización.
- Evaluación de decodificación especulativa: sus cifras (DR 91,2/140,2 tok/s con 3,5 bpw; 146,6 en GB10 con C12; prefill de 1.615 pp/s) permiten reproducir comparativas de motores de inferencia en hardware consumer.
- Generación de borradores o pre-anotación en pipelines de anotación de datos, donde el coste de un error es bajo y priman la latencia y el espacio en VRAM.
- Despliegue en DGX Spark GB10 / RTX 3090 con extensiones CUDA bajo Basalt, según la matriz de compatibilidad de la model card, para experimentos que requieren hasta ~6,67 GB de peso residente.
- No recomendado como modelo de producción para tareas de precisión (matemáticas, código crítico, cumplimiento de instrucciones estrictas), según la advertencia explícita del autor de preferir el tier 4,5 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) completos en la información disponible. Los datos medidos por el autor se limitan a:

| Metrica | Resultado |
|---|---|
| Perplejidad (2,5 bpw) | 25,6430 (referencia BF16: 20,8800) |
| KLD media / mediana / p90 | 0,6411 / 0,3382 / 1,5514 |
| Tramo uniforme 4K (base) | 32,5 % (13/40): LCB 2/10, MATH 3/10, MMLU 4/10, IFEval 4/10 |
| Throughput RTX 5070 Ti (s8) | 91,0 prose / 112,1 code tok/s; 91,2/140,2 con 3,5 bpw |
| Throughput RTX 5060 Ti (s8) | 54,9 / 67,7 tok/s |
| Throughput DGX Spark GB10 | 51,3/59,9 tok/s (s8, 3,5 bpw), C12 146,6, 1.615 pp/s |
| Kernel Opt2 | 1.283,0 GB/s |

## Requisitos de hardware

- VRAM mínima estimada: 6,21 GiB de pesos (6,67 GB) más caché de contexto y buffers del motor; la model card indica que el tamaño de descarga no es el requisito de memoria.
- GPU probadas: NVIDIA GeForce RTX 5060 Ti 16 GB GDDR7 y RTX 5070 Ti 16 GB GDDR7 en Linux x86_64 con `basalt-fitq2-707b68c4`.
- GPU adicionalmente listadas: DGX Spark GB10 y RTX 3090 con extensión CUDA opt.
- Hardware no listado: no probado, no necesariamente incompatible.
- Encaja en GPUs consumer de 16 GB, con generación de 91,0–112,1 tok/s en RTX 5070 Ti y 54,9–67,7 tok/s en RTX 5060 Ti.
- Despliegue: únicamente el motor Basalt (repositorio `abliter8-ai/basalt`) con formato nativo FITQ 2.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Contexto en las pruebas: 8.192 tokens; el modelo base admite 262.144, pero la memoria del contexto adicional no está cuantificada.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Perplejidad / KLD | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-2.5bpw-BASALT | 11,96 B | 2,5 bpw | PPL 25,6430 / KLD 0,6411 | 91,0–112,1 tok/s (5070 Ti) | Apache-2.0 |
| Gemma-4-12B-it-FITQ2-4.5bpw | 11,96 B | 4,5 bpw | KLD 0,0703 | Hasta 80,0 % (base) | Apache-2.0 |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96 B | 4,5 bpw | Hasta 82,5 % | No disponible | Apache-2.0 |
| Gemma 4 12B-it (BF16) | 11,96 B | BF16 | PPL 20,8800 | No disponible | Licencia Gemma 4 |

El trade-off clave entre variantes del mismo linaje: cada aumento de bit rate cuesta memoria a cambio de una menor divergencia respecto al original.

## Limitaciones y advertencias

- Degradación de calidad significativa a 2,5 bpw: KLD media de 0,6411 y perplejidad 25,6430 frente a 20,8800 en BF16; el autor recomienda el tier 4,5 bpw (KLD 0,0703) para tareas sensibles a la precisión.
- La model card advierte explícitamente del riesgo de aplicaciones que requieran corrección; el tramo de evaluación dañado (32,5 %) se detecta en MMLU, MATH y cumplimiento de instrucciones.
- Compatibilidad con modelos similares: en el tier 4,5 bpw, la base puntúa 80,0 % y Heretic 82,5 %, lo que sugiere un margen de mejora frente a las 2,5 bpw.
- Sesgos conocidos: no documentados en la información proporcionada; al ser una versión estándar (no abliterada), conviene asumir los sesgos del modelo base Gemma 4 12B-it.
- Riesgo de alucinación: elevado por la cuantización agresiva; no hay métricas de alucinación publicadas.
- Idiomas: no especificados; la cobertura multilingüe del modelo base no está detallada en el paquete.
- Licencia: Apache-2.0 según las etiquetas, pero el campo `license_link` apunta a la licencia de Gemma 4; conviene verificar los términos aplicables al uso comercial.
- Restricción de motor: el formato `.basalt` solo funciona con Basalt; no es portable a vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Existencia de un tramo de evaluación degradado (`Uniform 4K`, 32,5 %) sugiere comportamiento irregular en rangos de contexto concretos; las pruebas solo cubrieron 8.192 tokens.
- Hardware no verificado fuera de las RTX 5060 Ti / 5070 Ti y DGX Spark GB10 / RTX 3090 listadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-BASALT
- Archivo de pesos: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-BASALT/blob/fe06105db0f7c0f901c710516d93e97c84e4fd8b/Gemma-4-12B-it-FITQ2-2.5bpw-BASALT.basalt
- Modelo base (Google): https://huggingface.co/google/gemma-4-12B-it
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Colección FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Variante 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
