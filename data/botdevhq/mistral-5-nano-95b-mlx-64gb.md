# botdevhq/Mistral-5-Nano-95B-MLX-64GB

## Resumen

Mistral-5-Nano-95B-MLX-64GB es una cuantización comunitaria en formato MLX del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, entrenado conjuntamente por Mistral AI y NVIDIA dentro del programa Nemotron Coalition. El objetivo del repositorio es comprimir el modelo original de 57,6 GiB a 41,50 GiB en disco (38,38 GiB de pesos de texto) para que quepa completamente en la memoria unificada de un Mac con 64 GB de Apple Silicon, sin descarga a SSD.

Se trata de un modelo de arquitectura tipo Mixture of Experts con 95.000 millones de parámetros declarados y aproximadamente 7.000 millones activos por token (según la nomenclatura A7B del nombre), con una torre de visión Pixtral cargada de forma diferida y una cabeza MTP (multi-token prediction) nativa de 3 pasos. La cuantización emplea 3,0 bits por peso en los 28 niveles de expertos enrutados y una "espina dorsal" en 8 bits, con soporte para 47 idiomas.

Su relevancia actual radica en que demuestra inferencia local de un modelo de 95B en hardware de consumo Apple sin offloading, con una divergencia KL de 0,0226 frente a la versión sin pérdida (pérdida de calidad medible pero baja) y compatibilidad con herramientas de cliente tipo Claude Code u OpenAI. No es una publicación oficial de Mistral AI ni de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con cabeza MTP de 3 pasos y torre de visión tipo Pixtral |
| Parametros totales | 95B (segun nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | A7B (aproximadamente 7B activos, segun nombre del modelo) |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 64K y 32K) |
| Tipos de cuantizacion | 3,0 bits por peso (expertos enrutados) y 8 bits (espina dorsal), en formato MLX |
| Idiomas soportados | 47 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | safetensors (MLX), tamano del repositorio 150,3 GB |

## Arquitectura y entrenamiento

El modelo base, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, fue preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. La arquitectura es MoE: 28 capas de expertos enrutados, con todos los 512/512 expertos cargados en memoria en esta cuantización, junto con una cabeza de predicción multi-token (MTP) de 3 pasos. La torre de visión es del tipo Pixtral y se carga de forma perezosa (3,12 GiB), de modo que no consume memoria hasta que se envía una imagen.

La cuantización de este repositorio comunitario mantiene una "espina dorsal" en 8 bits y reduce los expertos enrutados a 3,0 bits por peso de forma uniforme. Según la model card, la versión v4 alcanza una divergencia KL de 0,0226 (cota inferior) frente a la conversión MLX sin pérdida del modelo base, con una coincidencia top-1 del 92,73% y top-5 del 99,73%, y 0 flips confiados sobre 518 posiciones. La medición se realizó sobre 64 documentos mantenidos fuera de entrenamiento, 16 dominios y 1.536 posiciones con logprobs top-20 y decodificación voraz.

## Capacidades

- Generación de texto y razonamiento en 47 idiomas.
- Capacidad de visión mediante torre Pixtral de carga diferida (activable o desactivable con `--no-vision`).
- Soporte de tool calling y function calling (endpoints compatibles con OpenAI y `/v1/messages` de Anthropic).
- Modo thinking configurable: la model card menciona `thinking: {"type": "disabled"}` para desactivarlo.
- Compatibilidad con Claude Code y herramientas OpenAI, incluido `count_tokens`.
- Cabeza MTP de 3 pasos para decodificación especulativa.
- Buen rendimiento declarado en extracción estructurada, código (Python, Go, Rust), matemáticas y multilingüismo.

## Casos de uso

- Asistente de código local en Mac: integración con Claude Code, Cursor o Cline mediante servidor local en `http://127.0.0.1:8080/v1`, aprovechando el soporte de tool calling y contexto largo para trabajar con repositorios completos.
- Extracción estructurada de datos: la model card reporta 20/20 aciertos con una mediana de 3,49 s, lo que lo hace adecuado para pipelines de parsing de documentos en local sin nube.
- Procesado de imágenes con bajo consumo: la torre de visión Pixtral no ocupa memoria hasta recibir una imagen, útil en flujos multimodales esporádicos.
- Agentes locales con uso de herramientas: 4/4 en pruebas de tool calling a 32K de contexto, apto para asistentes que consultan APIs o bases de datos.
- Asistencia multilingüe en 47 idiomas: útil para atención al cliente o traducción en organizaciones con usuarios en varios idiomas.
- Desarrollo y revisión de PR en local: la model card reporta 4/8 PR multiarchivo superados en pruebas reales, con Go entre 2,2x y 3,1x más rápido en los PR aprobados.
- Prototipado de investigación con Apple Silicon: alternativa sin GPU dedicada para evaluar un modelo de 95B en memoria unificada de 64 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card aporta métricas propias de fidelidad de cuantización y tareas internas:

