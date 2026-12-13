# Animateus/gemma-4-E4B-vi-GGUF

## Resumen

`Animateus/gemma-4-E4B-vi-GGUF` es una distribucion cuantizada y recortada del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus para su uso en inferencia local con llama.cpp. Se trata de un modelo de generacion de texto de aproximadamente 4.375 millones de parametros totales, convertido a formato GGUF y cuantizado en Q6_K con matriz de importancia (imatrix), con un peso final de 3,62 GB.

La particularidad de esta variante es que su vocabulario ha sido reducido de 262.144 tokens a 26.062, conservando unicamente los tokens relevantes para vietnamita (y los necesarios para construir el resto mediante tokens mas cortos o bytes). El objetivo declarado es el motor de sugerencias de texto en dispositivo de TypeSeer. Al recortar las tablas de embeddings, que concentran buena parte de los parametros del modelo, el fichero pasa de 6,22 GB (version completa de Animateus) a 3,62 GB.

Es relevante ahora porque demuestra una tecnica practica de compresion selectiva por idioma sobre modelos grandes, manteniendo intactas las capas y los pesos del transformer. No es una version oficial de Google: es un derivado de terceros, distribuido bajo Apache 2.0 pero sujeto adicionalmente a las condiciones de uso de la familia Gemma. Es un checkpoint base, no ajustado a instrucciones, por lo que debe usarse con texto plano para continuacion, no con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4), no se detalla en la informacion disponible |
| Parametros totales | 4.375.345.706 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (imatrix); unica variante publicada |
| Idiomas soportados | Vietnamita (objetivo del recorte); otros idiomas funcionan con peor prediccion |
| Licencia | Apache 2.0, con restricciones adicionales de Gemma Terms, Prohibited Use Policy e Intended Use Statement |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 26.062 tokens (recortado desde 262.144) |
| Tamano del fichero | 3,62 GB (Q6_K) |
| Modelo base | google/gemma-4-E4B |
| Encoders incluidos | Solo texto; sin encoder de audio ni de vision |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint `google/gemma-4-E4B`. La informacion disponible no detalla el tipo exacto de transformer, el numero de capas ni la composicion del dataset de entrenamiento original, por lo que esos datos se marcan como no disponibles. Lo que si se documenta es que el modelo base dispone de un vocabulario de 262.144 tokens y que una gran parte de sus parametros reside en tablas con una fila por token (`token_embd` y `per_layer_token_embd`), lo que hace especialmente rentable el recorte de vocabulario.

El proceso de creacion fue el siguiente: conversion del checkpoint original a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte del vocabulario con scripts propios de TypeSeer y cuantizacion final a Q6_K con la misma imatrix que la version completa de Animateus. El recorte conserva todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens que el tokenizer necesita para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de las tablas de embeddings y las entradas correspondientes del tokenizer (y merges cuando aplica); los ids de token se renumeran y los ids de tokens especiales se remapean. Las capas y los pesos del transformer no se modifican.

No se menciona en la informacion disponible ningun proceso de RLHF, DPO ni ajuste por instrucciones: se trata explicitamente de un checkpoint base.

## Capacidades

- Generacion de texto por continuacion de texto plano (modelo base, no instruido).
- Sugerencia de texto en dispositivo: el caso de uso declarado es el motor de TypeSeer.
- Prediccion de vietnamita con calidad practicamente identica a la version completa (88,4% de sugerencias identicas en las pruebas del autor).
- Manejo de otros idiomas mediante tokens cortos o bytes, con degradacion notable de la prediccion (45,1% de sugerencias identicas en ingles).
- Inferencia local con llama.cpp, incluida ejecucion en CPU.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa: es un modelo base sin ajuste instructivo.
- No incluye vision ni audio: los encoders correspondientes se han excluido del fichero.

## Casos de uso

