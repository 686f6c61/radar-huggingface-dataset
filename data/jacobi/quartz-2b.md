# jacobi/quartz-2b

## Resumen

Quartz 2B (identificador interno `quartz-2b-v8`) es un modelo multimodal any-to-any compacto derivado de `google/gemma-4-E2B-it` mediante fine-tuning, publicado por el usuario jacobi. Está diseñado específicamente para el motor de inferencia Quartz, escrito en Rust, con soporte para CUDA/Blackwell (NVFP4), Apple Silicon Metal y CPU x86_64 con AVX-512 y AVX2. Su propuesta central es unificar en un único modelo de aproximadamente 2B parámetros tareas de decisión calibrada (lo que el autor denomina "System-1"), grounding visual, comprensión de audio y vídeo, contexto largo de hasta 1M de tokens y chat conversacional convencional.

La arquitectura subyacente es la del modelo base Gemma 4 E2B, sobre la que se añade una segunda cabeza de decisión que permite tareas estructuradas como elección entre opciones (`choice`), abstención (`noul`), puntuación (`score`), selección múltiple, localización de cajas delimitadoras (`box`), intervalos temporales (`time_span`) y fragmentos de texto (`text_span`). El autor afirma que el comportamiento de chat del modelo base se conserva íntegramente, con una deriva declarada de `0.000000` respecto a Gemma 4 E2B.

El modelo es relevante por su enfoque en eficiencia en el borde: huella de 4,4 a 5,2 GiB según cuantización, latencias de decisión de 20 a 23 ms en GPU y throughput de decodificación de hasta 857 tok/s con `B=8` en NVFP4. Se distribuye bajo licencia Gemma y con pesos en formato safetensors con shards `lm_head` perezosos en formato `.qshard`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 E2B con doble cabeza (chat y decisión calibrada) |
| Parámetros totales | Aproximadamente 2B (modelo base `gemma-4-E2B-it`; dimensión `d = 1536`) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 1.000.006 tokens (contexto disperso) |
| Tipos de cuantización | `nvfp4`, `int8`, `q4_0` |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Gemma License / Terms of Use |
| Formato de pesos | `.safetensors` con tokenizer embebido (`__quartz.tokenizer_json`) y shard `lm_head` en `.qshard` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer multimodal de aproximadamente 2B parámetros con dimensión oculta de 1536. Sobre esta base, el autor añade una segunda cabeza de decisión que produce salidas estructuradas y calibradas para tareas de clasificación, abstención, puntuación, selección múltiple, localización espacial (cajas) y localización temporal (intervalos de audio y vídeo). El modelo se ejecuta exclusivamente sobre el motor Quartz, escrito en Rust, que implementa decodificación especulativa sin pérdida (EAGLE-3 en la variante `int8`) y soporte para NVFP4 en GPUs Blackwell, Metal en Apple Silicon y AVX-512/AVX2 en CPU.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se emplearon técnicas de RLHF o DPO. El autor declara que el comportamiento conversacional del modelo base se preserva con deriva cero, lo que sugiere un entrenamiento cuidadosamente regularizado para no degradar las capacidades originales de Gemma 4 E2B. La innovación técnica destacable es la unificación de decisiones calibradas y chat generativo en un único modelo compacto, junto con el contexto disperso de 1M de tokens con ingesta en streaming a aproximadamente 5.000 tok/s.

## Capacidades

- Generación de texto y chat conversacional multi-turno (System-2 streaming chat).
- Decisiones calibradas estructuradas: `choice`, `noul` (abstención), `score`, `multi_choice`, `box`, `time_span`, `text_span`.
- Grounding visual con localización de cajas delimitadoras en vocabulario abierto (imágenes COCO, documentos, interfaces de usuario).
- Comprensión de audio con clasificación y localización temporal exacta de eventos.
- Comprensión de vídeo multi-frame con clasificación y localización temporal.
- Contexto largo de hasta 1M de tokens con recuperación dispersa (sparse NIAH).
- Capacidades de OCR implícitas en las tareas de documento e interfaz.
- Soporte multilingüe (inglés y otros idiomas, sin listado detallado disponible).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Moderación y triaje de correo o tickets: uso de `qz decide` con opciones cerradas (`yes`/`no`) y abstención (`noul`) para clasificar urgencia en 20 a 23 ms por decisión, adecuado para pipelines de alta frecuencia.
- Anonimización y extracción documental: la cabeza `box` permite localizar campos concretos (por ejemplo, "barra de búsqueda" o campos de formulario) en capturas de pantalla e imágenes de documentos con BoxIntel 56,27 y Acc@0.5 del 62,3%.
- Análisis de audio en tiempo real: clasificación de eventos sonoros (ESC-50) y localización temporal (`time_span`) con 94,1% de tAcc@0.5 y más de 30 veces tiempo real, útil para monitorización de llamadas o detección de eventos.
- Análisis de vídeo para vigilancia o QA: clasificación y localización temporal de eventos en vídeo multi-frame a 25,7+ FPS con 100% de tAcc@0.5, apto para resumen automático de clips.
- Recuperación en documentos largos: el contexto de 1M de tokens con recuperación dispersa permite responder preguntas sobre corpus extensos con ingesta en streaming a 5.000 tok/s.
- Asistentes de escritorio en el borde: con huella de 4,6 GiB en `nvfp4` o `q4_0`, el modelo cabe en GPUs de consumo (RTX 50-series) y en Apple Silicon, habilitando asistentes locales multimodales sin conexión.
- Automatización de QA visual en CI/CD: integración del servidor Quartz con `qz box` para validar capturas de interfaz en pruebas de regresión visual.

