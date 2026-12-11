# Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF

## Resumen

Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF es una cuantizacion GGUF agresiva del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version la publica el usuario Jakevin bajo el esquema de cuantizacion propietario "Speed-D3 v2", cuyo objetivo es comprimir el modelo completo por debajo de los 16 GB manteniendo intactos los 256 expertos del bloque MoE, de modo que quepa y funcione en equipos de consumo con GPU de gama alta o en Apple Silicon con memoria unificada.

El modelo base declara 56.376.690.560 parametros totales en safetensors (aproximadamente 56,4 mil millones), con una arquitectura MoE donde solo una fraccion de esos parametros se activa por token (de ahi el sufijo A3B, que sugiere unos 3 mil millones de parametros activos). La cuantizacion combina tres niveles de precision por capas (IQ3_XXS, IQ2_S e IQ2_XS) mas una tabla de embeddings de tipo Q1_0 de 20B de parametros (2,88 GB) y conserva el modulo de decodificacion especulativa MTP nativo del modelo original.

La relevancia de esta ficha es practica: demuestra que un MoE de ~56B puede ejecutarse en un espacio de 15,74 GB con soporte de vision y decodificacion especulativa, a costa de una perdida de calidad medible (perplejidad de 8,45 en WikiText-2 frente a 7,28 de la referencia Q8_0). Es una opcion a considerar cuando el limite de VRAM es estricto y se prioriza el throughput sobre la fidelidad absoluta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 256 expertos y modulo MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (dato de safetensors) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmacion numerica) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | IQ3_XXS (8 capas), IQ2_S (16 capas), IQ2_XS (16 capas), Q1_0 para tabla PLE de 20B, mmproj en BF16 |
| Idiomas soportados | no disponible (se miden perplejidades en ingles y chino; el imatrix cubre EN, ZH y codigo) |
| Licencia | no disponible |
| Formato de pesos | GGUF (split en 2 shards) + `mmproj-BF16.gguf` para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos por capa, del que esta publicacion solo redistribuye los pesos cuantizados; no se aporta informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Lo que si documenta el autor es el proceso de cuantizacion: asignacion empirica de precision por capas segun la sensibilidad KL medida con la metodologia D3, usando una importance matrix multi-dominio (ingles, chino y codigo). Las capas mas sensibles reciben IQ3_XXS, las intermedias IQ2_S y las mas robustas IQ2_XS, mientras que la tabla de embeddings PLE de 20B se comprime a Q1_0 (2,88 GB).

La innovacion tecnica destacable es la preservacion del modulo MTP (Multi-Token Prediction) nativo del modelo, que actua como cabecera de decodificacion especulativa en llama.cpp con `--spec-type draft-mtp --spec-draft-n-max 1`. Segun las mediciones del autor, esto eleva el decode de 51,35 tok/s a 57,51 tok/s (factor 1,12x) con una tasa de aceptacion del 78,73%. Tambien se conserva el proyector de vision en BF16 (`mmproj-BF16.gguf`, 0,90 GB), de modo que la cuantizacion mantiene capacidades multimodales.

## Capacidades

- Generacion de texto conversacional en el estilo instruct del modelo original.
- Razonamiento multi-paso y respuesta a instrucciones complejas (hereda las capacidades del base Qwen4-35B-A3B).
- Generacion de codigo, con cobertura explicita en el imatrix de cuantizacion (dominio Code).
- Capacidades multilingues: el imatrix cubre ingles y chino, y se reportan perplejidades separadas para EN (8,4498) y ZH (10,9989).
- Vision: soportada mediante el proyector `mmproj-BF16.gguf` incluido en el repositorio.
- Decodificacion especulativa nativa via MTP (`blk.40`), con hasta 1 token draft por paso.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como API.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con 16 GB de VRAM: al ocupar 15,74 GB el modelo completo (mas 0,90 GB del proyector de vision), permite ejecutar un MoE de ~56B en una unica GPU de consumo de gama alta sin offloading a CPU.
- Asistentes conversacionales locales con contexto de 8K: el ejemplo oficial arranca con `-c 8192`, suficiente para dialogos multi-turno y documentos de extension media en un servidor llama.cpp.
- Procesamiento de documentos con imagenes: la presencia del proyector BF16 permite tareas de OCR ligero, descripcion de capturas y VQA sobre imagenes, sin necesidad de un segundo modelo.
- Generacion de codigo en local: el imatrix incluye dominio Code y el modelo conserva los 256 expertos, lo que reduce el riesgo de degradacion en tareas de programacion frente a cuantizaciones con poda de expertos.
- Servicio de inferencia de baja latencia en Apple Silicon: las mediciones del autor en un M4 Pro (51-57 tok/s de decode) lo hacen viable para prototipos y demos interactivas en un Mac con 24 GB o mas de memoria unificada.
- Evaluacion comparativa de cuantizaciones: util como variante "baja VRAM" frente a la referencia Q8_0 (60,90 GB) o a la version de 19,52 GB, para medir el impacto de la compresion en tareas concretas.
- Pipelines de investigacion con llama.cpp: la preservacion de MTP permite experimentar con decodificacion especulativa sin reentrenar cabeceras.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M4 Pro con llama.cpp b12973 y `-ngl 99`:

