# FujitsuPolycom/Gemma-4-E4B-Jetson-Flare

## Resumen

Gemma-4-E4B-Jetson-Flare es una conversión optimizada del modelo multimodal Gemma 4 E4B (variante QAT Q4_0) de Google, preparada por FujitsuPolycom para ejecutarse en GPUs NVIDIA Jetson Orin (arquitectura SM87 / ga10b). El modelo conserva el pipeline image-text-to-text del original: acepta texto e imágenes y genera respuestas de texto, con soporte de decodificación especulativa mediante un asistente MTP emparejado.

La aportación principal de esta ficha no es el modelo base, sino el empaquetado para el runtime Hyperflare (Rust + CUDA Driver API, sin Python, PyTorch, GGUF ni vLLM). Incluye kernels W4A16 INT4 con grupo de 32, pesos tied entre `embed_tokens` y `lm_head` (ahorro de 920 MiB de VRAM), un encoder de visión BF16 de 16 capas y offload a disco NVMe de las Per-Layer Embeddings (PLE) en formato FP8_E4M3_GLOBAL (2,63 GiB fuera de la GPU). El resultado es un modelo de ~4B parámetros que cabe en un Jetson Orin Nano Super de 8 GB con hasta ~53,2K tokens de KV utilizable y decodificación de ~16-20 tok/s.

Es relevante porque demuestra una vía práctica de servir modelos multimodales de tamaño medio en hardware edge con memoria muy restringida, sacrificando el frontend de audio para mantener compatibilidad con el runtime upstream sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4 E4B) con encoder de visión BF16 de 16 capas; decodificación especulativa MTP |
| Parametros totales | ~4B (denominación E4B del modelo base; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta ~53,2K tokens de KV en Jetson Orin Nano 8 GB con `--memory-limit 0.95`; ~45,1K-47,1K en configuración estándar |
| Tipos de cuantizacion | W4A16 INT4 group-32 (QAT Q4_0 del modelo base); PLE en FP8_E4M3_GLOBAL offloaded a disco; encoder de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de Hyperflare/Flare (no GGUF, no safetensors estándar); repo de 6,0 GB |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, una variante entrenada con Quantization-Aware Training (QAT) en Q4_0. Sobre esa base, FujitsuPolycom aplica una conversión específica para SM87: 343 capas lineales del decoder en W4A16 INT4 con grupo de 32 (con un ratio de correlación medio reportado de 0,9999975 frente al original), pesos tied entre `embed_tokens` y `lm_head` (correlación 0,9999974, ahorro de 920 MiB de VRAM) y un GEMM MTP con Tensor Cores de 40 registros (`mma.sync.aligned.m16n8k16`).

La innovación clave es el offload de las Per-Layer Embeddings (PLE) a disco NVMe mediante una `EngramTable` de un solo plano en FP8_E4M3_GLOBAL: 2,63 GiB salen de la GPU y quedan en almacenamiento, con 0 B de VRAM ocupados por esa tabla. Esto libera memoria para el KV cache y permite ventanas de contexto muy superiores a lo habitual en un dispositivo de 8 GB. El encoder de visión se mantiene en BF16 exacto (16 capas, con variantes `vision630`/`1260`/`2520`). El frontend de audio se desactiva intencionadamente para que el core arranque en el `flare` upstream sin parches personalizados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a Google y no se detallan en la model card proporcionada.

## Capacidades

- Generación de texto en inglés (idiomas adicionales no confirmados).
- Comprensión de imágenes: entrada image-text-to-text con soporte de PNG, JPEG y WebP vía data URI o URL.
- OCR: la model card reporta 4/4 aciertos en una prueba de OCR de 4 cuadrantes en 1,94 s.
- Razonamiento de contexto largo: prueba NIAH (Needle In A Haystack) superada a 24,6K tokens.
- Decodificación especulativa con asistente MTP emparejado (`W=1,2,4`, `D=3`, tasa de aceptación del 45,0%).
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) con nombre de modelo `Gemma-4-E4B`.
- Offload de PLE a disco NVMe o a RAM del host (en AGX Orin de 32/64 GB).
- No se menciona soporte de tool calling, function calling ni modo thinking en la información disponible.
- Audio: deshabilitado explícitamente en esta conversión.

## Casos de uso

