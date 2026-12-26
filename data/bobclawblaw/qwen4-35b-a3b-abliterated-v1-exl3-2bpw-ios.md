# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS es una cuantización extrema de 2,0 bits por peso (2.0 bpw) de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal desarrollado por Alibaba Qwen y redistribuido por BobClawblaw. El pack, de 29,79 GiB y 57 archivos, está diseñado para ejecución 100 % local sobre Metal 4 NAX en Apple Silicon móvil: iPad Pro M5 con 16 GB e iPhone 17 Pro/17 Pro Max con 12 GB, dentro de los límites de memoria de Apple Personal Team.

La variante combina el backbone de texto en MLX Affine Q4 (1,25 GiB residentes), una tabla de Per-Layer Embeddings en FP8 E4M3 (19,07 GiB en disco, leída bajo demanda con `pread()` sin asignación virtual) y los expertos enrutados (40 capas × 256 expertos) en EXL3 2.0 bpw (7,66 GiB, cargados en una caché LRU sobre GPU). Esta especialización de solo 2 bits es relevante ahora porque demuestra que un modelo MoE multimodal de 35B puede caber en un teléfono con calidad utilizable (94,0 % en GSM8K, 86,0 % en MMLU) mediante cuantización agresiva y particionado en disco.

El modelo base está etiquetado como multimodal (`image-text-to-text`), abliterated (eliminación de mecanismos de rechazo) e introduce nombres de bloque nuevos (GDN, HC, QSA, shared expert, MTP) que no se detallan en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (`qwen4_moe`) con bloques GDN, HC, QSA, shared expert, sin MTP; visión con M-RoPE 3D |
| Parametros totales | 35B en el checkpoint base; el pack cuantizado ocupa 29,79 GiB y el autor no verifica el recuento exacto |
| Parametros activos | Aproximadamente A3B (unos 3B activos según el identificador del checkpoint base; no verificado en la model card) |
| Longitud de contexto | No disponible en la model card (se muestran pruebas de prefill hasta 35,0K tokens) |
| Tipos de cuantizacion | Backbone: MLX Affine Q4 g64 (485 matrices) + BF16/F32; ruteados: EXL3 2.0 bpw `mul1`; PLE: FP8 E4M3 escalado; `embed_tokens`, visión y vision tower en BF16 |
| Idiomas soportados | Inglés y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX; librería `mlx`), pack de 57 archivos con F8/FP8 auxiliares |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal. La model card cita componentes internos identificados como GDN, HC, QSA, shared expert y un vision tower de 333 tensores en BF16 con 3D M-RoPE. El pack distribuye la inferencia entre memoria residente (backbone Q4, 1,25 GiB), decodificación bajo demanda de tablas grandes (embeddings y PLE) mediante `pread()` sin VA y una caché LRU de expertos ruteados sobre GPU con `pread()` NVMe en paralelo, superpuesto con el cómputo en Metal.

No se especifican los datos de entrenamiento (número de tokens, composición del corpus, RLHF/DPO) en la información disponible. La variante "Abliterated-v1" indica que se han aplicado técnicas de eliminación de rechazo (abliteration) sobre el checkpoint base, pero el procedimiento concreto, los objetivos y el impacto en capacidades no se documentan. Las pruebas cualitativas se ejecutaron con `TensorFold 0a49433d3a` sobre Apple M5 Ultra.

## Capacidades

- Generación de texto y razonamiento con modo thinking opcional: activado produce cadenas de razonamiento (media de 1.371 caracteres en la prueba de lógica) sin filtraciones según la model card.
- Código y matemáticas: el autor reporta 94,0 % en GSM8K en modo thinking off y PASS en el bucle agentic Hermes de codificación (4/4 módulos leídos, sin repeticiones).
- Vision multimodal: entrada image-text-to-text con ViT block-streamed y M-RoPE 3D; 6/6 en la comprobación de visión integrada.
- Tool calling: 5/5 casos de herramienta superados según la model card.
- Salidas estructuradas con XGrammar: 18/18 esquemas y regex obedecidos; regex inválida devuelve 400.
- Muestreo determinista con semilla: 9/9 repeticiones bit a bit idénticas.
- Razonamiento multi-paso en agentes: flujo de 6 respuestas en bucle agentic con prefilling de 2.506,2 tok/s en el primer turno y 88,7 % de caché caliente.
- Capacidad de caché de prompts y manejo de URLs de visión (público 200, loopback 400, http 400).
- Bilingüe inglés-chino; no se documentan otros idiomas.

