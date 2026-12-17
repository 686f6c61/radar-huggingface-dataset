# aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FITQ-6bpw

## Resumen

DFly2-QSA-Qwen4-35B-A3B-FITQ-6bpw es la version cuantizada a 6 bits (6,00 bpw, formato `t6` de FITQ) de DFly2-QSA, un drafter especulativo block-parallel de 381,72 millones de parametros desarrollado por Aktor Lab para el modelo objetivo Qwen/Qwen4-35B-A3B. No es un modelo generativo autonomo: es un modelo auxiliar que propone bloques de tokens (B = 8, 7 propuestas) que el modelo objetivo verifica, acelerando la decodificacion sin alterar su distribucion de salida.

Su innovacion principal es que lee directamente las caches QSA dispersas de las cinco capas superiores del objetivo (capas 23, 27, 31, 35 y 39, con los 2.048 indices top) en lugar de mantener su propio historial KV. Esto elimina el colapso de aceptacion que sufren los drafters block-parallel en contextos largos: mantiene 3,6211 tokens aceptados por bloque a 128K de contexto, un 41,2 % mas que DFlash2 B8 en SGLang, con 0 bytes de cache KV persistente del drafter.

La variante FITQ 6bpw reduce el peso de 763,45 MB (BF16) a 286,68 MB (-62,45 %), con un error relativo L2 del 1,7525 % y similitud coseno de 0,999846 frente a los pesos maestros. Esta pensado para despliegues en GPU Blackwell (B200) con TensorFold, y su licencia Apache 2.0 facilita la integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo block-parallel (DFly2-QSA) con lectura de caches QSA dispersas del objetivo; etiquetas think no aplicables |
| Parametros totales | 381.719.553 (381,72 M) |
| Parametros activos | No disponible (no es MoE; el modelo objetivo Qwen4-35B-A3B si es MoE) |
| Longitud de contexto | 128K (validado hasta 128K en el benchmark eval_200) |
| Tipos de cuantizacion | FITQ 6,00 bpw (formato t6, trellis); existen variantes BF16, FP8 E4M3 y EXL3 6,00 bpw en la coleccion |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `drafter.fitq` (286.678.080 bytes) para TensorFold; BF16 en safetensors en el repo maestro |

## Arquitectura y entrenamiento

DFly2-QSA es un drafter especulativo de tipo block-parallel con un tamano de bloque B = 8 (7 tokens propuestos por paso). A diferencia de los drafters independientes, no dispone de cache KV de historial propio (zero-history-KV): en cada paso lee las caches QSA (attention dispersa) de las capas 23, 27, 31, 35 y 39 del modelo objetivo congelado Qwen4-35B-A3B, tomando los 2.048 indices top de cada una. Esta dependencia directa del estado interno del objetivo es lo que le permite mantener la tasa de aceptacion en contextos largos, donde los drafters convencionales degradan su rendimiento.

El modelo se entreno desde cero en una unica NVIDIA B200 (paso 23.500 en los pesos maestros BF16). La cuantizacion FITQ 6,00 bpw aplica un esquema trellis de 6 bits por peso sobre las 43 matrices del drafter, con normas y cabezas de atencion almacenadas en BF16 bit-exacto (30/30). La verificacion independiente reporta 1,7525 % de error relativo L2 y 0,999846 de similitud coseno; en ejecucion real con TensorFold en RTX PRO 6000 (8K, c=1) se observa KL = 0,0 frente al objetivo sobre 128 x 248.320 logits, aceptacion identica de 79/313 (25,24 %) en 48 rondas y 420 MiB menos de VRAM pico (24.746 -> 24.326 MiB). No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion especulativa de tokens: propone bloques de 8 tokens (7 propuestas) que el modelo objetivo Qwen4-35B-A3B verifica en paralelo.
- Decodificacion especulativa de largo contexto: mantiene 3,6211 tokens aceptados por bloque a 128K, con una caida short-to-long de solo -0,1260 tokens/bloque (8,2 veces menor que DFlash2).
- Cero cache KV de historial del drafter: no consume memoria adicional por contexto acumulado.
- Compatibilidad con cuantizacion mixta: funciona con KV del objetivo en FP8 o BF16 (mejor resultado global con MXFP8 / FP8 KV: 3,8367).
- Integracion con SGLang y TensorFold: disenado para ejecutarse junto al objetivo en pipelines de inferencia existentes.
- Soporte multilingue heredado del objetivo: ingles y chino.
- No dispone de tool calling, vision, audio ni modo de razonamiento propio: su unica funcion es acelerar la generacion del modelo objetivo.