- OCR y digitalización en edge: el modelo procesa imágenes y transcribe texto visible; los 4/4 en la prueba de 4 cuadrantes en 1,94 s lo hacen apto para lectura de etiquetas, formularios o carteles en dispositivos sin conexión a la nube.
- Asistente multimodal embebido en robots o cámaras industriales: con encoder de visión BF16 y ~45K-53K tokens de contexto, puede mantener conversaciones multi-turno sobre lo que ve la cámara en un Jetson Orin Nano de 8 GB.
- Análisis de documentos largos con imágenes: la ventana efectiva de ~53K tokens y el NIAH superado a 24,6K permiten resumir informes con figuras o tablas escaneadas en local.
- Despliegue en flotas de dispositivos edge: al usar el runtime Hyperflare (Rust + CUDA Driver API) sin Python ni PyTorch, el arranque es de 7,8-9,0 s y el consumo de VRAM fijo es de 3,10 GiB, lo que simplifica la gestión de flotas.
- Prototipado de agentes visuales con API OpenAI-compatible: el endpoint `/v1/chat/completions` acepta imágenes y texto, de modo que herramientas existentes basadas en OpenAI pueden apuntar al servidor local sin cambios de cliente.
- Evaluación de cuantización QAT en producción: al derivar de un modelo QAT Q4_0 con correlaciones >0,99999 frente al original, sirve para validar que la pérdida de calidad por cuantización es despreciable en tareas de visión y texto.
- Inferencia ahorrando memoria con offload de PLE: útil en escenarios donde el almacenamiento NVMe es abundante pero la VRAM es el cuello de botella, como AGX Orin con múltiples servicios concurrentes.

## Benchmarks y rendimiento

Datos de rendimiento reportados en la model card (Jetson Orin Nano Super 8 GB, SM87, 8 SMs, NVMe, `jetson-orin-slim`, `cached_tokens=0`):

| Metrica | Valor |
|---|---|
| VRAM fija / disco PLE | 3,10 GiB / 2,63 GiB |
| KV live (`-200M` / `-400M` / `-200M` con PR #1272 / `0.95`) | 47,1K / 45,1K / 51,2K / 53,2K tokens |
| Prefill en frío (2,1K / 8,4K / 16,8K) | 268,7 / 181,6 / 97,7 tok/s |
| Decode 8 prompts `T=1.0` (`-200M` / `-400M`) | 16,6 (19,0 mediana) / 19,9 tok/s (20,5 mediana, pico 32,7) |
| Tiempo de arranque (`-200M` / `-400M`) | 9,0 s / 7,8 s |
| OCR 4 cuadrantes | 4/4 en 1,94 s |
| `vision_test` | 1,56 s, 34,9 tok/s |
| NIAH a 24,6K tokens | PASS (87,5 prefill) |
| Tasa de aceptación MTP | 45,0% (`W=1,2,4`, `D=3`) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM fija: 3,10 GiB en GPU; 2,63 GiB de PLE offloaded a NVMe (o a RAM del host en AGX Orin).
- GPU objetivo: NVIDIA Jetson Orin con arquitectura SM87 (ga10b), incluido Orin Nano Super 8 GB y AGX Orin 32/64 GB.
- En Jetson Orin Nano 8 GB se recomienda la imagen `local-inference-lab/jetson-orin-slim` (MemTotal 7.940 MiB) y ejecutar `drop_caches` antes del arranque.
- En AGX Orin 32/64 GB funciona con JetPack estándar y `--embedding-table-storage ram`.
- No está pensado para GPUs de escritorio (RTX, A100, H100): el runtime es específico de SM87.
- Despliegue: exclusivamente mediante `flare` (Hyperflare, v0.5.1+) con API OpenAI-compatible en `127.0.0.1:8000`. No soporta vLLM, llama.cpp, Ollama ni TGI.
- Throughput: prefill 97,7-268,7 tok/s según longitud; decode 16,6-19,9 tok/s (pico 32,7).
- Latencia de arranque: 7,8-9,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-Jetson-Flare | ~4B | ~45K-53K KV en 8 GB | Apache 2.0 | Hugging Face (FujitsuPolycom) | Runtime Hyperflare, SM87, PLE en disco |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | ~4B | No disponible | Apache 2.0 | Hugging Face (Google) | Modelo base QAT Q4_0, sin optimización edge |
| google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant | No disponible | No disponible | Apache 2.0 | Hugging Face (Google) | Asistente MTP para decodificación especulativa |
| Otros modelos ~4B edge (p. ej. Phi-3-mini, Llama-3.2-3B) | 3-4B | 4K-128K | MIT / Llama | Hugging Face | No multimodales en todos los casos; sin offload de PLE |

No se dispone de comparativas de rendimiento publicadas frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de Jetson Orin SM87: no es portable a GPUs de escritorio ni a otras arquitecturas sin reconversión.
- El frontend de audio está deshabilitado; no hay capacidades de audio en esta variante.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del inglés.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad en la información disponible.
- El offload de PLE a disco depende de NVMe; un almacenamiento lento degradará la latencia de forma notable.
- En Orin Nano 8 GB es necesario gestionar manualmente `drop_caches` y `--memory-limit`; sin ello, el KV disponible cae por debajo de 47K tokens.
- La decodificación especulativa requiere el asistente MTP emparejado; sin él, el throughput baja.
- Verificar la identidad del publicador `FujitsuPolycom` en el primer arranque: Flare solicita aceptación explícita.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Google.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Gemma-4-E4B-Jetson-Flare
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Asistente MTP: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Releases de Flare: https://github.com/NVIDIA/hyperflare-inference/releases
- PR #1272 (heap trimming): https://github.com/NVIDIA/hyperflare-inference/pull/1272
- Imagen Jetson Orin slim: https://github.com/local-inference-lab/jetson-orin-slim
