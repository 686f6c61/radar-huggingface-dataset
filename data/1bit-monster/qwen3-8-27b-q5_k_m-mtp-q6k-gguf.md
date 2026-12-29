# 1bit-MONSTER/Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF

## Resumen

Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF es una cuantización GGUF en formato k-quant Q5_K_M del modelo Qwen3.8-27B (desarrollado por Qwen) publicada por el usuario 1bit-MONSTER. Incluye el bloque de predicción multi-token (MTP, tensores `blk.64`) fijado a Q6_K, lo que permite usar decodificación especulativa nativa desde el propio archivo, sin un modelo borrador externo. El archivo ocupa 18,23 GiB en disco y está pensado para ejecutarse en GPU integrada AMD Strix Halo (Radeon 8060S, gfx1151) mediante la ruta GGUF de llama.cpp dentro del "1bit engine".

La relevancia del archivo es práctica: frente a la variante Q4_K_M del mismo autor (que se queda por debajo de su umbral de calidad del 95 % de coincidencia top-1, con un 93,627 %), esta rung Q5_K_M alcanza un 95,848 ± 0,140 % de misma top-1 medida sobre 80 chunks de `wiki.test.raw` mediante KLD de `llama-perplexity`. El MTP activado eleva la velocidad de decodificación de 11,04 a 15,92 tok/s, con una tasa de aceptación de borrador del 54,55 % (390/715).

La model card es inusualmente rigurosa en metodología: documenta instrumentos, hashes de referencia, tamaño de chunks y errores estándar agrupados por chunk, y advierte explícitamente de que el cálculo de KLD no puede evaluar el bloque `blk.64` porque `llama-perplexity` no lo carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque de predicción multi-token (MTP) integrado; base Qwen3.8-27B |
| Parametros totales | No disponible (la model card no declara el número de parámetros del modelo base; el nombre indica 27B, dato no verificado) |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q5_K_M (cuerpo completo, incluida la cabeza MTP) + Q6_K para el bloque MTP `blk.64` (15 tensores, 8 cuantizables) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (18,23 GiB en disco; repositorio de 19,6 GB) |

## Arquitectura y entrenamiento

El archivo es una cuantización post-entrenamiento (relación `quantized` respecto al modelo base Qwen/Qwen3.8-27B) de un modelo transformer con un bloque adicional de predicción multi-token. Ese bloque MTP ocupa 15 tensores identificados como `blk.64`, de los cuales 8 son cuantizables, y se mantiene en Q6_K mientras el resto del modelo se cuantiza a Q5_K_M. El propósito de esa asimetría es conservar la precisión de la cabeza de predicción, que actúa como borrador integrado para decodificación especulativa (`--spec-type draft-mtp --spec-draft-n-max 3`) sin necesidad de cargar un modelo drafter separado.

No se dispone de información sobre el entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. La referencia usada para medir la fidelidad de la cuantización es el GGUF BF16 upstream de Qwen3.8-27B con su cabeza MTP (dos shards que suman 54,66 GB y 866 tensores; 54.657.735.488 bytes fusionados, sha256 `37dbec17e5b27d28f904ec38335cd7e4ce6692d7b3ac3030ea16405b01a9032c`).

Como innovación técnica, destaca el uso de decodificación especulativa asistida por el propio bloque MTP del archivo: en la medición del autor, el borrador propone tres tokens por paso (`--spec-draft-n-max 3`) y consigue una aceptación del 54,55 %, con una ganancia de velocidad del 44 % sobre la decodificación sin borrador (15,92 frente a 11,04 tok/s).

## Capacidades

- Generación de texto en inglés, en pipeline `text-generation` con modo conversacional.
- Decodificación especulativa nativa mediante el bloque MTP incluido en el GGUF (no requiere drafter externo).
- Compatible con endpoints (`endpoints_compatible`), lo que permite servirla como API HTTP vía `llama-server`.
- Razonamiento y generación de código: no documentado en la información proporcionada.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card; el tokenizador del base tiene un vocabulario de 248.320 tokens.
- Capacidades especiales: modo de pensamiento y visión, no documentados en la información proporcionada.

## Casos de uso

- Inferencia local en equipos con GPU integrada Strix Halo (Radeon 8060S): es el escenario medido por el autor (llama-server con `-ngl 99`, ventana de 4096 y `-fa on`), donde el archivo ocupa 18,23 GiB y decodifica a 15,92 tok/s con el borrador MTP activo.
- Servidores de alta demanda de contexto con presupuesto de VRAM ajustado: usar la ruta GGUF de llama.cpp permite cargar los pesos cuantizados en alrededor de 18,2 GiB en lugar de los 54,66 GB del BF16.
- Asistentes conversacionales locales en inglés: el pipeline `conversational` y la compatibilidad con endpoints permiten exponerlo como API HTTP mediante `llama-server` para clientes chat.
- Evaluación y benchmarking de cuantizaciones: el archivo está documentado con el procedimiento de `llama-perplexity` en modo divergencia KL frente a la referencia BF16, útil para quienes validan umbrales de calidad antes de pasar a producción.
- Sistemas con requisitos de velocidad que puedan aprovechar decodificación especulativa: al incluir `blk.64` en Q6_K, la ganancia de 11,04 a 15,92 tok/s se obtiene sin descargar ni mantener un modelo borrador aparte.
- Experimentación con cuantización asimétrica de la cabeza MTP: el autor mantiene Q5_K_M en el cuerpo y Q6_K en `blk.64`, lo que sirve de plantilla reproducible (fijando el hash de referencia y el comando exacto) para experimentos equivalentes en otros modelos con MTP.

