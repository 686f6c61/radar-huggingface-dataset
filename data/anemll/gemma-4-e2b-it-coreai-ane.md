# anemll/Gemma-4-E2B-IT-CoreAI-ANE

## Resumen

Gemma 4 E2B IT CoreAI ANE es un reempaquetado de los pesos oficiales de `google/gemma-4-E2B-it` (modelo multimodal de Google DeepMind, licencia Apache 2.0) en formato CoreAI optimizado para ejecutarse de forma nativa sobre la Apple Neural Engine (ANE) de Macs con Apple Silicon (M5/M6 y MacBook Neo con A18 Pro, macOS 27+). Lo publica el proyecto Anemll y elimina cualquier dependencia de LiteRT o de un runtime Python en inferencia.

El paquete (~3,8 GB) incluye un bundle CoreAI de 4K con cabeza LUT y verificador especulativo Tree8, un drafter MTP de 4K, un codificador visual INT8 de 16 capas empaquetado en `vision.g4`, el tokenizador SentencePiece de Google (vocabulario de 262.144 tokens) y un segundo bundle `forge32` que soporta ventanas de contexto progresivas de 4K a 32K mediante handoffs de KV-cache.

Su relevancia radica en que demuestra inferencia multimodal (texto e imagen) completamente local en hardware de Apple sin GPU dedicada, con throughput medido de hasta 8.700 tok/s en prefill y 170 tok/s en decodificación sobre un M6 de 32 GiB, y de hasta 4.544 tok/s en prefill y 70,8 tok/s en decodificación sobre un A18 Pro de 8 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con codificador visual de 16 capas; bundle CoreAI con verificador especulativo Tree8 (4K) y drafter Chain4/MTP (32K) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4K nativo en `bundle/`; hasta 32K en `forge32/` mediante handoffs progresivos 4K → 8K → 12K → 16K → 32K |
| Tipos de cuantizacion | Pesos empaquetados en formato CoreAI `.aimodel`; codificador visual en INT8 empaquetado (`vision.g4`); tablas LUT de embeddings y scan |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreAI `.aimodel` (MLIR bundle), `.npy` (embeddings, tablas LUT y RoPE), `.g4` (vision), `tokenizer.model` (SentencePiece) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un transformer multimodal de Google DeepMind con un codificador visual de 16 capas y proyección multimodal. Este repositorio no entrena pesos nuevos: reempaqueta los pesos originales y los assets de LiteRT-LM (`gemma-4-E2B-it_coreai_4k.litertlm` y `gemma-4-E2B-it_coreai_4k_32k.litertlm`) en bundles CoreAI nativos para ANE, extrayendo el codificador visual de las secciones 8–10 del paquete LiteRT y añadiendo una fila EOI aprendida.

La innovación principal es la decodificación especulativa nativa: en modo 4K se usa una cabeza LUT con verificador Tree8 y un drafter MTP de 4K (7,7 MB); en modo 32K se emplea un drafter Chain4 (7,9 MB) y un decodificador multifunción que soporta handoffs progresivos de KV-cache entre niveles de contexto. Las tablas de embeddings por capa (PLE), embeddings de tokens y tablas de scan se comparten entre los modos 4K y 32K mediante memory-mapping, evitando duplicaciones. La primera especialización CoreAI de un nuevo nivel de contexto se compila en el dispositivo y se cachea en `AIModelCache`.

## Capacidades

- Generación de texto en inglés con ventana de contexto configurable entre 4K y 32K tokens.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante el codificador visual INT8 nativo.
- Decodificación especulativa integrada (Tree8 en 4K, Chain4 en 32K) para acelerar la generación.
- Ejecución nativa en Apple Neural Engine sin dependencias de LiteRT ni de Python en tiempo de inferencia.
- Handoffs progresivos de KV-cache para escalar el contexto sin recargar el modelo completo.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Modo de razonamiento o thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes locales en macOS con privacidad total: el modelo se ejecuta íntegramente en la ANE del Mac sin enviar datos a la nube, adecuado para procesar documentos confidenciales con contexto de hasta 32K tokens.
- Análisis de capturas y documentos escaneados: el codificador visual INT8 permite extraer texto y describir imágenes en aplicaciones de escritorio nativas de macOS 27+.
- Autocompletado y generación de texto en editores: con 170 tok/s de decodificación en M6 y 70,8 tok/s en A18 Pro, es viable para sugerencias interactivas en tiempo real.
- Procesamiento por lotes de prompts largos: el prefill de 8.700 tok/s en M6 (4K) y 5.597 tok/s (32K) permite clasificar o resumir grandes volúmenes de texto en local.
- Aplicaciones iOS/macOS integradas con Anemll Forge: el paquete se carga directamente desde la carpeta E2B de Forge o mediante la variable `FORGE_E2B_BUNDLE`, facilitando su integración en apps nativas.
- Prototipado de pipelines multimodales sin GPU: investigadores pueden evaluar un modelo visión-lenguaje en un MacBook Neo de 8 GiB sin infraestructura adicional.
- Inferencia de bajo consumo energético: al ejecutarse en ANE en lugar de GPU, reduce el consumo y la temperatura en portátiles durante sesiones prolongadas.

