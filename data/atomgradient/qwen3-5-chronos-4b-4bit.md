# AtomGradient/Qwen3.5-Chronos-4B-4bit

## Resumen

Qwen3.5-Chronos-4B-4bit es un paquete de modelo cuantizado a 4 bits publicado por AtomGradient sobre la arquitectura Qwen 3.5, empaquetado dentro del ecosistema Chronos v0.8.0. Segun la model card, el paquete incluye un "lockless llm model package", un puente continuo de roles de 256 dimensiones (256d) firmado y un puerto de polaridad de capas intermedias en formato `.v9pp`, orientado a enrutado `AUTO` en Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD con latencias declaradas inferiores a 2 ms. El autor lo etiqueta como modelo on-device con soporte de continual learning.

El modelo esta disenado para ejecutarse en local, con inferencia sin bloqueos y arbitraje de nivel 2 en modo sin texto (VSP1) junto con relay Path B. El ID indica un tamano nominal de 4B parametros en precision de 4 bits, y el repositorio ocupa 5,5 GB en Hugging Face. La fecha de creacion es el 15 de diciembre de 2026 y la ultima actualizacion el 28 de diciembre de 2026, con 70 descargas y 0 likes en el momento de la consulta.

Su relevancia actual reside en que propone un formato de empaquetado propietario (Chronos) con cuantizacion de 4 bits y puentes de manifold firmados, acompanado de un stack de inferencia propio (`chronos-infer` y `chronos-learn`). No obstante, la informacion publica es escasa en cuanto a datos de entrenamiento, benchmark y capacidades concretas, y la licencia no es OSI open source al excluir explicitamente a Anthropic y a modelos Claude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (transformer, segun tag `qwen3_5`); detalles de capas no disponibles |
| Parametros totales | 4B nominales segun el nombre del repositorio; no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (unica modalidad publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.1 + No Claude (LicenseRef-MITNC-1.1-NoClaude), source-available, no OSI |
| Formato de pesos | safetensors; artefactos adicionales `.v9rk` y `.v9pp` |

## Arquitectura y entrenamiento

La arquitectura base es Qwen 3.5, segun indican los tags del repositorio (`qwen3_5`), combinada con la capa de empaquetado Chronos v0.8.0. Esta capa anade un puente continuo de manifold de roles de 256 dimensiones (256d) firmado y un puerto de polaridad de capas intermedias `.v9pp`, que el autor describe como parte de un mecanismo de enrutado `AUTO` en multiples backends (Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD) con latencias por debajo de 2 ms. Tambien se menciona un mecanismo de arbitraje Tier-2 en modo sin texto (`VSP1`) y un relay Path B.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de atencion o decodificacion especulativa mas alla de lo citado anteriormente. La model card no describe el proceso de cuantizacion a 4 bits mas alla de la mencion al paquete empaquetado y firmado.

## Capacidades

- Generacion de texto como modelo de lenguaje base Qwen 3.5.
- Ejecucion on-device con enrutado `AUTO` declarado sobre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.
- Mecanismo de continual learning segun el tag `continual-learning`.
- Puentes firmados de manifold de roles (256d) y puerto de polaridad `.v9pp` para integracion con Chronos v0.8.0.
- Arbitraje Tier-2 sin texto (`VSP1`) y relay Path B, segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Thinking mode, vision o audio: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con Apple Silicon: el paquete declara soporte nativo Apple Metal con enrutado `AUTO` por debajo de 2 ms, lo que permite ejecutar un modelo de 4 bits sin depender de servicios en la nube.
- Despliegue en GPU consumer con cuantizacion 4-bit: el repositorio ocupa 5,5 GB, lo que encaja en GPUs de 8 GB o mas en VRAM si el formato Chronos es compatible con el runtime elegido.
- Integracion en pipelines de inferencia mixtos: los backends declarados (CUDA, OpenVINO, Vulkan, CPU SIMD) permiten seleccionar el hardware disponible sin cambiar el paquete del modelo.
- Experimentacion en continual learning: el tag `continual-learning` y el puente de manifold de roles 256d sugieren uso en investigacion sobre adaptacion continua y control de rol por capas.
- Investigacion en arbitraje de modelos: el mecanismo `VSP1` de nivel 2 sin texto y el relay Path B permiten evaluar tecnicas de seleccion de ruta sin depender de contenido textual.
- Evaluacion de formatos de empaquetado firmados: util para equipos que quieran auditar la integridad de los artefactos `.v9rk` y `.v9pp` y comparar con safetensors estandar.
- Pruebas de portabilidad entre backends: al declarar cinco backends, el paquete sirve para validar consistencia de inferencia entre Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,5 GB en disco en cuantizacion 4-bit; la VRAM de inferencia exacta no esta disponible, aunque el orden de magnitud es compatible con GPUs de 8 GB o mas.
- GPU recomendadas: no especificadas por el autor; los backends declarados son Apple Metal (Apple Silicon), CUDA (NVIDIA), OpenVINO (Intel), Vulkan y CPU SIMD.
- GPU consumer: compatible una vez que el runtime Chronos soporte el backend; no se confirma compatibilidad con modelos concretos como RTX 4090 o RTX 3090.
- Opciones de despliegue: el stack propio `chronos-learn==0.8.0` y `chronos-infer==0.8.0`; no se declara soporte directo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el autor declara enrutado `AUTO` por debajo de 2 ms, pero no se publica throughput ni latencia por token.
- Requisitos de software: Python con `chronos-learn` y `chronos-infer` en version 0.8.0; la descarga se realiza con `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-4B-4bit (este) | 4B nominales (no verificado) | no disponible | no disponible | MITNC-1.1 + No Claude | Empaquetado Chronos, 4-bit, empaquetado firmado |
| Qwen 2.5 4B Instruct | 4B | 128K | Ver card del modelo | Apache 2.0 | Modelo base publico de referencia, sin empaquetado Chronos |
| Llama 3.2 3B Instruct | 3B | 128K | Ver card del modelo | Llama 3.2 Community License | Alternativa cercana en tamano, licencia comunitaria |
| Gemma 2 2B | 2B | 8K | Ver card del modelo | Gemma Terms of Use | Alternativa en el mismo rango de parametros |

La comparativa refleja solo datos publicos conocidos de los modelos alternativos; no hay benchmark que permita afirmar superioridad o inferioridad de Qwen3.5-Chronos-4B-4bit frente a ellos.

## Limitaciones y advertencias

- Datos de entrenamiento, contexto y capacidades no documentados, lo que impide evaluar el modelo con rigor para produccion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Soporte de idiomas no declarado; no se garantiza castellano ni multilingue.
- Licencia source-available con exclusion explicita de Anthropic, Claude, Claude Code y ClaudeBot, ademas de laboratorios con restricciones asimetricas; no es OSI open source.
- El modelo depende de un stack propietario (`chronos-learn`, `chronos-infer`) y formatos firmados `.v9rk`/`.v9pp`, lo que limita portabilidad a runtimes estandar como vLLM, llama.cpp, Ollama o TGI.
- El recuento de parametros (4B) no esta verificado por el autor y no debe usarse para inferir VRAM.
- Repositorio con 0 likes y 70 descargas: adopcion marginal, sin comunidad ni mantenimiento demostrado.
- Longitud de contexto desconocida: no se recomienda su uso en tareas que dependan de ventanas largas sin validacion previa.
- No hay benchmarks publicados, por lo que no se recomienda basar decisiones de produccion unicamente en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-4bit
- Fichero de licencia: LICENSE (en el repositorio)
- Atribucion de pesos upstream: NOTICE.md (en el repositorio)
- Terminos de pesos originales: LICENSE-weights.txt (en el repositorio)
- Paper, blog, demos o repositorio adicional: no disponible
