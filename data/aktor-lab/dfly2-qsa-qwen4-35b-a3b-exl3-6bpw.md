# aktor-lab/DFly2-QSA-Qwen4-35B-A3B-EXL3-6bpw

## Resumen

DFly2-QSA para Qwen4-35B-A3B en formato EXL3 6.00 bpw es un drafter de decodificacion especulativa block-parallel de 381,72 millones de parametros, desarrollado por Aktor Lab. Su funcion no es generar texto de forma autonoma, sino proponer bloques de tokens (B = 8, con 7 propuestas por bloque) que el modelo objetivo Qwen/Qwen4-35B-A3B verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida del modelo base.

La innovacion principal es que lee directamente las caches QSA dispersas de las cinco capas superiores del objetivo congelado (capas 23, 27, 31, 35 y 39, con los 2.048 indices top), lo que elimina el colapso de aceptacion que sufren los drafters block-parallel en contextos largos. Con cero bytes de KV cache de historial propio, sostiene 3,6211 tokens aceptados por bloque a 128K de contexto, un 41,2% por encima de DFlash2 B8 en SGLang.

Este repositorio concreto contiene los pesos calibrados en EXL3 a 6,00 bpw (286,90 MB, un 62,4% menos que BF16), pensados para cargarse con la libreria exllamav3 sobre GPUs Blackwell como la B200. Es relevante ahora porque permite desplegar decodificacion especulativa de alto ratio de aceptacion en contextos de 128K con un coste de VRAM minimo para el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter block-parallel de decodificacion especulativa (dfly2_drafter), con lectura de caches QSA dispersas del modelo objetivo |
| Parametros totales | 381,72 M (381.719.553 en BF16 maestro; 143.440.897 reportados en metadatos del Hub para este repo cuantizado) |
| Parametros activos | No aplica (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | 128K (evaluado hasta 128K sobre el objetivo) |
| Tipos de cuantizacion | EXL3 6,00 bpw (este repo); tambien disponibles BF16, FP8 E4M3 y FITQ 6,00 bpw en la coleccion |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 286.897.418 bytes) |

## Arquitectura y entrenamiento

DFly2-QSA es un drafter de decodificacion especulativa block-parallel entrenado desde cero sobre una unica NVIDIA B200, con B = 8 (7 propuestas por bloque). En lugar de mantener su propio historial de KV cache, lee las caches QSA dispersas de las capas 23, 27, 31, 35 y 39 del objetivo congelado Qwen4-35B-A3B, tomando los 2.048 indices top de cada una. Esta lectura directa de la representacion interna del objetivo es lo que reduce el deterioro de aceptacion en contextos largos: el paso de corto a largo contexto cae solo 0,1260 tokens por bloque, frente a 1,0329 de DFlash2 B8, una mejora de 8,2x.

La cuantizacion EXL3 a 6,00 bpw se aplico sobre las 43 proyecciones lineales con calibracion Hessiana sobre 240 prompts, manteniendo exactos los 30 tensores de norma, gate y cabeza (73/73 claves verificadas, error L2 relativo del 2,2054%). En un piloto held-out de 8 prompts y 4 brazos, disjunto de la calibracion, la KL alineada del drafter frente a BF16 fue de 0,000864 (683/692 coincidencias top-1) y la aceptacion libre igualo a BF16 con -0,21 puntos porcentuales (709/2.120 frente a 711/2.113, IC 95% de -0,61 a 0,00).

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre Qwen4-35B-A3B (7 propuestas por bloque, B = 8).
- Aceptacion sostenida en contextos largos: 3,6211 tokens por bloque a 128K con MXFP8/FP8 KV.
- Funcionamiento con cero bytes de KV cache de historial propio (zero-history-KV).
- Compatibilidad con las caches QSA dispersas del objetivo (capas 23, 27, 31, 35, 39, top-2.048 indices).
- Soporte de cuantizacion EXL3 a 6,00 bpw con calibracion Hessiana.
- Integracion con la libreria exllamav3 y orientacion a GPUs Blackwell (B200).
- Idiomas: ingles y chino (heredados del modelo objetivo).
- No es un modelo de proposito general: no realiza tool calling, agentes ni razonamiento por si mismo; su unica tarea es acelerar la inferencia del objetivo.

## Casos de uso

- Servicio de inferencia de alta concurrencia con Qwen4-35B-A3B: el drafter eleva la aceptacion a 3,84 tokens por bloque de media, lo que reduce el numero de pasos de verificacion del modelo objetivo y aumenta el throughput efectivo en despliegues con SGLang o exllamav3.
- Procesamiento de documentos largos de hasta 128K tokens: a diferencia de DFlash2 B8, que cae a 2,5645 tokens por bloque a 128K, DFly2-QSA mantiene 3,6211, por lo que es adecuado para resumenes, extraccion y QA sobre contratos, informes o codigo extenso.
- Despliegue en GPUs Blackwell con VRAM ajustada: el drafter ocupa solo 286,90 MB en EXL3 6,00 bpw y no necesita KV cache de historial, dejando casi toda la memoria para el modelo objetivo y su cache.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible en benchmarks de aceptacion por longitud de contexto (1K-4K, 4K-8K, 32K, 64K, 128K) frente a DFlash2 y MTP-3.
- Pipelines de generacion de codigo en produccion: al acelerar la decodificacion del objetivo en contextos largos de repositorio, reduce la latencia percibida en autocompletado y generacion de parches.
- Investigacion sobre drafters que leen caches internas del objetivo: el diseno de lectura de caches QSA dispersas con top-2.048 indices es un punto de partida para estudiar la transferencia de representaciones entre modelos y la estabilidad de aceptacion en contexto largo.
- Entornos con restricciones de licencia: al ser Apache 2.0 y no incluir pesos derivados del objetivo mas alla del drafter, su integracion comercial es sencilla siempre que se cumpla la licencia del modelo base.

