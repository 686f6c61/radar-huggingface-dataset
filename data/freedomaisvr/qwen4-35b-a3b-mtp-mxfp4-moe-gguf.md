# FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF

## Resumen

Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario FreedomAISVR para su uso con llama.cpp. El modelo base es un transformer híbrido con arquitectura `qwen4exp` que combina 30 capas Gated DeltaNet y 10 capas QSA (atención lineal selectiva), con 256 expertos y 8 activos por token. El modelo incluye además una tabla de embeddings n-gram por capa (PLE) de 20.480 millones de parámetros y una cabeza MTP (multi-token prediction), lo que eleva el total residente a unos 56.380 millones de parámetros según los metadatos del Hub.

La cuantización emplea el esquema mixto `MXFP4_MOE` de llama.cpp: los 123 tensores de expertos enrutables se cuantizan a MXFP4 (valores E2M1 de 4 bits con escalado E8M0 por cada 32 valores), el resto de pesos quedan en Q8_0 y las normas y sesgos en F32. El resultado es un archivo de 42,44 GB (6,0207 bits por peso) que, junto con un proyector de visión F16 de 0,90 GB, permite ejecutar el modelo en GPUs de consumo mediante descarga parcial de expertos a RAM del sistema. Es relevante porque demuestra que un modelo MoE de ~57B con visión y contexto de 128K puede servirse en una GPU de 16 GB con rendimientos de decodificación de hasta 42 t/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`: 30 capas Gated DeltaNet + 10 capas QSA, `full_attention_interval = 4`, MoE con 256 expertos y 8 activos |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); el modelo base declara 35B + 20B de embedding n-gram (PLE) + 2B de MTP |
| Parametros activos | 3B (según la model card del modelo base) |
| Longitud de contexto | 128K (medido en los benchmarks del autor) |
| Tipos de cuantizacion | MXFP4_MOE (expertos en MXFP4, resto Q8_0, normas/sesgos F32, 1 tensor F16); 6,0207 BPW |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión separado en F16 (`mmproj-qwen4-35b-a3b-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida denominada `qwen4exp`, con 30 capas Gated DeltaNet y 10 capas QSA (atención lineal selectiva), con una cadencia de atención completa cada 4 capas (`full_attention_interval = 4`). El bloque MoE dispone de 256 expertos con 8 activos por token, lo que explica la relación entre los 35B de parámetros y los 3B activos. Además de los pesos del transformer, el modelo incorpora una tabla de embeddings n-gram por capa (`per_layer_token_embd.weight`) de 20.480 millones de parámetros, almacenada en Q8_0, que ocupa 21,8 GB del archivo (51 % del total), y una cabeza MTP (multi-token prediction) con 6 tensores `blk.40.nextn.*` para decodificación especulativa.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO. La cuantización se generó a partir de un intermedio en Q8_0 (una sola generación), y el autor advierte que los pesos MTP incluidos son anteriores al 7 de diciembre de 2026. El proyector de visión es un `clip` con 27 bloques y un merger `qwen3vl_merger`. Los benchmarks del autor indican que el rendimiento es muy sensible a la versión de llama.cpp y a la presión de RAM del host: las mejoras de decodificación entre compilaciones de diciembre de 2026 llegan al 40 % (de 30,50 a 42,71 t/s a 128K).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas (capacidad implícita del modelo base, sin benchmarks publicados en la información disponible).
- Generación de código (capacidad implícita del modelo base, sin benchmarks publicados).
- Comprensión de imágenes mediante el proyector de visión `mmproj-qwen4-35b-a3b-f16.gguf` (pipeline `image-text-to-text`).
- Decodificación especulativa mediante la cabeza MTP incluida (6 tensores `blk.40.nextn.*`).
- Contexto largo de hasta 128K tokens.
- Compatible con endpoints de llama.cpp (`endpoints_compatible`).
- No se menciona soporte explícito de tool calling, function calling ni modo agente en la información disponible.

## Casos de uso

- Asistente conversacional multilingüe (inglés y chino): el modelo gestiona diálogos multi-turno con hasta 128K tokens de contexto, adecuado para atención al cliente o asistentes de soporte en entornos donde se requiera contexto largo sin reentrenamiento.
- Análisis de documentos extensos: con 128K de contexto, puede procesar informes, contratos o bases de código completas en una sola pasada, aunque el rendimiento decae a medida que crece el contexto (de 42,71 t/s a 128K frente a valores mayores en contextos cortos).
- Procesamiento de imágenes con texto asociado: el proyector de visión F16 permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas, integrándose en pipelines de documentación técnica.
- Despliegue en estaciones de trabajo con GPU de consumo: con una RTX 5060 Ti de 16 GB y `-ncmoe 20`, el modelo sirve a 30,50 t/s en decodificación (build antiguo) o 42,71 t/s (build nuevo), lo que lo hace viable para prototipos y uso personal con presupuesto de VRAM limitado.
- Servicio de inferencia en servidor con 48 GB o más: con todos los expertos residentes en GPU o memoria unificada, se obtiene la configuración más rápida y se elimina la penalización de lectura de expertos por PCIe.
- Generación asistida con decodificación especulativa: la cabeza MTP incluida permite acelerar la generación en llama.cpp, útil en aplicaciones interactivas donde la latencia de decodificación es crítica.
- Experimentación e investigación en cuantización MoE: el archivo sirve como referencia para estudiar el impacto de MXFP4 en expertos frente a Q8_0 en el resto de tensores, con métricas de BPW y tamaño por componente publicadas.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (no de calidad) en llama.cpp con RTX 5060 Ti 16 GB, Ryzen 7 5700X y 64 GB DDR4-3800, con `-fa on`, KV cache q8_0 y `-np 1`:

