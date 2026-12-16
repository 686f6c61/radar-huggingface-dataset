# Animateus/gemma-3-1b-pt-nl-fr-en-GGUF

## Resumen
`Animateus/gemma-3-1b-pt-nl-fr-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus y orientada a la generacion de texto en dispositivo (on-device) para el producto TypeSeer. No es una version oficial de Google: es una derivacion comunitaria con la licencia Gemma.

La particularidad del modelo es que su vocabulario ha sido recortado de 262.144 tokens a 102.839, conservando solo los tokens relevantes para neerlandes, frances e ingles estadounidense (mas tokens de control, byte y ASCII imprimible). Dado que aproximadamente un tercio de los parametros de Gemma 3 1B residen en la matriz de embeddings, este recorte reduce el tamano del fichero de 1,01 GB a 0,81 GB en Q6_K y a 0,65 GB en Q5_K_M, manteniendo sin cambios las capas y el resto de pesos.

El modelo se distribuye en dos cuantizaciones (Q6_K y Q5_K_M) generadas con una importance matrix, y esta pensado para tareas de continuacion de texto y autocompletado de baja latencia en CPU, no para instrucciones conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base) |
| Parametros totales | 816.366.592 (segun metadatos del Hub; aprox. 816 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | Neerlandes, frances e ingles estadounidense (vocabulario recortado para ellos); otros idiomas funcionan degradados |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
El modelo deriva de `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 en version base (no instruction-tuned). No se ha realizado ningun entrenamiento adicional: el proceso consiste en convertir el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recortar el vocabulario y cuantizar a Q6_K y Q5_K_M usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

El recorte del vocabulario se hizo con scripts propios de TypeSeer: se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos con el tokenizer, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de `token_embd` y las entradas del tokenizer (y merges donde aplica), renumerando los token ids y remapeando los ids de tokens especiales. Las capas y el resto de pesos no se modifican.

## Capacidades
- Generacion de texto y continuacion de texto en modo base (raw text completion), no chat.
- Autocompletado y sugerencias de escritura en neerlandes, frances e ingles estadounidense, que es el caso de uso principal declarado.
- Tokenizacion eficiente para los tres idiomas objetivo gracias al vocabulario recortado (100% de coincidencia de tokens en nl y fr, 97,6% en en frente al modelo completo).
- Capacidad multilingue degradada: el texto en otros idiomas (por ejemplo, polaco) se representa con tokens mas cortos o bytes, con una caida notable de calidad.
- No dispone de modo chat, tool calling, function calling, capacidades de agente, vision ni audio en esta version base.
- No se menciona soporte de etiquetas think ni modo de razonamiento.

## Casos de uso
- Autocompletado en dispositivos de escritura (el caso de TypeSeer): el modelo sugiere continuaciones de texto mientras el usuario teclea, con latencia baja en CPU y un consumo de memoria contenido (260 MB de pico en Q6_K para 120 pulsaciones).
- Prediccion de siguiente palabra en teclados moviles o de escritorio en neerlandes, frances e ingles: el recorte de vocabulario reduce el peso en disco y en RAM sin perdida medible de caracteres ahorrados en esos idiomas.
- Integracion en editores de texto o correctores locales que necesiten un modelo pequeno que quepa en menos de 1 GB y se ejecute sin GPU.
- Prototipado de pipelines de generacion de texto con llama.cpp en entornos con recursos limitados (Raspberry Pi, portatiles antiguos, contenedores pequenos).
- Filtrado o normalizacion de texto en los tres idiomas soportados en entornos offline, aprovechando el bajo coste de inferencia.
- Base para fine-tuning o adaptaciones ligeras (LoRA) en neerlandes, frances o ingles, partiendo de un vocabulario ya optimizado para esos idiomas.
- Evaluacion comparativa de tecnicas de recorte de vocabulario y cuantizacion con importance matrix en modelos pequenos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones propias de continuacion de texto frente al modelo completo `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo -> recortado) | Primera palabra correcta (completo -> recortado) |
|---|---|---|---|---|---|
| nl | si | 100,0% | 92,8% | 1,81 -> 1,81 | 47,9% -> 48,0% |
| fr | si | 100,0% | 96,0% | 1,79 -> 1,79 | 47,0% -> 46,7% |
| en | si | 97,6% | 77,6% | 2,26 -> 2,29 | 55,3% -> 55,3% |
| pl | no | 0,0% | 16,7% | 1,27 -> 0,45 | 35,9% -> 16,0% |

Resultados equivalentes para Q5_K_M:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo -> recortado) | Primera palabra correcta (completo -> recortado) |
|---|---|---|---|---|---|
| nl | si | 100,0% | 64,3% | 1,81 -> 1,79 | 47,9% -> 46,7% |
| fr | si | 100,0% | 70,6% | 1,79 -> 1,78 | 47,0% -> 46,7% |
| en | si | 97,6% | 60,3% | 2,26 -> 2,26 | 55,3% -> 54,9% |
| pl | no | 0,0% | 15,9% | 1,27 -> 0,46 | 35,9% -> 15,9% |

Medicion de latencia y memoria (120 pulsaciones): modelo completo 2,1 s, 0,7 s de CPU y 334 MB de pico; modelo recortado 1,6 s, 0,4 s de CPU y 260 MB de pico.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: alrededor de 0,81 GB para Q6_K y 0,65 GB para Q5_K_M en disco; en ejecucion, el autor reporta 260 MB de pico para 120 pulsaciones en Q6_K en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU con llama.cpp. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede cargarlo con holgura, pero no es necesario.
- Cabe en GPU consumer y tambien en dispositivos sin GPU dedicada (portatiles, moviles, SBC).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y otros runners compatibles con GGUF; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput: 1,6 s para 120 pulsaciones en CPU con Q6_K (0,4 s de CPU), segun las mediciones del autor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas/vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-nl-fr-en-GGUF | 816 M | no disponible | Vocabulario recortado a nl, fr, en (102.839 tokens) | Gemma Terms of Use | GGUF (Q6_K, Q5_K_M) |
| Animateus/gemma-3-1b-pt-GGUF | 816 M | no disponible | Vocabulario completo (262.144 tokens) | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | 816 M | no disponible | Multilingue completo | Gemma Terms of Use | safetensors (checkpoint original) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias
- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni con instrucciones; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos de neerlandes, frances e ingles (en polaco, los caracteres ahorrados caen de 1,27 a 0,45 y la primera palabra correcta de 35,9% a 16,0%).
- Incluso en ingles, la coincidencia de sugerencias con el modelo completo baja al 77,6% en Q6_K y al 60,3% en Q5_K_M, aunque los caracteres ahorrados se mantienen.
- Riesgo de alucinacion propio de un modelo base de 816 M: no es fiable para generacion factual sin verificacion.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (seccion 3.2); revisar antes de uso comercial.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni datos de entrenamiento detallados en la informacion proporcionada.
- El modelo esta disenado para autocompletado de texto corto; no esta pensado para razonamiento multi-paso ni tareas de agente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-nl-fr-en-GGUF
- Modelo completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Checkpoint original: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
