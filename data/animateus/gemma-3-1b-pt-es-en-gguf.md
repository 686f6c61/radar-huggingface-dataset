# Animateus/gemma-3-1b-pt-es-en-GGUF

## Resumen

Animateus/gemma-3-1b-pt-es-en-GGUF es una cuantizacion GGUF del checkpoint base google/gemma-3-1b-pt de Google, publicada por el usuario Animateus. No es una version oficial de Google: se trata de una derivacion comunitaria en la que se ha recortado el vocabulario del modelo (de 262.144 tokens a 97.404) para conservar unicamente los tokens relevantes en espanol e ingles estadounidense, y se ha cuantizado en Q6_K y Q5_K_M con matriz de importancia (imatrix) para su uso con llama.cpp.

El modelo resuelve un problema muy concreto: reducir el peso en disco y en memoria de un modelo de 1.000 millones de parametros para inferencia en dispositivo (on-device), manteniendo practicamente intacto el rendimiento en espanol e ingles. El recorte afecta a la tabla de embeddings de entrada, que representa aproximadamente un tercio de los parametros totales, por lo que el archivo Q6_K pasa de 1,01 GB a 0,81 GB.

Es relevante porque demuestra una tecnica de optimizacion de vocabulario aplicada a un modelo abierto de Google con licencia Gemma, orientada a aplicaciones de autocompletado de texto en tiempo real (el autor lo desarrollo para TypeSeer). El checkpoint es base, no ajustado por instrucciones, por lo que debe usarse con texto plano para continuacion, no con plantillas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, checkpoint base) |
| Parametros totales | 810.105.472 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | espanol e ingles estadounidense (vocabulario recortado para estos idiomas); otros idiomas funcionan con peor rendimiento |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-3-1b-pt, un transformer decoder-only de la familia Gemma 3 de Google con aproximadamente 810 millones de parametros. El checkpoint original fue entrenado por Google; esta derivacion no modifica las capas ni los pesos, solo la tabla de embeddings de entrada y el tokenizador asociado.

El proceso de derivacion fue: conversion a bf16 con convert_hf_to_gguf.py de llama.cpp (build b11115), recorte del vocabulario a 97.404 tokens y cuantizacion a Q6_K y Q5_K_M usando una matriz de importancia. El criterio de recorte conserva todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de token_embd y las entradas del tokenizador (y merges donde aplique), renumerando los ids y remapeando los ids de tokens especiales. Las mediciones del autor muestran que en espanol se conserva el 100 % de la segmentacion en tokens y el 94,4 % de las sugerencias identicas respecto al modelo completo; en ingles, el 97,6 % y el 76,7 %. En polaco (idioma no contemplado) la segmentacion cae al 0 % y las sugerencias identicas al 11,3 %, lo que confirma que el recorte degrada idiomas fuera del objetivo.

## Capacidades

- Generacion y continuacion de texto en espanol e ingles (modelo base, sin ajuste por instrucciones).
- Autocompletado y sugerencia de texto en tiempo real, caso de uso principal para el que fue optimizado.
- Razonamiento y generacion de codigo basicos, heredados del modelo base Gemma 3 de 1B.
- Capacidades multilingues limitadas: otros idiomas se procesan mediante tokens mas cortos o bytes, con degradacion notable.
- No incluye modo de pensamiento (thinking), vision ni audio, al ser un checkpoint base de texto.
- No se documenta soporte de tool calling ni de agentes en la model card.

## Casos de uso