- Autocompletado y sugerencias de texto en aplicaciones moviles o de escritorio: el modelo esta disenado para continuar texto en vietnamita con bajo consumo de memoria (378 MB de pico en la prueba del autor) y tiempos de CPU de 0,5 s por 120 pulsaciones, lo que lo hace viable en dispositivo.
- Teclados predictivos y correctores para vietnamita: el vocabulario recortado mantiene el 100% de los tokens del test en vietnamita, de modo que la tokenizacion coincide exactamente con la version completa.
- Generacion de texto offline en entornos sin GPU: la cuantizacion Q6_K y el tamano de 3,62 GB permiten ejecucion en CPU con llama.cpp sin conexion a servicios externos.
- Prototipado rapido de continuacion de texto en llama.cpp: la instruccion `llama-cli -hf` permite probar el modelo en pocos comandos, util para experimentar con tecnicas de recorte de vocabulario.
- Investigacion sobre compresion de vocabularios por idioma: sirve como referencia reproducible de como el recorte de embeddings afecta a la calidad por idioma, con metricas publicadas de tokens identicos, sugerencias identicas y caracteres ahorrados.
- Aplicaciones de escritura asistida en vietnamita con requisitos estrictos de privacidad: al ejecutarse localmente, el texto del usuario no sale del dispositivo.
- Evaluacion comparativa de cuantizaciones: permite contrastar el rendimiento del Q6_K recortado frente a la version completa de 6,22 GB en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones propias de la prueba de continuacion de texto de TypeSeer (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| vi | si | 100,0% | 88,4% | 1,91 → 1,92 | 60,6% → 60,4% |
| en | no | 19,3% | 45,1% | 2,36 → 2,23 | 56,6% → 52,0% |

Mediciones de rendimiento con 120 pulsaciones:

| Version | Tiempo total | Tiempo de CPU | Pico de memoria |
|---|---|---|---|
| Completa (6,22 GB) | 3,4 s | 1,0 s | 535 MB |
| Recortada (3,62 GB) | 3,4 s | 0,5 s | 378 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 3,62 GB; con overhead de contexto y cache KV, se recomienda al menos 5-6 GB de VRAM para ejecucion integra en GPU.
- Ejecucion en CPU: viable; el autor reporta 378 MB de pico de memoria en su prueba de continuacion, lo que sugiere que el modelo puede ejecutarse en equipos modestos con llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para carga completa; en GPUs con menos memoria puede hacerse offload parcial de capas a CPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, koboldcpp). No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: 0,5 s de CPU por 120 pulsaciones en la prueba del autor; no se publican tokens por segundo ni latencia de generacion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-vi-GGUF | 4.375 M (vocabulario recortado) | no disponible | GGUF Q6_K | Apache 2.0 + restricciones Gemma | Version recortada para vietnamita, 3,62 GB |
| Animateus/gemma-4-E4B-GGUF | 4.375 M (vocabulario completo) | no disponible | GGUF | Apache 2.0 + restricciones Gemma | Version completa, 6,22 GB, mejor en otros idiomas |
| google/gemma-4-E4B | 4.375 M | no disponible | safetensors (bf16) | Apache 2.0 + restricciones Gemma | Checkpoint original de Google, base para ambos derivados |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no debe usarse con formato de chat ni como asistente conversacional; responde mejor a continuacion de texto plano.
- Degradacion severa en idiomas distintos del vietnamita: en ingles solo el 19,3% de las lineas se tokenizan igual y la tasa de sugerencias identicas cae al 45,1%, con perdida de caracteres ahorrados y de precision en la primera palabra.
- Riesgo de alucinacion: como todo modelo de lenguaje base, puede generar continuaciones plausibles pero incorrectas; no se han publicado evaluaciones de factualidad.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el entrenamiento original de Gemma puede arrastrar sesgos de los datos web utilizados.
- Longitud de contexto no documentada: se desconoce la ventana maxima efectiva de esta variante.
- Restricciones de licencia: aunque el repositorio se distribuye bajo Apache 2.0, las Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement de Google siguen aplicandose a los pesos; es necesario revisarlas antes de un uso comercial.
- No es una release oficial de Google: "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- Sin soporte de vision ni audio: los encoders fueron excluidos en la conversion.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa del recorte.
- El recorte del vocabulario y la renumeracion de ids pueden romper compatibilidad con herramientas que asuman el vocabulario original de Gemma 4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-vi-GGUF
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
