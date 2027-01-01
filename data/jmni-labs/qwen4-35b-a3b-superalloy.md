# JMNI-Labs/Qwen4-35B-A3B-Superalloy

## Resumen

Qwen4-35B-A3B-Superalloy es un empaquetado y optimización de inferencia publicado por JMNI-Labs sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. No es un modelo entrenado desde cero: es una conversión a un formato nativo de Apple Silicon y Metal 4 pensado para ejecutarse con el runtime Superalloy en Mac Studio M5 Ultra con al menos 96 GB de memoria unificada.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B (35B de backbone activo, unos 56,8B totales contando las tablas de embeddings residentes y 3B de parámetros activos por token) y una ventana de contexto de 1.048.576 tokens. Mantiene entrada multimodal de texto e imagen (hasta 64 imágenes por petición) y salida de texto, con cuantización INT8 casi sin pérdida, tablas de embeddings en precisión completa y caché KV en FP8.

Su relevancia es práctica: demuestra inferencia multimodal de una ventana de 1M tokens con decodificación especulativa adaptativa en hardware de consumo de Apple, con 54,13 GiB de pesos residentes, 0,00 MB de crecimiento de swap y throughput agregado de hasta 1.258 tok/s a C=32 según las cifras publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + imagen) en el backend del modelo base; runtime nativo Metal 4 (Apple Silicon) |
| Parametros totales | 56,8B (incluyendo tablas de embeddings residentes; 35B de backbone) |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens (1M); capacidad de KV en memoria unificada: 2.682.368 tokens con `--memory-limit 86G` |
| Tipos de cuantizacion | INT8 casi sin pérdida en los pesos, embeddings residentes sin pérdida, caché KV en FP8 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 58,2 GB; 54,13 GiB de pesos residentes en ejecución) |

Otros datos relevantes del empaquetado: identificador de build `apple10-metal4-tp1`, pipeline `image-text-to-text`, hasta 64 imágenes por petición en formatos JPEG/PNG/WebP/GIF/BMP/TIFF/ICO/QOI/PNM/HEIC/HEIF/AVIF, concurrencia C=1..32, arranque aproximado de 9,2 s.

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer MoE de Qwen (Qwen4-35B-A3B) con 35B de backbone, 56,8B totales y 3B activos por token, que en esta build incorpora un codificador de visión nativo y una ventana de contexto de 1.048.576 tokens. El runtime Superalloy ejecuta este backbone sobre Metal 4 con decodificación especulativa basada en MTP (multi-token prediction) adaptativa: la configuración de ejemplo usa 7 tokens de borrador con verificación adaptativa y permite desactivarla con `--mtp-draft-tokens 0`.

Los datos de entrenamiento no están disponibles en la información proporcionada: la ficha no documenta número de tokens, composición del dataset, ni si hubo RLHF, DPO o fases de post-entrenamiento. Tampoco se describe el proceso de cuantización a INT8 ni las técnicas de calibración empleadas. La aportación técnica de esta ficha es de inferencia y despliegue: cuantización INT8 casi sin pérdida, embeddings residentes sin pérdida, caché KV en FP8 y decodificación especulativa adaptativa que eleva el throughput de un solo usuario por encima de 300 tok/s en tareas de código con T=0.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre ventanas de hasta 1M tokens.
- Entrada multimodal de imagen y texto, con salida de texto; hasta 64 imágenes por petición.
- Generación de código: el autor reporta salidas completas en HTML5, Rust y Python en benchmarks de 1K tokens y entre 9,1K y 12,3K tokens.
- Tool calling y function calling: la suite de verificación incluye `Tool Call Roundtrip` y `Structured Output JSON Schema`.
- Compatibilidad con la API OpenAI en `/v1/chat/completions`, además de Anthropic Messages (`count_tokens` incluido) y Responses API, en JSON y SSE.
- Cancelación en mitad de stream con recuperación de KV y secuencias de parada.
- Decodificación especulativa adaptativa (MTP) activable o desactivable en tiempo de ejecución.
- Cacheo de prefijo (prefijo caliente con 15,20× de mejora en TTFT a 4K) y ramificación multi-turno sobre prefijo cacheado.
- Concurrencia hasta C=32 peticiones simultáneas.