## Casos de uso

- Servicio de chat de largo contexto en produccion: al mantener 3,6211 tokens aceptados por bloque a 128K, el drafter acelera respuestas sobre documentos extensos sin la degradacion tipica de los drafters block-parallel, lo que reduce la latencia percibida en asistentes con ventanas de 32K-128K.
- Despliegue en GPU Blackwell (B200): el formato FITQ 6bpw y la integracion con TensorFold estan optimizados para B200, permitiendo servir Qwen4-35B-A3B con decodificacion especulativa y 420 MiB menos de VRAM pico que la version BF16.
- Reduccion de coste por token en inferencia de alto volumen: al proponer 7 tokens por paso con una tasa de aceptacion del 25,24 % (79/313) verificada en vivo, se disminuye el numero de pasos de decodificacion del objetivo y, con ello, el coste computacional por respuesta.
- Pipelines de generacion de codigo y documentacion tecnica: el drafter acelera la salida de Qwen4-35B-A3B en tareas de completado de codigo y redaccion larga, donde la aceptacion sostenida en contextos de 4K-8K (3,6910-4,1047 tokens/bloque) es especialmente relevante.
- Evaluacion comparativa de drafters: el benchmark eval_200 y las cifras por rango de contexto (1K-4K, 4K-8K, 32K, 64K, 128K) permiten usar este modelo como referencia para medir el impacto de la cuantizacion FITQ frente a BF16, FP8 y EXL3 en tareas de aceptacion.
- Integracion en infraestructura SGLang existente: al ser compatible con SGLang y con el objetivo Qwen4-35B-A3B, se puede incorporar como drafter en despliegues ya operativos sin reentrenar el modelo principal.
- Investigacion en decodificacion especulativa: la arquitectura zero-history-KV con lectura de caches QSA dispersas sirve como base para experimentos sobre drafters que dependen del estado interno del objetivo en lugar de historial propio.

## Benchmarks y rendimiento

Resultados de aceptacion (tokens aceptados por bloque) en el benchmark eval_200 con 1x NVIDIA B200, greedy T=0, B=8:

| Drafter / Precision | Overall | Short | Long | 1K-4K | 4K-8K | 32K | 64K | 128K |
|---|---|---|---|---|---|---|---|---|
| DFly2-QSA (MXFP8 / FP8 KV) | 3,8367 | 3,9000 | 3,7740 | 4,1047 | 3,6910 | 3,8537 | 3,8382 | 3,6211 |
| DFly2-QSA (MXFP8 / BF16 KV) | 3,8400 | 3,9076 | 3,7731 | 4,1074 | 3,7037 | 3,8859 | 3,8511 | 3,5703 |
| DFly2-QSA (BF16 / FP8 KV) | 3,8065 | 3,8662 | 3,7473 | 4,0523 | 3,6763 | 3,8329 | 3,8364 | 3,5618 |
| DFly2-QSA (BF16 / BF16 KV) | 3,8284 | 3,8963 | 3,7613 | 4,1126 | 3,6755 | 3,8543 | 3,8241 | 3,5957 |
| DFlash2 B8 (SGLang, n=200) | 3,1618 | 3,6782 | 2,6453 | 3,7133 | 3,6431 | 2,6505 | 2,7161 | 2,5645 |
| MTP-3 (SGLang, n=200) | 2,4295 | 2,4689 | 2,3900 | 2,4770 | 2,4608 | no disponible | no disponible | no disponible |

Verificacion de la cuantizacion FITQ 6bpw frente a BF16:

| Metrica | FITQ 6bpw | Referencia BF16 |
|---|---|---|
| Error relativo L2 (43 matrices) | 1,7525 % | 0 % |
| Similitud coseno | 0,999846 | 1,0 |
| Normas y cabezas BF16 | 30/30 bit-exactas | 30/30 |
| Tamano de pesos | 286,68 MB | 763,45 MB |
| Reduccion de tamano | -62,45 % | - |
| KL objetivo (TensorFold, 8K c=1) | 0,0 | 0,0 |
| Aceptacion (48 rondas) | 79/313 (25,24 %) | 79/313 (25,24 %) |
| VRAM pico (RTX PRO 6000) | 24.326 MiB | 24.746 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un drafter y no un generador autonomo.

