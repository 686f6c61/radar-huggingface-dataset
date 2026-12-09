# FreedomAISVR/Qwen4-35B-A3B-MTP-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-MTP-NVFP4-GGUF es una cuantización en formato NVFP4 (FP4 de NVIDIA para arquitectura Blackwell) del modelo Qwen/Qwen4-35B-A3B, empaquetada en GGUF para su uso con llama.cpp. La publica el usuario FreedomAISVR, no el equipo de Qwen, por lo que se trata de una conversión de terceros sobre los pesos oficiales del modelo base, distribuido bajo licencia Apache 2.0. El objetivo es permitir la ejecución de un modelo MoE de gran tamaño en GPUs Blackwell con soporte de tensor cores FP4, reduciendo el peso en disco desde los 113,6 GB del original en bf16 hasta 42,56 GB.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, a los que se suman unos 20B de embeddings n-gram y 2B de una cabeza MTP (multi-token prediction), lo que eleva el total residente a unos 57B parámetros (56.376.691.111 según los safetensors del modelo base). Incorpora capacidad de visión mediante un proyector multimodal separado y soporta inglés y chino. La ficha del cuantizador advierte de un requisito duro: hace falta una build de llama.cpp del 4 de diciembre de 2026 o posterior con soporte de escalas compañeras NVFP4 (commit verificado `c3e91d61`), o los pesos se decodifican incorrectamente.