| Configuración (128K, `-ncmoe 20`) | Build antiguo `c3e91d61` (4 dic) | Build nuevo `279ba5e9` (9 dic) |
|---|---|---|
| Prefill pp512 | 697,83 t/s | 603,21 ± 7,1 t/s |
| Decode tg128 | 30,50 t/s | 42,71 ± 0,08 t/s (+40 %) |
| Hermano NVFP4, decode | 29,10 t/s | 42,31 ± 0,03 t/s |

Barrido de `-ncmoe` a 128K (build antiguo `c3e91d61`):

| `-ncmoe` | Prefill pp512 | Decode tg128 | VRAM usada | Libre |
|---|---|---|---|---|
| 36 | 392,71 t/s | 18,40 t/s | — | — |
| 30 | 533,30 t/s | 24,55 t/s | — | — |
| 26 | 623,04 t/s | 28,16 t/s | — | — |
| 24 | 647,83 t/s | 28,96 t/s | — | — |
| 20 | 697,83 t/s | 30,50 t/s | 15.225 MiB | 1.086 MiB |
| 16 | 750,86 t/s | 32,38 t/s | 16.013 MiB | 298 MiB (demasiado ajustado) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM mínima viable: 16 GB con descarga de expertos a RAM (`-ncmoe 20` sin MTP; `-ncmoe 24` con cabeza MTP separada a 128K; `-ncmoe 22` si se aceptan 711 MiB libres).
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor); 24 GB o más para mejor equilibrio entre expertos residentes y ancho de banda de RAM; 48 GB o memoria unificada para tener todo residente.
- No es un archivo nativo para 16 GB: solo los 123 tensores de expertos son de 4 bits; los 453 tensores Q8_0 concentran la mayor parte del tamaño restante.
- Opciones de despliegue: llama.cpp (compilación de 2026-12-11 o posterior recomendada); compatible con endpoints; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Rendimiento medido: prefill de 603-698 t/s y decode de 30,50-42,71 t/s a 128K en RTX 5060 Ti 16 GB según build; el rendimiento es sensible a la presión de RAM del host (ejecutar un benchmark a la vez).
- Commits relevantes verificados: `d521ac52` (atención a la selección QSA mediante listas de filas K/V), `d820375b` (convolución PLE con `ggml_conv_2d_dw_direct`), ambos en `e43fe3ba` (build 4017); `218c576c` (soporte QKV fusionado) no aplica a este archivo porque usa tensores `attn_q`/`attn_k`/`attn_v` separados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF | 56,38B totales (3B activos) | 128K | apache-2.0 | GGUF en Hugging Face | Cuantización MXFP4_MOE de 42,44 GB + mmproj F16 de 0,90 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B + 20B PLE + 2B MTP | no disponible en la información | apache-2.0 | Pesos originales en Hugging Face | Fuente bf16 de 113,6 GB |
| Hermano NVFP4 de Qwen4-35B-A3B | no disponible | 128K (medido) | no disponible | no disponible | Decode de 42,31 t/s en build nuevo, similar al MXFP4_MOE |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El archivo no es un modelo de 35B en sentido estricto: los ~57B residentes incluyen 20,48B de tabla PLE y 2B de MTP, lo que duplica el tamaño frente a una cuantización convencional de un 35B-A3B.
- La tabla PLE ocupa el 51 % del archivo (21,8 GB) y se almacena en Q8_0; no es posible reducirla sin cambiar el esquema de cuantización.
- Los pesos MTP incluidos son anteriores al 7 de diciembre de 2026; pueden no reflejar las versiones más recientes del modelo base.
- La cuantización se generó en una sola pasada desde un intermedio Q8_0, lo que puede introducir pérdida de calidad adicional frente a una cuantización directa desde bf16.
- El rendimiento es extremadamente sensible a la versión de llama.cpp y a la presión de RAM del host; con menos de 10 GB de RAM libre las mediciones caen de 42,71 a 30,50 t/s.
- `-ncmoe 12` provocó un cierre inesperado en las pruebas del autor; `-ncmoe 16` deja solo 298 MiB libres, insuficiente para servir.
- El modelo solo declara soporte para inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan evaluar la degradación introducida por la cuantización.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribución del modelo base Qwen/Qwen4-35B-A3B.
- No se menciona soporte de tool calling ni de modo agente en la información disponible; no asumir su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/FreedomAISVR
