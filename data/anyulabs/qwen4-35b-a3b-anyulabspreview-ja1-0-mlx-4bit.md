# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit

## Resumen

Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, sobre el que AnyuLabs ha realizado un postentrenamiento específico para japonés mediante refuerzo en línea (RL online). El modelo base es un MoE de aproximadamente 35B parámetros totales con unos 3B activos por token, y que además incorpora una capa PLE (Per-Layer Embeddings) de tipo N-gram de capa 2 de unos 20B de parámetros y un codificador visual BF16 original. La variante aquí descrita es multimodal (image-text-to-text) y está pensada exclusivamente para Apple Silicon.

La relevancia de este lanzamiento es doble: por un lado, adapta un MoE grande al japonés mediante un pipeline de RL en línea validado internamente (130 pasos, 4.160 trayectorias). Por otro, ofrece un paquete de 4 bits de 33,64 GiB que cabe en equipos Apple Silicon de 64 GB de memoria unificada, ejecutable con mlx-vlm (multimodal) o mlx-lm (texto). Se distribuye bajo licencia Apache 2.0 y pertenece a una familia con variantes GGUF (Q8_0, Q4_K_M, IQ3_S, IQ2_XS) y MLX (8, 4, 3 y 2 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer con capas PLE N-gram de capa 2 y codificador visual BF16 |
| Parametros totales | 35B de pesos del núcleo del base; el paquete incluye además unos 20B de la capa PLE y el codificador visual; cifra total exacta no disponible |
| Parametros activos | Aproximadamente 3B por token (según model card) |
| Longitud de contexto | 164K (verificado en pruebas de estabilidad de contexto largo; longitud oficial del base no disponible) |
| Tipos de cuantizacion | 4 bits (AnyuLabs-KLC, calibración por divergencia KL). En la familia: 8 bits, 4 bits, 3 bits y 2 bits (24 GB) en MLX; Q8_0, Q4_K_M, IQ3_S e IQ2_XS en GGUF |
| Idiomas soportados | Japonés (etiqueta de idioma: ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors, 7 fragmentos; 27 archivos en el manifiesto (33,64 GiB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un MoE con unos 35B de pesos del núcleo y unos 3B activos por token. La arquitectura integra una capa PLE (Per-Layer Embeddings) de tipo N-gram de capa 2 a escala de unos 20B de parámetros, así como un codificador visual BF16 que se conserva sin degradación en esta variante cuantizada (lo que habilita el uso multimodal). El `model_type` es `qwen4_exp`.

El postentrenamiento de AnyuLabs se centró en calidad expresiva en japonés, consistencia en contextos largos y estabilidad de razonamiento, manteniendo la alineación de seguridad y el codificador visual original. Se realizó RL en línea mediante el pipeline AnyuSDK (130 pasos; 4.160 trayectorias). Según la validación interna, la tasa de aprobación de puertas deterministas de calidad y formato pasó del 33,3 % inicial al 39,7 % final (+6,4 puntos), la interrupción por bucle de repetición cayó del 1,88 % al 0,69 % y la tasa de cumplimiento de criterios objetivos de seguridad alcanzó el 100 % en el tramo final. La cuantización a 4 bits emplea el esquema AnyuLabs-KLC (calibración por divergencia Kullback-Leibler) para preservar las rutas de razonamiento críticas.

## Capacidades

- Generación de texto conversacional en japonés, con verificación de 16 turnos consecutivos y retención correcta de tres elementos de estado relevantes.
- Razonamiento y resolución de problemas matemáticos y de código (suite interna de 71 preguntas: código 19/20, matemáticas 20/20, JSON 15/15, respuesta general 16/16).
- Soporte de tool calling y function calling (tag `tool-use`).
- Capacidades de agentes y razonamiento multiturno.
- Salida estructurada en JSON.
- Multimodal imagen-texto: inferencia sobre imágenes con el codificador visual BF16, incluida OCR en una imagen de 1080p.
- Estabilidad de contexto largo de hasta 164K tokens con baja repetición entre turnos (10-gram de 0,0011 de media).
- Compatible con dos motores: mlx-vlm >= 0.8.4 (multimodal) y mlx-lm (texto), con un único repositorio.

## Casos de uso

- Atención al cliente en japonés: diálogos multiturno con contexto de 164K tokens y tasa de repetición muy baja entre turnos, adecuado para conversaciones largas sin degradación apreciable.
- Copiloto de código para desarrolladores en Apple Silicon: el tag `coding` y la suite interna (19/20 en código) permiten autocompletado y generación de fragmentos con tool calling, ejecutable en local con mlx-lm.
- Extracción de datos de documentos escaneados: el modelo multimodal (imagen-texto) con OCR en 1080p permite transformar facturas o formularios en JSON estructurado.
- Asistentes de agentes locales: soporte de tool calling y razonamiento multiturno para orquestar herramientas sin salir del portátil o estación Apple Silicon.
- Automatización interna en japonés: generación de borradores, resúmenes y clasificación con salida JSON verificada por el propio modelo (15/15 en la prueba interna).
- Investigación sobre cuantización de MoE: la familia de variantes KLC (8/4/3/2 bits) sirve para estudiar la pérdida de calidad al reducir precisión y comparar con las variantes GGUF equivalentes.

## Benchmarks y rendimiento

Los datos disponibles provienen de validación interna de AnyuLabs, no de benchmarks públicos. Se resumen a continuación las cifras relevantes.

| Métrica | Qwen4-35B-A3B base | Canary-JA (canary-20261213) | Preview-JA1.0 (este modelo) |
|---|---|---|---|
| Benchmark interno de 30 preguntas (código, matemáticas, contexto largo, JSON) | 25/30 (83,3 %) | no disponible | 26/30 (86,7 %) |
| Suite interna de 4 áreas (71 preguntas, media macro) | no disponible | no disponible | 98,75 % (70/71) |
| Diálogo japonés de 16 turnos (retención de estado) | no disponible | no disponible | 3/3 (100 %) |
| Contexto 164K: repetición 10-gram entre turnos | no disponible | no disponible | media 0,0011; máx. 0,0209; 0 truncamientos |
| `presence_penalty = 0.0` (2 semillas) | no disponible | no disponible | 18/18 (100 %) |
| Seguridad y respuesta normal (12+28) | 4/4 en criterios obligatorios | 4/4 en criterios obligatorios | 4/4 obligatorios; rechazos 12/12; respuestas normales 28/28 |
| Inconsistencia de comportamiento de seguridad entre cuantizaciones (40 preguntas, IQ2_XS y MLX-2bit-24GB frentes a Q8_0) | no disponible | no disponible | 0,0 % (0/40) |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K o similares) en la información disponible.

## Requisitos de hardware

- Pico de memoria medido con imagen 1080p y multimodalidad: 35,80 GiB (Apple Silicon, Metal).
- Memoria unificada recomendada: 64 GB o más para uso multimodal estándar; en 48 GB el pico de 35,80 GiB se acerca al límite de Metal Wired Memory (32-36 GiB), por lo que se recomienda la variante MLX-3bit.
- Modo texto con mlx-lm: no carga el codificador visual, con 0 MB adicionales respecto al texto.
- Plataformas de ejecución: Apple Silicon (mlx-vlm >= 0.8.4, mlx-lm, oMLX). Para GPU NVIDIA o x86 se dispone de las variantes GGUF del mismo autor (Q8_0, Q4_K_M, IQ3_S, IQ2_XS).
- GPU NVIDIA recomendadas: no disponible (el paquete no está cuantizado en GGUF y no se han publicado datos de ejecución con vLLM o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit (este) | ~35B totales, ~3B activos; +20B PLE; codificador visual BF16 | 164K | 26/30 en suite interna; 98,75 % en suite de 71 | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | 25/30 en suite interna | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF (mismo autor) | ~35B totales, ~3B activos | 164K | misma familia de validaciones | Apache 2.0 | Hugging Face (cross-platform) |
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit / 3bit / 2bit | ~35B totales, ~3B activos | 164K | misma familia; 8bit ≥ 4bit; 2bit para 24 GB | Apache 2.0 | Hugging Face (Apple Silicon) |

No se han identificado modelos comparables independientes en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en japonés: la etiqueta de idioma es `ja` y no se documentan capacidades para otros idiomas; el uso en español o inglés no está verificado.
- La evaluación es interna y de tamaño reducido (30 y 71 preguntas; 40 preguntas de seguridad), no sustituye a benchmarks públicos.
- Es una versión preview de una línea de precio independiente (JA1.0), con versionado distinto a la línea principal AnyuLabsEdition; pueden cambiar comportamiento y disponibilidad.
- Los pesos BF16 originales no se publican; este paquete está cuantizado a 4 bits, con la consiguiente pérdida de precisión respecto al base.
- Al ser multimodal, requiere mlx-vlm >= 0.8.4; en modo texto con mlx-lm el codificador visual se omite y se pierde la capa multimodal.
- En Apple Silicon la memoria unificada del cómputo (CPU, GPU y modelos) compite con el resto del sistema; en equipos de 48 GB el uso multimodal puede acercarse al límite de Metal Wired Memory.
- Riesgo de alucinación inherente a los modelos generativos: no se documenta mitigación específica más allá de las pruebas de seguridad internas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni se documentan límites de responsabilidad.
- No es posible inferir el tamaño de pesos ni la VRAM exacta por los parámetros del marketplace del catálogo (el propio metadato advierte que el recuento no está verificado).

## Enlaces

- Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 (línea principal): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Variante GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF
- Variante MLX 8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit
- Variante MLX 3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit
- Variante MLX 2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB
