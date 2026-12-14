# cdiamond/Qwen4-35B-A3B-1M-Operator-iMatrix-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-1M-Operator-iMatrix-NVFP4-MTP-GGUF es una cuantizacion GGUF de precision mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el desarrollador independiente cdiamond (Michal Piszczek). No se trata de un fine-tune: los pesos se derivan del checkpoint oficial en BF16, con diez tensores de atencion tomados del archivo Q8_0 oficial. El objetivo declarado es permitir trabajo de agente de larga duracion (horas) sobre una unica GPU de 24 GB, con contexto de hasta 1.040.384 tokens realmente ocupados y sin que la velocidad de decodificacion se desplome a medida que el contexto se llena.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token (la nomenclatura A3B indica parametros activos). Esta cuantizacion emplea un presupuesto de 3,72 bits por peso (15,18 GiB de pesos), calibracion iMatrix, mezcla de precisiones (NVFP4 combinado con Q8_0 y otras), una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla n-gram de 13,11 GiB en RAM de sistema.

La relevancia actual reside en la combinacion de tres factores: contexto de un millon de tokens en hardware de consumo profesional, decodificacion sostenida por encima de 140 tok/s al llenar el contexto completo y un consumo energetico moderado (106 W en las mediciones principales). El precio a pagar es la dependencia de un fork propio de llama.cpp y un rendimiento inferior en perplejidad frente a cuantizaciones estandar como Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con cabeza MTP y cabeza DFlash2 |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B por token (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.040.384 tokens (medidos con cache llena) |
| Tipos de cuantizacion | GGUF de precision mixta a 3,72 bits por peso; NVFP4, Q8_0, Q4_0 (cache K/V), Q5_0 (tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 31.686.409.920 bytes, 29,5 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Esta cuantizacion anade dos cabezas auxiliares empaquetadas en el mismo GGUF: una cabeza MTP (multi-token prediction) expuesta como vista `::mtp`, que actua como drafter para decodificacion especulativa con un token borrador, y una cabeza DFlash2 expuesta como vista `::dflash`. Ademas incluye una tabla n-gram de 13,11 GiB en Q5_0 que reside en RAM de sistema.

El proceso de cuantizacion parte del checkpoint oficial en BF16, salvo diez tensores de atencion cuyos datos Q8_0 provienen del archivo Q8_0 oficial. El autor aporta el presupuesto de bits, la calibracion (corpus descrito en `recipe/corpus-manifest.json`, sin contenido publicado) y parte del trabajo sobre el motor de inferencia. El resultado es un archivo de 3,72 bits por peso con 15,18 GiB de pesos en GPU. La decodificacion especulativa via MTP aporta, segun las mediciones del autor, entre un 41 % y un 48 % de velocidad de decodificacion adicional y reduce aproximadamente un tercio la energia por token en comparacion con la ejecucion sin drafter.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen4-35B-A3B.
- Contexto extremadamente largo: hasta 1.040.384 tokens ocupados en cache, adecuado para repositorios completos, historiales de herramientas y conversaciones prolongadas en un unico contexto.
- Trabajo de agente de larga duracion (agentic): el perfil esta optimizado para sesiones de horas sobre una sola tarjeta pequena.
- Decodificacion especulativa mediante cabeza MTP con un token borrador, que acelera la generacion.
- Salida JSON bien formada cuando se usa una gramatica JSON (en la prueba de recall a 1M el autor reporta 15 de 15 con gramatica).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo de larga duracion: cargar un repositorio completo, su historial de git y la salida de herramientas en un unico contexto de hasta 1M de tokens, manteniendo decodificacion por encima de 140 tok/s al final del contexto; adecuado para tareas de refactorizacion o auditoria que requieren coherencia a lo largo de muchas iteraciones.
- Sesiones de operador unico en estacion de trabajo: el perfil esta disenado para un solo usuario con cuatro slots de 24K de historial cada uno (334 tok/s agregados, 84,7 por flujo), lo que encaja en un puesto de trabajo individual con una GPU de 24 GB y 64 GB de RAM de sistema.
- Analisis de documentos extensos: procesar contratos, expedientes o bases de conocimiento de cientos de miles de tokens sin truncar, gracias al contexto medido de 1M y a los tiempos de primer token de 0,53 s en el extremo del contexto.
- Generacion estructurada con gramatica JSON: pipelines que requieren salida JSON validada mediante gramatica, donde el autor reporta 15 de 15 en la prueba de recall a 1M con gramatica JSON aplicada.
- Despliegue en hardware de bajo consumo: entornos con limite de potencia (70 W nominales de la tarjeta medida) donde el consumo por token importa, con 0,61 J por token a 1M y 70 W.
- Prototipado e investigacion de contexto largo: banco de pruebas para experimentos que necesitan contexto de un millon de tokens en una sola GPU consumer profesional, con scripts de medicion incluidos en `bench/`.
- Inferencia por lotes pequenos en local: escenarios de un solo operador o pocos flujos concurrentes, no para servicio multiusuario a gran escala (para ello el autor recomienda vLLM o SGLang).

## Benchmarks y rendimiento

Mediciones del autor sobre una NVIDIA RTX PRO 4000 Blackwell SFF (24 GB, 106 W, 432 GB/s), con MTP de un token borrador, cache K/V en Q4_0, prompts en prosa inglesa y 1.024 tokens generados; medianas de tres prompts por longitud:

| Tokens en cache | Decodificacion | Decodificacion, siguiente turno | Primer token, siguiente turno | VRAM libre minima |
|---|---:|---:|---:|---:|
| 260.096 | 155,5 tok/s | 155,0 tok/s | 0,24 s | 5.555 MiB |
| 522.240 | 151,3 tok/s | 149,3 tok/s | 0,34 s | 3.709 MiB |
| 1.040.384 | 142,0 tok/s | 143,2 tok/s | 0,53 s | 18,7 MiB |

El mismo archivo a distintos limites de potencia (mismas frecuencias, sesion del 11 de diciembre):

| Limite de potencia | Decodificacion a 24K | Decodificacion a 1M | Energia por token a 1M |
|---|---:|---:|---:|
| 70 W (nominal) | 138,7 tok/s | 114,4 tok/s | 0,61 J |
| 106 W | 161,6 tok/s | 141,8 tok/s | 0,74 J |
| 120 W | 164,4 tok/s | 144,9 tok/s | 0,80 J |

Sin el drafter, a 120 W, el archivo decodifica a 111,1 tok/s a 24K y 102,5 tok/s a 1M (1,05 y 1,16 J por token): el MTP anade entre un 41 % y un 48 % de decodificacion y reduce cerca de un tercio la energia por token. En perplejidad, el autor reporta 7,89 en WikiText-2 frente a 7,56 de la cuantizacion oficial Q4_K_M (que es 4,7 GiB mas grande). En una prueba de lectura en ingles, una variante anterior devolvio JSON bien formado 81 veces de 100, frente a 92 del Q4_K_M oficial; con gramatica JSON, la prueba de recall a 1M obtuvo 15 de 15. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 15,18 GiB de pesos en GPU mas la cabeza MTP y la cache K/V; el autor reporta 18,7 MiB de VRAM libre minima con 1.040.384 tokens en cache sobre una tarjeta de 24 GB.
- RAM de sistema: 64 GB recomendados; la tabla n-gram (13,11 GiB en Q5_0) reside en RAM de host y se mantiene residente con `pin-ngram.py`.
- GPU recomendadas: NVIDIA RTX PRO 4000 Blackwell SFF de 24 GB es la plataforma medida; el autor indica que una tarjeta con mas ancho de banda (RTX 3090, 936 GB/s; RTX 5090, 1.792 GB/s) deberia ser mas rapida con el mismo archivo, aunque no publica mediciones en ellas.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas; el autor solo midio una tarjeta de 24 GB y advierte que no ha probado nada menor.
- Despliegue: requiere el fork de llama.cpp del autor (`github.com/pich/llama.cpp`, rama `qwen4-1m-24gb`), compilado manualmente; no hay variante cargable en llama.cpp estandar, LM Studio ni Ollama. El script `run-qwen4-1m.sh` arranca `llama-server` con los perfiles `1m`, `512k` o `1m-nodraft`. Para servicio multiusuario el autor recomienda vLLM o SGLang.
- Latencia y throughput: 155,5 tok/s a 260K, 151,3 a 522K y 142,0 a 1M (106 W); primer token de 0,24 s, 0,34 s y 0,53 s respectivamente; cuatro slots de 24K alcanzan 334 tok/s agregados (84,7 por flujo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta cuantizacion (Operator 1M) | 35B totales / 3B activos | 1.040.384 tokens medidos | 7,89 | 15,18 GiB (3,72 bpw) | Apache 2.0 | Requiere fork de llama.cpp |
| Q4_K_M oficial de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 7,56 | 19,88 GiB (4,7 GiB mas) | Apache 2.0 | llama.cpp estandar |
| Q8_0 oficial de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Apache 2.0 | llama.cpp estandar |

La comparacion con modelos de otros fabricantes de la misma categoria (MoE de 30-40B totales con pocos parametros activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un fork no estandar de llama.cpp: el archivo no carga en llama.cpp estandar, LM Studio ni Ollama; exige compilar el fork del autor.
- Perplejidad superior a la cuantizacion oficial Q4_K_M (7,89 frente a 7,56 en WikiText-2), aunque con 4,7 GiB menos de pesos.
- Salida JSON menos fiable sin gramatica: una variante anterior devolvio JSON bien formado 81 de 100 veces frente a 92 del Q4_K_M oficial; se recomienda usar gramatica JSON en produccion.
- Perfil optimizado para un solo operador: cuatro slots de 24K alcanzan 334 tok/s agregados (84,7 por flujo); no es adecuado para servir muchos usuarios concurrentes, para lo que el autor recomienda vLLM o SGLang.
- Solo medido en una GPU de 24 GB (RTX PRO 4000 Blackwell SFF); no hay datos para tarjetas con menos VRAM ni para otras arquitecturas.
- Requiere 64 GB de RAM de sistema para mantener residente la tabla n-gram.
- Idiomas soportados no documentados en la informacion disponible; las mediciones se hicieron con prompts en prosa inglesa.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre la paridad con el modelo base en tareas distintas de las medidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cdiamond/Qwen4-35B-A3B-1M-Operator-iMatrix-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo tecnico del autor: https://piszczek.pl/blog/qwen4-35b-a3b-1m-context-24gb-gpu
- Perfil del autor: https://piszczek.pl/michal-piszczek
- Fork de llama.cpp requerido: https://github.com/pich/llama.cpp/tree/qwen4-1m-24gb