| Métrica | v4 (este repo) | v3 | v2.1 | v2 | v1 |
|---|---:|---:|---:|---:|---:|
| Disco / texto cargado (GiB) | 41,50 / 38,38 | 41,50 / 38,38 | 38,86 / 35,75 | 41,99 / 38,88 | 41,99 / 38,88 |
| Divergencia KL (cota inferior) | 0,0226 | 0,0401 | 0,0473 | 0,0490 | 0,0484 |
| Coincidencia top-1 | 92,73% | 89,44% | 89,30% | 89,10% | 88,34% |
| Coincidencia top-5 | 99,73% | 99,45% | 99,31% | 99,18% | 99,45% |
| Flips confiados | 0/518 | 0/518 | 0/519 | 2/519 | 1/518 |

Datos adicionales de la model card: KL en tool calls de asistente 0,020 (frente a 0,039 en v3), Python 0,009, coding 0,017, Go y Rust -52%, extracción estructurada 0,033, matemáticas 0,074, italiano -67%, alemán -66% y chino -59%. Pruebas de tareas reales en M4 Pro de 64 GB: 4/8 PR multiarchivo, 48/49 comprobaciones de imagen, 20/20 extracción, 4/4 tool checks a 32K y 11/12 en código/razonamiento/tool.

## Requisitos de hardware

- Memoria: 41,50 GiB en disco (38,38 GiB de pesos de texto más 3,12 GiB de visión, tokenizer y configuración); diseñado para Macs con 64 GB de memoria unificada.
- Hardware de referencia en la model card: Apple M4 Pro de 64 GB con límites de macOS por defecto (`iogpu.wired_limit_mb=0`).
- Compatibilidad: Apple Silicon exclusivamente (MLX); no cabe en GPUs convencionales con menos de ~48-64 GB de VRAM.
- Software: MLX, servidor propio `botdevhq/mlx-serve` v26.12.4-botdev.12+, macOS 26.2+ y `botdev-local` 0.2.7+; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia/throughput: lectura de prompt en caché de 13K reducida de 34,73 s a 0,243 s con `--prefix-cache-mem 1GB` y caché de prefijo activo a 64K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-MLX-64GB (este repo) | 95B totales, A7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, comunitario | Cuantización MLX para 64 GB Mac |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, A7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, oficial base | 57,6 GiB sin cuantizar |
| Versiones v1/v2/v2.1/v3 del mismo repo | igual | no disponible | igual | commit history y tag v1 | Revisiones previas de la cuantización |

La model card no menciona modelos de terceros comparables en la misma categoría; la comparación disponible es entre versiones de la propia cuantización.

## Limitaciones y advertencias

- No es una publicación oficial de Mistral AI ni de NVIDIA; no está afiliada ni respaldada por ellos.
- La cuantización a 3 bits introduce pérdida medible frente al modelo sin pérdida (KL 0,0226, top-1 92,73%), por lo que tareas sensibles a la fidelidad pueden degradarse.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones específicas de uso; revisar `LICENSE.md` antes de uso comercial.
- Solo Apple Silicon y MLX: no es portable a CUDA ni a otros formatos sin recuantizar.
- La longitud de contexto no está documentada en la información disponible; aunque se prueba con 64K y 32K, no se garantiza un máximo oficial.
- La model card indica que el recuento de parámetros no está verificado; no inferir tamaño de pesos ni VRAM a partir de ello.
- Riesgo habitual de alucinación en modelos de generación de texto; en tareas médicas, legales o financieras requiere validación humana.
- La torre de visión y la cabeza MTP añaden complejidad de despliegue; el servidor propietario (`botdevhq/mlx-serve`) es necesario para aprovechar todas las capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-64GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repo del servidor MLX: https://github.com/botdevhq/mlx-serve
- Guía de configuración: https://bot.dev/local
- Configuración de clientes: https://bot.dev/local#connect
- Tag v1: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-64GB/tree/v1