## Casos de uso

- Codificación asistida en local sobre Mac Studio: con 304–326 tok/s sostenidos en generación de código y salida completa de ficheros de 1K tokens, es viable para autocompletado, generación de funciones y refactorizaciones en un flujo de trabajo de un único desarrollador.
- Análisis de repositorios grandes: la ventana de 1M tokens y la capacidad de 2,68M tokens en caché KV permiten cargar árboles de proyecto completos y mantener conversaciones largas sin truncar, según la evaluación de needles de 512 a 128K (18/18 correctos).
- Atención al cliente multimodal automatizada: entrada de imágenes (capturas, facturas, fotos de producto) junto a texto en un mismo endpoint compatible con OpenAI, con hasta 64 imágenes por petición y concurrencia C=32 para agregar 1.244–1.258 tok/s.
- Servidor de inferencia multi-usuario en oficina o laboratorio: el barrido a C=1..32 con ITL p95 de 24,4–28,3 ms permite atender un equipo pequeño desde un único Mac Studio con memoria unificada y sin swap.
- Agentes con llamadas a herramientas: la verificación de tool calling, JSON Schema y las APIs OpenAI, Anthropic Messages y Responses facilita integrar el modelo en orquestadores de agentes existentes.
- Procesamiento de documentos extensos con imágenes: extracción y resumen de informes con gráficos o escaneos, combinando prefill alto (8.369–10.642 tok/s entre 4K y 64K) con la entrada de imagen.
- Flujos de generación de front-end: la evaluación de Tetris HTML5 y WebAudio en 9,1K–12,3K tokens con salida válida 3/3 indica utilidad para generar aplicaciones web de un solo fichero.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor para Mac Studio M5 Ultra de 96 GB con `--memory-limit 86G` y 0,00 MB de swap. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

| Carga (C=1, decodificación especulativa) | Throughput medio | Mediana 1s | Pico 1s | Salida |
|---|---:|---:|---:|---|
| HTML5 Tetris (1024 tok, T=0.0) | 323,4 tok/s | 326,6 tok/s | 330,2 tok/s | Código completo |
| Rust Dijkstra (1024 tok, T=0.0) | 304,5 tok/s | 299,1 tok/s | 330,7 tok/s | Código completo |
| Python LRU O(1) (1024 tok, T=0.0) | 325,8 tok/s | 327,9 tok/s | 331,3 tok/s | Código completo |
| Tetris HTML5+WebAudio (9,1K–12,3K tok, T=0.0) | 317,9 tok/s | 308,6 tok/s | 367,9 tok/s | 3/3 válidos |
| Tetris HTML5+WebAudio (9,7K–11,6K tok, T=0.6) | 318,1 tok/s | 321,6 tok/s | 386,4 tok/s | 3/3 válidos |

| Concurrencia (barrido `clink`, 4 dominios) | Throughput agregado | Por petición | ITL p95 |
|---|---:|---:|---:|
| C=1 | 193,2–200,8 tok/s | 193,2–200,8 tok/s | 16,1–16,4 ms |
| C=2 | 291,2–306,3 tok/s | 151,3–165,6 tok/s | 20,4 ms |
| C=4 | 384,8–414,1 tok/s | 97,3–115,3 tok/s | 27,2–28,3 ms |
| C=8 | 690,7–699,0 tok/s | 91,9–95,5 tok/s | 26,9–27,2 ms |
| C=16 | 993,0–1.008,3 tok/s | 63,3–63,7 tok/s | 26,9–27,2 ms |
| C=32 | 1.244,2–1.258,0 tok/s | 39,2–40,0 tok/s | 24,4–24,9 ms |
| C=32 mixto (96 eventos prefill+decode) | 303,4 tok/s | — | — |

| Contexto | Prefill en frío | TTFT | Decode en contexto profundo (C=1) |
|---|---:|---:|---:|
| 4K | 8.369 tok/s | 493,0 ms (prefijo caliente: 55,5 ms) | — |
| 8K | 9.885 tok/s | 833,7 ms | 262,6 tok/s |
| 16K | 10.290 tok/s | 1,60 s | — |
| 32K | 10.642 tok/s (pico 10.797) | 3,08 s | 200,1 tok/s |
| 64K | 10.450 tok/s | 6,28 s | 195,0 tok/s |
| 128K | 9.722 tok/s | 13,49 s | 134,9 tok/s |

