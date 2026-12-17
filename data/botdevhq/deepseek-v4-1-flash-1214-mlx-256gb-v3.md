# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v3

## Resumen

Bot.dev DeepSeek-V4.1-Flash-1214 (256 GB Mac Studio, v3, BG4v3) es una cuantizacion de terceros del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` publicada por el usuario `botdevhq` en Hugging Face, orientada a ejecucion local en Apple Silicon con 256 GB de memoria unificada (M5 Ultra). No se trata de un modelo entrenado desde cero, sino de una redistribucion cuantizada en formato MLX y `safetensors` del checkpoint original de DeepSeek de 512 GB, con el objetivo de reducir el peso en memoria a unos 212,83 GiB de carga GPU sin eliminar expertos.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion agresiva con codec propio (BG4v3, trellis de dos niveles) que mantiene los 384 expertos por capa, la torre de vision, las cabezas especulativas DSpark y la tabla Engram (189 GiB en SSD), con una longitud de contexto configurada de 256K. El autor reporta metricas de fidelidad frente al modelo original de 512 GB (KL aproximada, Top-1, flips de tokens confiables) y rendimiento en tokens por segundo sobre un Mac Studio de 256 GB.

Al tratarse de una publicacion de un tercero con 0 descargas y 0 likes en el momento de la consulta, la ficha debe leerse como documentacion de una cuantizacion experimental, no como una ficha oficial de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); el modelo base incluye torre de vision, cabezas especulativas DSpark y tabla Engram modular |
| Parametros totales | no disponible (el repo ocupa 129,1 GB; el payload GPU residente reportado es de 212,83 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K configurados |
| Tipos de cuantizacion | BG4v3 (trellis de dos niveles, 256 estados MSB-first, multiplicadores impares PCG64(20261216), desempaquetado algebraico 5/3 bits); expertos MXFP4 nativos en L0 y 88 expertos MXFP4 calientes por capa en L1-L39; niveles frios asimetricos 25/35 y 20/30 |
| Idiomas soportados | no disponibles (la model card menciona evaluaciones en EN, DE, FR, ES, IT, ZH, JA y KO) |
| Licencia | no disponible |
| Formato de pesos | safetensors (88 shards verificados, 212,83 GiB de payload GPU) + tabla `engram/` separada en SSD (189 GiB); libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` es un transformer con mezcla de expertos (MoE) del que esta publicacion no documenta detalles de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La model card de la cuantizacion tampoco aporta esa informacion, por lo que debe considerarse no disponible.

La innovacion tecnica de esta ficha es la cuantizacion. El autor describe un codec propio llamado BG4v3, un trellis de dos niveles con 256 estados MSB-first y desempaquetado algebraico de 5/3 bits por byte, con buffers contiguos `[coarse | lane-strided fine]`. La capa L0 mantiene los 384 expertos en MXFP4 nativo; en las capas L1-L39 se conservan 88 expertos MXFP4 "calientes" por capa junto a niveles frios asimetricos 25/35 y 20/30. No se elimina ningun experto (384/384 en todas las capas), se conservan las 259 claves de la torre de vision, las cabezas especulativas DSpark y la tabla Engram sin modificar, esta ultima almacenada en SSD con 0 asignacion de pesos en GPU. El modelo se ejecuta con `botdevhq/mlx-serve` (version `v26.12.4-botdev.4`) y un pool de memoria por defecto de 8 GiB.

## Capacidades

- Generacion de texto y conversacion multi-turno en contexto largo (hasta 256K configurados).
- Razonamiento y modo de pensamiento: la model card menciona cargas de trabajo con etiquetas think en la evaluacion de chat y codigo.
- Generacion de codigo: el autor reporta pruebas de Python greedy a 4K y buckets de codigo y herramientas en la evaluacion de fidelidad.
- Capacidades multilingues: evaluaciones en ingles, aleman, frances, espanol, italiano, chino, japones y coreano.
- Vision: la torre de vision se conserva intacta (259 claves), aunque no se detallan tareas concretas.
- Tool calling y function calling: no se documenta de forma explicita en la informacion disponible.
- Agentes y razonamiento multi-paso: no se documenta de forma explicita; se mencionan cabezas especulativas DSpark y decodificacion especulativa nativa.
- Ejecucion concurrente: el autor reporta 8 streams concurrentes en un unico Mac Studio de 256 GB.

## Casos de uso

- Inferencia local en Mac Studio de 256 GB: el modelo esta disenado para ejecutarse en Apple Silicon con memoria unificada, con 212,83 GiB de payload GPU y la tabla Engram en SSD, lo que permite servir un modelo de gran tamano sin GPU dedicada.
- Analisis de documentos largos: con 256K de contexto configurado y una prueba NIAH superada segun el autor, es adecuado para resumir, extraer y razonar sobre corpus extensos en una sola pasada.
- Generacion de codigo en local: el autor reporta 120,84 tok/s en Python greedy a 4K, lo que lo hace viable para asistentes de codigo en estaciones de trabajo Apple Silicon.
- Evaluacion de cuantizaciones: la ficha incluye metricas de fidelidad frente al modelo original de 512 GB (KL aproximada, Top-1, flips de tokens confiables), util para investigadores que comparan esquemas de cuantizacion.
- Servicio multiusuario ligero: con 8 streams concurrentes reportados (139,16 tok/s de pared en `c=8`), puede atender varias sesiones simultaneas en un unico equipo.
- Procesamiento multilingue: la evaluacion cubre EN, DE, FR, ES, IT, ZH, JA y KO, por lo que es adecuado para tareas de traduccion o atencion en varios idiomas.
- Prototipado de agentes con contexto largo: la combinacion de 256K de contexto y modo de pensamiento permite cadenas de razonamiento extensas, aunque el soporte de tool calling no esta documentado.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo original de 512 GB (sonda de 64 documentos, 1.470 posiciones validas comunes):

