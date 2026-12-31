# metalaorg/BgGPT-4-Q3.8-27B-Q4_K_XL-GGUF-loom

## Resumen

BgGPT-4-Q3.8-27B-Q4_K_XL-GGUF-loom es un paquete de despliegue para la plataforma AMD Loom (`.loom` y `model.json`) del modelo BgGPT-4-Q3.8-27B, un modelo de 27.320.697.856 parámetros (27,3 B) desarrollado por INSAIT Institute como ajuste fino en búlgaro de la arquitectura Qwen3.8-27B. Publicado por metalaorg el 28 de diciembre de 2026, su objetivo no es distribuir pesos nuevos, sino adaptar el GGUF cuantizado Q4_K_XL oficial para que cargue en el motor Gufo/loom-serve sobre el chip AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete resuelve dos problemas concretos de integración. Primero, el GGUF publicado almacena los tensores de Gated DeltaNet fusionados (`attn_qkv_gate`, `ssm_beta_alpha`) mientras la librería de kernels genérica los espera separados, por lo que aquí se renombraron y dividieron 96 tensores mediante un corte de bytes puro, sin recuantizar, con el mismo reparto por nivel de cuantización y el mismo total de bytes (17.518.690.304). Segundo, el GGUF original no incluye ningún tensor de visión, por lo que se añade el proyector `mmproj-Qwen3.8-27B-bf16.gguf` de bartowski, verificado bit a bit contra el tower de visión congelado del modelo base.

