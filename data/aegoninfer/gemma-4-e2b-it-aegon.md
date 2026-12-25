# AegonInfer/gemma-4-E2B-it-aegon

## Resumen

Gemma 4 E2B (Aegon) es un empaquetado cuantizado y optimizado del modelo multimodal `google/gemma-4-E2B-it` de Google, distribuido por AegonInfer en formato propietario `.aegon` v1 para su uso con el motor de inferencia Aegon, un runtime sin SDK orientado a inferencia en dispositivos Android con GPU Adreno mediante Vulkan y NPU Hexagon v75 de Qualcomm. El modelo resuelve el problema de desplegar un modelo de lenguaje y visión de nivel "edge" en un telefono de gama alta sin depender de servidores ni de SDK propietarios de terceros.

La arquitectura subyacente es un decoder de 35 capas con atencion deslizante y completa, Double-Wide MLP, Per-Layer Embeddings (PLE), un encoder de vision embebido y un modelo borrador asistente para decodificacion especulativa. El perfil `q4` empaqueta todas las proyecciones lineales del tronco con cuantizacion simetrica de 4 bits en grupos de 32 (4,5 bits por peso) manteniendo las normalizaciones en FP32.

Su relevancia actual radica en que combina un modelo base reciente de Google con un runtime que alcanza 658 tok/s de prefill y hasta 50,9 tok/s de decodificacion en un Galaxy S24 Ultra, con un pico de memoria residente de 1,2 a 2,4 GiB segun el backend, lo que permite usar modelos multimodales cuantizados en produccion movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder Transformer de 35 capas (atencion deslizante + atencion completa intercaladas), Double-Wide MLP, Per-Layer Embeddings (PLE), encoder de vision embebido y modelo borrador asistente para decodificacion especulativa |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Perfil `q4`: cuantizacion simetrica group-32 en 4 bits (Q4_G32, 4,5 bits/peso) para proyecciones lineales; RMSNorm en FP32; archive con alineacion de 128 bytes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archive zero-copy con mmap); borrador en safetensors (`drafter/model.safetensors`); encoder de vision embebido a partir de `gemma-4-E2B-it-mmproj.gguf` |
| Modelo base | `google/gemma-4-E2B-it`, revision `4adf15748de9e1a0097b6274cee9c15836c41c37` |
| Libreria | aegon |
| Tamano del repositorio | 9,0 GB (modelo `q4`: 2,95 GB; borrador: 150,27 MiB) |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` es un decoder de 35 capas que alterna atencion deslizante y atencion completa, con Double-Wide MLP y Per-Layer Embeddings (PLE), orientado a dispositivos con presupuesto de memoria restringido. Sobre esa base, AegonInfer anade un encoder de vision embebido (el `mmproj` de `google/gemma-4-E2B-it-qat-q4_0-gguf`) y un modelo borrador asistente (`gemma_assistant`) que habilita decodificacion especulativa para incrementar el rendimiento en generacion autoregresiva.

Los pesos del archive se empaquetan a partir de los safetensors BF16 oficiales de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, evitando una doble cuantizacion. En concreto, todas las proyecciones lineales del tronco se cuantizan con esquema simetrico group-32 de 4 bits (4,5 bits por peso: nibbles emparejados con escalas FP16 de 128 bytes alineadas cada 32 elementos, para cargas directas HVX/NEON/Vulkan), mientras que las normas RMSNorm permanecen en FP32. Cada archive `.aegon` v1 alinea tensores a 128 bytes e incrusta configuracion y tokenizer para un arranque por `mmap` sin copias. No se han publicado en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, mezcla del dataset o procedimientos de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles, con soporte de modo "it" (instruction tuned) heredado del modelo base.
- Comprension de imagenes (pipeline image-text-to-text) mediante el encoder de vision embebido en cada archive `.aegon`.
- Decodificacion especulativa opcional con el borrador `gemma_assistant`, que multiplica el throughput en generacion libre (prosa).
- Modo "grounded decode" que acelera respuestas ancladas a contexto (por ejemplo, RAG o lectura de documentos).
- Capacidades de cuantizacion QAT oficiales de Google 4-bit QAT para preservar calidad tras la compresion.
- Inferencia en dispositivo Android con tres backend seleccionables: Vulkan (GPU Adreno), Hexagon v75 (NPU) e Hybrid (prefill en Vulkan, decode en Hexagon).
- Ejecucion offline, sin conexion a red, con pico de memoria residente bajo (1,2-2,4 GiB).
- Soporte via `aegon-cli` de entrada de imagen (`--image`) y de borrador externo (`--draft-model`).
- No se detalla en la informacion disponible: soporte de tool calling, function calling, agentes multi-turno, ni capacidades de audio.

## Casos de uso

- Asistente multimodal en movil sin conexion: descripcion de fotos y respuestas de texto en un Galaxy S24 Ultra usando el encoder de vision embebido y perfiles Vulkan/Hexagon, sin enviar datos a la nube.
- Traduccion y accesibilidad en dispositivo: el motor de decode especulativo con borrador llega a 36-38 tok/s en prosa, adecuado para subtitulado en tiempo real o lectura de pantalla en telefonia.
- Atencion al cliente offline en dispositivos: prefill de 658 tok/s en Vulkan permite procesar prompts largos desde RAG local sin latencia perceptible.
- Analisis de documentos e imagenes en campo: uso del "grounded decode" (44-51 tok/s en S24 Ultra) para responder preguntas ancladas a capturas, facturas o senalizacion fotografiada.
- Telemetria y mantenimiento industrial en tablet Android rugged: despliegue sobre NPU Hexagon con 1,2 GiB de RSS, ideal para entornos sin cobertura y con restricciones de memoria.
- Evaluacion y benchmarking de motores on-device: Aegon Bench descarga el `.aegon` verificado por SHA-256 y compara los tres backends con `--temp 0`, sirviendo para elegir backend segun el equilibrio latencia/memoria.
- Prototipado rapido via `aegon-cli` de agentes de vision en shell: comandos simples con `--image` y `--draft-model` permiten integrar el modelo en scripts de validacion de pipelines.

## Benchmarks y rendimiento

Mediciones publicadas en Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, Adreno 750 Vulkan + Hexagon v75, `--temp 0`):

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prosa + drafter (tok/s) | Grounded decode (tok/s) | Handoff (ms) | RSS pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Vulkan (Adreno 750) | 658,3 | 23,7 | 37,8 | 50,9 | — | 2366 |
| Hexagon v75 | 194,5 | 25,8 | 36,6 | 40,2 | — | 1258 |
| Hybrid | 601,6 | 26,6 | 34,2 | 44,4 | 6,5 | 2388 |

Nota del autor: las cifras del S24 Ultra se midieron sobre empaques `.aegon` del mismo perfil de cuantizacion construidos a partir del GGUF `Q4_K_M`, mientras que los archives subidos al repositorio se empaquetan a partir de los safetensors QAT 4-bit oficiales de Google.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada en inferencia: 1,2 GiB de RSS pico en NPU Hexagon, hasta 2,4 GiB en Vulkan o Hybrid, con archive `q4` de 2,95 GB en disco.
- GPU recomendadas: Adreno 750 (Snapdragon 8 Gen 3) validada con Vulkan 1.3; NPU Hexagon v75 validada en el mismo SoC. No se documentan resultados en GPUs de escritorio (A100, H100, RTX 4090) ni en otros Snapdragon.
- Cabe en telefono de gama alta (Samsung Galaxy S24 Ultra); la informacion disponible no reporta compatibilidad con GPUs de consumo de escritorio.
- Opciones de despliegue: Aegon Bench (Android) y `aegon-cli` (CLI de escritorio/ADB); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato `.aegon` es exclusivo del motor Aegon.
- Latencia y throughput: 658 tok/s de prefill en Vulkan, 26,6 tok/s de decode simple en Hybrid, hasta 50,9 tok/s con grounded decode en Vulkan; handoff Hybrid de 6,5 ms.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento on-device | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B (Aegon) | Transformer 35 capas, vision, spec decoding | No disponible | Hasta 50,9 tok/s decode / 658 tok/s prefill en S24 Ultra | Apache 2.0 | `.aegon` v1 via AegonInfer |
| `google/gemma-4-E2B-it` (base) | Transformer 35 capas con vision | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face, safetensors BF16 / QAT |
| `google/gemma-4-E2B-it-qat-q4_0-gguf` | Mismo modelo en GGUF Q4 | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face, GGUF |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized` | Mismo modelo, QAT 4-bit sin cuantizar | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face, safetensors |

