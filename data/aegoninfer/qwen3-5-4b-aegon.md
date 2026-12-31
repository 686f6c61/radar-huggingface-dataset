# AegonInfer/Qwen3.5-4B-aegon

## Resumen

Qwen3.5-4B-aegon es un empaquetado en formato `.aegon` v1 del modelo base Qwen/Qwen3.5-4B, realizado por AegonInfer para su motor de inferencia on-device Aegon, orientado a Android sobre hardware Snapdragon 8 Gen 3 (GPU Adreno 750 por Vulkan 1.3 y NPU Hexagon v75). Resuelve el problema de desplegar un modelo multimodal de 4B con vision y decodificacion especulativa en un telefono de gama alta sin SDK propietario de terceros, mediante archivos zero-copy con `mmap`.

El paquete incluye el modelo cuantizado a 4 bits en un archivo de 3,06 GB (`Qwen3.5-4B-M.aegon`), el codificador de vision (`mmproj` F16) embebido dentro del propio archivo y un drafter MTP (`drafter/mtp.safetensors`, 230 MiB) para decodificacion especulativa. La arquitectura upstream es un decoder hibrido de 32 capas con atencion Gated DeltaNet y GQA en proporcion 3:1, tamano oculto 2560 e intermedio 9216.

Es relevante ahora porque demuestra inferencia multimodal local con latencias de decodificacion de 18,6 tok/s en GPU Vulkan y 16,5 tok/s en NPU Hexagon, con un pico de RSS de 2105 MiB en la NPU, lo que hace viable ejecutar un modelo de 4B con vision en un movil sin conexion a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 32 capas: Gated DeltaNet + GQA en proporcion 3:1, con codificador de vision embebido y drafter MTP |
| Parametros totales | No disponible (modelo base de 4B; tamano oculto 2560, intermedio 9216) |
| Parametros activos | No disponible (no es una arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Perfil `q4`: Q4_G32 simetrico por grupos de 32, 4,5 bits/peso, escalas FP16 alineadas a 128 bytes; RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con tensores alineados a 128 bytes), `safetensors` para el drafter MTP, `mmproj` F16 embebido |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). El decoder tiene 32 capas con un diseño hibrido 3:1 entre Gated DeltaNet (atencion lineal de estado recurrente) y GQA (Grouped Query Attention), con tamano oculto 2560 e intermedio 9216. Incluye un codificador de vision embebido y un drafter de Multi-Token Prediction (MTP) tomado del mismo modelo base, que se usa para decodificacion especulativa.

El empaquetado no modifica los pesos de entrenamiento: los archivos se generan a partir de `Qwen3.5-4B-BF16.gguf` de unsloth, una copia BF16 sin perdida de los pesos de Qwen/Qwen3.5-4B, para evitar doble cuantizacion. La cuantizacion `q4` usa Q4_G32 simetrico por grupos de 32 elementos con escalas FP16 alineadas a 128 bytes, pensada para cargas directas HVX/NEON/Vulkan. No se dispone de datos sobre entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en ingles y otros idiomas (el conjunto exacto no esta disponible).
- Comprension de imagenes: la pipeline es `image-text-to-text` y el codificador de vision viene embebido en el archivo `.aegon`, sin descarga separada de `mmproj`.
- Decodificacion especulativa mediante drafter MTP, con incremento de velocidad en generacion de prosa (de 18,6 a 28,6 tok/s en Vulkan).
- Ejecucion en tres backends de Snapdragon 8 Gen 3: Vulkan (Adreno GPU), Hexagon v75 (NPU) y Hybrid (prefill en Vulkan, decode en Hexagon con handoff de 26,0 ms).
- Arranque zero-copy mediante `mmap` gracias a la alineacion a 128 bytes de todos los tensores.
- No hay informacion disponible sobre soporte de tool calling, function calling ni agentes multi-paso en la documentacion del paquete.

## Casos de uso

- Asistente multimodal offline en telefono Android: permitiria describir una imagen (`--image photo.ppm`) y responder preguntas sobre ella en local, con el codificador de vision embebido y sin conexion de red, usando el backend Hexagon para minimizar memoria (pico de 2105 MiB).
- Clasificacion y etiquetado de fotos en el dispositivo: procesar imagenes de galeria con el backend Vulkan para obtener descripciones o etiquetas sin enviar datos a la nube.
- Generacion de texto en modo avion: con el backend Hexagon a 16,5 tok/s y 2105 MiB de pico, el modelo cabe en un movil de gama alta y funciona sin conectividad.
- Asistente de voz/chat con baja latencia: la combinacion de prefill rapido (99,1 tok/s en Vulkan) y decodificacion especulativa (28,6 tok/s con drafter) es adecuada para respuestas cortas en una interfaz de chat nativa.
- Prototipado de aplicaciones Android de IA local: Aegon permite cargar el `.aegon` desde su catalogo con verificacion SHA-256 y ejecutar el modelo sin convertir GGUF en el dispositivo, reduciendo el tiempo de puesta en marcha.
- Evaluacion comparativa de backends (GPU frente a NPU): el paquete documenta numeros medidos en S24 Ultra para Vulkan, Hexagon y Hybrid, lo que permite medir el coste real de cada ruta de ejecucion en hardware movil.
- Integracion en pipelines de `aegon-cli` para pruebas automatizadas: ejecutar prompts fijos sobre Vulkan o Hexagon con `--temp 0` para validar regresiones de calidad y rendimiento antes de publicar una aplicacion.

