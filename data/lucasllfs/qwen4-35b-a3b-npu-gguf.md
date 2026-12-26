# Lucasllfs/Qwen4-35B-A3B-NPU-GGUF

## Resumen

Qwen4-35B-A3B-NPU-GGUF es una recuantización GGUF del modelo Qwen/Qwen4-35B-A3B publicada por el usuario Lucasllfs, diseñada específicamente para ejecutarse en la NPU Hexagon (HTP) de portátiles con Snapdragon X Elite y X2 Elite a través de GenieX, un runtime derivado de llama.cpp. El problema que resuelve es la incompatibilidad entre las cuantizaciones habituales de los GGUF de Qwen (tipos IQ1/IQ2/IQ3/IQ4_XS) y el hardware Hexagon, que rechaza esos tipos o los ejecuta entre 2 y 3 veces más lentos.

La propuesta es un shard principal de 14,47 GB con todos los tensores excepto la tabla n-gram y un segundo shard de 11,52 GB que contiene la tabla n-gram de embeddings por capa (formato IQ4_NL), idéntica byte a byte a la de unsloth/Qwen4-35B-A3B-GGUF. Gracias a un parche de lectura perezosa de la tabla, el uso de RAM se reduce a unos 15,7 GB. Los metadatos del Hub reportan 56.376.690.560 parámetros totales y un tamaño de repositorio de 26,0 GB. El modelo está etiquetado como MoE, base de Qwen4-35B-A3B, con licencia Apache 2.0 e idiomas inglés y portugués.

