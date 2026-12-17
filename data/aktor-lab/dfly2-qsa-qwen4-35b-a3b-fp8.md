# aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FP8

## Resumen

DFly2-QSA-Qwen4-35B-A3B-FP8 es un modelo borrador (*drafter*) de decodificacion especulativa en paralelo por bloques, desarrollado por Aktor Lab, que se acopla al modelo objetivo Qwen/Qwen4-35B-A3B (un modelo MoE de 35.000 millones de parametros totales, con 128K de contexto). El borrador tiene 381,72 millones de parametros y una caracteristica diferencial: no mantiene cache KV de historial propio (zero-history-KV). En lugar de ello, lee directamente las caches dispersas QSA de las cinco capas superiores del modelo objetivo congelado (capas 23, 27, 31, 35 y 39, con los 2.048 indices principales), lo que evita el colapso de aceptacion tipico de los borradores por bloques en contextos largos.

La relevancia actual del modelo reside en su comportamiento a 128K de contexto: segun la model card, sostiene 3,6211 tokens aceptados por bloque con 0 bytes de cache KV de historial, frente a los 2,5645 de DFlash2 B8 (una mejora del 41,2%). El repositorio contiene los pesos cuantizados en FP8 E4M3 (382,34 MB, un 49,92% menos que la version BF16 maestra), con todas las matrices de proyeccion lineal cuantizadas y las 30 tensores de normalizacion, puertas y cabezas preservados en BF16 bit-exacto. Esta orientado a despliegue en GPU Blackwell (B200) con motores como SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa en paralelo por bloques (block-parallel speculative drafter), zero-history-KV, con lectura de caches QSA dispersas del objetivo |
| Parametros totales | 381,72 M (381.719.553 en la version BF16 maestra) |
| Parametros activos | No aplica (no es MoE; el modelo objetivo Qwen4-35B-A3B si es MoE, con 35B totales y A3B activos) |
| Longitud de contexto | Hasta 128K (evaluado en 1K-4K, 4K-8K, 32K, 64K y 128K) |
| Tipos de cuantizacion | FP8 E4M3 (este repo), BF16 (maestro), FITQ 6.00 bpw, EXL3 6.00 bpw |
| Idiomas soportados | Ingles y chino (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`drafter_best.safetensors`, 382.343.597 bytes) |

## Arquitectura y entrenamiento

DFly2-QSA es un borrador de decodificacion especulativa por bloques con B = 8 y 7 propuestas por bloque, entrenado desde cero en una unica NVIDIA B200. Su innovacion principal es la lectura directa de las caches dispersas QSA del objetivo congelado: las capas 23, 27, 31, 35 y 39, con los 2.048 indices principales. Esto elimina la necesidad de cache KV de historial persistente del borrador (0 bytes) y reduce el desplome de aceptacion entre contexto corto y largo en un factor de 8,2 (de -1,0329 a -0,1260 tokens por bloque). El entrenamiento fue en el paso 23.500 segun la tabla de formatos de la model card; no se detallan la composicion del dataset ni el numero de tokens de entrenamiento.

La cuantizacion FP8 E4M3 de este repositorio afecta a las 43 matrices de proyeccion lineal con 143.360 escalas por fila, mientras que los 30 tensores de normalizacion, puertas y cabezas se mantienen en BF16 bit-exacto. La verificacion independiente de reconstruccion reporta un error L2 relativo del 2,6423% en las 43 matrices. El modelo esta etiquetado para hardware Blackwell (B200) y el formato FP8 E4M3 es el que se evalua con caches KV MXFP8/FP8 en los resultados de aceptacion.

## Capacidades

- Decodificacion especulativa en paralelo por bloques: genera hasta 7 propuestas por bloque (B = 8) para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B.
- Aceptacion sostenida en contexto largo: 3,6211 tokens aceptados por bloque a 128K con caches MXFP8/FP8.
- Cero cache KV de historial propio: no consume memoria VRAM adicional por historial del borrador.
- Lectura de caches QSA dispersas del objetivo: aprovecha los indices top-2.048 de las capas 23, 27, 31, 35 y 39.
- Compatibilidad con modo de razonamiento del objetivo: la evaluacion separa "Think ON", donde obtiene 4,23 tokens aceptados por bloque.
- Buen comportamiento en dominios matematicos: 4,88 tokens aceptados por bloque en el dominio de matematicas.
- Idiomas: el modelo base soporta ingles y chino; el borrador hereda el espacio de tokens del objetivo.
- No es un modelo de generacion autonoma: no dispone de capacidades propias de tool calling, agentes o vision, que residen en el modelo objetivo.

## Casos de uso

- Aceleracion de servidores de inferencia con SGLang: el borrador se integra en el motor SGLang junto a Qwen4-35B-A3B para aumentar el throughput de generacion, con la ventaja de que su aceptacion no se degrada a 128K como ocurre con DFlash2 B8.
- Atencion al cliente con contexto largo: conversaciones multi-turno que acumulan decenas de miles de tokens se benefician de los 3,6211 tokens aceptados por bloque a 128K, frente a los 2,5645 de DFlash2 B8, lo que reduce la latencia percibida en sesiones largas.
- Razonamiento con modo think activado: en tareas de razonamiento encadenado, el borrador alcanza 4,23 tokens aceptados por bloque (un 30% mas que DFlash2 B8), adecuado para pipelines de analisis que generan cadenas de pensamiento extensas.
- Procesamiento de documentos extensos: resumen y extraccion sobre entradas de 64K-128K tokens, donde el borrador mantiene 3,8382 y 3,6211 tokens aceptados por bloque respectivamente.
- Despliegue en GPU Blackwell B200: el formato FP8 E4M3 y las caches MXFP8/FP8 estan optimizados para B200, con 382,34 MB de pesos que dejan mas VRAM libre para el modelo objetivo y las caches KV.
- Evaluacion de pipelines de decodificacion especulativa: el repositorio incluye el benchmark `eval_200` y el manifiesto SHA256SUMS, util para reproducir y comparar estrategias de borradores en entornos de investigacion.
- Tareas matematicas de alta densidad: con 4,88 tokens aceptados por bloque en el dominio de matematicas, es adecuado para asistentes de resolucion de problemas donde las respuestas son largas y estructuradas.

