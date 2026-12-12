# Animateus/gemma-4-E2B-fr-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-fr-en-GGUF` es una cuantizacion GGUF Q6_K del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y orientada a la inferencia local con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion con una modificacion estructural relevante: el vocabulario original de 262.144 tokens se ha recortado a 88.756, conservando unicamente los tokens necesarios para frances e ingles estadounidense.

El modelo resuelve un problema muy concreto: el checkpoint original ocupa 3,85 GB en GGUF porque aproximadamente la mitad de sus parametros son tablas de embeddings con una fila por token. Al eliminar las filas no utilizadas para dos idiomas, el fichero baja a 2,34 GB, lo que reduce el uso de CPU y memoria en dispositivos de gama baja. El autor lo ha desarrollado para TypeSeer, un sistema de sugerencias de texto en dispositivo.

La relevancia de esta ficha es acotada pero clara: demuestra una tecnica de poda de vocabulario reproducible y medible, con un coste documentado en idiomas no cubiertos. Es un modelo base (no instruction-tuned), sin codificador de vision ni audio, pensado para continuacion de texto con prompts en crudo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), segun modelo base |
| Parametros totales | 2.827.569.699 (2,83 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, fichero unico) |
| Idiomas soportados | Frances e ingles estadounidense (vocabulario optimizado); otros idiomas funcionan con peor rendimiento |
| Licencia | Apache 2.0, con terminos adicionales de Gemma |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 2,34 GB |
| SHA-256 | `fa4c54a1bdf17889affe04757ced100f143f77fb07a4c2bf3392bd74489b3e1b` |
| Vocabulario | 88.756 tokens (frente a 262.144 del original) |
| Modelo base | `google/gemma-4-E2B` |
| Version de llama.cpp usada | build b11115 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del checkpoint `google/gemma-4-E2B`, un transformer decoder-only de 2,83 mil millones de parametros. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo es un checkpoint base, no ajustado para instrucciones.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la poda del vocabulario. El autor identifico que aproximadamente la mitad de los parametros del modelo son tablas de embeddings (`token_embd` y `per_layer_token_embd`) con una fila por token. Conservo 88.756 tokens aplicando tres criterios: todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que los merges del tokenizer construyan esas palabras, y todos los tokens de control, byte y ASCII imprimible. Elimino el resto de filas junto con las entradas y merges correspondientes del tokenizer, renumerando los ids y remapeando los ids de tokens especiales.

El flujo de conversion fue: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorte del vocabulario con scripts propios de TypeSeer, y cuantizacion a Q6_K usando la misma importance matrix que la version completa de Animateus. Las capas y los pesos distintos de los embeddings no se modificaron. Los codificadores de vision y audio no estan incluidos.

## Capacidades

- Generacion de texto y continuacion de texto en crudo, orientada a autocompletado y sugerencias de escritura.
- Optimizado para frances e ingles estadounidense a nivel de tokenizacion y prediccion.
- Capacidad residual multilingue: palabras fuera del vocabulario se representan con tokens mas cortos o bytes, con degradacion notable del rendimiento.
- No soporta tool calling ni function calling de forma nativa (es un checkpoint base sin ajuste de instrucciones).
- No soporta razonamiento multi-paso guiado por instrucciones ni modo thinking.
- Sin capacidades de vision ni audio en este fichero GGUF.
- Inferencia en CPU viable gracias al tamano reducido y a la cuantizacion Q6_K.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado de teclado): es el caso de uso original. El modelo predice continuaciones a partir de texto en crudo con latencia baja medida en CPU (2,0 s para 120 pulsaciones, 0,5 s de CPU, 257 MB de pico de memoria).
- Autocompletado en editores para frances e ingles: con un 95,1% y un 72,1% de sugerencias identicas respecto al modelo completo, respectivamente, es adecuado para completar frases en esas dos lenguas en entornos sin GPU.
- Prototipado de aplicaciones de escritura offline: al caber en 2,34 GB y ejecutarse con llama.cpp, se puede desplegar en portatiles, Raspberry Pi de gama alta o moviles con suficiente RAM.
- Generacion de texto de relleno o borradores en frances e ingles: util para generar variaciones de texto en herramientas de redaccion asistida donde no se requiere instruction-following.
- Investigacion sobre poda de vocabulario: sirve como referencia reproducible para medir el impacto del recorte de embeddings en calidad por idioma, con metricas publicadas (tokens identicos, sugerencias identicas, caracteres ahorrados).
- Pruebas de regresion de pipelines llama.cpp: util para validar integraciones de llama.cpp con modelos Gemma 4 de vocabulario reducido antes de pasar al checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones propias de su test de continuacion de texto (longitud media, temperatura 0) comparando el modelo completo con el recortado:

