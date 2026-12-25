# BobClawblaw/Qwen4-35B-A3B-FITQ2-4bpw

## Resumen

Qwen4-35B-A3B-FITQ2-4bpw es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw el 23 de diciembre de 2026. El modelo base es un transformer híbrido con arquitectura MoE (Mixture of Experts) de 28.670.181.915 parámetros totales almacenados en pesos completos según los metadatos del Hub, con 256 expertos enrutados y top-8 activos por token, pensado para tareas de imagen-texto a texto (pipeline `image-text-to-text`) y conversación.

La cuantización emplea el formato FITQ 2.0 (`2.0-dev`, perfil `fq4` de 4,00 bits por peso efectivos) sobre las matrices de los expertos enrutados, manteniendo en BF16 el backbone de atención, las proyecciones GDN, los expertos compartidos, las hiperconexiones, los embeddings, el `lm_head`, los routers, la cabeza MTP y la torre de visión Qwen-VL de 27 capas. El resultado ocupa unos 61,03 GiB en disco y unos 19,68 GiB de pesos activos residentes en GPU en modo texto, lo que permite servir un modelo de esta categoría en Apple Silicon (Metal 4 NAX) y en NVIDIA CUDA (`sm_80` a `sm_120`, incluida RTX 5090).

Su relevancia inmediata radica en que reduce el peso de los expertos enrutados a 15,13 GiB sin degradar la fidelidad de logits frente a BF16 (KL medio de 0,03242 y top-1 del 95,21% en las suites retenidas), y permite velocidades de decodificación de 130,8 tok/s en M5 Ultra y 175,5 tok/s en RTX 5090 con prefill de hasta 12.873 tok/s, cifras medidas con el runtime TensorFold.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos enrutados top-8, experto compartido, hiperconexiones, cabeza MTP en BF16 y torre de visión Qwen-VL de 27 capas |
| Parámetros totales | 28.670.181.915 (pesos completos, metadatos del Hub); denominación comercial 35B-A3B |
| Parámetros activos | No disponible en la información proporcionada (el sufijo A3B del nombre del modelo base sugiere del orden de 3B activos, dato no confirmado en la ficha) |
| Longitud de contexto | 64K con KV en BF16 (según las pruebas de calificación del autor); ventana máxima oficial del modelo base no disponible |
| Tipos de cuantización | FITQ 2.0 (`2.0-dev`) `fq4` de 4,00 bpw para expertos enrutados; backbone, visión, embeddings y PLE en BF16; checkpoint hermano de 3 bpw mixto disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17 shards + manifiesto, 65.527.209.513 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención dispersa de Qwen con capas Gated DeltaNet en una proporción de 10 capas de atención sobre 30 de GDN, un patrón de estado del arte que busca combinar recuperación exacta de contexto largo con razonamiento secuencial eficiente. La capa MoE usa 256 expertos enrutados con activación top-8 y un experto compartido, además de hiperconexiones y una cabeza de predicción multi-token (MTP) en BF16. La torre de visión proviene de Qwen-VL con 27 capas en BF16, y las tablas de Per-Layer Embeddings (PLE) se mantienen verbatim en BF16 con mmap desde el host.

El proceso de cuantización no es un GPTQ estándar: el autor aplica búsqueda LDLQ nativa en GPU Metal con `keep = 256` sobre hessianos de streaming en BF16 calculados con atención SDPA causal, calibrando con 64 × 512 = 32.768 tokens de múltiples dominios y encogimiento bayesiano empírico. La retícula FITQ 2.0 usa 16 niveles de código (`fq1` a `fq8`), rotación de Hadamard en bloques de 16 × 16 y escalas de fila en FP32 con `a8_block_size = 128` para los activadores. Solo se cuantizan las matrices `gate_up_proj` y `down_proj` de los expertos enrutados (20.480 tensores); el resto del modelo permanece en BF16. La SQNR media por capa es de 22,68 dB en `down_proj` y 22,19 dB en `gate_up_proj`. No se publica información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con soporte de modo de pensamiento (etiquetas think) verificado con 0 fugas de esas etiquetas en la prueba de calificación lógica.
- Comprensión de imágenes y texto combinados: torre Qwen-VL de 27 capas con 6/6 aciertos en las pruebas de visión del autor.
- Razonamiento matemático: 49/50 en GSM8K-50 en ambas plataformas probadas.
- Razonamiento lógico: 10/10 en la prueba de lógica (`recipe-harness`) tanto con pensamiento activado como desactivado.
- Conocimiento general: 51/57 (89,5%) en MMLU-57 (1 muestra por asignatura, semilla 2026) en M5 Ultra y 50/57 (87,7%) en RTX 5090.
- Llamada a herramientas (tool calling): 5/5 en las pruebas del autor.
- Flujos agénticos multi-paso: prueba de agente Hermes de 12K de prompt de sistema y 4 saltos superada con 4/4 módulos, pico de 23,5K tokens y 4,9 s en RTX 5090.
- Salida estructurada: 18/18 aciertos.
- Idiomas: no disponibles en la información proporcionada.
- Capacidades no cubiertas por la ficha del autor: audio, código generativo evaluado, etc., no disponibles.