La relevancia de esta publicación es doble: por un lado, demuestra la viabilidad de cuantizar a FP4 todos los tensores de un MoE grande (no solo los expertos) para GPUs Blackwell; por otro, documenta con mediciones reales el compromiso de rendimiento en tarjetas de 16 GB, donde la ventaja de FP4 se diluye porque los expertos deben residir en RAM del sistema. Es, por tanto, una ficha útil para quien evalúe desplegar Qwen4 en hardware consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp` en llama.cpp), con vision (proyector `qwen3vl_merger`) y cabeza MTP |
| Parametros totales | 56.376.691.111 (35B base + ~20B embeddings n-gram + ~2B MTP) |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 128K tokens (medido en las pruebas del cuantizador) |
| Tipos de cuantizacion | NVFP4 (4 bits E2M1 con escala E4M3 por bloque de 16 valores y escala FP32 por tensor); embeddings y tensores 1-D en Q8_0; proyector de vision en F16 |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); 6,0377 BPW; 1463 tensores (551 NVFP4, 551 escalas `.scale` F32, 886 F32, 25 Q8_0, 1 F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, al que se añaden embeddings n-gram de gran tamaño (~20B) y una cabeza de predicción multi-token (~2B). La cuantización NVFP4 convierte todos los tensores de pesos, no solo los expertos, a diferencia de los formatos MoE-mixtos: cada tensor NVFP4 lleva una escala compañera F32 por tensor (convención `amax/2688`, compatible con ModelOpt) y escalas de bloque E4M3 cada 16 valores. Los embeddings (`token_embd`, `per_layer_token_embd`) y los tensores 1-D se mantienen en Q8_0 porque la operación `GET_ROWS` no puede aplicar escala. La generación se realizó en un solo paso, recuantizando desde un intermedio Q8_0, lo que el autor señala como posible fuente de pérdida de calidad.

El paquete incluye la cabeza MTP (tensores `blk.40.nextn.*`) para decodificación especulativa, aunque en esta versión corresponde a pesos anteriores al 7 de diciembre de 2026; el autor indica que los pesos MTP upstream se actualizaron después y remite a las revisiones posteriores. La visión se sirve mediante un proyector separado en F16 (`mmproj-qwen4-35b-a3b-f16.gguf`, 0,90 GB, arquitectura `clip`). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) mediante el proyector de visión F16.
- Mezcla de expertos con 3B parámetros activos, lo que reduce el coste de cómputo por token frente a un modelo denso de tamaño equivalente.
- Decodificación especulativa mediante cabeza MTP integrada, con aceptación de borrador medida de 0,725 y longitud media aceptada de 3,17 tokens.
- Soporte multilingüe limitado a inglés y chino.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistencia conversacional multilingüe (inglés/chino): el modelo puede mantener diálogos multi-turno con hasta 128K tokens de contexto, adecuado para atención al cliente o asistentes internos en organizaciones con operaciones en ambos idiomas.
- Análisis de documentos largos con imágenes: gracias al proyector de visión y a la ventana de 128K, se pueden procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Despliegue en estaciones de trabajo con GPU Blackwell de 24 GB o más: el formato NVFP4 activa los tensor cores FP4 y permite mantener más pesos residentes en VRAM, útil para prototipos de agentes y asistentes de código en local.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP incluida permite acelerar la decodificación (1,55x medido en el build hermano MXFP4_MOE) en servidores llama.cpp con prompts largos, útil para aplicaciones interactivas de baja latencia.
- Investigación en cuantización FP4: el paquete sirve como referencia reproducible para estudiar el impacto de NVFP4 frente a MXFP4 en modelos MoE, con mediciones públicas de prefill y decode.
- Procesamiento por lotes en CPU/Vulkan: en hardware sin tensor cores FP4 (Ada, Ampere, AMD, Intel) el modelo carga y funciona por rutas genéricas, útil para pipelines offline donde la latencia no es crítica.
- Extracción y resumen de información en corpus bilingües inglés-chino: la combinación de contexto largo y capacidades multilingües permite tareas de resumen y Q&A sobre documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de inferencia en hardware concreto (RTX 5060 Ti 16 GB, Ryzen 7 5700X, 64 GB DDR4-3800, `-fa on`, KV cache q8_0, `-np 1`), realizadas sobre el build hermano MXFP4_MOE por compartir geometría:

| Configuracion (`-ncmoe`) | Prefill pp512 | Decode tg128 | VRAM usada |
|---|---|---|---|
| 36 | 392,71 t/s | 18,40 t/s | no disponible |
| 30 | 533,30 t/s | 24,55 t/s | no disponible |
| 24 | 647,83 t/s | 28,96 t/s | no disponible |
| 20 | 697,83 t/s | 30,50 t/s | 15.225 MiB |
| 16 | 750,86 t/s | 32,38 t/s | 16.013 MiB (298 MiB libres) |

Comparativa directa NVFP4 frente a MXFP4_MOE a 128K de contexto y `-ncmoe 20`:

| Formato | Prefill pp512 | Decode tg128 |
|---|---|---|
| MXFP4_MOE (42,44 GB) | 697,83 t/s | 30,50 t/s |
| NVFP4 (42,56 GB) | 584,44 t/s | 29,10 t/s |

Con cabeza MTP separada actualizada (prompt de 74K tokens, `-ncmoe 22`, servidor en caliente):

| Configuracion | Decode | Prefill | Aceptacion de borrador |
|---|---|---|---|
| Sin MTP | 34,08 t/s | 560 t/s | no disponible |
| Con MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) | 52,70 t/s | 539 t/s | 0,725 (150/207), longitud media 3,17 |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 42,56 GB; con KV cache q8_0 y contexto de 128K, el autor reporta 15.225 MiB en uso con `-ncmoe 20` en una tarjeta de 16 GB (la mayor parte de expertos queda en RAM del sistema).
- GPU recomendadas: Blackwell (RTX 50 series) con 24 GB o más como objetivo previsto para aprovechar los tensor cores FP4; RTX 5060 Ti de 16 GB funciona con offload de expertos (`-ncmoe`) pero pierde la ventaja FP4.
- Cabe en GPU consumer: sí, en RTX 5060 Ti 16 GB con `-ncmoe 20` (1.086 MiB libres) o `-ncmoe 16` (298 MiB libres, demasiado ajustado para servir); `-ncmoe 12` provoca caída.
- Opciones de despliegue: llama.cpp con build del 4 de diciembre de 2026 o posterior (commit verificado `c3e91d61`) que soporte escalas compañeras NVFP4; no se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: prefill de 584,44 t/s y decode de 29,10 t/s a 128K en RTX 5060 Ti 16 GB con `-ncmoe 20`; con MTP se alcanzan 52,70 t/s de decode en el build MXFP4_MOE. En hardware sin FP4 (Ada, Ampere, AMD, Intel) el autor recomienda el build MXFP4_MOE por mejor rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-NVFP4-GGUF (este) | 56,4B totales, 3B activos | 128K | GGUF NVFP4 (42,56 GB) | Apache 2.0 | Requiere llama.cpp con soporte NVFP4; orientado a Blackwell |
| Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF (mismo autor) | 56,4B totales, 3B activos | 128K | GGUF MXFP4_MOE (42,44 GB) | Apache 2.0 | Mejor opción en GPUs de 16 GB y hardware sin FP4; 4,6% más rápido en decode y 16% en prefill en RTX 5060 Ti |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,4B totales, 3B activos | no disponible | safetensors bf16 (113,6 GB) | Apache 2.0 | Referencia de calidad sin cuantizar; requiere mucha más VRAM |

## Limitaciones y advertencias

- Requisito estricto de build: sin una versión de llama.cpp del 4 de diciembre de 2026 o posterior con soporte de escalas compañeras NVFP4, los pesos se decodifican 2688 veces más pequeños y el resultado es ruido sin mensaje de error.
- La cabeza MTP incluida corresponde a pesos anteriores al 7 de diciembre de 2026; el autor remite a revisiones posteriores del repositorio para la versión actualizada.
- La cuantización se generó en un solo paso desde un intermedio Q8_0, lo que el propio autor señala como posible fuente de degradación de calidad; no se publican evaluaciones de calidad tras la cuantización.
- En GPUs de 16 GB la ventaja de FP4 se pierde porque los expertos residen en RAM del sistema; el archivo no es más pequeño que el build MXFP4_MOE (42,56 frente a 42,44 GB).
- En hardware sin tensor cores FP4 (Ada, Ampere, AMD, Intel) el modelo carga por rutas genéricas pero sin aceleración FP4; el autor recomienda MXFP4_MOE en esos casos.
- Idiomas limitados a inglés y chino; no se documenta soporte de español.
- No se documentan datos de sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión de terceros conviene verificar la procedencia y los términos del modelo base antes de producción.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermano MXFP4_MOE: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF
- Perfil del autor: https://huggingface.co/FreedomAISVR