Otras verificaciones reportadas: 20/20 en protocolo y endpoints (health, models, chat/completions JSON y SSE, Anthropic Messages, Responses API, UTF-8 multi-byte, tool call, JSON Schema, stop sequences, cancelación con recuperación de KV, smoke de visión), 18/18 needles de 512 a 128K, 4/4 en needle-checksum (5,2 s) y 0 errores de ejecutor.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 54,13 GiB de pesos residentes; el autor recomienda `--memory-limit 86G` sobre un equipo de 96 GB y elevar el límite de GPU cableada a 88 GiB con `sudo sysctl iogpu.wired_limit_mb=90112`. No se documentan configuraciones inferiores.
- GPU recomendadas: Apple M5 Ultra en Mac Studio con 96 GB o más de memoria unificada y macOS 27.x. No hay soporte documentado para CUDA (A100, H100, RTX 4090) ni para GPU de consumo convencionales.
- Cabe en GPU de consumo: no, según la información disponible; el requisito mínimo documentado es un Mac Studio M5 Ultra de 96 GB.
- Opciones de despliegue: exclusivamente el runtime Superalloy (`superalloy run JMNI-Labs/Qwen4-35B-A3B-Superalloy`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque de unos 9,2 s; 193–201 tok/s en C=1 con el barrido de 4 dominios y 304–326 tok/s en tareas de código con decodificación especulativa; hasta 1.258 tok/s agregados a C=32; TTFT de 493 ms a 4K en frío y 55,5 ms con prefijo caliente; ITL p95 de 16,1 ms a C=1 y 24,4–28,3 ms hasta C=32.

## Comparativa con modelos similares

No se dispone de datos de modelos alternativos en la información proporcionada más allá del modelo base del que deriva esta build.

| Modelo | Parametros | Contexto | Precisión / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Superalloy | 56,8B totales / 3B activos | 1.048.576 | INT8, safetensors, runtime Metal 4 | Apache 2.0 | Hugging Face, runtime Superalloy |
| Qwen/Qwen4-35B-A3B-FP8 (base) | No disponible en la ficha | No disponible en la ficha | FP8 | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

El rendimiento comparado con el modelo base no está disponible: la ficha publica cifras absolutas de esta build, no comparativas frente a FP8 sin cuantizar ni frente a otros runtimes.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información sobre evaluación de sesgos en la información proporcionada; al derivar de Qwen4-35B-A3B-FP8 hereda las limitaciones del modelo base, que esta ficha no documenta.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; las pruebas de long-context (18/18 needles) miden recuperación de información, no veracidad.
- Limitaciones de contexto e idioma: la lista de idiomas soportados no está disponible; las evaluaciones publicadas son de código, matemáticas, tool calling y visión, sin desglose por idioma.
- Restricciones de hardware: el modelo depende de macOS 27.x, Metal 4 y un runtime propietario de terceros (Superalloy); no hay checkpoint utilizable en CUDA, vLLM, llama.cpp u Ollama.
- Requisito de memoria: 54,13 GiB de pesos residentes obligan a máquinas de 96 GB como mínimo documentado; un Mac de 64 GB no está soportado según el autor.
- Ajuste del sistema: exige cambiar `iogpu.wired_limit_mb` y `ulimit -n 8192`; sin ello la ejecución con 1M de contexto y C=32 puede fallar.
- Precisión cuantizada: los pesos están en INT8 y la caché KV en FP8; no se publican comparativas de calidad frente al FP8 original, por lo que la degradación real no está cuantificada.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 31 de diciembre de 2026; es un artefacto muy reciente y sin validación externa.
- Cifras de rendimiento: todas proceden del propio autor en un único equipo (Mac Studio M5 Ultra de 96 GB) y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-Superalloy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Runtime Superalloy: https://superalloy.dev
- Licencia (Apache 2.0) incluida en el repositorio: ./LICENSE
- Imagen de benchmark referenciada en la model card: ./benchmark.png