## Casos de uso

- Asistente de atención al cliente con imágenes adjuntas: el modelo acepta entrada de imagen-texto y mantiene conversaciones multi-turno dentro de una ventana de 64K tokens en BF16, suficiente para hilos largos con historial y capturas de pantalla del cliente.
- Análisis documental con extracción de datos estructurados: la cadena de salida estructurada verificado (18/18) permite generar JSON conforme a un esquema a partir de documentos e imágenes escaneadas, integrándolo en pipelines de ETL.
- Automatización agéntica de tareas IT: el soporte de tool calling (5/5) y los 4 saltos de la prueba Hermes lo hacen apto para agentes que consulten APIs, ejecuten scripts o actualicen tickets en flujos con prompt de sistema grande (12K tokens).
- Tutoría matemática y resolución paso a paso: con 49/50 en GSM8K-50 y modo de pensamiento disponible, el modelo puede explicar enunciados de problemas con formato estructurado de solución.
- Asistente de código integrado en IDE local: con 19,68 GiB de pesos activos y hasta 175 tok/s de decodificación en una RTX 5090, es viable ejecutarlo a baja latencia en máquinas de desarrollo con GPU consumer de gama alta sin enviar código a la nube.
- Despliegue en estaciones de trabajo Apple Silicon: en un M5 Ultra de 256 GB sirve a 130 tok/s con prefill de 7.000 a 7.668 tok/s, suficiente para asistentes locales con visión y contexto de 64K sin dependencia de proveedores externos.
- Moderación y triaje multimodal en continuo: el prefill de 12,8K tok/s en RTX 5090 sobre prompts de hasta 35K permite procesar lotes de imágenes y texto con latencias de prefill de un dígito de segundos.

## Benchmarks y rendimiento

Los datos siguientes son los publicados por el autor en la ficha del modelo, con el runtime TensorFold sobre RTX 5090 (CUDA A8 + Graph Decode) y Apple M5 Ultra (Metal 4 NAX + backbone Q8), KV en BF16 a 64K y `--vision --thinking`.

| Prueba | Apple M5 Ultra | NVIDIA RTX 5090 |
|---|---|---|
| Lógica (pensamiento off) | 10/10 (100%) a 111,5 tok/s | 10/10 (100%) a 169,8 tok/s |
| Lógica (pensamiento on) | 10/10 (100%) a 114,3 tok/s, 0 fugas | 10/10 (100%) a 165,3 tok/s, 0 fugas |
| MMLU-57 (1 muestra/asignatura, semilla 2026) | 51/57 (89,5%) a 98,9 tok/s | 50/57 (87,7%) a 164,3 tok/s |
| GSM8K-50 | 49/50 (98,0%) a 95,5 tok/s | 49/50 (98,0%) a 165,4 tok/s |
| Prefill en frío (4,4K / 17,5K / 35K) | 4.609 / 6.982 / 7.668 tok/s | 10.456 / 12.248 / 12.873 tok/s |
| Agente Hermes (12K sistema, 4 saltos) | PASS (4/4 módulos, pico 23,6K, 7,1 s) | PASS (4/4 módulos, pico 23,5K, 4,9 s) |
| Salida estructurada | 18/18 PASS | 18/18 PASS |
| Tool calling | 5/5 PASS | 5/5 PASS |
| Visión | 6/6 (100%) a 56,3 tok/s | 6/6 (100%) a 126,3 tok/s |

Rendimiento de decodificación y prefill frente a EXL3 4 bpw sin drafting:

| Plataforma | EXL3 4 bpw | FITQ 2.0 4 bpw | Huella |
|---|---|---|---|
| Apple M5 Ultra (256 GB) | 127,2 tok/s decodificación, 6.981 tok/s prefill 5K | 130,8 tok/s decodificación (125,1 a 5K), 7.000-7.668 tok/s prefill 5K-35K | 19,68 GiB de pesos en GPU (-1,81 GiB) |
| NVIDIA RTX 5090 (32 GB) | 170,8 tok/s decodificación, 12,7K-13,5K tok/s prefill | 175,5 tok/s decodificación greedy (173,3 con muestreo), 12,5K-13,4K tok/s prefill 6,7K-30K | 25,0 GiB de VRAM (64K KV BF16 + visión) |

Fidelidad de logits frente a BF16 (cuatro suites retenidas: `multi_2048`, `wiki_2048`, `code_1024`, `gsm8k_1024`):