| Modelo 256 GB (vs Original 512 GB) | KL_LB (menor es mejor) | TV_LB (menor es mejor) | Top-1 | Top-5 | Flips confiables (p>=0,90, n=633) | Code & Tools (n=1.052) | EN & EU Prose/Math (n=285) | CJK (n=133) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bot.dev 256 GB (v3, BG4v3) | 0,0270 | 0,0550 | 92,18% | 99,46% | 0/633 (0,00%) | 91,25% | 94,04% | 95,49% |
| Bot.dev 256 GB (v2) | 0,0293 | 0,0582 | 92,11% | 99,32% | 0/633 (0,00%) | 91,16% | 93,68% | 96,24% |
| Bot.dev 256 GB (v1) | 0,1022 | 0,1109 | 86,26% | 98,30% | 4/633 (0,63%) | 84,89% | 89,12% | 90,98% |

Metricas de rendimiento en Apple M5 Ultra de 256 GB con `mlx-serve v26.12.4-botdev.4`:

| Metrica | v3 | v2 |
|---|---:|---:|
| Prefill 129K (tok/s) | 6.407,4 | 2.912,2 |
| TTFT 129K (s) | 20,12 | 44,26 |
| Decode a 129K (tok/s) | 104,98 | 86,81 |
| Decode solo, mediana (tok/s) | 100,76 | 84,51 |
| Python greedy 4K (tok/s) | 120,84 | 109,00 |
| Chat + think 4K (tok/s) | 107,32 | 82,64 |
| Throughput de pared `c=4` (tok/s) | 119,77 | 113,58 |
| Throughput de pared `c=8` (tok/s) | 139,16 | 140,30 |

Precision en contexto largo: el autor reporta 29/29 Top-1 y 0/14 flips confiables en 29 casos de contexto largo (posiciones 900, 1.150 y 1.400) frente a su linea base BF16-spine v3, con KL media de 0,0119 y mediana de 0,0049.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 212,83 GiB de payload GPU residente mas la tabla Engram de 189 GiB en SSD (0 asignacion en GPU); el autor reporta 217,08 GiB cableados tras NIAH a 129K.
- GPU recomendadas: Apple M5 Ultra con 256 GB de memoria unificada (Mac Studio). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo convencionales por el tamano del payload; esta disenado especificamente para Apple Silicon de 256 GB.
- Opciones de despliegue: `botdevhq/mlx-serve` (version `v26.12.4-botdev.4`) con pool de memoria por defecto de 8 GiB. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 129K a 6.407,4 tok/s con TTFT de 20,12 s; decode solo de 100,76 tok/s de mediana; 120,84 tok/s en Python greedy a 4K; 139,16 tok/s de pared con 8 streams concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bot.dev DeepSeek-V4.1-Flash-1214 256 GB v3 | no disponible | 256K | Top-1 92,18% vs original 512 GB; 100,76 tok/s solo en M5 Ultra | no disponible | Hugging Face (0 descargas) |
| Bot.dev DeepSeek-V4.1-Flash-1214 256 GB v2 | no disponible | 256K | Top-1 92,11%; 84,51 tok/s solo | no disponible | Hugging Face |
| Bot.dev DeepSeek-V4.1-Flash-1214 256 GB v1 | no disponible | 256K | Top-1 86,26%; 4/633 flips confiables | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 original (512 GB) | no disponible | no disponible | Referencia de fidelidad | no disponible | Hugging Face (modelo base) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las metricas reportadas por el autor.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. La licencia del modelo base tampoco se detalla en la informacion proporcionada.
- Las metricas de fidelidad (KL_LB, TV_LB) son cotas inferiores aproximadas calculadas sobre la interseccion top-20 de logprobs, no sobre el vocabulario completo; el autor lo advierte explicitamente.
- Las pruebas de rendimiento se realizan con un binario concreto (`mlx-serve v26.12.4-botdev.4`) y hardware concreto (M5 Ultra de 256 GB); no son extrapolables a otras configuraciones.
- Requiere 256 GB de memoria unificada y una tabla Engram de 189 GiB en SSD; no es desplegable en equipos con menos memoria.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- La cuantizacion es agresiva (codec BG4v3 con niveles frios asimetricos); aunque el autor reporta 0/633 flips confiables, existe degradacion medible frente al modelo original (Top-1 del 92,18%).
- El modelo base es de terceros y esta ficha no documenta su entrenamiento, datos ni procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de inferencia: https://github.com/botdevhq/mlx-serve
- Guia de instalacion: https://bot.dev/local
