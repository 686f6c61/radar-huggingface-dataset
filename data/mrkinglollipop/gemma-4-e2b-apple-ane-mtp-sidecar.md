# MrKingLollipop/Gemma-4-E2B-Apple-ANE-MTP-Sidecar

## Resumen

Gemma-4-E2B-Apple-ANE-MTP-Sidecar es un paquete de despliegue y servidor auxiliar (sidecar) creado por el usuario MrKingLollipop que permite ejecutar el modelo Google Gemma 4 E2B (variante instruct, 32K de contexto) íntegramente sobre la Apple Neural Engine (ANE) de chips Apple Silicon, sin utilizar la GPU Metal. Se apoya en Google LiteRT-LM y Apple Core AI, y añade decodificación especulativa MTP (Multi-Token Prediction) ejecutada también sobre la ANE, además de un servidor compatible con la API OpenAI (`/v1/chat/completions`) con streaming SSE.

El interés del proyecto reside en su propuesta de "zero-GPU": el modelo consume 0 % de GPU y aproximadamente 1,37 GB de memoria USS, lo que permite mantenerlo como servicio permanente en segundo plano mientras la GPU se dedica a otros modelos (por ejemplo, un LLM de 30B en MLX). Según las mediciones del autor en un M5 Max, la decodificación alcanza hasta 109,3 tok/s con MTP activado (2,03× de aceleración) y el arranque en caliente se reduce a 3,19–4,29 s gracias al cacheado de la especialización de Core AI.

