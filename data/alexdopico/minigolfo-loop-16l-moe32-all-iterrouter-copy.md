# AlexDopico/minigolfo-loop-16l-moe32-all-iterrouter-copy

## Resumen

`minigolfo-loop-16l-moe32-all-iterrouter-copy` es un modelo de lenguaje de tipo Looped Transformer con mezcla de expertos (MoE) desarrollado por AlexDopico dentro del ecosistema Cervantes Labs y el proyecto Parametro Golfo. Con 292,4 millones de parametros totales y 98,1 millones ejecutados por token, el modelo se ha entrenado de forma estricta sobre el corpus Minigolfo (497,3 millones de tokens en una sola pasada), lo que lo convierte en un banco de pruebas controlado para arquitecturas MoE con bucles iterativos y enrutado por iteracion.

Su relevancia tecnica reside en la combinacion de innovaciones poco habituales en modelos de este tamano: routers independientes por vuelta del bucle (`--iter-router`), balanceo agregado entre iteraciones, MoE en todas las capas (incluidos preludio y coda), mecanismos de atencion como DepthAttnRes, XSA y Gated Attention, y una cabeza de copia (`CopyHead`) con tablas de bigramas para memoria lexica. El checkpoint final alcanza un BPB ponderado de 1,0193 en el conjunto `heldout` v1.2, con resultados desglosados por idioma (castellano, catalan, gallego y euskera).

Se trata de un modelo de investigacion experimental, publicado bajo licencia Apache 2.0, con cero descargas y orientado a validar recetas de entrenamiento eficientes en parametros antes que a servir como asistente generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (16 capas: `2 + 6x2 + 2`, `d=640`, GQA 10/5) con MoE en todas las capas |
| Parametros totales | 292.392.694 |
| Parametros activos | 98.086.930 ejecutados por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la evaluacion cubre castellano, catalan, gallego y euskera) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer apilado con bucle iterativo (Rotate the Loop, `G=2`) sobre un nucleo de 6 capas que se ejecuta dos veces: 2 capas de preludio, 6 capas de nucleo por 2 iteraciones y 2 capas de coda, todas con dimension oculta `d=640` y atencion con GQA de 10 cabezas de consulta y 5 de clave/valor. El nucleo emplea MoE-32 fino con 1 experto compartido (`d_ff=1472`) y Top-2 sobre 32 expertos enrutados (`d_ff=736`) con activacion ReLU²; preludio y coda usan MoE-16 con la misma configuracion de experto compartido y enrutados. Cada iteracion del bucle dispone de su propio router, con balanceo agregado de carga entre las vueltas `k=1` y `k=2`. Ademas, incorpora DepthAttnRes, conexiones U-Net entre capas, Canon-conv con `k=4`, `docmask`, Value Residual, XSA y Gated Attention. La memoria lexica se gestiona mediante CopyHead (`d_copy=128`), doble tabla coprima de bigramas (65521 + 65519) y sufijo-3.

El entrenamiento se realizo en una unica pasada sobre 500.000 filas de Minigolfo en orden, equivalentes a 497,3 millones de tokens y 2,927 x 10^17 FLOPs, sobre el dataset `rubenfb23/parametro-golfo-train`. El optimizador combinado es NorMuon V4 para tensores 2D (`lr=0.010`, Cautious WD de 0.04) con AdEMAMix para embeddings y routers, y un schedule `wsd_sqrt` con 25 % de cooldown y suelo de 0.02. El codigo de referencia se publica en el PR #2 de `cervanteslabs/loop`.

## Capacidades

- Modelado de lenguaje en castellano, catalan, gallego y euskera, segun los resultados de `bpb_heldout` v1.2.
- Prediccion de siguiente token con los mecanismos de memoria lexica (CopyHead, bigramas coprimos y sufijo-3) orientados a reducir la perplexidad y el coste en bits por byte.
- Razonamiento iterativo via bucle compartido entre las vueltas `k=1` y `k=2`, con routers diferenciados por iteracion.
- Eficiencia de parametros: 292,4 M totales pero 98,1 M activos por token gracias al MoE en todas las capas.
- Capacidades multilingues evaluadas sobre cuatro lenguas ibericas mediante metricas de BPB.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, vision, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion en arquitecturas MoE con bucle: el modelo permite medir el efecto de routers independientes por iteracion y balanceo agregado comparando `ck_010` a `ck_100` en BPB, como ya se publica en su tabla de checkpoints.
- Evaluacion de tecnicas de memoria lexica: CopyHead y las tablas de bigramas coprimas (65521 + 65519) son un caso de estudio reproducible para reducir perplexidad sin ampliar el vocabulario.
- Experimentos de eficiencia de parametros: con 98,1 M activos por token frente a 292,4 M totales, es util como referencia para analizar trade-offs de sparsity MoE Top-2.
- Modelado de lenguas ibericas de bajo recurso: los resultados de BPB en castellano, catalan, gallego y euskera sirven de base para experimentos de transferencia interlinguistica en corpus pequenos.
- Benchmark de optimizadores NorMuon V4 + AdEMAMix: la receta de entrenamiento (lr, weight decay, schedule wsd_sqrt con cooldown del 25 %) es directamente replicable sobre `rubenfb23/parametro-golfo-train`.
- Prototipado de pretraining a escala pequena: el modelo se entrena en una sola pasada de 497,3 M tokens, util como linea base de receta antes de escalar a modelos mayores.
- Analisis de extraccion de checkpoints: la tabla con `ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100` y `ck_100_ema` permite estudiar la evolucion del aprendizaje por idioma y la diferencia entre peso final y media exponencial.