## Casos de uso

- Asistente multimodal offline en iPhone o iPad Pro: el pack cabe en 12–16 GB de RAM móvil con caché LRU autoajustada al límite de Jetsam; se usa como chat local con visión y razonamiento sin conexión.
- Atención al cliente en dispositivo: conversaciones multi-turno con caché de prompts reutilizable (turns resumed == again: True), útil en apps donde la privacidad impide enviar texto a la nube.
- Automatización de agentes con tool calling: pasar 5/5 casos de herramienta y el bucle Hermes permite orquestar acciones (lectura de archivos, llamadas a APIs locales) desde un teléfono.
- Generación de código asistida en movilidad: el PASS del bucle Hermes Coding Loop con reutilización de caché caliente (88,7 %) permite editar módulos en un iPad sin portátil.
- Extracción estructurada de datos desde documentos o capturas: XGrammar con 18/18 esquemas y el vision tower permiten convertir imágenes en JSON validado sin servidor.
- Educación y cálculo matemático en local: 94,0 % en GSM8K (47/50) y a 105,8 tok/s en M5 Ultra, apropiado para tutores offline con problemas verbales.
- Evaluación de modelos abliterados en investigación móvil: reproducción determinista (9/9) y benchmarks en dispositivo (MMLU 86,0 %, lógica 90,0 % con thinking) permiten medir efectos de ablación en hardware de consumo.

## Benchmarks y rendimiento

Resultados verificados por el autor con `TensorFold 0a49433d3a` sobre Apple M5 Ultra (no son comparables directamente con resultados de GPU de datacenter):

| Prueba | Resultado | Notas |
|---|---|---|
| Lógica 10 preguntas (thinking off) | 8/10 (80,0 %) | 106,5 tok/s, 0 errores |
| Lógica 10 preguntas (thinking on) | 9/10 (90,0 %) | 106,7 tok/s, 0 filtraciones |
| GSM8K (thinking off) | 47/50 (94,0 %) | 105,8 tok/s |
| MMLU (thinking off, 57 materias × 1) | 49/57 (86,0 %) | 102,0 tok/s |
| Visión integrada | 6/6 (100,0 %) | 45,2 tok/s |
| Salidas estructuradas (XGrammar) | 18/18 (100 %) | bad regex -> 400 |
| Tool calling | 5/5 (100 %) | — |
| Muestreo con semilla | 9/9 (100 %) | Bit a bit |
| Agentic Hermes | PASS | 6 respuestas, 4/4 módulos, 2.506,2 tok/s prefill |
| Decode (ruler, fresh/after) | 112,1–114,1 tok/s | TTFT 0,47–0,54 s |
| Prefill en frío (4,4K – 35,0K) | 2.366–2.823 tok/s | 35,0K: 2.682,0 tok/s |

Los hermanos del pack reportan otras cifras: `FITQ2-3bpw-iOS` (10/10 lógica, 49/50 GSM8K, 51/57 MMLU) y `EXL3-2p5bpw-iOS` (el más rápido en Metal 4 NAX según el autor). No hay datos de GPUs NVIDIA ni comparativas publicadas frente a Qwen4-35B-A3B en BF16 o Q4.

## Requisitos de hardware