## Requisitos de hardware

- VRAM estimada para el drafter: 286,68 MB de pesos en FITQ 6bpw; 382,34 MB en FP8; 763,45 MB en BF16. El consumo total depende del modelo objetivo Qwen4-35B-A3B.
- GPU recomendadas: NVIDIA B200 (entrenamiento y evaluacion principal), RTX PRO 6000 (verificacion en vivo con TensorFold, 8K c=1, VRAM pico 24.326 MiB).
- Cabe en GPU consumer: no hay datos publicados sobre ejecucion en RTX 4090 u otras GPU consumer; la verificacion disponible se realizo en RTX PRO 6000 y B200.
- Opciones de despliegue: TensorFold (libreria nativa del formato `drafter.fitq`) y SGLang (usado en las evaluaciones con DFlash2 y MTP-3). No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; se reporta la aceptacion de 3,6211 tokens/bloque a 128K y 79/313 (25,24 %) en 48 rondas, que determinan la aceleracion efectiva sobre el objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion 128K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFly2-QSA FITQ 6bpw (este) | 381,72 M | 128K | 3,6211 tok/bloque | Apache 2.0 | Hugging Face (aktor-lab) |
| DFly2-QSA BF16 (maestro) | 381,72 M | 128K | 3,5957 tok/bloque (BF16/BF16 KV) | Apache 2.0 | Hugging Face (aktor-lab) |
| DFlash2 B8 | no disponible | 128K | 2,5645 tok/bloque | no disponible | SGLang (referencia en eval_200) |
| MTP-3 | no disponible | no disponible | no disponible | no disponible | SGLang (referencia en eval_200) |

La variante FITQ 6bpw iguala o supera ligeramente la aceptacion de la version BF16 en el rango 128K (3,6211 frente a 3,5957 con KV BF16) con un 62,45 % menos de peso, y supera a DFlash2 B8 en 1,0566 tokens/bloque a 128K. No se dispone de datos de parametros ni licencia de DFlash2 y MTP-3 en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del objetivo: el drafter solo funciona con Qwen/Qwen4-35B-A3B y requiere acceso a las caches QSA de las capas 23, 27, 31, 35 y 39; no es utilizable con otros modelos.
- No es un modelo autonomo: no genera respuestas por si mismo ni puede usarse sin el modelo objetivo y un motor de decodificacion especulativa compatible (TensorFold o SGLang).
- Idiomas limitados: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: aunque el drafter propone tokens, la verificacion del objetivo preserva la distribucion de salida (KL = 0,0 verificado), por lo que el riesgo de alucinacion es el del modelo objetivo, no del drafter.
- Sesgos: no se documentan sesgos especificos del drafter en la informacion disponible; hereda los del modelo objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Requisitos de hardware especificos: el formato `drafter.fitq` requiere la libreria TensorFold; no hay soporte documentado para llama.cpp, Ollama o vLLM.
- Caveat de produccion: la aceptacion reportada (25,24 %) corresponde a una configuracion concreta (RTX PRO 6000, 8K, c=1, 48 rondas); el rendimiento real dependera del hardware, la carga y el rango de contexto.
- Sin datos de benchmarks estandar: al ser un drafter, no hay resultados de MMLU, HumanEval o GSM8K que permitan compararlo con modelos generativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FITQ-6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo maestro BF16: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-FP8
- Variante EXL3 6bpw: https://huggingface.co/aktor-lab/DFly2-QSA-Qwen4-35B-A3B-EXL3-6bpw
- Coleccion de drafters: https://huggingface.co/collections/aktor-lab/dfly2-qsa-qwen4-35b-a3b-drafters-6b23de91c3449e0c6c54e891
- Libreria TensorFold: https://github.com/aktor-lab/TensorFold
- Web de Aktor Lab: https://aktorlab.com
- Perfil en X: https://x.com/AktorLab
- Perfiles de autores: https://x.com/lasse_ai y https://x.com/niklaslenz_ai