## Benchmarks y rendimiento

Metrica publicada: BPB en `heldout` v1.2 (bits por byte; menor es mejor).

| Checkpoint | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,1704 | 1,3237 | 1,3770 | 1,5417 | 1,3166 |
| `ck_025` | 1,0734 | 1,2101 | 1,2649 | 1,4080 | 1,2060 |
| `ck_050` | 1,0157 | 1,1358 | 1,1921 | 1,3174 | 1,1354 |
| `ck_075` | 0,9922 | 1,1129 | 1,1710 | 1,2970 | 1,1131 |
| `ck_100` | 0,9182 | 1,0153 | 1,0723 | 1,1726 | 1,0193 |
| `ck_100_ema` | 0,9186 | 1,0155 | 1,0728 | 1,1732 | 1,0198 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 7,0 GB en safetensors, lo que corresponde a pesos en precision alta (aproximadamente 4 bytes por parametro sobre 292,4 M, mas ficheros adicionales). La VRAM de inferencia con cuantizacion reducida no esta documentada.
- Con 292,4 M de parametros totales y 98,1 M activos, el modelo cabe holgadamente en GPUs de consumo: una RTX 4090 (24 GB) o incluso GPUs de 8-12 GB tras cuantizacion a 8 o 4 bits, aunque los tipos de cuantizacion no estan listados en la model card.
- Para entrenamiento o ejecucion sin cuantizar en BF16 se requiere aproximadamente 1 GB de pesos mas estado de activaciones; GPUs recomendadas del ecosistema de investigacion (A100, H100, H200) son sobredimensionadas para este tamano.
- Opciones de despliegue: el formato safetensors sugiere ejecucion con frameworks de Hugging Face Transformers; el codigo de referencia esta en `cervanteslabs/loop` (PR #2), lo que implica un soporte experimental fuera de vLLM, llama.cpp, Ollama o TGI. La adaptacion a GGUF implicaria convertir pesos e implementar depth-attn-res, rotate-the-loop y los routers por iteracion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `minigolfo-loop-16l-moe32-all-iterrouter-copy` | 292,4 M totales / 98,1 M activos | no disponible | BPB ponderado 1,0193 (heldout v1.2) | Apache 2.0 | Hugging Face (0 descargas) |
| no disponible | - | - | - | - | - |
| no disponible | - | - | - | - | - |
| no disponible | - | - | - | - | - |

La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables, por lo que no se han rellenado las filas alternativas.

## Limitaciones y advertencias

- Entrenamiento de una sola pasada sobre 497,3 M tokens: el modelo no ha visto datos suficientes para generalizacion fuera del dominio de Minigolfo, por lo que las alucinaciones en generacion abierta seran frecuentes.
- No hay datos disponibles sobre longitud de contexto ni tipos de cuantizacion, lo que dificulta planificar despliegues de produccion.
- La evaluacion se limita a BPB en cuatro lenguas ibericas; no hay metricas de tareas generativas, razonamiento ni codigo.
- No se documenta soporte para tool calling, function calling, agentes, vision ni audio.
- El codigo de infraestructura esta en un PR de GitHub (`cervanteslabs/loop`, PR #2), por lo que el propio modelo es experimental y puede requerir modificaciones para cargarse en un transformers estandar.
- La arquitectura incorpora componentes poco soportados por los runtimes habituales (Rotate the Loop, DepthAttnRes, CopyHead, routers por iteracion), lo que reduce la portabilidad a vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero la ausencia de datos de contexto y de sesgos conocidos obliga a evaluar el checkpoint en la tarea concreta antes de usarlo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que no existe validacion externa ni comunidad asociada.
- No existe informacion sobre sesgos conocidos; el entrenamiento sobre un corpus reducido y en orden fijo puede inducir conductas repetitivas en generacion.

## Enlaces

- Hugging Face: https://huggingface.co/AlexDopico/minigolfo-loop-16l-moe32-all-iterrouter-copy
- Codigo de referencia: https://github.com/cervanteslabs/loop/pull/2
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`)