## Benchmarks y rendimiento

Resultados de aceptacion en `eval_200` (1x NVIDIA B200, tokens aceptados por bloque, B = 8, greedy T = 0):

| Borrador / Precision | Overall | Short | Long | 1K-4K | 4K-8K | 32K | 64K | 128K |
|---|---|---|---|---|---|---|---|---|
| DFly2-QSA (MXFP8 / FP8 KV) | 3,8367 | 3,9000 | 3,7740 | 4,1047 | 3,6910 | 3,8537 | 3,8382 | 3,6211 |
| DFly2-QSA (MXFP8 / BF16 KV) | 3,8400 | 3,9076 | 3,7731 | 4,1074 | 3,7037 | 3,8859 | 3,8511 | 3,5703 |
| DFly2-QSA (BF16 / FP8 KV) | 3,8065 | 3,8662 | 3,7473 | 4,0523 | 3,6763 | 3,8329 | 3,8364 | 3,5618 |
| DFly2-QSA (BF16 / BF16 KV) | 3,8284 | 3,8963 | 3,7613 | 4,1126 | 3,6755 | 3,8543 | 3,8241 | 3,5957 |
| DFlash2 B8 (SGLang en vivo) | 3,1618 | 3,6782 | 2,6453 | 3,7133 | 3,6431 | 2,6505 | 2,7161 | 2,5645 |
| MTP-3 (SGLang en vivo) | 2,4295 | 2,4689 | 2,3900 | 2,4770 | 2,4608 | 2,3741 | 2,4243 | 2,3705 |

Aceptacion por dominio (MXFP8 / FP8 KV frente a DFlash2 B8 y MTP-3):

| Dominio | DFly2-QSA | DFlash2 B8 | MTP-3 |
|---|---|---|---|
| Matematicas | 4,88 | 5,09 | 2,83 |
| Think ON | 4,23 | 3,25 | 2,50 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden aceptacion de tokens del borrador, no calidad del modelo objetivo.

## Requisitos de hardware

- VRAM para el borrador: 382,34 MB en FP8 E4M3; 763,45 MB en BF16; 286,68 MB en FITQ 6 bpw; 286,90 MB en EXL3 6 bpw. A esto se suma la VRAM del modelo objetivo Qwen4-35B-A3B y sus caches KV.
- GPU recomendadas: NVIDIA B200 (Blackwell) es el hardware de referencia del entrenamiento y la evaluacion; el formato FP8 E4M3 y las caches MXFP8 estan orientados a esa generacion.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU consumer, y el objetivo de 35B MoE con 128K de contexto excede la VRAM de una GPU consumer individual.
- Opciones de despliegue: SGLang es el motor usado en las evaluaciones en vivo; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos de latencia o throughput; la mejora se expresa en tokens aceptados por bloque (3,6211 a 128K frente a 2,5645 de DFlash2 B8, +41,2%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion a 128K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFly2-QSA-Qwen4-35B-A3B-FP8 | 381,72 M | 128K | 3,6211 | Apache 2.0 | Hugging Face (aktor-lab) |
| DFlash2 B8 | No disponible | No disponible | 2,5645 | No disponible | SGLang en vivo (referencia de la model card) |
| MTP-3 | No disponible | No disponible | 2,3705 | No disponible | SGLang en vivo (referencia de la model card) |
| DFly2-QSA (BF16 maestro) | 381,72 M | 128K | 3,5957 (BF16/BF16 KV) | Apache 2.0 | Hugging Face (aktor-lab) |

La comparativa se limita a los borradores evaluados en la model card; no se dispone de datos de otros borradores de la misma categoria fuera de esa evaluacion.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B y un motor compatible (SGLang) para funcionar; no genera texto por si solo.
- Dependencia de caches QSA: el mecanismo de lectura de las capas 23, 27, 31, 35 y 39 con top-2.048 indices exige que el objetivo exponga esas caches; no es portable a otros modelos objetivo sin adaptacion.
- Idiomas limitados: la model card del objetivo declara solo ingles y chino; no hay evidencia de soporte en castellano.
- Riesgo de alucinacion: no aplica directamente al borrador, pero la calidad final depende del modelo objetivo; un borrador no corrige errores del objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los motores de inferencia utilizados.
- Repositorio recien creado (17 de diciembre de 2026) con 0 descargas y 0 likes: no hay validacion comunitaria independiente de los resultados reportados.
- Los benchmarks publicados miden aceptacion de tokens, no calidad de generacion; no hay datos de MMLU, HumanEval ni GSM8K.
- Hardware de referencia limitado a Blackwell B200: el rendimiento en otras arquitecturas de GPU no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FP8
- Version BF16 maestra: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B
- Version FITQ 6 bpw: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FITQ-6bpw
- Version EXL3 6 bpw: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-EXL3-6bpw
- Coleccion DFly2-QSA Qwen4-35B-A3B Drafters: https://huggingface.co/collections/aktor-lab/dfly2-qsa-qwen4-35b-a3b-drafters-6b23de91c3449e0c6c54e891
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Aktor Lab: https://aktorlab.com
- Perfil en X de Aktor Lab: https://x.com/AktorLab
- Perfiles de los autores en X: https://x.com/lasse_ai y https://x.com/niklaslenz_ai
