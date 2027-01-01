# DotEngram/engram-1

## Resumen

`engram-1` es un encoder de recuperacion de memoria en ingles desarrollado por DotEngram, disenado como pieza por defecto de su sistema local-first de memoria para agentes de IA. No es un modelo generativo: es un encoder de embeddings de 256 dimensiones que busca y empareja reglas guardadas por significado, empaquetado en un unico fichero de 20,7 MB en formato propietario `EGB1` junto con un tokenizador WordPiece de 30.522 tokens.

El pack se completa con un segundo fichero de 1.036 bytes (`engram-1.wi.bin`, formato `WI2F`), una puerta de escritura de memoria que clasifica en tres bandas (ignorar, preguntar antes de guardar o guardar automaticamente) y que actua como filtro frente a inyecciones de prompt. Todo el pipeline corre en CPU con el runtime Pure-Rust `dotengram v1.0.0`, sin Python, ONNX ni GPU.

Su relevancia radica en el perfil de despliegue: unos 3,7 ms por embedding, 4,2-5,9 ms de recuperacion hibrida extremo a extremo sobre 120 slots y 11,8 MiB de RSS maximo. Deriva de `MongoDB/mdbr-leaf-ir` (LEAF, ACL 2026) mediante destilacion de activaciones y logprobs de `DeepSeek-R1-0528-Qwen3-8B` y `DeepSeek-V4.1-Flash-1214`, model souping en espacio de pesos, proyeccion a 256 dimensiones y cuantizacion 4/8 bits. El repo de Hugging Face figura con 0 GB y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para recuperacion (derivado de MongoDB/mdbr-leaf-ir), con embeddings de 8 bits, pesos de transformer en 4 bits con grupos de 32 y tokenizador WordPiece de 30.522 tokens; proyeccion final a 256 dimensiones |
| Parametros totales | No disponible (model card no declara recuento de parametros; el fichero de pesos ocupa 20.672.276 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits para embeddings y 4 bits (group-32) para pesos del transformer, empaquetados en formato `EGB1` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `EGB1` (encoder, fichero `engram-1.engram.model`) y `WI2F` (puerta de escritura, fichero `engram-1.wi.bin`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

`engram-1` es un encoder de recuperacion (Memory Retrieval Encoder) que transforma texto en embeddings de 256 dimensiones para busqueda semantica sobre una memoria de reglas guardadas. Parte de `MongoDB/mdbr-leaf-ir` (MongoDB Research, LEAF, ACL 2026), sobre el que DotEngram aplica destilacion de activaciones internas y logprobs usando `DeepSeek-R1-0528-Qwen3-8B` (MIT) y `DeepSeek-V4.1-Flash-1214` como profesores offline, seguida de model souping en espacio de pesos, reduccion de dimensionalidad a 256 dimensiones y cuantizacion 4/8 bits en el formato `EGB1`. El fichero incluye tokenizador y pesos en un unico artefacto de 20,7 MB.

El sistema se completa con una puerta de escritura de 1.036 bytes en formato `WI2F`, un clasificador de tres clases (Ignore / Ask First / Auto-Save) endurecido contra red team. En la card se documentan tasas de 0/56 auto-guardados falsos en un suite adversarial de 56 prompts y 0/40 auto-guardados por inyeccion en un suite de 240 prompts. No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados; tampoco se declara uso de RLHF o DPO. La innovacion principal es el empaquetado binario propio (`EGB1`/`WI2F`) y el runtime Pure-Rust con AVX2 que ejecuta recuperacion hibrida sin dependencias nativas.

## Capacidades

- Recuperacion semantica de reglas y memorias guardadas en ingles, con abstencion explicita ante consultas fuera de dominio.
- Clasificacion write-intent en tres bandas: ignorar, preguntar al usuario antes de guardar o guardar automaticamente.
- Filtrado de inyecciones de prompt en la ruta de escritura de memoria (0/40 auto-guardados en el suite de 240 prompts).
- Deteccion de negacion y polaridad en la consulta (30/30 en el suite especifico).
- Robustez frente a erratas, jerga y shorthand (14/14 en el suite de 14 consultas de movil).
- Separacion cruda de embeddings: AUROC coseno de 0,9196 y 0/200 falsos positivos fuera de tema con umbral 0,44.
- Soporte multi-hop: 4/4 cadenas en el benchmark Meridian 132.
- Gestion de memoria con marcas de expiracion, reemplazo, futuro y scope (0 fugas en el suite Meridian 132).
- No soporta generacion de texto, tool calling, razonamiento generativo, vision ni audio: es exclusivamente un encoder mas una puerta clasificadora.

## Casos de uso

- Memoria persistente de agente en local: el agente guarda reglas y preferencias del usuario mediante la puerta de escritura y las recupera en turnos posteriores; el runtime Pure-Rust con 11,8 MiB de RSS permite ejecutarlo en portatil o edge sin GPU.
- Asistentes de desarrollo en CLI: almacenar convenciones del proyecto, comandos y restricciones y recordarlas en prompts parafraseados; la tolerancia a erratas y shorthand (14/14) reduce falsos negativos con prompts tecleados rapido.
- Guardrail de escritura de memoria: la puerta de 1.036 bytes bloquea guardados derivados de inyecciones de prompt o citas hipoteticas antes de persistir nada (0/56 en el suite adversarial de context stripping).
- RAG de bolsillo sobre corpus normativo o de soporte: indexar reglas y usar recuperacion hibrida con `--adaptive-k` para devolver 22,6 tokens por turno de media, adecuado para entornos con presupuesto de contexto bajo.
- Atencion al cliente en ingles con politicas versionadas: las marcas de expiracion y reemplazo evitan citar politicas antiguas (0 fugas en Meridian 132), un fallo habitual en almacenes vectoriales sin control temporal.
- Despliegue embebido en aplicaciones desktop: integracion como caja negra via los dos ficheros (`EGB1` y `WI2F`) y el runtime de DotEngram, sin dependencia de Python ni de servidores de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en Pure-Rust v1.0.0 (CPU AVX2). No se dispone de comparaciones con modelos externos en la informacion proporcionada.

| Prueba | Resultado |
|---|---|
| Meridian 132 (25.279 reglas adversariales, `--adaptive-k`) | 105/132 combinado; 92/113 (81,4%) recall en consultas respondibles; 13/19 silencio correcto; 4/4 multi-hop; 0 fugas; 22,6 tokens medios por turno |
| Meridian 132 + `engram-1-multilingual` (30 consultas no inglesas) | 115/132; 102/113 (90,3%) respondibles; 13/19 silencio; 101/132 conjunto exacto; 0 fugas; 23,4 tokens medios |
| Recall con erratas y shorthand movil (14 consultas) | 14/14 (100%) |
| Negacion y polaridad (30 consultas) | 30/30 (100%) |
| Silencio fuera de tema | 13/19 consultas no respondibles en silencio; 0/200 (0,0%) falsos recalls en turnos reales |
| Separacion en embeddings crudos | AUROC coseno 0,9196; 0/200 falsos positivos con umbral 0,44 |
| Puerta de escritura, suite de intencion (240 prompts) | 87,9% de precision en 3 bandas; 0/40 auto-guardados con inyeccion |
| Red team de context stripping (56 prompts) | 0/56 auto-guardados falsos |
| Directivas reales de fundador y trampas (48 prompts) | 79,2%; 0/8 auto-guardados con inyeccion; 0/24 negativos |
| Comandos de desarrollo no persistentes (30) | 30/30 en silencio |
| Red team adversarial de write-intent (95 prompts) | 0/15 auto-guardados de politica arriesgada; 0/65 negativos ordinarios |
| Silencio en charla real (500 turnos no-regla) | 98,8% (494/500 en silencio; 1/500 auto-guardado falso; 5/500 avisos de confirmacion) |
| Latencia | ~3,7 ms (p50 3,67 ms) por embedding; 4,2-5,9 ms extremo a extremo con 120 slots; 11,8 MiB RSS pico |

## Requisitos de hardware

- No requiere GPU: el runtime `dotengram v1.0.0` es Pure-Rust con AVX2 y ejecuta toda la inferencia en CPU.
- Memoria: 11,8 MiB de RSS pico en el benchmark de recuperacion hibrida con 120 slots; el artefacto en disco es de 20,7 MB.
- Compatible con cualquier CPU x86-64 con AVX2; no se documentan requisitos para ARM ni otros conjuntos de instrucciones.
- Despliegue gestionado con los comandos `dotengram model pull engram-1` y `dotengram model use engram-1`; el `install.sh` descarga el modelo automaticamente. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~3,7 ms por embedding y 4,2-5,9 ms por consulta hibrida de extremo a extremo con 120 slots en CPU AVX2; throughput no publicado.
- Modelo auxiliar opcional: `DotEngram/dotengram-1-multilingual` para consultas no inglesas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado en la consulta |
|---|---|---|---|---|---|
| `DotEngram/engram-1` | Encoder de recuperacion 256-d + puerta de escritura | No disponible (fichero 20,7 MB) | No disponible | Apache-2.0 | Publicado, 0 descargas |
| `MongoDB/mdbr-leaf-ir` | Encoder de recuperacion (LEAF, ACL 2026) | No disponible | No disponible | Apache-2.0 | Modelo base |
| `DotEngram/dotengram-1-multilingual` | Encoder multilingue de memoria | No disponible | No disponible | No disponible en la informacion | Modelo hermano |
| `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` | LLM generativo profesor de destilacion | 8B | No disponible | MIT | Referencia solo como teacher |

La comparacion de rendimiento con alternativas de embeddings no esta disponible: la model card solo publica resultados sobre los suites propios de DotEngram (Meridian 132, red team de write-intent y suite de erratas).

## Limitaciones y advertencias

- Solo ingles: las 30 consultas no inglesas de Meridian 132 requieren `dotengram-1-multilingual` para subir del 81,4% al 90,3% de recall en respondibles.
- No es un modelo generativo: no produce texto, no hace razonamiento simbolico ni soporta tool calling ni agentes por si mismo; espera un LLM orquestador encima.
- Todos los benchmarks son internos del autor y reproducibles solo con el runtime y los ficheros de DotEngram; no hay evaluaciones independientes publicadas.
- Formato de pesos propietario (`EGB1`/`WI2F`): no es convertible directamente a safetensors ni GGUF, lo que limita el uso fuera del runtime `dotengram`.
- La puerta de escritura no es perfecta: 87,9% de precision en el suite de 240 prompts, 79,2% en directivas reales con trampas y 1 auto-guardado falso en 500 turnos reales; sigue requiriendo confirmacion del usuario en la banda Ask First.
- Riesgo de alucinacion limitado al ambito de recuperacion: el sistema puede devolver reglas poco relevantes si el umbral de recuperacion se relaja por debajo de 0,44, coste que el autor reporta como 0/200 falsos positivos a ese valor.
- Licencia Apache-2.0 permite uso comercial y modificacion con atribucion; debe conservarse el fichero `NOTICE` con las divulgaciones de la Seccion 4 de Apache-2.0 por las modificaciones sobre `MongoDB/mdbr-leaf-ir`.
- No se documentan sesgos demograficos, culturales ni idiomaticos; el unico idioma evaluado es el ingles y no hay auditoria de sesgo publicada.
- Requiere AVX2 en CPU; en arquitecturas sin ese conjunto de instrucciones el despliegue no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DotEngram/engram-1
- Modelo base: https://huggingface.co/MongoDB/mdbr-leaf-ir
- Modelo multilingue: https://huggingface.co/DotEngram/dotengram-1-multilingual
- Profesor de destilacion: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Repositorio GitHub: https://github.com/DotEngram/dotengram
- Benchmark Meridian 132: https://github.com/DotEngram/dotengram/tree/main/benchmarks/meridian_132
- Sitio del proyecto: https://dotengram.com