El repositorio no contiene pesos nuevos: es un envoltorio de inferencia sobre `google/gemma-4-E2B-it` y el bundle `litert-community/gemma-4-E2B-it-litert-lm`, con licencia Apache 2.0 y un tamaño total de 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, variante instruct); el sidecar añade decodificación especulativa MTP sobre ANE |
| Parametros totales | no disponible (denominación E2B del modelo base; cifra exacta no publicada en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (buckets de 4K a 32K en Core AI) |
| Tipos de cuantizacion | no disponible (bundle LiteRT-LM precompilado para Core AI; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM con grafos Core AI para ANE) |

## Arquitectura y entrenamiento

El modelo base es Google Gemma 4 E2B en su variante instruct, un transformer de la familia Gemma 4. El repositorio no entrena ni ajusta el modelo: lo empaqueta para ejecución en la ANE mediante LiteRT-LM y Apple Core AI, con cinco grafos de borrador MTP (`mtp_drafter_cache_*`) correspondientes a los buckets de contexto de 4K a 32K. La innovación técnica principal es la carga de esos grafos de decodificación especulativa en la ANE en el momento de crear el motor (`litert_lm.Engine(...)` con `SpeculativeDecodingConfig(mode=SpeculativeDecodingMode.ON)`); si se pasa solo en `create_conversation()`, el sistema cae silenciosamente a decodificación no especulativa.

El segundo elemento diferencial es la especialización persistente de Core AI en un `cache_dir`: la primera compilación de los cinco buckets tarda entre 126 y 225 s, pero los arranques posteriores se reducen a 3,19 s (MTP desactivado) o 4,29 s (MTP activado). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en dos modos expuestos como alias: `gemma-4-E2B-it-ANE` (modo rápido, `enable_thinking=False`) y `gemma-4-E2B-it-ANE-thinking` (modo razonamiento, `enable_thinking=True`, con salida separada en `reasoning_content` y `content`).
- Generación de código: el autor incluye una prueba con Python (`TokenBucketRateLimiter` y tests) a 89,8 tok/s con MTP.
- Resumen de documentos largos: caso medido con un documento real de 6.866 tokens a 69,6 tok/s.
- Recuperación en contexto largo: supera pruebas needle-in-a-haystack en 512, 4K, 16K y 32K tokens.
- Servidor compatible con OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`) con streaming SSE en tiempo real.
- Ejecución con 0 % de GPU y sin contención medible con cargas Metal simultáneas (+1,1 % de variación en el modelo MLX concurrente).
- CLI integrada para resumen (`summarize`) y chat (`chat --stream`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Servicio auxiliar permanente en macOS: mantener el modelo como sidecar OpenAI-compatible en el puerto 8008 con arranque en caliente de ~4,3 s, para atender peticiones ligeras de chat o resumen sin ocupar la GPU.
- Coprocesamiento junto a modelos grandes en GPU: ejecutar Gemma 4 E2B en la ANE mientras un LLM de 30B en MLX satura la GPU Metal, aprovechando la ausencia de contención medida (+1,1 %).
- Resumen de documentos largos en local: procesar documentos de ~7K tokens con prefill a ~6.000 tok/s y decodificación a 69,6 tok/s, adecuado para resúmenes de README, informes o contratos en un portátil Apple Silicon.
- Asistencia de código en el editor: generar fragmentos y tests en Python a ~90 tok/s con MTP, integrándolo como backend OpenAI-compatible en plugins de IDE.
- Razonamiento en dos fases: usar el alias `gemma-4-E2B-it-ANE-thinking` para tareas que requieren cadena de razonamiento separada (`reasoning_content`) y el alias rápido para respuestas directas.
- Automatización de bajo consumo en estaciones de trabajo: despliegue always-on con ~1,37 GB de memoria USS para tareas de clasificación, extracción o generación breve sin coste energético de GPU.
- Evaluación de decodificación especulativa en ANE: usar los scripts `bench_gemma4_ane.py` y el servidor como banco de pruebas para medir MTP, TTFT y escalado de contexto en Apple Silicon.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5 Max (128 GB, macOS 27.2.1), con `temperature=0.0` y `thinking=off`:

| Carga / contexto | Prefill ANE | TTFT | Decode MTP OFF | Decode MTP ON | Aceleración MTP | NIAH |
|---|---:|---:|---:|---:|---:|:---:|
| 512 (653 tok) | 5.608 tok/s | 0,126 s | 53,9 tok/s | 109,3 tok/s | 2,03× | PASS |
| 4K (4.686 tok) | 6.230–6.524 tok/s | 0,737 s | 50,6 tok/s | 88,4 tok/s | 1,75× | PASS |
| Resumen real 6,9K (6.866 tok) | 5.988 tok/s | ~1,15 s | 51,3 tok/s | 69,6 tok/s | 1,36× | — |
| 16K (18.366 tok) | 4.440–4.490 tok/s | 4,12 s | 37,7 tok/s | 47,5 tok/s | 1,26× | PASS |
| 32K (31.758 tok) | 3.371 tok/s | 9,45 s | 38,2 tok/s | 47,3 tok/s | 1,24× | PASS |
| Código Python | 2.550 tok/s | ~0,02 s | 53,5 tok/s | 89,8 tok/s | 1,68× | — |

Arranque y memoria:

| Modo de arranque | Inicialización | Memoria USS |
|---|---:|---:|
| Primera especialización Core AI (5 buckets, 32K) | 224,87 s | 2,38 GB |
| Reinicio en caliente con `cache_dir` (MTP OFF) | 3,19 s | 1,32 GB |
| Reinicio en caliente con `cache_dir` (MTP ON) | 4,29 s | 1,37 GB |

Prueba de convivencia GPU Metal + ANE: un modelo `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` en oMLX pasó de 53,5 tok/s en solitario a 54,1 tok/s (+1,1 %) mientras Gemma 4 E2B ejecutaba un prefill de 18.366 tokens y decodificación MTP en la ANE.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Apple Neural Engine y macOS 27.2 o superior (mediciones en M5 Max de 128 GB).
- Memoria: ~1,37 GB USS en ejecución con MTP activado; ~1,32 GB con MTP desactivado; 2,38 GB durante la primera especialización.
- GPU: 0 % de uso de GPU Metal; no requiere GPU dedicada ni VRAM tradicional.
- Almacenamiento: repositorio de 3,2 GB más el `cache_dir` de especialización Core AI.
- Despliegue: LiteRT-LM nightly (`litert-lm-nightly 0.22.0.dev20261221`), `ai-edge-litert-sdk-apple-coreai-nightly 2.6.0.dev20261221`, `coreai-core 1.0.0` y Python 3.12; servidor OpenAI-compatible incluido (`ane_gemma4_server.py`).
- Latencia: TTFT de 0,126 s en 512 tokens hasta 9,45 s en 32K; throughput de decodificación entre 47,3 y 109,3 tok/s según contexto y MTP.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en la información disponible: el formato `.litertlm` y la ruta Core AI son específicos de LiteRT-LM en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecución | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-Apple-ANE-MTP-Sidecar | no disponible (base E2B) | 32K | ANE, 0 % GPU | Apache 2.0 | Sidecar OpenAI-compatible con MTP; hasta 109 tok/s en M5 Max |
| google/gemma-4-E2B-it | no disponible (E2B) | 32K (según este repo) | GPU/CPU estándar | Apache 2.0 (según este repo) | Modelo base original de Google |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible | LiteRT-LM | no disponible | Bundle LiteRT-LM sin el sidecar MTP ni el servidor OpenAI |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 30B (según nombre) | no disponible | GPU Metal (MLX) | no disponible | Usado en la prueba de convivencia; mucho mayor y dependiente de GPU |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un proyecto personal sin validación externa ni mantenimiento garantizado.
- Dependencias de versiones nightly (`litert-lm-nightly`, `ai-edge-litert-sdk-apple-coreai-nightly`) y de macOS 27.2+, lo que implica riesgo de rotura por cambios de API.
- La primera ejecución requiere entre 126 y 225 s de especialización Core AI; sin `cache_dir` persistente el arranque es muy lento.
- El modo MTP solo se activa si `SpeculativeDecodingConfig` se pasa en la creación del motor; pasarlo en `create_conversation()` cae a decodificación no especulativa sin aviso.
- Los benchmarks son del propio autor en un único equipo (M5 Max); no hay validación independiente ni comparación con MMLU, HumanEval o GSM8K.
- No se detallan idiomas soportados, cuantizaciones ni parámetros exactos; la información sobre capacidades multimodales o tool calling no está disponible.
- Riesgo de alucinación y sesgos del modelo base Gemma 4 E2B: no documentados en la información disponible.
- La licencia Apache 2.0 figura en el repositorio, pero conviene verificar las condiciones de uso comercial del modelo base de Google antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrKingLollipop/Gemma-4-E2B-Apple-ANE-MTP-Sidecar
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Bundle LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Script de benchmarks incluido en el repo: `./bench_gemma4_ane.py`
- Servidor sidecar incluido en el repo: `ane_gemma4_server.py`