No se dispone de datos comparativos de benchmarks de calidad ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion proporcionada no detalla sesgos conocidos del modelo base; al estar orientado a uso general en ingles, probablemente presentara sesgos linguisticos y de dominio no documentados.
- No se han publicado evaluaciones de alucinacion ni de calidad tras cuantizacion; las mediciones publicadas son de rendimiento (tok/s y RSS), no de precision.
- La longitud de contexto y la lista de idiomas soportados no se especifican; no asumir capacidades multilingues mas alla de las del modelo base.
- El formato `.aegon` es propietario del motor Aegon: no puede ejecutarse en vLLM, llama.cpp, Ollama, TGI ni otras herramientas estandar. Requiere `aegon-cli` o Aegon Bench.
- Los benchmarks se validaron unicamente en Snapdragon 8 Gen 3 (Galaxy S24 Ultra); no hay datos para lecturas en otros SoC Adreno/Hexagon ni en GPUs de escritorio.
- Se recomienda verificar las sumas SHA-256 publicadas en `manifest.json` y en la tabla de ficheros antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero es obligatorio conservar el aviso de licencia y la atribucion a Google (modelo base) y al empaquetado de AegonInfer.
- Las cifras del S24 Ultra se midieron sobre packs `.aegon` derivados del GGUF Q4_K_M, no sobre los archives QAT que se distribuyen en el repositorio; puede haber variaciones menores de calidad y velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegonInfer/gemma-4-E2B-it-aegon
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Safetensors QAT 4-bit (origen de pesos): https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Borrador asistente: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant
- GGUF con `mmproj` (encoder de vision): https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Motor y aplicacion Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