- Autocompletado en editores de texto y teclados moviles: el modelo esta disenado para sugerir continuaciones de texto en espanol e ingles con un consumo de memoria bajo (257 MB de pico con Q6_K en la prueba de 120 pulsaciones), ideal para ejecucion en dispositivo.
- Aplicaciones de escritura asistida sin conexion: al pesar 0,81 GB (Q6_K) o 0,65 GB (Q5_K_M), cabe en portatiles y moviles y puede ejecutarse con llama.cpp sin GPU dedicada.
- Prototipado de pipelines de generacion de texto: sirve como modelo base ligero para experimentar con tecnicas de continuacion, tokenizacion o cuantizacion antes de escalar a modelos mayores.
- Sistemas embebidos o dispositivos con RAM limitada: la reduccion del vocabulario y la cuantizacion permiten desplegar generacion de texto en entornos donde un modelo de 1 GB no cabria.
- Investigacion sobre recorte de vocabulario y cuantizacion: el repositorio incluye mediciones detalladas que permiten reproducir y evaluar el impacto del recorte en distintos idiomas.
- Generacion de texto en castellano para tareas de baja latencia: con 1,0 s para 120 pulsaciones en CPU (Q6_K), es adecuado para aplicaciones interactivas que requieran respuesta casi inmediata.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones propias de TypeSeer sobre continuacion de texto, comparando el modelo recortado con el modelo completo Animateus/gemma-3-1b-pt-GGUF:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| es | si | 100,0 % | 94,4 % | 1,75 → 1,79 | 45,5 % → 45,4 % |
| en | si | 97,6 % | 76,7 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 11,3 % | 1,27 → 0,22 | 35,9 % → 8,9 % |

Para Q5_K_M, respecto al mismo modelo completo:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| es | si | 100,0 % | 67,0 % | 1,75 → 1,77 | 45,5 % → 44,7 % |
| en | si | 97,6 % | 59,5 % | 2,26 → 2,26 | 55,3 % → 54,8 % |
| pl | no | 0,0 % | 11,3 % | 1,27 → 0,22 | 35,9 % → 9,5 % |

Medicion de rendimiento en 120 pulsaciones: con Q6_K, 1,3 s totales, 0,6 s de CPU y 335 MB de pico para el modelo completo; 1,0 s, 0,3 s de CPU y 257 MB de pico para el recortado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,81 GB para Q6_K y 0,65 GB para Q5_K_M en pesos; el pico medido en CPU fue de 257 MB para Q6_K en la prueba de continuacion.
- GPU recomendadas: no se especifican; al ser un modelo de ~0,8 GB, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, integradas con memoria compartida) e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; los tags del repo incluyen endpoints_compatible.
- Latencia y throughput estimados: 1,0 s para 120 pulsaciones en CPU con Q6_K (0,3 s de CPU); no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-es-en-GGUF (este) | 810 M | no disponible | Continuacion es/en: 94,4 % / 76,7 % misma sugerencia (Q6_K) | Gemma Terms of Use | Hugging Face (GGUF) |
| Animateus/gemma-3-1b-pt-GGUF | 810 M | no disponible | Referencia completa; 1,01 GB en Q6_K | Gemma Terms of Use | Hugging Face (GGUF) |
| google/gemma-3-1b-pt | 810 M | no disponible | Checkpoint base oficial | Gemma Terms of Use | Hugging Face (safetensors) |

El modelo recortado ocupa un 20 % menos que el GGUF completo de Animateus (0,81 GB frente a 1,01 GB en Q6_K) con una perdida minima en espanol e ingles, pero con degradacion severa en idiomas no contemplados. Frente al checkpoint oficial google/gemma-3-1b-pt, este repo ofrece formatos GGUF listos para llama.cpp, aunque el oficial es la referencia para fine-tuning y conversiones propias.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con plantillas de chat ni instrucciones formateadas; hay que alimentarlo con texto plano para continuacion.
- El recorte de vocabulario degrada gravemente idiomas distintos del espanol y el ingles estadounidense (en polaco, la segmentacion en tokens cae al 0 % y la primera palabra correcta del 35,9 % al 8,9 %).
- La cuantizacion Q5_K_M reduce la coincidencia de sugerencias en espanol del 94,4 % al 67,0 % y en ingles del 76,7 % al 59,5 % frente al modelo completo.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- Uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con restricciones de uso en la seccion 3.2.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni longitud de contexto en la informacion proporcionada.
- El modelo tiene 141 descargas y 0 likes, por lo que su validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-es-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