Es relevante porque demuestra un desbloqueo práctico: soporte de entrada de texto e imagen, 262.144 tokens de contexto, canal de razonamiento (etiquetas think), tool calling nativo y decodificación especulativa MTP, todo ejecutable localmente en hardware AMD en una única unidad con memoria unificada de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido estilo Qwen3.8 (`qwen35`): 64 capas + bloque MTP, combinando atención completa y capas recurrentes Gated DeltaNet |
| Parametros totales | 27.320.697.856 (27,3 B) en 866 tensores |
| Parametros activos | No es MoE (930, no disponible un dato de parámetros activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Mezcla ponderada Q4_K_XL (`general.file_type` 17): Q5_K 44,3 %, IQ4_XS 27,0 %, Q4_K 16,6 %, Q6_K 11,0 %, Q8_0 0,7 %, IQ3_S 0,3 %, F32 0,0 % |
| Idiomas soportados | Búlgaro (modelo ajustado por INSAIT para búlgaro); el resto no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (programas Loom `.loom` + `model.json`); proyector de visión en GGUF BF16 (`mmproj-Qwen3.8-27B-bf16.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 64 capas con un bloque MTP (multi-token prediction) en la capa 64, seguido de decodificación especulativa. El patrón de atención es híbrido: la capa *i* usa atención completa cuando `(i+1) % 4 == 0` (capas 3, 7, 11 … 63, 16 en total) y las otras 48 son capas recurrentes Gated DeltaNet. La atención completa usa 24 cabezas de consulta y 4 de KV, head_dim 256, QK RMSNorm por cabeza, una salida de compuerta en el tensor `attn_gate` independiente y NeXt-RoPE con theta 1e7 aplicado a 64 de las 256 dimensiones de cabeza. Las capas Gated DeltaNet tienen 16 cabezas de clave, 48 de valor, head_k/head_v de 128, ancho interno 6144 y kernel de convolución 4.

Solo 16 capas tocan la KV cache, por lo que su tamaño se dimensiona por esas 16 y no por 64; el estado recurrente ocupa 149,6 MiB por fila de petición repartido entre las 48 capas recurrentes (3 MiB de estado por capa más su ventana de convolución). La FFN es SwiGLU con anchura 17408; la dimensión oculta es 5120 y el vocabulario 248.320, con embeddings sin atar, sin tabla n-gram de posiciones, sin hyper-connections y sin logit softcap. M-RoPE usa secciones [11, 11, 10, 0] intercaladas, lo que habilita el posicionamiento de imágenes. El tower de visión tiene 27 capas, oculta 1152, patch 16 y un merger 2x2 hasta 5120 (`qwen3vl_merger`). El encuadre conversacional usa `<|im_start|>` / `<|im_end|>` y el razonamiento se activa o desactiva mediante `chat_template_kwargs.enable_thinking`.

No se han publicado en la información disponible detalles sobre volumen de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) del ajuste fino de INSAIT. Sí se documenta que el tower de visión es el del modelo base congelado y que todos los tensores de visión son idénticos bit a bit a los de `mmproj-Qwen3.8-27B-bf16.gguf` (diferencia absoluta máxima 0,0).

## Capacidades

- Generación de texto y razonamiento en modo híbrido: canal de pensamiento activable con etiquetas think, conmutable por petición.
- Entrada multimodo image-text-to-text: lectura de imágenes mediante el tower de visión de 27 capas y M-RoPE.
- Tool calling y function calling nativos, sin adaptador externo.
- Uso orientado a agentes y razonamiento multi-paso, con tool calls nativos.
- Decodificación especulativa MTP integrada, que acelera la generación a partir de un bloque MTP entrenado.
- Comprensión y generación en búlgaro: el modelo ha sido específicamente ajustado por INSAIT para ese idioma.
- Contexto largo de hasta 262.144 tokens, unido a 16 capas recurrentes que no crecen en KV cache.

## Casos de uso

- Atención al cliente en búlgaro: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens gracias a las 16 capas con atención completa, suficiente para históricos de cliente y documentos de producto.
- Asistentes de agente con tool calling: los agentes pueden encadenar llamadas a APIs y razonamiento multi-paso usando el soporte nativo de function calling y el bloque MTP para reducir latencia.
- Análisis de documentos con imágenes: facturas, capturas o formularios se procesan combinando el tower de visión y el contexto largo, con salida estructurada mediante esquemas de tool call.
- Automatización de flujos internos en un único equipo Strix Halo: al caber en memoria unificada de 128 GB con 26 GiB para pesos, 3 GiB para MTP y hasta 16 GiB de KV cache a contexto completo, se puede ejecutar un asistente local sin GPU dedicada.
- Traducción y asistencia bilingüe búlgaro-castellano para equipos de producto, aprovechando el ajuste específico de INSAIT para búlgaro y el razonamiento con etiquetas think.
- Asistencia a la programación con contexto de repositorio: la ventana de 262.144 tokens permite cargar código fuente extenso y mantener diálogo con tool calls para pruebas o refactorizaciones.
- Evaluación de calidad de imagen y texto en pipelines: el formato image-text-to-text y la salida conversacional permiten clasificar o describir lotes de imágenes en servidores con poca carga concurrente, el escenario para el que el autor declara adecuado el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

Los únicos datos de rendimiento proporcionados son de integración y no de precisión: la reescritura de 96 tensores fusionados en pares separados es una operación de nombre y corte de bytes, verificada con `tools/verify_split.py`; el total de bytes de pesos es idéntico en ambos sentidos (17.518.690.304); y al servir el archivo fusionado original frente al dividido se obtuvieron 10/10 respuestas greedy idénticas byte a byte. El paquete ha sido probado con `Gufo` y `loom-serve`, y el autor indica que la versión actual es adecuada para un servidor sin carga excesiva con peticiones relativamente pequeñas sobre Strix Halo.

## Requisitos de hardware

- Memoria mínima: 26 GiB para pesos estáticos, más unos 3 GiB para el bloque MTP, más KV cache. Con FP16 para KV cache se consumen 64 KiB por token de las partes de texto, es decir, hasta 16 GiB adicionales al llenar los 262.144 tokens (total aproximado de 45 GiB en el peor caso).
- Estado recurrente adicional: 149,6 MiB por fila de petición, además de la KV cache de las 16 capas con atención completa.
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada de 128 GB; es el único hardware para el que el autor publica cifras medidas (26 de diciembre de 2026).
- GPU tradicionales (A100, H100, RTX 4090): no disponible; este paquete son programas `.loom` y `model.json` generados con `hrx-loom 0.3.0`, no una build estándar de llama.cpp, por lo que su ejecución fuera de Loom no está documentada.
- Cabia en GPU de consumo: no disponible como dato verificado; con 18,5 GB de repo y ~17,5 GB de pesos cuantizados el tamaño encajaría en tarjetas de 24 GB en teoría, pero el formato Loom lo limita a la pila ROCm descrita.
- Opciones de despliegue: `Gufo` (motor nativo) y `loom-serve`, más `loom-fun/loom-skills` (workflow `hrx-loom 0.3.0`); no se documentan vLLM, TGI, Ollama ni llama.cpp para este paquete.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a datos parciales de rendimiento en la plataforma Strix Halo recogidos en el documento del paquete.
- Cambiar la memoria de la KV cache requiere modificar el programa `.loom`; la versión actual usa FP16 fija.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| BgGPT-4-Q3.8-27B-Q4_K_XL-GGUF-loom (este) | 27,3 B | 262.144 | Sí (proyector añadido) | Apache 2.0 | Paquete Loom para Strix Halo | Tensores Gated DeltaNet divididos y 96 renombrados; MTP y tool calling nativos |
| INSAIT-Institute/BgGPT-4-Q3.8-27B (base) | 27,3 B | mismo diseño (`qwen35`) | Sí en el modelo, ausente en el GGUF publicado | Apache 2.0 | Pesos originales y GGUF de INSAIT | El GGUF de INSAIT no incluye tensores de visión; usa nombres fusionados de Gated DeltaNet |
| INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF | no disponible | no disponible | No en el GGUF | Apache 2.0 | GGUF oficial | Archivo del que procede este paquete; requiere este renombrado para kernels genéricos |
| loom-fun/unsloth-Qwen3.8-27B-UD-Q4_K_XL | misma arquitectura, tamaño no especificado | no disponible | no disponible | no disponible | Paquete Loom | Misma arquitectura, pero sus kernels fijan longitudes de Unsloth y rechazan el archivo de BgGPT |

Datos de rendimiento comparativo: no disponibles. La única comparación empírica documentada es la de identidad byte a byte entre el GGUF fusionado de INSAIT y el dividido de este paquete (10/10 respuestas greedy idénticas).

## Limitaciones y advertencias

- Riesgo de alucinación: no hay datos empíricos en la información disponible; como modelo de lenguaje de 27 B en modo generativo conversacional, no se documenta ninguna mitigación específica más allá del tool calling.
- Sesgos: no se publican evaluaciones de sesgo ni composición del dataset de ajuste fino; el ajuste está orientado a búlgaro y el comportamiento en otros idiomas no está caracterizado.
- Cobertura idiomática: solo búlgaro está declarado explícitamente; el resto de idiomas no disponibles.
- Licencia: Apache 2.0 para el paquete y el modelo; el modulo de visión proviene de `bartowski/Qwen3.8-27B-GGUF@87410e7b`, verificado con sha256 `e43a597863a21bfa48b0fbd4553a771ae4117e25bb172e66f1dbc3fc6d037131`, pero su licencia propia no se detalla en la información proporcionada.
- El archivo de pesos NO es el GGUF de INSAIT tal cual: contiene 96 tensores renombrados y divididos (`attn_qkv_gate` -> `attn_qkv` + `attn_gate`, `ssm_beta_alpha` -> `ssm_beta` + `ssm_alpha`). Las herramientas que esperen los nombres fusionados interpretarán el archivo de forma incorrecta.
- El proyector de visión no está dentro del GGUF: hay que cargar `mmproj-Qwen3.8-27B-bf16.gguf` por separado para obtener capacidades de imagen.
- Restricción fuerte de plataforma: los `.loom` y `model.json` están generados para gfx1151 (Strix Halo) con `hrx-loom 0.3.0`; no hay garantía de funcionamiento en otras GPU AMD, NVIDIA u otras versiones de Loom.
- Memoria de KV cache fija en FP16 mediante el programa `.loom`; reducirlo exige editar el programa, y con contexto completo el consumo puede acercarse a 16 GiB adicionales más 149,6 MiB por fila de petición de estado recurrente.
- Idoneidad declarada por el autor: servidor con poca carga y peticiones relativamente pequeñas; no se valida para alta concurrencia ni cargas de producción solicitadas.
- Fecha de medición de rendimiento: 26 de diciembre de 2026, dos días antes de la publicación; no hay verificación independiente.
- Descargas y tracción muy bajas (798 descargas, 1 like) en el momento de la información disponible; comunidad y soporte limitados.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/metalaorg/BgGPT-4-Q3.8-27B-Q4_K_XL-GGUF-loom
- Modelo base en Hugging Face: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- GGUF oficial de INSAIT: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Paquete Loom comparable de Unsloth y Qwen3.8-27B: https://huggingface.co/loom-fun/unsloth-Qwen3.8-27B-UD-Q4_K_XL
- Proyector de visión de origen: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF (revisión `87410e7b`)
- `SIMILARITY.md` y scripts de verificación (`tools/verify_split.py`, `tools/check_vision_identity.py`): distribuidos dentro del paquete, sin URL pública en la información proporcionada.