- VRAM/RAM GPU: el autor dimensiona el pack al techo de Jetsam; en M5 iPad Pro (16 GB) e iPhone 17 Pro/17 Pro Max (12 GB) la caché LRU de expertos ocupa 0,9–2,3+ GiB según contexto, más 1,25 GiB de backbone residente y ~0,12 GiB de pico para visión.
- Almacenamiento: 29,79 GiB para el pack completo (57 archivos); el prefill y el decode requieren lectura secuencial NVMe.
- GPU compatibles: Apple Silicon con Metal 4 NAX (M series recientes). Los benchmarks se midieron en M5 Ultra y se validó en M5 iPad Pro y A19 Pro (iPhone 17 Pro/Pro Max según la model card).
- GPUs de consumo NVIDIA/AMD: no se documenta soporte; el formato es MLX + EXL3 para Metal.
- Opciones de despliegue: app `cantkow/tensorfold-qwen4-ios` (v0.4.0) con Xcode y descarga HTTPS reanudable; `cantkow/TensorFold` rama `feat/qwen4-ios-fitq2`. No se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M5 Ultra, 106–114 tok/s de decode, TTFT 0,47–0,54 s y 2.366–2.823 tok/s de prefill hasta 35K; en el dispositivo móvil la model card no desglosa cifras.
- Carga de expertos: `mmap` sobre GPU LRU con `pread()` NVMe en paralelo; el rendimiento efectivo depende de la velocidad del SSD del dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1 EXL3 2bpw iOS | 35B totales / ~3B activos | No disponible | EXL3 2,0 bpw | Apache 2.0 | Este pack (335 descargas) |
| Qwen4-35B-A3B-Abliterated-v1 EXL3 2,5 bpw iOS | 35B/~3B | No disponible | EXL3 2,5 bpw | Apache 2.0 | Hermano (32,66 GiB en disco) |
| Qwen4-35B-A3B-FITQ2 3bpw iOS | 35B/~3B | No disponible | FITQ2 3 bpw | Apache 2.0 | Hermano (34,38 GiB), mejor precisión |
| Qwen/Qwen4-35B-A3B (base) | 35B/~3B | No disponible | BF16/FP16 | Apache 2.0 | Hugging Face |

El trade-off del pack es claramente precisión frente a tamaño: el hermano FITQ2 gana 2 puntos en lógica (10/10) y 3 en GSM8K (49/50) a costa de ~2 GiB más; el EXL3 2,5 bpw se publicita como el más rápido en Metal 4 NAX.

## Limitaciones y advertencias

- Abliterated: la eliminación de rechazo puede aumentar la tasa de contenido dañino o no deseado; requiere moderación externa en producción.
- Cuantización a 2,0 bpw: loss por compresión agresiva (80 % de lógica frente a 100 % en FITQ2) y especial sensibilidad de los expertos ruteados.
- Idiomas: solo inglés y chino; no hay datos para español ni otros.
- Dependencia de almacenamiento: PLE (19,07 GiB) y embeddings se leen desde disco en cada token; SSDs lentos degradan drásticamente el throughput y la latencia.
- Memoria: el LRU de expertos debe ajustarse al límite de Jetsam; en dispositivos de 12 GB el margen es estrecho.
- Licencia Apache 2.0 en el pack, pero la model card no aclara fitness/terapéutico; el aviso de uso responsable del upstream Qwen debe revisarse.
- Sin datos de contexto máximo verificado ni entrenamiento (tokens, composición, alineación), lo que limita la evaluación de riesgos de sesgo y alucinación.
- El pipeline oficial es iOS/iPadOS; no se garantiza portabilidad a CUDA ni otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- App iOS/iPadOS: https://github.com/cantkow/tensorfold-qwen4-ios
- Mirror de la receta: https://recipes.c21r.com/recipe/tensorfold-qwen4-ios/
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/qwen4-ios-fitq2
- Recetas y telemetría: https://recipes.c21r.com/
- Dossier Quick Gate: https://recipes.c21r.com/target/qwen4-35b-abliterated-v1-exl3-2bpw-ios-m5/20261222-190632-quick/
- Trazas de lógica: https://recipes.c21r.com/logic/qwen4-35b-abliterated-v1-exl3-2bpw-ios-m5/
- Hermano FITQ2 3bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-iOS
- Hermano EXL3 2,5 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