| Metrica | Resultado |
|---|---|
| WikiText-2 EN (20 chunks, ctx 512) | PPL 8,4498 |
| Held-out ZH (10 chunks, ctx 512) | PPL 10,9989 |
| llama-bench prefill (`-p 512`) | 608,73 tok/s |
| llama-bench decode (`-n 128`) | 51,24 tok/s |
| llama-server decode sin especulacion | 51,35 tok/s |
| llama-server decode con MTP nativo | 57,51 tok/s (1,12x, accept rate 78,73%) |

Comparacion con otras variantes de la misma familia (datos del propio autor):

| Variante | Tamano | PPL EN | Decode |
|---|---|---|---|
| Esta version (Original, 16 GB) | 15,74 GB | 8,45 | 57,5 tok/s |
| SpeedD3 Original (19,52 GB) | 19,52 GB | 7,81 | 55,8 tok/s |
| 12GB IQ2XXS 192E | 11,03 GB | 9,89 | 53,2 tok/s |
| Referencia Q8_0 | 60,90 GB | 7,28 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,74 GB para los dos shards del modelo; 16,64 GB si se anade el proyector de vision BF16. Con overhead de contexto y KV cache, planificar 17-18 GB para `-c 8192`.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 Super (16 GB, al limite), A100 40 GB, H100, L40S. En GPUs de 16 GB exactos puede requerir ajuste fino de capas offloaded.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 4080 Super (16 GB) con margen justo; en GPUs de 12 GB no cabe sin offloading a CPU.
- Apple Silicon: validado por el autor en M4 Pro; requiere al menos 24 GB de memoria unificada para dejar espacio al sistema y al contexto.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench) con soporte de MTP nativo; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no estan confirmados para este formato GGUF con MTP.
- Latencia y throughput: 608,73 tok/s de prefill y 51-57 tok/s de decode en M4 Pro. En una RTX 4090 se espera un throughput de decode sustancialmente mayor, aunque no se han publicado cifras para esa GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-v2-16GB (esta ficha) | 56,4B totales (MoE) | no disponible | 8,45 | no disponible | GGUF, 15,74 GB |
| Qwen4-35B-A3B-SpeedD3 Original | 56,4B totales (MoE) | no disponible | 7,81 | no disponible | GGUF, 19,52 GB |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E | 56,4B totales (MoE, 192 expertos) | no disponible | 9,89 | no disponible | GGUF, 11,03 GB |
| Qwen4-35B-A3B referencia Q8_0 | 56,4B totales (MoE) | no disponible | 7,28 | no disponible | GGUF, 60,90 GB |

No se dispone de datos de modelos de otros autores para una comparacion cruzada fiable en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad en ingles sube de 7,28 (Q8_0) a 8,45, y la de chino a 10,9989; en tareas sensibles a la fidelidad lexica puede degradarse mas que la media.
- Cuantizacion extrema: el uso de IQ2_XS e IQ2_S en 32 de las capas, mas una tabla PLE en Q1_0, implica una compresion muy agresiva; el rendimiento en razonamiento complejo y matematicas no esta medido.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen4-35B-A3B antes de desplegar en produccion.
- Idiomas: solo se validan ingles y chino; el rendimiento en castellano no esta medido.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion de baja precision.
- Dependencia de llama.cpp reciente: el MTP nativo requiere una version con soporte de `--spec-type draft-mtp` (el autor cita b12973); versiones antiguas perderan la aceleracion.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion independiente de las cifras del autor.
- Vision: el proyector BF16 anade 0,90 GB y no esta cuantizado, lo que reduce el margen de VRAM en GPUs de 16 GB.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K): no se puede comparar de forma objetiva con alternativas fuera de la perplejidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante Uncensored 16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante Original 19,52 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante 12 GB (192 expertos): https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX 16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Referencia Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
