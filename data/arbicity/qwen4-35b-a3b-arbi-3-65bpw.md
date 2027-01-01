# arbicity/Qwen4-35B-A3B-arbi-3.65bpw

## Resumen

Qwen4-35B-A3B-arbi-3.65bpw es una cuantización de alta fidelidad del modelo MoE Qwen/Qwen4-35B-A3B, publicada por arbicity bajo el formato propietario `arbi` v1 (trellis 2D L=16, codebook `w20lloyd-tb`, bloques Hadamard de 128 y asignación de tasa por capa guiada por Hessian con protección del trunk denso). El objetivo es reducir un modelo MoE de 35B parámetros totales y 3B activos a ~3,67 bits por peso efectivos para que quepa en una única GPU de 24 GB manteniendo contexto largo y decodificación especulativa multi-token (MTP=2).

La relevancia inmediata es práctica: permite servir el modelo base con ~18,7 GiB de pesos cuantizados y una caché KV paginada de 3,05 GiB (360.448 tokens a `tkv k4v4`) en tarjetas como RTX 4090, RTX A5000 o RTX 3090, algo inviable en BF16. Incluye un sidecar PLE pre-codificado (`sidecars/ple.v4.engram`) para eliminar la latencia de primera codificación, con una descarga total de 33,34 GiB frente a los ~74 GiB sin recortar.

El autor reporta mejoras consistentes frente a EXL3 3,65 bpw en todas las evaluaciones emparejadas de KL contra el profesor BF16 (-23,9% en 323 hechos retenidos, -11,9% en ventanas web/código de 2k, -16,2% en ventanas de 8k) y 324/324 respuestas correctas en servicio en vivo con thinking activado y desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con trunk denso (atención, GDN, MLP compartido) y expertos enrutados; decodificación especulativa MTP=2 |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo base; recuento no verificado) |
| Longitud de contexto | 360.448 tokens servibles con caché KV paginada de 3,05 GiB en 24 GB (a `tkv k4v4`); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | arbi v1 trellis 2D L=16 (`w20lloyd-tb`), bloques Hadamard 128, 3,6652 bpw efectivos: trunk denso 5,0-7,0 bpw (media 5,60), expertos MoE 3,5-4,0 bpw, `lm_head` 6,5 bpw; PLE en sidecar `rot-trellis6` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `arbi-serve`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos que combina un trunk denso (capas de atención, GDN y MLP compartido) con 30.720 lineales de expertos enrutados repartidos en 40 capas. Esta versión no entrena pesos nuevos: es una cuantización post-entrenamiento del checkpoint BF16 que aplica un esquema trellis 2D de longitud 16 con codebook `w20lloyd-tb`, bloques Hadamard de tamaño 128 y búsqueda Viterbi en CUDA para la asignación de índices. La tasa de bits se asigna por capa con criterio Hessian, protegiendo el trunk denso (media 5,60 bpw) y comprimiendo más agresivamente los expertos (3,5 bpw en 34 capas, 4,0 bpw en 6).

El proceso de cuantización incluyó una auditoría de refit con weight-check sobre los 30.720 expertos enrutados, con 0 casos sin resolver. La tabla de Per-Layer Embedding se pre-codifica en un sidecar `rot-trellis6` con índice verificado (`metadata.ple_sidecar`), de modo que el arranque no paga la codificación PLE y los embeddings se transmiten directamente desde RAM del host (~26,4 GiB de pico). Se mantiene MTP=2 activo para decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni técnicas de alineamiento (RLHF/DPO) del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento con thinking activable y desactivable.
- Contexto largo: ventana servible de 360.448 tokens con caché KV paginada en 24 GB.
- Decodificación especulativa multi-token (MTP=2) integrada.
- Aplicable a tareas de código y web de contexto largo (evaluaciones específicas de 2k y 8k).
- Tratamiento especializado de Per-Layer Embeddings vía sidecar `engram` con prefetch desde RAM del host.
- Soporte de tool calling, agentes, visión, audio o funciones multimodales: no disponible en la información proporcionada.

