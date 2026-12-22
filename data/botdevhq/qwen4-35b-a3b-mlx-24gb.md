# botdevhq/Qwen4-35B-A3B-MLX-24GB

## Resumen

Qwen4-35B-A3B-MLX-24GB es una cuantización en formato MLX de Qwen4-35B-A3B, el modelo híbrido de mezcla de expertos (MoE) publicado por Qwen (Alibaba) bajo licencia Apache 2.0. La ficha corresponde a una redistribución no oficial de `botdevhq`, cuantizada directamente desde los pesos originales de Qwen, orientada a ejecutar el modelo con visión y predicción multi-token (MTP) en un Mac Apple Silicon de 24 GB de memoria unificada.

El modelo combina 40 capas (30 de atención lineal y 10 de atención con query agrupada), 256 expertos enrutados con 8 activos por token, un codificador de visión y una cabeza MTP, todo dentro de una descarga de 25,9 GiB (13,9 GiB en pesos GPU + 12,0 GiB de tabla de embeddings mapeada a disco). El autor reporta 69,9 tok/s en decodificación de código (hasta 97,8 tok/s con MTP), 49/49 en pruebas de visión y 19/20 en extracción estructurada sobre un M4 Pro con techo de GPU de 18 GiB.

Su relevancia radica en demostrar que un MoE de 35B totales puede servirse con calidad razonable en hardware de consumo Apple sin swap, usando atención lineal, cuantización de KV en 8 bits y decodificación especulativa con MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (30 capas de atención lineal + 10 de grouped-query attention), con codificador de visión y cabeza MTP |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado por el autor de la ficha) |
| Parametros activos | No disponible de forma explícita; el sufijo A3B sugiere ~3B activos por token |
| Longitud de contexto | 65 536 tokens (configurado en las pruebas del autor con `--ctx-size 65536`) |
| Tipos de cuantizacion | 8 bits (tag `8-bit`), KV cache en 8 bits (`--kv-quant 8`), tabla de embeddings de 4 bits mapeada a disco |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 27,8 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido MoE con 40 capas: 30 emplean atención lineal y 10 usan atención con query agrupada (GQA). El bloque MoE contiene 256 expertos enrutados de los que 8 se activan por token. Adicionalmente incorpora un codificador de visión para entrada de imágenes y una cabeza de predicción multi-token (MTP) que actúa como mecanismo de decodificación especulativa integrada, lo que permite acelerar la generación sin un modelo borrador externo (el autor usa `--mtp --no-drafter`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta ficha se centra en la versión cuantizada por `botdevhq`, que se generó directamente desde los pesos oficiales de `Qwen/Qwen4-35B-A3B` y no desde una cuantización comunitaria intermedia. La cuantización incluye una tabla de embeddings por capa de 4 bits mapeada a disco (12,0 GiB) para reducir la memoria GPU residente, y el autor recomienda `--no-ple-gpu` para no cargar esa tabla en GPU.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Generación de código: el autor reporta 69,9 tok/s en decodificación de código y 11/12 en tareas de código, razonamiento y herramientas.
- Comprensión de imágenes (pipeline `image-text-to-text`): capturas de pantalla, OCR y llamadas a herramientas a partir de imágenes (49/49 en la suite de visión del autor).
- Soporte de tool calling / function calling, verificado con 4/4 en pruebas de contexto largo de 32K.
- Extracción estructurada de datos (19/20 en la suite del autor, mediana de 2,55 s).
- Decodificación especulativa mediante cabeza MTP integrada (hasta 97,8 tok/s frente a 69,9 tok/s sin MTP).
- Modo texto únicamente disponible con `--no-vision`.
- Capacidad de agente multi-paso: el autor reporta 4/8 a 6/8 en resolución de PRs reales sobre 8 repositorios.

## Casos de uso

- Asistente de código local en Mac: el modelo se sirve con `mlx-serve` exponiendo una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, y se conecta a clientes como Claude Code, Cursor, Cline o `pi`; los 65 536 tokens de contexto permiten cargar repositorios medianos en una sola ventana.
- Atención al cliente multilingüe (inglés/chino): con 64K de contexto puede mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos, y usar tool calling para consultar sistemas internos.
- Procesamiento de documentos con OCR y extracción estructurada: el codificador de visión y la suite de extracción estructurada (19/20) lo hacen adecuado para digitalizar facturas, formularios o capturas y devolver JSON validado.
- Agentes autónomos de resolución de incidencias en repositorios: el autor valida 4/8 a 6/8 PRs reales resueltos; útil como agente local en pipelines de revisión antes de abrir PRs.
- Automatización de escritorio con visión: el modelo puede interpretar capturas de pantalla y emitir llamadas a herramientas para operar interfaces, aprovechando los 49/49 en la suite de visión.
- Evaluación e investigación en hardware de consumo: sirve para probar arquitecturas MoE híbridas con atención lineal y MTP en un portátil de 24 GB sin necesidad de GPU dedicada.
- Servicio de chat local con privacidad de datos: al ejecutarse íntegramente en el Mac del usuario con una API local, evita enviar datos sensibles a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones propias de ingeniería sobre Apple M4 Pro (techo de GPU de 18 GiB, `mlx-serve v26.12.4-botdev.12`, `--ctx-size 65536 --max-concurrent 2 --kv-quant 8 --no-ple-gpu --mtp --no-drafter --max-resident-models 1`):

| Prueba | Medición |
|---|---|
| Tamano de descarga | 25,9 GiB (13,9 GiB pesos GPU + 12,0 GiB tabla mapeada a disco) |
| Memoria GPU cableada | 12,7 GiB bajo techo de 18,0 GiB (0 swapouts, 0 OOM) |
| Prefill de código en frío 4K | 659 tok/s (6,2 s) |
| Decodificación de código 4K | 69,9 tok/s (hasta 97,8 tok/s con MTP) |
| Prompt de agente 13K en frío / cacheado | 21,3 s (611 tok/s) / 0,19 s cacheado |
| Pruebas de tool-call en contexto largo 32K | 4/4 PASS |
| Suite de visión (capturas, OCR, tool call) | 49/49 PASS |
| Suite de extracción estructurada | 19/20 (mediana 2,55 s) |
| Tareas de código, razonamiento y herramientas | 11/12 |
| PRs reales end-to-end (8 repos) | 4/8 a 6/8 entre ejecuciones (frente a 0/8 en el default anterior de 24 GB) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,9 GiB de pesos residentes en GPU más 12,0 GiB de tabla mapeada a disco; el autor mide 12,7 GiB cableados bajo un techo de 18 GiB.
- Hardware objetivo: Apple Silicon con 24 GB de memoria unificada (probado en M4 Pro con techo de GPU de 18 GiB). Requiere macOS 26.2 o superior.
- GPU dedicadas (NVIDIA/AMD): no aplica; el formato MLX está pensado para Apple Silicon. Para esas GPUs habría que recurrir al modelo base en otro formato.
- Cabe en GPU de consumo: sí, en Macs de 24 GB; el autor indica que el modelo está dimensionado para ese límite.
- Opciones de despliegue: `botdev-local` 0.2.6+ con `botdevhq/mlx-serve` v26.12.4-botdev.12+ (API compatible con OpenAI en `127.0.0.1:8080/v1`), o `mlx-serve serve` manual. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 69,9 tok/s en decodificación de código (97,8 tok/s con MTP), prefill de 659 tok/s en 4K, 21,3 s para prompt de agente de 13K en frío y 0,19 s en caché.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-24GB (esta ficha) | 35B totales (A3B) | 65 536 | Apache 2.0 | MLX safetensors 8-bit | Cuantización no oficial para Apple Silicon 24 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (A3B) | No disponible | Apache 2.0 | safetensors | Modelo oficial de Qwen; sin cuantizar para MLX |
| Default anterior de 24 GB (`Cascade-3`) | No disponible | No disponible | No disponible | MLX | Referencia del autor; 0/8 en PRs reales frente a 4/8-6/8 de esta ficha |

## Limitaciones y advertencias

- Es una redistribución no oficial de `botdevhq`; no está afiliada ni respaldada por Qwen ni Alibaba.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los benchmarks publicados son mediciones propias del autor en tareas específicas (visión, extracción, PRs), no resultados de suites estándar; la reproducibilidad puede variar según el hardware y la configuración.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos conocidos no documentados.
- La cuantización a 8 bits y la tabla de embeddings de 4 bits pueden degradar la precisión frente al modelo base en tareas sensibles.
- Requiere macOS 26.2+ y Apple Silicon; no es portable a otras plataformas sin reconvertir los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de soporte ni de estabilidad de la API.
- El despliegue depende de `mlx-serve` y `botdev-local` en versiones concretas; versiones anteriores pueden no funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Qwen4-35B-A3B-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de instalación y configuración: https://bot.dev/local
- Conexión a clientes (pi, Claude Code, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
- Repositorio `mlx-serve`: https://github.com/botdevhq/mlx-serve
- Script de instalación: https://bot.dev/local/install.sh