| Idioma | Recortado para | Tokens identicos | Sugerencia identica | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Frances | si | 100,0% | 95,1% | 1,95 → 1,96 | 48,2% → 48,2% |
| Ingles | si | 97,6% | 72,1% | 2,36 → 2,37 | 56,0% → 55,8% |
| Polaco | no | 0,0% | 14,3% | 1,75 → 0,36 | 40,4% → 14,1% |

Mediciones de rendimiento (120 pulsaciones): version completa 2,3 s totales, 0,9 s de CPU, 373 MB de pico; version recortada 2,0 s totales, 0,5 s de CPU, 257 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5-3 GB considerando el fichero de 2,34 GB y el overhead de llama.cpp.
- Cabe en GPUs de consumo con 4 GB o mas de VRAM, aunque el caso de uso declarado es CPU.
- En CPU: funciona en equipos con 4 GB de RAM libre; el autor reporta 257 MB de pico en su test, pero ese dato corresponde a su escenario concreto y no al modelo cargado completo.
- GPUs recomendadas: no se especifican; cualquier GPU con 4 GB o mas puede alojar el fichero.
- Opciones de despliegue: llama.cpp (probado con build b11115), y por compatibilidad de formato, cualquier frontend que consuma GGUF (por ejemplo, Ollama, si acepta el fichero). No se mencionan vLLM ni TGI.
- Latencia y throughput: el autor reporta 2,0 s para 120 pulsaciones en su test, sin detallar la maquina de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E2B-fr-en-GGUF` | 2,83 mil millones | no disponible | 88.756 | Apache 2.0 + terminos Gemma | GGUF Q6_K, 2,34 GB |
| `Animateus/gemma-4-E2B-GGUF` | 2,83 mil millones | no disponible | 262.144 | Apache 2.0 + terminos Gemma | GGUF, 3,85 GB |
| `google/gemma-4-E2B` | 2,83 mil millones | no disponible | 262.144 | Apache 2.0 + terminos Gemma | safetensors |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. La diferencia principal frente a las dos alternativas de la misma familia es el tamano del fichero y el vocabulario, con el coste documentado en idiomas no cubiertos.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no responde a instrucciones en formato chat; hay que alimentarlo con texto en crudo para continuacion.
- El recorte de vocabulario degrada severamente idiomas no cubiertos. En polaco, la tasa de sugerencias identicas cae al 14,3% y la primera palabra correcta del 40,4% al 14,1%.
- Incluso en ingles, la tasa de sugerencias identicas es del 72,1%, lo que implica diferencias notables respecto al modelo completo en algunas continuaciones.
- Sin codificadores de vision ni audio: no admite entradas multimodales.
- Riesgo de alucinacion inherente a un modelo base de 2,83 mil millones de parametros; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la model card; al derivar de un checkpoint de Google, hereda los sesgos del dataset original, no analizados aqui.
- Restricciones de licencia: aunque el tag es Apache 2.0, Google aplica los Gemma Terms of Use, la Gemma Prohibited Use Policy y la Gemma Intended Use Statement, que siguen vigentes sobre estos pesos. Es necesario revisarlos antes de uso comercial.
- El modelo no es una publicacion oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni patrocinado por Google.
- Longitud de contexto no documentada en la model card; conviene verificar la del checkpoint base antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-fr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version completa GGUF del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