## Benchmarks y rendimiento

Resultados de aceptacion en `eval_200` sobre 1x NVIDIA B200 (tokens aceptados por bloque, greedy T=0):

| Drafter / Precision | Overall | Short | Long | 1K-4K | 4K-8K | 32K | 64K | 128K |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| DFly2-QSA (MXFP8 / FP8 KV) | 3,8367 | 3,9000 | 3,7740 | 4,1047 | 3,6910 | 3,8537 | 3,8382 | 3,6211 |
| DFly2-QSA (MXFP8 / BF16 KV) | 3,8400 | 3,9076 | 3,7731 | 4,1074 | 3,7037 | 3,8859 | 3,8511 | 3,5703 |
| DFly2-QSA (BF16 / FP8 KV) | 3,8065 | 3,8662 | 3,7473 | 4,0523 | 3,6763 | 3,8329 | 3,8364 | 3,5618 |
| DFly2-QSA (BF16 / BF16 KV) | 3,8284 | 3,8963 | 3,7613 | 4,1126 | 3,6755 | 3,8543 | 3,8241 | 3,5957 |
| DFlash2 B8 (SGLang, n=200) | 3,1618 | 3,6782 | 2,6453 | 3,7133 | 3,6431 | 2,6505 | 2,7161 | 2,5645 |
| MTP-3 (SGLang, n=200) | 2,4295 | 2,4689 | 2,3900 | 2,4770 | 2,4608 | 2,3741 | 2,4243 | 2,3705 |

Metricas de cuantizacion del repo EXL3 6,00 bpw: error L2 relativo del 2,2054% sobre las 43 matrices lineales, 73/73 claves verificadas, KL alineada del drafter frente a BF16 de 0,000864 (683/692 coincidencias top-1) y aceptacion libre dentro de -0,21 puntos porcentuales de BF16.

## Requisitos de hardware

- VRAM para el drafter: 286,90 MB en EXL3 6,00 bpw (frente a 763,45 MB en BF16 maestro y 382,34 MB en FP8 E4M3), sin KV cache de historial propio.
- VRAM total: debe sumarse la del modelo objetivo Qwen4-35B-A3B y su cache QSA; la informacion proporcionada no detalla el consumo del objetivo.
- GPU recomendadas: NVIDIA B200 (Blackwell), plataforma sobre la que se entreno y evaluo. La informacion no confirma compatibilidad con Ampere, Ada ni Hopper.
- GPU de consumo: no disponible; no se indica soporte en RTX 4090 ni similares.
- Opciones de despliegue: libreria exllamav3 (este repo) y SGLang (usado en la evaluacion de DFlash2 y MTP-3). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se reportan ratios de aceptacion por bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion overall | Aceptacion 128K | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| DFly2-QSA (EXL3 6,00 bpw) | 381,72 M | 128K | 3,8367 | 3,6211 | Apache 2.0 | Hugging Face (Aktor Lab) |
| DFly2-QSA (BF16 maestro) | 381,72 M | 128K | 3,8284 | 3,5957 | Apache 2.0 | Hugging Face (Aktor Lab) |
| DFlash2 B8 | No disponible | No disponible | 3,1618 | 2,5645 | No disponible | SGLang (live) |
| MTP-3 | No disponible | No disponible | 2,4295 | 2,3705 | No disponible | SGLang (live) |

DFly2-QSA supera a DFlash2 B8 en 0,6749 tokens por bloque de media y en 1,0566 a 128K, y a MTP-3 en 1,4072 de media. La ventaja crece con la longitud de contexto: la caida de corto a largo es de 0,1260 tokens por bloque frente a 1,0329 de DFlash2.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen4-35B-A3B como objetivo y no puede usarse para generacion independiente.
- Dependencia de la arquitectura del objetivo: la lectura de caches QSA dispersas de las capas 23, 27, 31, 35 y 39 solo es valida con Qwen4-35B-A3B; no es transferible a otros modelos sin reentrenamiento.
- Compatibilidad de hardware restringida: entrenado y evaluado en NVIDIA B200 (Blackwell) con exllamav3; no hay datos de funcionamiento en otras familias de GPU.
- Idiomas limitados a ingles y chino, heredados del objetivo; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: el drafter no genera contenido propio, pero una aceptacion incorrecta degradaria la fidelidad de la salida; los datos de calibracion muestran una KL de 0,000864 frente a BF16, no frente a la distribucion exacta del objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse por separado la licencia de Qwen4-35B-A3B para el despliegue completo.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta; conviene validar el SHA-256 de model.safetensors antes de desplegar.
- No se han publicado datos de latencia, throughput ni consumo energetico en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-EXL3-6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BF16 maestro: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B
- Variante FP8 E4M3: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FP8
- Variante FITQ 6,00 bpw: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FITQ-6bpw
- Coleccion de drafters: https://huggingface.co/collections/aktor-lab/dfly2-qsa-qwen4-35b-a3b-drafters-6b23de91c3449e0c6c54e891
- Web de Aktor Lab: https://aktorlab.com
- Perfil en X: https://x.com/AktorLab
- Perfil de Lasse: https://x.com/lasse_ai
- Perfil de Niklas Lenz: https://x.com/niklaslenz_ai