## Casos de uso

- **Servicio de contexto largo en una única RTX 4090**: desplegar el modelo con `arbi-serve` en una workstation de 24 GB y atender sesiones de hasta cientos de miles de tokens usando la caché KV paginada de 3,05 GiB (`tkv k4v4`), sin necesidad de GPUs de 80 GB.
- **Análisis de repositorios y ficheros web extensos**: las evaluaciones del autor con ventanas de 2k y 8k muestran menor divergencia KL frente al BF16 en código y web que EXL3 3,65 bpw, lo que lo hace adecuado para resumen y búsqueda sobre documentos largos.
- **Asistentes con modo thinking alternable**: aprovechar thinking ON para tareas de razonamiento y thinking OFF para respuestas rápidas, ambos con 324/324 aciertos reportados en el banco de pruebas del autor.
- **Despliegue en entornos con RAM de host abundante pero VRAM limitada**: el sidecar PLE (`33,34 GiB` de descarga total) se transmite desde RAM del host (~26,4 GiB de pico), lo que evita recodificación en el primer arranque y reduce el tiempo hasta la primera inferencia.
- **Integración en pipelines de generación con Docker o `uvx`**: las dos vías de arranque documentadas (`docker run` con `registry.arbicity.com/arbi-serve` o `uvx arbi-serve`) permiten incorporar el modelo a servicios existentes sin gestionar manualmente ficheros de cuantización.
- **Evaluación de fidelidad de cuantizaciones en investigación**: la metodología de evaluación emparejada contra el profesor BF16 (KL con IC al 95% sobre 40 capas) sirve como plantilla reproducible para comparar esquemas de cuantización a ~3,65 bpw.
- **Prototipado de aplicaciones sobre MoE con decodificación especulativa**: uso de MTP=2 para reducir latencia en entornos de generación interactiva sobre GPUs consumer.

## Benchmarks y rendimiento

Evaluaciones emparejadas de KL frente al profesor BF16 (40 capas, menor es mejor), comparadas con EXL3 3,65 bpw:

| Conjunto de evaluación | EXL3 3,65 bpw | arbi 3,65 bpw | Delta emparejado (IC 95%) | Tasa de victorias |
|---|---:|---:|---|---|
| Hechos retenidos (n=323) | 0,1627 | 0,1237 | -0,0389 [-0,0680, -0,0113] (-23,9%) | 190 / 323 |
| Long 2k (16 ventanas, 32.768 tok) | 0,0648 | 0,0571 | -0,0077 [-0,0113, -0,0045] (-11,9%) | 16 / 16 |
| Web 2k (8 x 2048) | 0,0432 | 0,0376 | -0,0057 [-0,0078, -0,0035] (-13,2%) | 8 / 8 |
| Code 2k (8 x 2048) | 0,0863 | 0,0765 | -0,0097 [-0,0158, -0,0041] (-11,3%) | 8 / 8 |
| Long 8k (2 ventanas, 16.384 tok) | 0,0690 | 0,0578 | -0,0112 [-0,0162, -0,0061] (-16,2%) | 2 / 2 |
| Web 8k | 0,0453 | 0,0392 | -13,5% | 2 / 2 |
| Code 8k | 0,0926 | 0,0765 | -17,4% | 2 / 2 |

Servicio en vivo con 324 preguntas (RTX 4090, MTP=2, `tkv k4v4`, temp=1,0, top_p=0,95, top_k=20):

| Modo | Estricta | Correcta (otra forma) | Incorrecta | Incompleta | Total correctas |
|---|---:|---:|---:|---:|---:|
| Thinking ON | 289 | 35 | 0 | 0 | 324 / 324 |
| Thinking OFF | 296 | 28 | 0 | 0 | 324 / 324 |

## Requisitos de hardware