## Benchmarks y rendimiento

Resultados declarados por el autor (RTX 5090 CUDA y Threadripper AVX-512, con 0% de contaminación declarada en JevBench):

| Benchmark | Métrica | Resultado |
|---|---|---|
| ImageJevBench Box (300 imágenes, @560) | BoxIntel / Acc@0.5 / Acc@0.75 / p50 | 56,27 / 62,3% / 44,3% @ 525,7 ms |
| JevBench Public Text (231 ítems) | Pure-S1 v1.3_est / Cascade Overall / p50 | 69,52 / 73,2% @ 20-23 ms |
| Audio (500 clips) | Cls Acc / time_span tAcc@0.5 / ECE | 92,05% / 94,1% (0,872 tIoU) / 0,059 |
| Vídeo multi-frame (265 clips) | Cls Acc / time_span tAcc@0.5 / FPS | 97,78% / 100,0% (0,760 tIoU) @ 25,7+ FPS |
| Long Context Sparse NIAH (4K a 1.000.006 tokens) | Block Recall y S1 Acc | 100% (56/56) |
| Throughput de decodificación | CUDA NVFP4 / Q4_0 / CPU AVX-512 | 325 y 857 tok/s (B=1 y B=8) / 606+ tok/s / 114-154 tok/s |

Desglose adicional de ImageJevBench: `coco/single` 77,8 (88,8%), `coco/ref` 64,6 (74,3%), `ui/ui` 50,4 (56%), `coco/small` 39,7 (44%).

## Requisitos de hardware

- VRAM estimada: 4,6 GiB para `nvfp4` y `q4_0`; 5,6 GiB para `int8`.
- GPU recomendadas: RTX 50-series / Blackwell para NVFP4 (máximo rendimiento); cualquier GPU CUDA para `q4_0` e `int8`; Apple Silicon con Metal; CPU x86_64 con AVX-512 o AVX2.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6 GiB de VRAM para las cuantizaciones de 4,6 GiB.
- Opciones de despliegue: exclusivamente el motor Quartz (`quartz serve --backend auto`), con CLI `qz` para decisiones, cajas, spans y chat. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 20-23 ms p50 en decisiones de texto; 525,7 ms p50 en localización de cajas; throughput de chat de 325 tok/s (B=1) y 857 tok/s (B=8) en NVFP4; 606-710 tok/s en Q4_0 CUDA; 114-154 tok/s en CPU AVX-512.

## Comparativa con modelos similares

| Sistema | Base | Text v1.3 | Hard Acc | p50 | Multimodal y chat |
|---|---|---:|---:|---|---|
| Decision 2B (FlyMy.AI) | MiniCPM5-2B | 72,04 | 58,2% | 189 ms | Solo texto S1 |
| **quartz-2b-v8** | Gemma-4-E2B | 69,52 (S1) | 45,1-48,6% | 20-23 ms | Chat (325-857 t/s) + OCR + Box 56,3 + Audio 92% + Vídeo 98% + contexto 1M |
| Malkuth-2B | 2B | 67,13 | 44,5% | 45 ms | Solo texto S1 |
| system-one-open | Gemma-4-E2B | 66,60 | 49,1% | 652 ms | Solo texto S1 (30 veces más lento) |
| decider-2b | Qwen3.5-2B | 61,68 | 47,3% | 261 ms | Solo texto S1 |

Quartz 2B destaca por latencia muy inferior (20-23 ms frente a 45-652 ms de los competidores) y por ser el único de la comparativa con capacidades multimodales, contexto de 1M y chat generativo, a costa de una precisión ligeramente inferior en Hard Acc frente a Decision 2B.

## Limitaciones y advertencias

- Sujeto a la Gemma License / Terms of Use, que restringe usos prohibidos; es necesario revisar los términos upstream antes de uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación inherente a modelos generativos; las tareas de decisión mitigan parte del riesgo mediante abstención (`noul`) y calibración (ECE declarada), pero no lo eliminan.
- Idiomas soportados no detallados más allá de inglés y "multilingual"; el rendimiento en castellano no está verificado.
- Dependencia exclusiva del motor Quartz: no hay soporte documentado para ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Los sidecars LoRA de 4B (`quartz-4b`, `d = 2560`) no son compatibles con este modelo (`d = 1536`).
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacobi/quartz-2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Motor de inferencia Quartz: https://github.com/jpetrucciani/quartz