## Benchmarks y rendimiento

Throughput medido en Anemll Forge (diciembre de 2026), mediana de 3 ejecuciones con 128 tokens generados en modo greedy/especulativo:

| Contexto | Tokens de prompt | Handoffs KV | M6 (32 GiB) Prefill | M6 Decode | A18 Pro (8 GiB) Prefill | A18 Pro Decode |
|---|---:|---:|---:|---:|---:|---:|
| 4K (Tree8 LUT) | 3.950 | 0 | 8.700,1 tok/s | 170,4 tok/s | 4.544,5 tok/s | 70,8 tok/s |
| 8K (Chain4, primer uso) | 8.045 | 1 | 4.390,4 tok/s | 109,4 tok/s | 1.007,1 tok/s | 39,3 tok/s |
| 16K (Chain4) | 16.240 | 3 | 7.447,2 tok/s | 96,1 tok/s | 3.859,4 tok/s | 37,0 tok/s |
| 32K (Chain4) | 32.620 | 4 | 5.597,3 tok/s | 62,2 tok/s | 2.588,2 tok/s | 24,8 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores miden exclusivamente rendimiento de inferencia.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine, específicamente Apple M5/M6 y MacBook Neo con A18 Pro, con macOS 27 o superior.
- Memoria: el paquete completo ocupa ~3,8 GB en disco; el A18 Pro de 8 GiB ejecuta el modo 4K y el modo 32K según la tabla de throughput.
- VRAM: no aplica (ejecución en ANE con memoria unificada); no disponible una estimación de memoria residente concreta.
- GPU recomendadas: no aplica; el modelo está especializado para ANE, no para CUDA ni ROCm.
- Opciones de despliegue: Anemll Forge (runtime C CoreAI nativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en M6 el modo 4K alcanza 170,4 tok/s de decodificación y en A18 Pro 70,8 tok/s.
- Compilación: la primera especialización de un nuevo nivel de contexto se compila en el dispositivo y se cachea en `AIModelCache`; en M6 (H18+) y A20 Pro (H19+) se recomienda `MPSGRAPH_ANE_BONDED_COMPILE_MODE=2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B IT CoreAI ANE (este) | no disponible | 4K–32K | Apple ANE (M5/M6, A18 Pro) | Apache 2.0 | Hugging Face (anemll) |
| google/gemma-4-E2B-it | no disponible | no disponible | GPU/CPU genérica | Apache 2.0 | Hugging Face (Google) |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible | LiteRT-LM (Android/escritorio) | Apache 2.0 | Hugging Face (LiteRT) |

Los tres comparten pesos y arquitectura base; la diferencia está en el formato y el runtime: el original de Google es el checkpoint de referencia, el de LiteRT está empaquetado para LiteRT-LM y este repositorio lo está para Anemll Forge sobre ANE. No se dispone de datos de benchmarks de calidad para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Idioma: solo inglés según los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- Hardware restringido: requiere Apple Silicon con ANE y macOS 27+; no funciona en GPUs NVIDIA, AMD ni en CPUs convencionales.
- Dependencia de Anemll Forge: el formato `.aimodel` y los bundles son específicos de este runtime; no son portables a otros motores de inferencia.
- Compilación inicial: la primera ejecución de cada nivel de contexto compila en el dispositivo, lo que introduce latencia adicional hasta que se cachea.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad del modelo base en la información disponible; debe validarse en producción.
- Sesgos: no se documentan sesgos específicos en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` y las atribuciones de los proyectos upstream (Google DeepMind, LiteRT-LM, SentencePiece, Anemll).
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval ni GSM8K que permitan evaluar la precisión del modelo en tareas concretas.
- Repositorio recién creado (0 descargas, 0 likes en el momento de la consulta): el soporte de la comunidad es mínimo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anemll/Gemma-4-E2B-IT-CoreAI-ANE
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Paquete LiteRT-LM base: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Anemll Forge: https://github.com/Anemll/anemll-forge
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- SentencePiece: https://github.com/google/sentencepiece
