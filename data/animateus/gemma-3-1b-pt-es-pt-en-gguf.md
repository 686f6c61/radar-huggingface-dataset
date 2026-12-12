# Animateus/gemma-3-1b-pt-es-pt-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-es-pt-en-GGUF` es una conversion a formato GGUF del checkpoint base `google/gemma-3-1b-pt`, publicada por el usuario Animateus y pensada para inferencia en dispositivo con llama.cpp. No es una version oficial de Google: se trata de un derivado con la tabla de embeddings y el vocabulario recortados a los tokens que aparecen en textos en espanol, portugues e ingles americano, con el objetivo de reducir el tamano del archivo y el consumo de memoria en el dispositivo.

El modelo conserva la arquitectura y los pesos originales de Gemma 3 (1B), pero sustituye el vocabulario de 262.144 tokens por uno de 103.120. El resultado es un unico archivo Q6_K de 0,81 GB (frente a 1,01 GB de la version sin recortar), con un uso de memoria pico de 263 MB en lugar de 336 MB durante una prueba de continuacion de texto de 120 pulsaciones. Esta pensado para el motor TypeSeer, que genera sugerencias de texto en local.

Su relevancia practica es acotada: es un checkpoint base (no ajustado a instrucciones), con licencia Gemma y con un vocabulario optimizado solo para tres idiomas. Sirve como ejemplo de tecnica de recorte de vocabulario para despliegue en dispositivo, pero no es un modelo generalista de proposito multiple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), segun el modelo base google/gemma-3-1b-pt |
| Parametros totales | 816.690.304 (dato de safetensors del modelo base); tras el recorte de vocabulario, no disponible con exactitud |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, con la misma importance matrix que Animateus/gemma-3-1b-pt-GGUF) |
| Idiomas soportados | Vocabulario optimizado para espanol, portugues e ingles americano; otros idiomas funcionan con peor calidad (polaco: 8,5 % de acierto en primera palabra frente a 35,9 % del modelo completo) |
| Licencia | Gemma Terms of Use (incluye Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (un unico archivo `gemma-3-1b-pt-es-pt-en.Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3. No se ha realizado ningun entrenamiento adicional: los pesos de las capas son identicos a los del modelo original. El proceso aplicado fue: conversion a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte del vocabulario y cuantizacion a Q6_K con la misma importance matrix que la version sin recortar.

El recorte del vocabulario es la innovacion principal. Se conservaron 103.120 de los 262.144 tokens originales: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos con el tokenizer, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron las filas correspondientes de `token_embd`, las entradas y merges del tokenizer, y se renumeraron los ids de token, incluidos los ids de tokens especiales. Aproximadamente un tercio de los parametros del modelo original corresponde a la tabla de embeddings, de ahi la reduccion de tamano.

## Capacidades

- Generacion de texto por continuacion: es un checkpoint base, por lo que debe usarse con texto crudo, no con formato de chat ni instrucciones.
- Prediccion de siguiente token optimizada para espanol, portugues e ingles americano (100 %, 100 % y 97,6 % de coincidencia de tokenizacion con el modelo completo, respectivamente).
- Sugerencia de texto en local para interfaces de escritura (caso de uso original: TypeSeer).
- Soporte de otros idiomas con calidad degradada: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes.
- No dispone de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento; la informacion proporcionada no menciona ninguna de estas capacidades.
- No es un modelo ajustado a instrucciones ni con RLHF/DPO.

## Casos de uso

- Sugerencias de texto en dispositivo: integrado en un editor o teclado para predecir la continuacion mientras el usuario escribe, con consumo pico de 263 MB y 1,4 s para 120 pulsaciones (0,4 s de CPU) en la prueba del autor.
- Autocompletado en aplicaciones moviles o de escritorio: el archivo de 0,81 GB y el bajo uso de memoria permiten ejecutarlo en local sin GPU dedicada.
- Procesamiento de texto en espanol y portugues en entornos con recursos limitados: al conservar el 100 % de la tokenizacion en ambos idiomas, la calidad de continuacion se mantiene practicamente igual a la del modelo completo (96,0 % y 96,4 % de sugerencias identicas).
- Prototipado de pipelines de generacion de texto con llama.cpp: sirve para validar integraciones antes de pasar a un modelo mayor o a un checkpoint ajustado a instrucciones.
- Filtrado o clasificacion ligera por continuacion de texto: util en tareas donde se compara la probabilidad de distintas continuaciones candidatas.
- Despliegue en entornos sin conexion: al ser un unico archivo GGUF y ejecutarse con llama.cpp, puede distribuirse en aplicaciones de escritorio que funcionan offline.
- Educacion e investigacion sobre tecnicas de recorte de vocabulario: el modelo documenta de forma medible el impacto del recorte por idioma, lo que lo hace util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye mediciones propias de calidad de tokenizacion y de continuacion de texto comparando con `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| es | si | 100,0 % | 96,0 % | 1,75 → 1,76 | 45,5 % → 45,3 % |
| pt | si | 100,0 % | 96,4 % | 1,47 → 1,47 | 37,5 % → 37,5 % |
| en | si | 97,6 % | 76,8 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 11,5 % | 1,27 → 0,22 | 35,9 % → 8,5 % |

Rendimiento medido por el autor en una prueba de 120 pulsaciones: modelo completo 1,9 s, 0,6 s de CPU y 336 MB de pico; modelo recortado 1,4 s, 0,4 s de CPU y 263 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo Q6_K ocupa 0,81 GB y el pico de memoria medido por el autor es de 263 MB en CPU.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta disenado para ejecucion en CPU mediante llama.cpp.
- Cabe en GPU de consumo: si, por tamano (0,81 GB), aunque no se han publicado mediciones en GPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-3-1b-pt-es-pt-en-GGUF:Q6_K`); otros motores no estan documentados.
- Latencia y throughput: 1,4 s para 120 pulsaciones con 0,4 s de CPU en la prueba del autor; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-es-pt-en-GGUF | 816.690.304 (base); recortado, no disponible con exactitud | no disponible | Q6_K, 0,81 GB | Gemma | Vocabulario de 103.120 tokens, optimizado para es/pt/en |
| Animateus/gemma-3-1b-pt-GGUF | 816.690.304 (base) | no disponible | GGUF (incluye Q6_K), 1,01 GB | Gemma | Mismo modelo sin recorte de vocabulario; referencia de comparacion del autor |
| google/gemma-3-1b-pt | 816.690.304 | no disponible | safetensors (bf16) | Gemma | Checkpoint base original de Google |

## Limitaciones y advertencias

- Es un checkpoint base: no responde bien a instrucciones ni a formato de chat; hay que usarlo con texto crudo para continuacion.
- El recorte de vocabulario degrada la calidad en idiomas no contemplados: en polaco la primera palabra correcta cae del 35,9 % al 8,5 % y los caracteres ahorrados de 1,27 a 0,22.
- Incluso en ingles, la coincidencia de sugerencias con el modelo completo es del 76,8 %, inferior a la de espanol y portugues.
- La renumeracion de ids de token y el remapeo de tokens especiales pueden romper integraciones que asuman el vocabulario original de Gemma 3.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; al ser un modelo base de 1B, la fiabilidad factologica es limitada.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las restricciones de la seccion 3.2 y a la Gemma Prohibited Use Policy.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- No hay datos publicados sobre longitud de contexto, rendimiento en GPU ni evaluaciones estandar de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-es-pt-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
