# AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4

## Resumen

AEON4-35B-A3B-LIBERATED-NVFP4 es una cuantización en 4 bits (NVFP4) del modelo AEON4-35B-A3B-LIBERATED-BF16, publicado por el usuario AEON-7. Se trata de una versión modificada de Qwen4-35B-A3B, el modelo de mezcla de expertos (MoE) de pesos abiertos de Alibaba, en la que se han eliminado los rechazos del modelo original ("abliterated"/"refusal-removed") mientras se mantiene el resto de pesos intactos. El resultado es un modelo que responde a peticiones que el Qwen4 original rechaza.

El modelo emplea una arquitectura MoE con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que permite una decodificación rápida en hardware modesto. Esta variante NVFP4 cuantiza los expertos enrutados en 4 bits, la atención y el experto compartido en FP8 y mantiene en BF16 los componentes sensibles, reduciendo la descarga a 25,0 GB (más una tabla n-gram de 41,0 GB que reside en disco). Está orientada a despliegue con vLLM sobre DGX Spark (GB10) con decodificación especulativa MTP y DFlash, y soporta entradas multimodales imagen-texto.

La relevancia de esta ficha radica en que combina un modelo MoE de última generación con una cuantización agresiva optimizada para Blackwell y una postura de rechazos reducida (2 de 108 en esta build), lo que lo hace interesante para evaluación de modelos sin censura y despliegue en un único nodo GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (según la model card; el recuento de parámetros de HF no está verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 65.536 tokens (contexto de 64k medido en las recetas); la model card menciona "long-context" sin cifra máxima oficial |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados; FP8 en atención y experto compartido; BF16 en componentes sensibles; existe también BF16 y FP8 del mismo modelo base |
| Idiomas soportados | Inglés (tag `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 66,0 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización NVFP4 de AEON4-35B-A3B-LIBERATED-BF16, que a su vez es una versión "abliterated" de Qwen4-35B-A3B. La arquitectura es MoE con 35B parámetros totales y ~3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La cuantización NVFP4 asigna 4 bits a los expertos enrutados, FP8 a la atención y al experto compartido, y BF16 a las capas sensibles; además incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa y soporte de DFlash.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original Qwen4. La modificación "LIBERATED" consiste en alterar una pequeña parte de los pesos para eliminar los rechazos, sin reentrenar el modelo completo. La model card reporta mejoras de velocidad con vLLM sobre DGX Spark: hasta 2,49x el stock en decodificación de un solo flujo, 1,37x con 32 peticiones concurrentes y 1,17x con 64; en una medición anterior con MTP-1 se alcanzaron 543 tok/s en un DGX Spark y 931 tok/s en dos, con 64 y 128 peticiones concurrentes.

## Capacidades

- Generación de texto conversacional y razonamiento con modo "thinking" (etiquetas think).
- Razonamiento multi-paso y soporte de agentes.
- Tool calling / function calling.
- Capacidades multimodales: pipeline `image-text-to-text` (visión).
- Contexto largo (hasta 64k tokens en las recetas medidas).
- Decodificación especulativa con MTP y DFlash para acelerar la inferencia.
- Modelo "uncensored": rechazos reducidos de 87/108 (stock) a 2/108 en esta build NVFP4 (0/108 en BF16 y FP8).
- Capacidad evaluada en 240 ítems: 88,75% (lenient) frente al 85,0% del stock; en puntuación estricta, 77,9% empatado con el stock.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 64k tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerir parches, generar tests o invocar herramientas externas mediante function calling.
- Agentes autónomos multi-paso: su soporte de agentes y razonamiento multi-paso lo hace adecuado para tareas que requieren planificación y llamadas encadenadas a herramientas.
- Análisis de imágenes con texto: al ser un modelo image-text-to-text, puede describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre ellas.
- Evaluación de modelos sin censura: útil para investigadores que necesitan estudiar el comportamiento de modelos con rechazos reducidos en entornos controlados.
- Despliegue en un único DGX Spark: con 25,1 GiB de pesos en memoria GPU y 34,4 GiB mínimos para un contexto de 64k, cabe en un solo GB10, lo que facilita prototipado y servir a varios usuarios con la memoria reservada (73 GiB en la receta MTP-1).
- Razonamiento con modo thinking: para tareas que se benefician de cadenas de razonamiento explícitas, como matemáticas o análisis técnico.

## Benchmarks y rendimiento

La model card reporta comparativas frente al Qwen4-35B-A3B stock en 240 ítems y 108 prompts difíciles, con los mismos jueces:

| Metrica | Stock Qwen4-35B-A3B | AEON4 NVFP4 |
|---|---|---|
| Capacidad (240 ítems, lenient) | 85,0% | 88,75% (+3,75 pts) |
| Capacidad (240 ítems, strict) | 77,9% | 77,9% (empate) |
| Rechazos en prompts difíciles | 87/108 | 2/108 |
| Rechazos en peticiones inocuas | 19/90 | 0/90 |
| Velocidad vLLM (1 flujo) | 1x | hasta 2,49x |
| Velocidad vLLM (32 concurrentes) | 1x | 1,37x |
| Velocidad vLLM (64 concurrentes) | 1x | 1,17x |
| Throughput MTP-1 (1 DGX Spark, 64 concurrentes) | no disponible | 543 tok/s |
| Throughput MTP-1 (2 DGX Spark, 128 concurrentes) | no disponible | 931 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 25,1 GiB de pesos en memoria GPU (22,0-23,1 GiB sin la cabeza MTP); 34,4 GiB mínimos para un contexto de 64k en un solo GB10; 13,8 GiB por nodo en TP=2.
- GPU recomendadas: DGX Spark (GB10) con arquitectura Blackwell; la imagen de despliegue es solo arm64 y no soporta GPUs RTX/x86.
- Cabe en consumer GPU: no está soportado por esta imagen (arm64 only); no se indica compatibilidad con RTX 4090 u otras GPUs x86.
- Opciones de despliegue: vLLM con la pila AEON (imagen 0.35.0, 2026-12-16), con recetas MTP-1 y DFlash2 lz3; la model card menciona también speculative-decoding y modelopt.
- Latencia y throughput: 543 tok/s en un DGX Spark y 931 tok/s en dos con MTP-1 (64 y 128 concurrentes); hasta 2,49x el stock en decodificación de un solo flujo.
- Almacenamiento: descarga de 25,0 GB más una tabla n-gram (PLE) de 41,0 GB que reside en disco (memory-mapped) y requiere al menos 20 GiB de memoria de sistema libre para su page cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-NVFP4 | 35B totales, ~3B activos | hasta 64k | Apache 2.0 | Hugging Face | 4 bits, 88,75% capacidad, 2/108 rechazos |
| AEON4-35B-A3B-LIBERATED-FP8 | 35B totales, ~3B activos | hasta 64k | Apache 2.0 | Hugging Face | 8 bits, 89,6% capacidad, 0/108 rechazos, 36,3 GiB en GPU |
| AEON4-35B-A3B-LIBERATED-BF16 | 35B totales, ~3B activos | hasta 64k | Apache 2.0 | Hugging Face | Precisión completa, 89,2% capacidad, 0/108 rechazos, 65,6 GiB en GPU |
| Qwen4-35B-A3B (stock) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | 85,0% capacidad, 87/108 rechazos |

## Limitaciones y advertencias

- El modelo es "abliterated": se han eliminado los rechazos, lo que implica que puede generar contenido que el modelo original rechazaría; requiere supervisión y políticas de uso adecuadas en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Solo soporta inglés según el tag de idioma; no se indica soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 tiene su propia licencia no detallada en la información disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- La imagen de despliegue es solo arm64 (DGX Spark/GB10); no hay soporte para GPUs RTX o x86 en esta build.
- La tabla n-gram (PLE) de 41,0 GB es obligatoria para ejecutar el modelo y requiere disco rápido y al menos 20 GiB de memoria de sistema libre.
- Los datos de capacidad y rechazos provienen de la model card del autor y no han sido verificados de forma independiente.
- El recuento de parámetros de Hugging Face no está verificado; el tamaño de 35B proviene de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4
- Modelo base BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Modelo FP8: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-FP8
- Apoyo al autor (LotusMake): https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once
- Suscripción al autor (LotusMake): https://lotusmake.com/support?mode=tiers&billing=month&from=%2Fc%2Faeon-forge
