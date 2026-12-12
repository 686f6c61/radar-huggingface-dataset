# jonpark0/Qwen2.5-0.5B-Instruct-krafla

## Resumen

Qwen2.5-0.5B-Instruct-krafla es una conversion cuantizada del modelo Qwen/Qwen2.5-0.5B-Instruct, publicada por jonpark0, para su uso con Krafla, un runtime de inferencia en C11 sin dependencias externas disenado para ejecucion exclusiva en CPU sobre x86-64 (SSE2 hasta AVX-512 VNNI) y ARM (ARMv7 NEON hasta i8mm y SVE). No se trata de un modelo nuevo ni de un reentrenamiento: los pesos, la arquitectura y el comportamiento derivan integramente del modelo base de Alibaba Qwen.

El interes de esta publicacion es practico: ofrece los mismos pesos en tres variantes cuantizadas (Q4_0 completa, Q4_0 mixta con capas emb/v/o/down en Q8_0, y Q8_0 completa) en un formato propietario `.mlb`, junto con el tokenizador en `.mlt`. El objetivo es permitir inferencia de un modelo de 0,5 mil millones de parametros en hardware sin GPU, con velocidades medidas de hasta 155 tok/s en decodificacion sobre un AMD EPYC con build AVX2 y 4 hilos.