- **VRAM estimada**: ~18,7 GiB de pesos cuantizados + 3,05 GiB de caché KV paginada (90.112 páginas = 360.448 tokens a `tkv k4v4`) + overhead de MTP=2. Objetivo declarado: caber en 24 GB.
- **GPUs recomendadas (24 GB)**: RTX 4090, RTX A5000, RTX 3090. Para RTX 5090 (32 GB) el autor sugiere la variante 4,15 bpw de mayor fidelidad; para prefill nelativo Blackwell, la variante NVFP4 de 4,53 bpw.
- **RAM del host**: ~26,4 GiB de pico para transmitir el sidecar PLE.
- **Almacenamiento**: 33,34 GiB de descarga total (frente a ~74 GiB sin recortar).
- **Opciones de despliegue**: `arbi-serve` vía Docker (`registry.arbicity.com/arbi-serve`) o `uvx arbi-serve`. Soporte para vLLM, llama.cpp, Ollama o TGI: no disponible.
- **Latencia y throughput**: no se publican valores numéricos de tokens por segundo; solo se indica que MTP=2 está activo en las pruebas de servicio en vivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión | Licencia | Disponibilidad | Fidelidad KL (hechos retenidos, n=323) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-arbi-3.65bpw (este) | 35B totales / 3B activos | 3,6652 bpw efectivos (arbi trellis) | Apache-2.0 | Hugging Face + `arbi-serve` | 0,1237 |
| Qwen4-35B-A3B EXL3 3.65 bpw | 35B / 3B | 3,65 bpw (EXL3) | no disponible | no disponible (referencia del autor) | 0,1627 |
| Qwen4-35B-A3B-arbi-4.15bpw | 35B / 3B | 4,15 bpw efectivos | no disponible | Hugging Face | no disponible |
| Qwen4-35B-A3B-arbi-4.53bpw-fp4 | 35B / 3B | 4,53 bpw (NVFP4, prefill Blackwell) | no disponible | Hugging Face | no disponible |

## Limitaciones y advertencias

- **Recuento de parámetros sin verificar**: el tamaño de 35B/3B proviene del nombre del modelo base; la propia ficha advierte de que no debe inferirse tamaño de pesos ni VRAM a partir de él. Las cifras de VRAM y KV provienen de la model card del autor.
- **Dependencia del runtime propietario**: la cuantización `arbi` v1 (trellis, Viterbi CUDA, sidecar PLE) solo se sirve con `arbi-serve`; no hay conversión documentada a GGUF, safetensors estándar o formatos compatibles con vLLM/llama.cpp.
- **Idiomas no especificados**: la información disponible no indica el conjunto de idiomas soportados ni su calidad relativa.
- **Riesgo de alucinación**: no se aportan métricas de alucinación más allá de los 324/324 aciertos del banco de preguntas del autor; la evaluación es mayoritariamente de KL, no de utilidad cualitativa.
- **Benchmarks limitados a fidelidad de cuantización**: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones estándar independientes; las cifras del autor comparan siempre contra EXL3 3,65 bpw y no contra el modelo BF16 en tareas aguas abajo.
- **Licencia Apache-2.0 del derivado, pero base sin verificar**: la ficha indica Apache-2.0; conviene verificar la licencia del modelo base antes de uso comercial.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta; la evaluación pública es muy limitada.
- **Longitud de contexto**: los 360.448 tokens son la capacidad servible con la configuración indicada (caché KV de 3,05 GiB y 24 GB de VRAM); la ventana nativa del modelo base no se documenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arbicity/Qwen4-35B-A3B-arbi-3.65bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime `arbi-serve`: https://github.com/arbicity/arbi-serve
- Variante de mayor fidelidad (32 GB): https://huggingface.co/arbicity/Qwen4-35B-A3B-arbi-4.15bpw
- Variante NVFP4 (Blackwell): https://huggingface.co/arbicity/Qwen4-35B-A3B-arbi-4.53bpw-fp4