Su relevancia actual es haber demostrado en pruebas emparejadas contra el Q8_0 original que la recuantización no introduce pérdidas estadísticamente significativas en tool calling (BFCL), seguimiento de instrucciones (IFEval, IFBench) y código (MBPP+), mientras alcanza 30,7 tok/s de decodificación en un Snapdragon X2 Elite a 16K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas adicionales tipo SSM y capa MTP (según descripción de los tensores del shard), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 3B aprox. (según la nomenclatura A3B del modelo base; no disponible como dato verificado en la ficha) |
| Longitud de contexto | 16K documentado en las mediciones de velocidad; no se especifica el máximo arquitectónico |
| Tipos de cuantizacion | Q2_K, Q3_K, Q4_K, IQ4_NL (sin IQ1/IQ2/IQ3/IQ4_XS); tabla n-gram en IQ4_NL |
| Idiomas soportados | en, pt |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos shards (14,47 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento del modelo base. Se sabe que Qwen4-35B-A3B es un modelo de mezcla de expertos sobre el que el autor ha realizado una recuantización selectiva de tipos: los tensores grandes usan Q2_K, Q3_K, Q4_K o IQ4_NL, que la NPU Hexagon ejecuta de forma nativa. El shard 1 contiene expertos, núcleo de atención/SSM, cabeza de salida, embeddings y la capa MTP; el shard 2 contiene la tabla `per_layer_token_embd.weight` en IQ4_NL, tomada sin modificaciones de unsloth/Qwen4-35B-A3B-GGUF (revisión 3260a77d6f04ad2a5b227b1915b6a1d148140fad).

La innovación técnica destacable no está en el entrenamiento, sino en el runtime: el autor proporciona un parche de llama.cpp con lectura perezosa de la tabla n-gram desde disco, variables de entorno para ajustar batch y ubatch, una corrección de sincronización host/DSP y una convolución n-gram más rápida. Con este parche el conjunto de trabajo baja a unos 15,7 GB de RAM. El funcionamiento sobre GenieX sin parchear está sin probar.

## Capacidades

- Generación de texto conversacional en inglés y portugués.
- Tool calling y function calling, medido con BFCL v4 (simple_python, multiple, parallel, parallel_multiple, irrelevance, live_simple, live_multiple, multi_turn_base) con tasa de parseo del 100% y sin JSON inválido en argumentos.
- Razonamiento multi-paso en modo thinking (todas las evaluaciones se ejecutaron con etiquetas think).
- Uso como agente de codificación: se reporta su integración en el agente pi con unos 29 tok/s de decodificación.
- Generación de código y matemáticas básicas de programación (MBPP+).
- Seguimiento de instrucciones estrictas (IFEval) y de formato libre (IFBench).
- Capa MTP (multi-token prediction) presente en los tensores del shard, según la documentación del autor.

## Casos de uso

- Asistentes de programación locales en portátiles Snapdragon: el modelo corre en la NPU con ~15,7 GB de RAM y soporta tool calling con parseo del 100%, lo que permite integrarlo en agentes tipo pi sin GPU dedicada.
- Atención al cliente multilingüe inglés-portugués: conversaciones multi-turno de hasta 16K de contexto con decodificación a 30,7 tok/s en X2 Elite, suficiente para respuestas interactivas.
- Automatización de llamadas a funciones en aplicaciones de escritorio: BFCL simple_python con 92,8% de precisión AST y multiple con 92,5% lo hacen adecuado para despachar herramientas locales desde un asistente residente.
- Generación y corrección de código en IDE local: MBPP+ pass@1 de 70,4%, equivalente al Q8_0 original, sin coste de API ni conexión.
- Agentes de múltiples pasos en entornos con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, es apto para flujos con datos sensibles que no pueden salir a la nube.
- Evaluación comparativa de cuantizaciones en entornos de investigación: el repositorio incluye resultados emparejados con intervalos de confianza al 95% y scripts reproducibles, útil como referencia metodológica.
- Inferencia en equipos sin GPU: alternativa a CUDA con ~638 tok/s de prefill en prompts de unos 3K tokens en X2 Elite.

## Benchmarks y rendimiento

Comparativa emparejada del autor contra el Q8_0 original de unsloth (A100 80 GB, llama.cpp CUDA, modo thinking, mismas semillas):

| Tarea (metrica) | n | Original Q8_0 | 13.5G-nucleo | Delta [IC 95%] |
|---|---:|---:|---:|---|
| BFCL simple_python (AST acc) | 400 | 92,5 | 92,8 | +0,2 [-2,2, +2,8] |
| BFCL multiple (AST acc) | 200 | 91,5 | 92,5 | +1,0 [-2,5, +4,5] |
| BFCL parallel (AST acc) | 200 | 90,5 | 89,5 | -1,0 [-5,0, +3,0] |
| BFCL parallel_multiple (AST acc) | 200 | 84,0 | 85,0 | +1,0 [-2,5, +4,5] |
| BFCL irrelevance (relevance acc) | 240 | 70,4 | 75,0 | +4,6 [+0,0, +9,2] |
| BFCL live_simple (AST acc) | 258 | 82,2 | 82,9 | +0,8 [-3,5, +5,0] |
| BFCL live_multiple (AST acc) | 1053 | 74,5 | 74,4 | -0,1 [-2,0, +1,8] |
| BFCL multi_turn_base (state+response acc) | 199 | 70,5 | 68,8 | -1,5 [-7,0, +4,0] |
| BFCL non-live + irrelevance (estratificado) | 1240 | 86,4 | 87,5 | +1,1 [-0,4, +2,7] |
| IFEval (prompt strict) | 200 | 81,5 | 81,5 | +0,0 [-5,5, +5,5] |
| IFBench (prompt loose) | 80 | 41,2 | 43,8 | +2,5 [-6,2, +11,2] |
| MBPP+ (plus pass@1) | 378 | 70,4 | 70,4 | +0,0 [-3,4, +3,7] |

Rendimiento en hardware NPU (solo NPU con GenieX y llama.dll parcheado):

| Dispositivo | Decode | Prefill | RAM |
|---|---:|---:|---:|
| Snapdragon X2 Elite (16K, ubatch 1536/batch 6144) | 30,7 tok/s | 638 tok/s (~3K tokens) | ~15,7 GB |
| Snapdragon X2 Elite en agente pi | ~29 tok/s | ~180 tok/s | no registrada |
| Snapdragon X Elite 1ª gen | no medido | no medido | ~15,7 GB (calculada) |

## Requisitos de hardware

- RAM: entorno a 15,7 GB en el dispositivo con lectura perezosa de la tabla n-gram; el conjunto completo de archivos ocupa 26,0 GB en disco.
- GPU/NPU: diseño específico para Hexagon NPU en Snapdragon X2 Elite (medido) y X Elite de primera generación (no medido). Requiere el runtime GenieX parcheado.
- Inferencia en GPU consumer: no está documentado como objetivo; los tipos Q2_K/Q3_K/Q4_K/IQ4_NL son compatibles con llama.cpp genérico, pero no hay mediciones en RTX.
- Despliegue: dos shards GGUF cargados como modelo dividido en llama.cpp; parches en docs/NPU-RUNTIME.md (lectura perezosa, batch/ubatch por variables de entorno, fix de sincronía host/DSP, n-gram conv acelerada).
- Latencia y throughput: 30,7 tok/s decode y 638 tok/s prefill en X2 Elite a 16K; 14,9-15,1 tok/s y ~338 tok/s en el hermano no publicado 12,5G sobre X Elite 1ª gen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucasllfs/Qwen4-35B-A3B-NPU-GGUF (13.5G-nucleo) | 56.376.690.560 totales | 16K medido | 30,7 tok/s NPU X2 Elite; tie estadístico frente a Q8_0 | apache-2.0 | HF, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (original BF16) | 56.376.690.560 | no disponible en esta ficha | referencia base de calidad | apache-2.0 (según la del fork) | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 56.376.690.560 | no disponible en esta ficha | sirve como fuente de la tabla n-gram | apache-2.0 | Hugging Face |
| Sibling 12.5G-nucleo | no disponible | no disponible | 14,9-15,1 tok/s y ~338 tok/s prefill en X Elite 1ª gen | no disponible | no publicado |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y se creó el 26 de diciembre de 2026, por lo que no existe validación independiente de terceros.
- El modelo base Qwen/Qwen4-35B-A3B no forma parte verificada del espacio estándar público; conviene confirmar su disponibilidad y licencia antes de uso comercial.
- El funcionamiento en GenieX sin parchear está sin probar; los números de rendimiento dependen del llama.dll modificado incluido en el repositorio.
- El modelo base muestra comportamiento sensible a la cuantización en un experimento alternativo del autor (Pups C2, cuantización ternaria QAT de terceros): perdió 30,5 puntos en IFEval y 20 en IFBench frente a la referencia, aunque en BFCL empató. Esa variante está descartada, pero indica que cuantizaciones mal elegidas pueden degradar mucho el seguimiento de instrucciones.
- La tabla n-gram en shard 2 debe descargarse obligatoriamente; cargar solo el shard 1 produce un modelo incompleto.
- Evaluación limitada a inglés y portugués; no hay pruebas de razonamiento matemático avanzado, visión ni audio.
- En la tarea BFCL multi_turn_base, un ítem no se respondió dentro del límite de tiempo (n=199 de 200).
- No se han publicado mediciones en Snapdragon X Elite de primera generación para este archivo exacto ni en GPUs CUDA o ROCm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasllfs/Qwen4-35B-A3B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentación del runtime: docs/NPU-RUNTIME.md (incluido en el repositorio)
- Resultados de experimentos: docs/EXPERIMENTS.md y docs/BENCHMARKS.md (incluidos en el repositorio)
- Resultados completos: results/benchmark-results.md (incluido en el repositorio)
- Versión en portugués: README.pt-BR.md (incluido en el repositorio)
