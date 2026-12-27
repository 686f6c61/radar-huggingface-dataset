# arthurhdr/lite-embed-edge-v1

## Resumen

`lite-embed-edge-v1` es un modelo de embeddings de frases (pipeline `sentence-similarity`) desarrollado por el usuario de Hugging Face `arthurhdr`, orientado a inferencia en el borde (edge) y en entornos sin conexion. Se construye mediante destilacion de conocimiento sobre dos modelos base: `google/embeddinggemma-300m` (referencia de calidad) e `intfloat/multilingual-e5-small`, con el objetivo de comprimir la huella de memoria y la latencia sin sacrificar demasiada calidad semantica.

El artefacto publicado en cuantizacion INT4 ocupa 17,2 MiB y se ejecuta en un contenedor Rust con un limite estricto de 64 MiB de RAM y un pico medido de 34,7 MiB. Soporta embeddings de 128 dimensiones y Matryoshka Representation Learning (MRL) para truncar a 64 dimensiones, con cuantizacion INT4 e INT8. Esta pensado para busqueda semantica, RAG y similitud de frases en portugues de Brasil e ingles.

Su relevancia actual radica en que demuestra que un modelo de embeddings bilingue puede caber en menos de 20 MiB de disco y 35 MiB de RAM manteniendo el 93,82% de retencion compuesta frente a `embeddinggemma-300m`. El autor recomienda ya su sucesor `arthurhdr/lite-embed-edge-v2` (licencia MIT, 19,0 MiB), y mantiene esta version por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings destilado (base: `google/embeddinggemma-300m` e `intfloat/multilingual-e5-small`); exportado a ONNX |
| Parametros totales | no disponible (repo de 0,1 GB; bundle INT4 de 17,2 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 e INT8 (variantes `int4/` e `int8/`) |
| Idiomas soportados | Portugues de Brasil (`pt`) e ingles (`en`) |
| Licencia | `gemma` (terminos de Gemma: https://ai.google.dev/gemma/terms) |
| Formato de pesos | ONNX; variantes INT4 e INT8 |
| Dimensiones del embedding | 128d nativo; MRL a 64d |
| Vocabulario | Unigram de 10.240 tokens (PT-BR/EN/CLI), 0,63 MiB |
| Tamano del bundle | 17,2 MiB (INT4) / 26,2 MiB (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder de frases destilado desde `google/embeddinggemma-300m`, usando `intfloat/multilingual-e5-small` como segundo modelo base. No se dispone de detalle publico sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo menciona "knowledge-distillation" en las etiquetas. La salida se exporta en formato ONNX para ejecucion nativa.

Las innovaciones tecnicas documentadas son tres. Primero, un vocabulario Unigram podado de 10.240 tokens que reduce el arranque en frio del tokenizador a 83,2 ms (frente a 7.911 a 8.095 ms en el modelo base con vocabulario BPE de 262k; el autor indica una mejora de 143x en carga del tokenizador, con 0,63 MiB y 11,0 ms en Rust frente a 1.576 ms). Segundo, soporte MRL para truncar el embedding de 128d a 64d sin reentrenar. Tercero, paridad bit-exacta entre implementaciones Python y Rust: `mean_cos = 1.00000000`, `min_cos = 0.99999995` y 0 de 12.800 diferencias binarias en 100 sondas adversariales.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Embeddings Matryoshka: 128d y 64d con truncado directo.
- Cuantizacion INT4 e INT8 con salida ONNX para despliegue offline.
- Soporte bilingue portugues de Brasil e ingles, incluida recuperacion cruzada PT↔EN.
- Ejecucion en contenedores de bajo limite de memoria (pico de 34,7 MiB bajo tope de 64 MB, sin swap).
- No soporta tool calling, function calling, agentes, vision, audio ni modos de razonamiento: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica offline en aplicaciones de escritorio o moviles: el bundle de 17,2 MiB se empaqueta dentro del binario y funciona sin red ni GPU, con latencia calida de 15,7 ms en un hilo de CPU.
- RAG ligero en dispositivos con RAM limitada: el autor reporta NDCG@10 de 94,0 y Recall@5 de 98,9 en tareas de RAG dentro de su suite interna, con 34,7 MiB de pico de memoria.
- Deduplicacion y clustering de documentos en portugues de Brasil e ingles: permite indexar corpus en entornos con 64 MB de RAM usando vectores de 128 B (128d INT8) o 64 B (64d INT8).
- Recuperacion cruzada entre idiomas PT↔EN: la puntuacion XL PT↔EN de 80,07 en MTEB v2 lo hace util para traduccion documental o busqueda bilingue en NAS o dispositivos IoT.
- Clasificacion de texto por similitud de prototipos en entornos embebidos: con vectores de 64 dimensiones (48x mas pequenos que el modelo base) cabe en memoria de microcontroladores y placas SBC.
- Integracion en pipelines Rust sin Python: la paridad bit-exacta Python↔Rust permite migrar sin recalcular el indice de embeddings existente.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre `arthurhdr/lite-embed-bench-pt-en` (720 muestras, sin solapamiento con entrenamiento), con 1 hilo, batch size 1 y contenedor Docker con tope de 64 MB:

| Variante | Disco | RAM pico | Arranque | p50 caliente | IOT R@1/R@5 | RAG NDCG@10/R@5 | STS (rho) | Retencion |
|---|---|---|---|---|---|---|---|---|
| `BASE-00` (`embeddinggemma-300m`) | 1.210,8 MiB | 1.639,5 MiB | 7.911,4 ms | 128,3 ms | 91,5% / 99,5% | 98,7% / 100,0% | 88,79 | 100,0% |
| `T2-RS-I4-128-V3` (INT4 128d) | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 82,5% / 98,0% | 94,0% / 98,9% | 85,83 | 93,82% |
| `T2-RS-I4-64-V3` (INT4 64d MRL) | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 75,0% / 95,5% | 90,1% / 96,1% | 82,65 | 88,56% |
| `T2-RS-I8-128-V3` (INT8 128d) | 26,2 MiB | 45,6 MiB | 84,6 ms | 8,1 ms | 82,5% / 97,5% | 92,9% / 98,3% | 85,43 | 92,99% |

Evaluacion publica MTEB v2 (12 tareas, 14 subconjuntos, excluyendo Tatoeba, `mteb==2.28.16`, CPU de 1 hilo):

| Modelo | Licencia | Disco | RSS pico | Arranque | p50 | PT Avg (6) | XL PT↔EN (2) | EN BEIR (3) | Overall (14) |
|---|---|---|---|---|---|---|---|---|---|
| `google/embeddinggemma-300m` | Gemma | 1.210,8 MiB | 1.226,6 MiB | 8.095 ms | 156,0 ms | 78,65 | 95,58 | 60,67 | 78,86 |
| `intfloat/multilingual-e5-small` | MIT | 470,0 MiB | 981,4 MiB | 8.260 ms | 33,7 ms | 72,06 | 87,17 | 45,96 | 68,78 |
| **`lite-embed-edge-v1` INT4 128d** | Gemma | **17,2 MiB** | **34,7 MiB** | **83,2 ms** | 15,7 ms | 69,37 | 80,07 | 36,72 | **64,55** |
| **`lite-embed-edge-v1` INT8 128d** | Gemma | 26,2 MiB | **45,6 MiB** | **84,6 ms** | **8,1 ms** | 68,72 | 79,42 | 35,44 | **63,86** |
| `paraphrase-multilingual-MiniLM-L12-v2` | Apache-2.0 | 476,4 MiB | 917,4 MiB | 7.037 ms | 30,3 ms | 66,77 | 80,84 | 29,01 | 62,27 |
| **`lite-embed-edge-v1` INT4 64d MRL** | Gemma | **17,2 MiB** | **34,7 MiB** | **83,2 ms** | 15,7 ms | 66,58 | 69,68 | 29,69 | **59,65** |
| `BAAI/bge-small-en-v1.5` (EN) | MIT | 128,2 MiB | 682,7 MiB | 5.874 ms | 35,8 ms | 54,57 | 51,22 | 54,87 | 59,49 |

El autor reporta ademas 93,82% de retencion compuesta y 98,07% de Mean Recall@5 frente a `embeddinggemma-300m` en su suite interna.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. Pico medido de 34,7 MiB de RAM con INT4 128d y 45,6 MiB con INT8 128d, bajo un limite de contenedor de 64 MB.
- Latencia medida en CPU de 1 hilo, batch size 1: p50 de 15,7 ms (INT4) y 8,1 ms (INT8); arranque en frio de 83,2 a 84,6 ms.
- Memoria de disco: 17,2 MiB (INT4) y 26,2 MiB (INT8).
- Cabe en cualquier GPU de consumo por reducido que sea, aunque no es su escenario objetivo; tambien cabe en placas SBC y contenedores con 64 MB de RAM.
- Opciones de despliegue: runtime ONNX en Rust (escenario medido por el autor) o Python con `onnxruntime`; no se documenta soporte especifico para vLLM, TGI, llama.cpp ni Ollama (es un encoder de embeddings, no un modelo autoregresivo).
- CUDA, AMD e H100 no son necesarios ni estan medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Disco | Overall MTEB v2 (14) | Arranque | p50 | Idiomas |
|---|---|---|---|---|---|---|
| `lite-embed-edge-v1` INT4 128d | Gemma | 17,2 MiB | 64,55 | 83,2 ms | 15,7 ms | pt, en |
| `intfloat/multilingual-e5-small` | MIT | 470,0 MiB | 68,78 | 8.260 ms | 33,7 ms | multilingue |
| `paraphrase-multilingual-MiniLM-L12-v2` | Apache-2.0 | 476,4 MiB | 62,27 | 7.037 ms | 30,3 ms | multilingue |
| `arthurhdr/lite-embed-core-v1` | Gemma | 240,4 MiB | 77,27 | 1.665 ms | 63,3 ms | pt, en |
| `lite-embed-edge-v2` (sucesor recomendado) | MIT | 19,0 MiB | 68,22+ | no disponible | no disponible | pt, en |

Frente a `multilingual-e5-small` saca 4,23 puntos de MTEB a cambio de perder cobertura multilingue y quedar 27x por debajo en ocupacion de disco. Frente a `paraphrase-multilingual-MiniLM-L12-v2` gana 2,28 puntos con un factor de 27x menos disco. El sucesor `lite-embed-edge-v2` esta recomendado por el propio autor, tiene licencia MIT y una puntuacion 3,67 puntos superior en su evaluacion interna de 14 tareas.

## Limitaciones y advertencias

- Licencia `gemma`: es necesario revisar los terminos de Google (https://ai.google.dev/gemma/terms) antes de uso comercial; la model card indica "MIT + Gemma" en la columna de licencia, pero el campo `license` oficial es `gemma`.
- Solo soporta portugues de Brasil e ingles. No es un modelo multilingue.
- Solo genera embeddings: no sirve para generacion de texto, codigo, tool calling ni razonamiento.
- La calidad es inferior a los modelos base originales: 64,55 frente a 78,86 de `embeddinggemma-300m` en MTEB v2 Overall-14, con retencion compuesta del 93,82% en la suite interna.
- El modelo esta marcado por el autor como mantenido solo por reproducibilidad; recomienda migrar a `lite-embed-edge-v2`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa independiente de los resultados.
- Longitud de contexto no documentada: no se conoce el limite de tokens por entrada.
- El rendimiento en GPU no esta medido en la informacion disponible.
- Existen sesgos potenciales heredados de los modelos base y de los datos de entrenamiento no documentados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/arthurhdr/lite-embed-edge-v1
- Repositorio `lite-embedding-agent`: https://github.com/arthurhdr/lite-embedding-agent
- Dataset de evaluacion `lite-embed-bench-pt-en`: https://huggingface.co/datasets/arthurhdr/lite-embed-bench-pt-en
- Sucesor recomendado `lite-embed-edge-v2`: https://huggingface.co/arthurhdr/lite-embed-edge-v2
- Modelo de la misma suite `lite-embed-core-v1`: https://huggingface.co/arthurhdr/lite-embed-core-v1
- Modelo base `google/embeddinggemma-300m`: https://huggingface.co/google/embeddinggemma-300m
- Modelo base `intfloat/multilingual-e5-small`: https://huggingface.co/intfloat/multilingual-e5-small
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