## Benchmarks y rendimiento

Los siguientes datos corresponden a mediciones publicadas en `BENCHMARKS.md` del autor sobre Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3, con `--temp 0` y sin SDK propietario de terceros. Nota del autor: esos numeros se midieron sobre paquetes `.aegon` del mismo perfil `q4` construidos desde el GGUF `Q4_K_M` upstream, mientras que los archivos de este repositorio se empaquetan desde el BF16 sin perdida de unsloth para evitar doble cuantizacion.

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prosa + drafter (tok/s) | Decode con grounding (tok/s) | Handoff | Pico RSS |
|---|---|---|---|---|---|---|
| Vulkan (Adreno 750) | 99,1 (Q4) | 18,6 | 28,6 | 35,4 | — | 4339 MiB |
| Hexagon v75 | 45,1 | 16,5 | 23,5 | 28,0 | — | 2105 MiB |
| Hybrid | 89,5 | 16,2 | 23,8 | 30,2 | 26,0 ms | 4344 MiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo del modelo ocupa 3,06 GB (2,85 GiB) y el drafter 230,03 MiB. Pico de RSS medido: 4339 MiB en Vulkan, 2105 MiB en Hexagon v75 y 4344 MiB en Hybrid.
- GPU recomendada: Adreno 750 con Vulkan 1.3 (Samsung Galaxy S24 Ultra, Snapdragon 8 Gen 3). No hay datos para otras GPU de escritorio o moviles.
- NPU recomendada: Hexagon v75 (Snapdragon 8 Gen 3). Es la ruta con menor huella de memoria.
- GPU de consumo: no hay datos publicados sobre RTX 4090, A100, H100 ni GPU de escritorio; el formato `.aegon` esta orientado a Android.
- Despliegue: Aegon Bench en Android (carga con verificacion SHA-256) y CLI `aegon-cli` con opciones `--backend vulkan`, `--backend hexagon`, `--draft-model ./drafter` y `--image`. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks; handoff Hybrid de 26,0 ms entre Vulkan para prefill y Hexagon para decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-4B-aegon | 4B (base) | No disponible | `.aegon` v1 | Apache 2.0 | On-device Android, multimodal, cuantizado q4 |
| Qwen/Qwen3.5-4B | 4B | No disponible | safetensors/GGUF upstream | Apache 2.0 | Modelo base generalista sin empaquetar |
| unsloth/Qwen3.5-4B-GGUF | 4B | No disponible | GGUF | Apache 2.0 | Copias GGUF (incluida BF16) para llama.cpp |
| Alternativas on-device Android | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo con alternativas de la misma categoria. Las diferencias conocidas con el modelo base y con las copias GGUF son de empaquetado y cuantizacion, no de pesos conceptualmente distintos.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo; al ser un modelo generalista de 4B, cabe esperar error de razonamiento y alucinaciones en preguntas facticas, pero no se cuantifica.
- La longitud de contexto no esta documentada, por lo que no se deben asumir ventanas largas en produccion sin medirlas.
- Los idiomas soportados no estan listados; no se garantiza un rendimiento especifico en castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar el `LICENSE` del repositorio, copiado literalmente del upstream.
- Los `.aegon` de este repositorio se empaquetan desde BF16 para evitar doble cuantizacion, mientras que los benchmarks publicados se midieron sobre packs `Q4_K_M`; los numeros de rendimiento pueden variar ligeramente con los archivos actuales.
- El formato `.aegon` v1 es especifico del motor Aegon y no es portable a vLLM, llama.cpp u otros runners sin conversion.
- El drafter MTP (`drafter/`) es necesario para la decodificacion especulativa; con `aegon-cli` hay que pasar `--draft-model ./drafter` explicitamente.
- Los benchmarks son de un unico dispositivo (S24 Ultra, Snapdragon 8 Gen 3); no hay datos para Snapdragon 8 Elite, MediaTek u otros SoC.
- El repositorio no incluye el codigo del motor Aegon, por lo que la reproducibilidad de los numeros depende de la aplicacion y la CLI del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegonInfer/Qwen3.5-4B-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF upstream usado para el empaquetado: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- `manifest.json` de checksums: https://huggingface.co/AegonInfer/Qwen3.5-4B-aegon/blob/main/manifest.json
- `LICENSE` del repositorio: https://huggingface.co/AegonInfer/Qwen3.5-4B-aegon/blob/main/LICENSE
- Referencia a `BENCHMARKS.md` y `drafter/config.json`: no se han encontrado URL publicas directas en la informacion proporcionada.