| Modelo | KL media | Top-1 media | Top-5 media | dPPL medio |
|---|---:|---:|---:|---:|
| Referencia BF16 | 0,00000 | 100,00% | 100,00% | 0,0000 |
| EXL3 4 bpw (`v4b`) | 0,03094 | 94,91% | 99,79% | -0,0165 |
| FITQ 2.0 4,0 bpw (este repo) | 0,03242 | 95,21% | 99,77% | -0,0095 |
| FITQ 2.0 3,0 bpw mixto | 0,06385 | 92,96% | 99,66% | +0,0241 |

## Requisitos de hardware

- Pesos activos residentes en GPU: 19,68 GiB en modo texto (medido en M5 Ultra con backbone Q8) y 25,0 GiB de VRAM con KV en BF16 a 64K y visión activada (RTX 5090).
- Tamaño en disco: 61,03 GiB repartidos en 17 shards safetensors y un manifiesto, de los cuales 38,15 GiB corresponden a tablas PLE en BF16 con mmap desde el host (no residentes en GPU).
- GPU compatibles según el autor: NVIDIA `sm_80` a `sm_120` (A100, H100, RTX 5090 y clase Blackwell) y Apple Silicon con Metal 4 NAX en macOS arm64.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB con 25,0 GiB de VRAM utilizados; no está documentado que quepa en RTX 4090 de 24 GB con el KV a 64K en BF16 sin reducir contexto o cuantizar la caché.
- Opciones de despliegue: runtime TensorFold (rama `feat/fitq2-full-stack`), que es el único soporte documentado por el autor para FITQ 2.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 130,8 tok/s de decodificación y hasta 7.668 tok/s de prefill en M5 Ultra; 175,5 tok/s de decodificación y hasta 12.873 tok/s de prefill en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Qwen4-35B-A3B-FITQ2-4bpw (este repo) | 28,67B pesos (MoE top-8 de 256) | 64K BF16 | KL 0,03242, top-1 95,21%, GSM8K 98,0%, MMLU-57 89,5% | Apache 2.0 | Hugging Face, 48 descargas, 1 like |
| Qwen4-35B-A3B-FITQ2-3bpw-mixed | No disponible | No disponible | KL 0,06385, top-1 92,96% (control negativo de este repo) | Apache 2.0 (heredada) | Hugging Face |
| Qwen4-35B-A3B-EXL3-4bpw-v2 | No disponible | No disponible | KL 0,03094, top-1 94,91%, 170,8 tok/s en RTX 5090 | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 28,67B pesos completos | No disponible | Referencia de fidelidad (KL 0) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE de 30-40B con visión) en la información proporcionada.

## Limitaciones y advertencias

- Soporte de runtime restringido: el formato FITQ 2.0 (`2.0-dev`) solo está documentado para TensorFold en la rama `feat/fitq2-full-stack`; no hay soporte conocido en vLLM, llama.cpp ni TGI, lo que ata el despliegue a ese runtime.
- El KV en BF16 a 64K exige 25,0 GiB de VRAM en RTX 5090; en GPU de 24 GB no se ha verificado que funcione sin recortar el contexto o cuantizar la caché.
- Las tablas PLE en BF16 de 38,15 GiB deben residir en el host con mmap: el modelo no cabe íntegramente en GPU y depende de la memoria del sistema y del ancho de banda de la conexión host-GPU.
- Riesgo de alucinación inherente a modelos de 28,67B pesos (del orden de 3B activos según el nombre del modelo base) con precisión de 4 bits en los expertos: la fidelidad de logits no es exacta (top-1 de 95,21% frente a BF16) y se acumula error en generaciones largas.
- Idiomas soportados no disponibles en la información proporcionada; no hay garantía de rendimiento multilingüe fuera del inglés.
- Sin datos sobre sesgos del modelo base ni de la calibración de cuantización (32.768 tokens de múltiples dominios pueden no cubrir dominios especializados como medicina o derecho).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y las condiciones del modelo base Qwen4-35B-A3B antes de producción.
- El checkpoint es una cuantización experimental (`2.0-dev`) con solo 48 descargas y 1 like: la comunidad de usuarios es mínima y el mantenimiento no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano 3 bpw mixto: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed
- Checkpoint hermano EXL3 4 bpw v2: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Rama de TensorFold: https://github.com/cantkow/TensorFold/tree/feat/fitq2-full-stack
- Dashboard M5 Ultra (run): https://recipes.c21r.com/target/qwen4-35b-a3b-fitq2-4bpw-m5/20261223-003351-logic/
- Trazas de lógica M5 Ultra: https://recipes.c21r.com/logic/qwen4-35b-a3b-fitq2-4bpw-m5/
- Dashboard RTX 5090 (run): https://recipes.c21r.com/target/qwen4-35b-a3b-fitq2-4bpw-5090/20261223-004414-logic/
- Trazas de lógica RTX 5090: https://recipes.c21r.com/logic/qwen4-35b-a3b-fitq2-4bpw-5090/