## Benchmarks y rendimiento

Calidad de cuantización medida con `llama-perplexity` en modo KLD frente al BF16 de referencia, sobre `wiki.test.raw`, evaluando las 248.320 entradas del vocabulario en cada posición (sin truncado top-k):

| Metrica | Ladder de 16 chunks | Run de 80 chunks |
|---|---|---|
| Mean KLD | 0,007944 ± 0,000439 | 0,009380 ± 0,000222 |
| Misma top-1 | 95,833 ± 0,313 % (SE agrupado 0,384 %) | 95,848 ± 0,140 % (SE agrupado 0,152 %) |
| PPL(Q) / PPL(base) | 1,000911 ± 0,002358 | 1,007325 ± 0,001239 |
| Mean PPL(Q) | 7,464497 ± 0,293428 | 6,750670 ± 0,116225 |
| Mean PPL(base) | 7,457703 ± 0,293709 | 6,701580 ± 0,115092 |
| Cor(ln PPL(Q), ln PPL(base)) | 99,82 % | 99,74 % |
| RMS Δp | 2,278 ± 0,111 % | 2,725 ± 0,063 % |

Velocidad en Strix Halo (Radeon 8060S, gfx1151), build `8a263c4fa`:

| Prueba | Resultado | Estado MTP |
|---|---|---|
| pp512 (prefill) | 476,78 ± 0,87 tok/s | no aplica |
| Decode sin borrador | 11,04 tok/s | desactivado |
| Decode con borrador MTP | 15,92 tok/s | activado (`--spec-type draft-mtp --spec-draft-n-max 3`) |
| Aceptación de borrador | 390 / 715 = 54,55 % | activado |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 18,23 GiB solo para los pesos GGUF, más la caché KV; con contexto de 4096 la huella supera ligeramente esa cifra.
- GPU medidas por el autor: Radeon 8060S (iGPU de Strix Halo, gfx1151) con `-ngl 99`, `-c 4096` y `-fa on`.
- GPUs de datacenter (A100, H100) y de consumo (RTX 4090): no hay datos de VRAM ni de rendimiento para ellas en la información proporcionada; por tamaño de pesos cabría esperar que modelos de 24 GB de VRAM o más puedan alojarlos, pero es una inferencia, no un dato medido.
- Opciones de despliegue: ruta GGUF de llama.cpp (llama-server, llama-bench, llama-perplexity) con la capa `1bit-engine`; la model card no menciona vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput medidos: prefill 476,78 ± 0,87 tok/s (pp512) y decodificación de 11,04 tok/s sin borrador y 15,92 tok/s con borrador MTP en Strix Halo.
- Nota sobre la medición de velocidad: se tomó la máxima de 5 repeticiones con 461 tokens de prompt y 128 tokens greedy, porque el equipo era compartido y el mínimo se consideró contaminación.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamano en disco | Misma top-1 | Decode (Strix Halo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B Q5_K_M + MTP Q6_K (este) | Q5_K_M / Q6_K | 18,23 GiB | 95,848 ± 0,140 % | 15,92 tok/s con MTP / 11,04 sin | Apache 2.0 | Hugging Face, 546 descargas |
| [Qwen3.8-27B Q4_K_M + MTP Q6_K](https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF) | Q4_K_M / Q6_K | no disponible | 93,627 % (por debajo del umbral 95 %) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (BF16 de referencia) | BF16 | 54,66 GB | referencia | no disponible | no disponible | Hugging Face |

La tercera rung de la escalera de k-quants del mismo autor aparece mencionada en la model card pero el texto se corta antes de dar sus valores, por lo que no se incluye.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no documentado en la información proporcionada.
- Idioma: soporte declarado solo para inglés; no se declaran capacidades en español ni en otros idiomas.
- Contexto: la longitud máxima de contexto del modelo no se especifica; las pruebas se hicieron con `-c 4096` y ventanas de 512 tokens.
- Punto ciego de la medición de calidad: `llama-perplexity` registra 15 veces `unused tensor blk.64.*` sobre este archivo y nunca carga el bloque MTP, de modo que la columna KLD no puede evaluar `blk.64`; la fijación a Q6_K solo afecta a tamaño en disco y comportamiento del borrador.
- Licencia: Apache 2.0 según los metadatos, pero la model card no desarrolla términos de atribución ni restricciones; conviene revisarla antes de uso comercial.
- Disponibilidad: solo 546 descargas y 0 likes en el momento de la consulta, y el repositorio se creó el 20 de diciembre de 2026 y se actualizó el 28 del mismo mes; es un artefacto reciente con poca validación de terceros.
- Fiabilidad de las cifras: los resultados proceden del propio autor y se midieron en CPU (KLD) y en un equipo Strix Halo compartido (velocidad); no hay mediciones independientes ni reproducidas por terceros.
- Rendimiento de tarea: no hay benchmarks de MMLU, HumanEval o GSM8K, por lo que la fidelidad de cuantización es el único indicador de calidad disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF
- Variante Q4_K_M del mismo autor: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Colección Qwen3.8 variants - 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Modelo base: Qwen/Qwen3.8-27B (no se ha proporcionado la URL directa)