Es relevante para desarrolladores que necesitan desplegar un modelo conversacional pequeno en entornos con CPU unicamente (edge, servidores sin acelerador, CI, entornos embebidos x86/ARM) y que valoran un binario sin dependencias frente a stacks como llama.cpp u Ollama. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32768 posiciones registradas en los ficheros; 4096 por defecto en `ml_run`/`ml_server` (configurable con `--ctx N`) |
| Tipos de cuantizacion | Q4_0 (4,5 bits/peso), Q4_0 mixta con `emb,v,o,down` en Q8_0, Q8_0 (8,5 bits/peso); escalas f16 por bloque de 32 pesos |
| Idiomas soportados | no disponible (la model card no los detalla; heredados del modelo base Qwen2.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlb` (formato propio de Krafla); tokenizador en `.mlt` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only denso de 0,5 mil millones de parametros. Esta publicacion no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO); esos detalles corresponden a la model card de Qwen. Lo unico documentado aqui es el proceso de conversion: los pesos se obtuvieron a partir de los safetensors del modelo base con Krafla 0.8.0 (commit `0b527a0`) el 2026-11-03, mediante las herramientas `convert_tokenizer.py` y `convert.py`.

La innovacion tecnica de esta ficha no esta en el modelo sino en el runtime y el formato de cuantizacion. Q4_0 y Q8_0 almacenan una escala f16 por cada bloque de 32 pesos, lo que resulta en 4,5 y 8,5 bits por peso respectivamente. La variante mixta mantiene en Q8_0 las matrices de embedding, proyeccion de valor, proyeccion de salida y proyeccion down, mientras el resto va en Q4_0, lo que reduce la perplejidad de 21,73 a 20,00 a costa de subir el tamano de 265 MiB a 391 MiB. El runtime Krafla selecciona automaticamente la build mas capable que soporte la CPU (SSE2, AVX2, AVX-512 VNNI, NEON, i8mm, SVE) y expone un servidor compatible con la API de OpenAI.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat Qwen (`--chat qwen`).
- Razonamiento basico e instrucciones en lenguaje natural, limitado por el tamano de 0,5B del modelo base.
- Generacion de codigo y matematicas sencillas, con calidad propia de un modelo de 0,5B (no comparable a modelos de 7B o superiores).
- Inferencia exclusiva en CPU, sin GPU ni dependencias externas, en x86-64 y ARM.
- Servidor HTTP compatible con la API de OpenAI (`/v1`) mediante `ml_server`.
- Contexto configurable hasta 32768 posiciones (4096 por defecto) mediante `--ctx N`, que dimensiona la KV cache.
- Capacidades multilingues: no documentadas en esta publicacion; dependen del modelo base Qwen2.5.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta model card.

## Casos de uso

- Despliegue en servidores sin GPU: el modelo corre en CPU con builds optimizadas para SSE2 hasta AVX-512 VNNI, lo que permite montar un endpoint de chat compatible con OpenAI en maquinas sin acelerador.
- Entornos edge y embebidos x86/ARM: con 265 MiB en Q4_0 y builds para ARMv7 NEON, i8mm y SVE, es viable en dispositivos ARM de gama media y en placas x86 de bajo consumo.
- CI/CD y pruebas automatizadas: al ser un binario sin dependencias, se puede incluir en pipelines para validar integraciones con la API de OpenAI sin coste de GPU ni servicios externos.
- Prototipado rapido de aplicaciones conversacionales: `ml_server` expone `/v1` en localhost, lo que permite apuntar SDKs de OpenAI contra el modelo para desarrollar y depurar la logica de la aplicacion antes de pasar a un modelo mayor.
- Asistentes locales de bajo consumo: tareas de clasificacion, resumen corto, reescritura o respuestas FAQ con contexto de 4096 tokens, donde la latencia de 155 tok/s en decodificacion es suficiente para interaccion en tiempo real.
- Evaluacion comparativa de cuantizaciones: las tres variantes (Q4_0, Q4_0 mixta, Q8_0) con perplejidad medida en wikitext-2 permiten estudiar el compromiso tamano/calidad en un modelo pequeno antes de aplicar la misma estrategia a modelos mayores.
- Educacion e investigacion en inferencia CPU: el codigo y los formatos documentados (bloques de 32 pesos con escala f16) sirven como referencia para estudiar tecnicas de cuantizacion y kernels SIMD.

## Benchmarks y rendimiento

Datos medidos por el autor en un GitHub runner (AMD EPYC 9V45, 4 hilos, build AVX2). Perplejidad sobre wikitext-2, 4 chunks de 512 tokens. Velocidad con `ml_bench -n 128` (128 tokens de prompt y 128 decodificados).

| Fichero | Pesos | Tamano | Perplejidad | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|---:|---:|
| `Qwen2.5-0.5B-Instruct-Q4_0.mlb` | Q4_0, todas las matrices 4-bit | 265 MiB | 21,73 | 744 | 155,1 |
| `Qwen2.5-0.5B-Instruct-Q4_0-mixed.mlb` | Q4_0 con `emb,v,o,down` en Q8_0 | 391 MiB | 20,00 | 623 | 109,1 |
| `Qwen2.5-0.5B-Instruct-Q8_0.mlb` | Q8_0, todas las matrices 8-bit | 501 MiB | 19,04 | 469 | 82,5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La perplejidad solo es comparable entre ficheros del mismo modelo.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU. El consumo de RAM ronda el tamano del fichero mas la KV cache (265 MiB en Q4_0, 391 MiB en Q4_0 mixta, 501 MiB en Q8_0, mas el coste de la cache segun `--ctx`).
- CPU: x86-64 con SSE2 como minimo, con builds optimizadas para AVX2 y AVX-512 VNNI; ARM con ARMv7 NEON como minimo, hasta i8mm y SVE.
- GPU: no se usa GPU en ningun caso; no hay soporte CUDA, ROCm ni Metal documentado.
- Consumer: cabe en cualquier PC actual y en muchas placas ARM; los 265 MiB de Q4_0 lo hacen viable incluso en dispositivos con poca RAM.
- Despliegue: binarios `ml_run` (CLI) y `ml_server` (API OpenAI en `http://127.0.0.1:8080/v1`) de las releases de Krafla 0.8.0 o superior para Linux x86-64, AArch64, ARMv7 y Windows x86-64.
- Latencia y throughput: medidos en AMD EPYC 9V45 con 4 hilos y AVX2; 744 tok/s de prefill y 155,1 tok/s de decode en Q4_0, 623/109,1 en Q4_0 mixta y 469/82,5 en Q8_0. El rendimiento variara segun CPU e ISA disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-krafla | 0,5B | 32768 (4096 por defecto) | `.mlb` / Krafla (CPU) | Apache 2.0 | Cuantizado Q4_0/Q8_0, sin dependencias, x86 y ARM |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32768 | safetensors / Transformers, vLLM | Apache 2.0 | Modelo original en precision completa; requiere framework Python |
| Qwen2.5-0.5B-Instruct en GGUF (llama.cpp) | 0,5B | 32768 | GGUF / llama.cpp | Apache 2.0 | Alternativa CPU mas extendida; el autor publica una comparativa en `docs/benchmarks.md` |
| SmolLM2-360M-Instruct | 0,36B | 8192 (segun variante) | safetensors / GGUF | Apache 2.0 | Alternativa de tamano similar orientada a edge |

No se dispone de datos de benchmarks de calidad comparativos en la informacion proporcionada; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Modelo de 0,5B: la calidad de razonamiento, codigo y matematicas es limitada; no es adecuado para tareas que requieran precision alta sin verificacion.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion Q4_0 (perplejidad 21,73 frente a 19,04 en Q8_0).
- La variante Q4_0 mixta mejora la perplejidad a 20,00 a costa de un 47 % mas de tamano; conviene elegirla si la RAM lo permite.
- El contexto por defecto es 4096 posiciones aunque los ficheros registren 32768; ampliarlo con `--ctx N` incrementa el uso de memoria de la KV cache.
- Idiomas soportados no documentados en esta publicacion; el rendimiento fuera de ingles y chino dependera del modelo base.
- Formato `.mlb` propietario: no es compatible con llama.cpp, vLLM, TGI ni Ollama; requiere los binarios de Krafla.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; no obstante, el autor no ofrece garantias sobre el runtime ni sobre la calidad de la cuantizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpark0/Qwen2.5-0.5B-Instruct-krafla
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Guia de usuario de Krafla: https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
- Commit de conversion: https://github.com/JonPark0/krafla/commit/0b527a04aebd4234ed3c2197bfbb0248a1628ac7
