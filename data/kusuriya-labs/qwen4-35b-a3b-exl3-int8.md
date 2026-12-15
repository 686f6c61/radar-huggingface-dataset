# kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8

## Resumen

Qwen4-35B-A3B-EXL3-INT8 es un repositorio de cuantizaciones de terceros del modelo Qwen/Qwen4-35B-A3B, publicado por kusuriya-labs. No es un modelo nuevo, sino un paquete de pesos cuantizados en formato EXL3-INT8 (identificador `mul1 = 0x00DCD12D`) junto con tablas PLE (Per-Layer Embedding / N-gram embedding) complementarias, todo distribuido en ramas de Git seleccionables mediante `--revision`.

El modelo base es un MoE de 35B de parametros totales con 3B activos, con capacidad image-text-to-text y soporte de ingles y japones. La cuantizacion se orienta al motor `shelf` de kusuriya-labs y al hardware AMD ROCm (en concreto una Radeon AI PRO R9700 de 32 GB), con perfiles de 4, 5 y 6 bits por peso y tablas N-gram de 4, 6 y 8 bits.

Su relevancia es practica: permite ejecutar un MoE multimodal de 35B en una unica GPU de 32 GB con margen de KV cache, algo inviable en BF16. La contrapartida es que los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 upstream, por lo que su uso queda restringido al runtime `shelf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion hibrida: GDN, MoE y QSA; incluye MTP draft head |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (se citan mediciones a 2K, 16K y 64K) |
| Tipos de cuantizacion | EXL3-INT8 a 4 bpw, 5 bpw y 6 bpw; tablas PLE `ngram-q` v1 en 4, 6 y 8 bits; drafter FP8 E4M3 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3-INT8 y `ngram-q` v1 para `shelf` (no safetensors estandar, no GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B de parametros totales y 3B activos, con atencion hibrida que combina capas GDN (probablemente Gated Delta Network), capas MoE y capas QSA, ademas de un cabezal MTP (Multi-Token Prediction) para decodificacion especulativa. La cuantizacion de kusuriya-labs mantiene el MTP fijado en 4 bpw en las tres variantes (`4bpw`, `5bpw`, `6bpw`), con `embed_tokens` en `Int8W32` y LM head y vision en 6 bpw.

En la variante `4bpw` la asignacion por capa es heterogenea: tronco a 4 bpw, 10 capas QSA con `k/v/o_proj` a 6 bpw, `q_proj` y `shared_expert` a 5 bpw, resultando en una media de 4.015 bpw. Las variantes `5bpw` y `6bpw` aplican 5 o 6 bpw de forma uniforme a GDN, MoE y QSA. La atencion KV usa un esquema hibrido `rotg4:k4v4` con capas L0-L19 en F16 y L20-L39 en `Int8W32`.

Las tablas PLE son embeddings N-gram de 16 cabezas x 128 dimensiones con 160.003.086 filas, cuantizadas con Lloyd-Max de 4 bits (ngram4), cuantizacion por bloques de 6 bits con `group_size=32` (ngram6) o cuantizacion por fila de 8 bits (ngram8). El repositorio incluye ademas un drafter DFlash2 en FP8 E4M3 derivado de incoai/Qwen4-35B-A3B-DFlash2. No se detallan datos de entrenamiento del modelo base ni del proceso de cuantizacion (calibracion, dataset, numero de tokens).

## Capacidades

- Generacion de texto y razonamiento en ingles y japones.
- Capacidad multimodal image-text-to-text (pipeline declarado `image-text-to-text`, vision a 6 bpw).
- Decodificacion especulativa mediante MTP con K=2 y drafter DFlash2 opcional.
- Aceleracion mediante tablas PLE N-gram (4, 6 u 8 bits) que actuan como memoria de n-gramas.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Inferencia local de un MoE de 35B en una unica GPU de 32 GB: la variante `4bpw` ocupa 17,08 GiB de arena de pesos y deja 11,09 GiB para KV cache, permitiendo servir el modelo en una Radeon AI PRO R9700 sin multi-GPU.
- Servicio de chat interactivo con baja latencia: el modo MTP k=2 con n-gram alcanza 198,37 tok/s en `4bpw` y 140,82 tok/s en `5bpw`, adecuado para asistencia conversacional en tiempo real.
- Procesamiento de documentos largos: el presupuesto de KV de 2.184.496 tokens en `4bpw` (modo MTP) permite ingerir contextos muy extensos para resumen o analisis de corpus.
- Descripcion y analisis de imagenes: al ser image-text-to-text, puede emplearse en pipelines de etiquetado visual o extraccion de informacion de capturas y documentos escaneados.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica KLD, PPL y tasa de coincidencia Top-1 frente a BF16, util para investigadores que comparan esquemas de cuantizacion en MoE.
- Despliegue en entornos ROCm/AMD: orientado explicitamente a hardware AMD, sirve para validar stacks de inferencia sobre Radeon frente a CUDA.
- Investigacion en decodificacion especulativa: combinando MTP, DFlash2 y n-gram se puede medir el impacto de cada tecnica en throughput y calidad.

## Benchmarks y rendimiento

Mediciones en 1x AMD Radeon AI PRO R9700 (32 GB, 30,98 GiB de GPU), KV `rotg4:k4v4`, `mc=1`, con `ple-ngram4`. KLD calculado sobre 8 casos y 20.841 posiciones frente a referencia BF16 con PPL 1,8810.

| Metrica | 4bpw | 5bpw | 6bpw |
|---|---:|---:|---:|
| Tamano de rama | 18,35 GiB | 22,21 GiB | 26,12 GiB |
| Arena de pesos usada | 17,08 GiB | 20,93 GiB | 24,85 GiB |
| KV restante (MTP) | 11,09 GiB (2.184.496 tok) | 8,43 GiB (1.660.848 tok) | 4,52 GiB (888.128 tok) |
| KV restante (AR) | 11,78 GiB (2.321.392 tok) | 8,94 GiB (1.760.720 tok) | 5,03 GiB (988.000 tok) |
| mean KLD (KV BF16) / Top-1 | 0,025020 / 96,11% | 0,019522 / 96,31% | 0,016307 / 96,68% |
| mean KLD (KV rotg4:k4v4) / Top-1 | 0,026700 / 95,89% | 0,021963 / 96,32% | 0,018652 / 96,52% |
| PPL (KV rotg4:k4v4, delta%) | 1,8889 (+0,4200%) | 1,8898 (+0,4703%) | 1,8862 (+0,2756%) |
| pp_2k / pp_16k (tok/s) | 8.642,42 / 8.458,09 | 8.608,41 / 8.524,11 | 8.500,87 / 8.509,31 |
| AR serve (mc=16) | 117,69 tok/s | 117,40 tok/s | 111,94 tok/s |
| MTP k=2 + n-gram (mc=1) | 198,37 tok/s (sin n-gram, mc=16) | 140,82 tok/s | 138,95 tok/s |

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de tareas en la informacion disponible; solo se reportan metricas de fidelidad de cuantizacion (KLD, PPL) y de rendimiento.

## Requisitos de hardware

- VRAM de pesos: 17,08 GiB (`4bpw`), 20,93 GiB (`5bpw`), 24,85 GiB (`6bpw`) en arena de pesos.
- VRAM total recomendada: 32 GB para `4bpw` y `5bpw` con KV holgado; `6bpw` deja solo 4,52 GiB de KV en 32 GB.
- GPU de referencia: AMD Radeon AI PRO R9700 (32 GB, ROCm). No se documentan pruebas en A100, H100 ni RTX 4090.
- No cabe en GPUs consumer de 24 GB con las variantes publicadas, dado que la arena de pesos minima es de 17,08 GiB y el KV adicional requerido supera ese margen.
- Despliegue: exclusivamente mediante el runtime `shelf` de kusuriya-labs. No es compatible con Transformers, vLLM, TGI, llama.cpp, Ollama ni ExLlamaV3 upstream.
- Throughput: 8.500-8.642 tok/s en prefill a 2K y 16K; 111,94-117,69 tok/s en generacion autorregresiva; hasta 198,37 tok/s con MTP k=2.
- Tablas PLE adicionales: 9,83 GiB (`ple-ngram4`), 15,50 GiB (`ple-ngram6`) y 19,37 GiB (`ple-ngram8`), que deben considerarse aparte del presupuesto de GPU.
- Drafter DFlash2 opcional: 414,3 MB en FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-INT8 (este) | 35B totales / 3B activos | No disponible | EXL3-INT8, solo `shelf` | Apache 2.0 | Cuantizacion de terceros, orientada a ROCm |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Pesos originales | Apache 2.0 | Referencia BF16, requiere mas VRAM |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter auxiliar | No aplica | FP8 E4M3 | No disponible | Usado como drafter opcional en este repo |

No se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 upstream; solo funcionan con `shelf`, lo que limita su portabilidad.
- La rama `main` no contiene pesos: hay que descargar una rama de pesos (`4bpw`, `5bpw` o `6bpw`) y una tabla PLE por separado.
- El repositorio ocupa 139,5 GB en total; el almacenamiento necesario es considerable.
- Solo se declaran ingles y japones; no hay garantia de calidad en castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las metricas publicadas son de fidelidad de cuantizacion, no de exactitud de tareas.
- La cuantizacion introduce degradacion medible: KLD de 0,018652 a 0,026700 y Top-1 de 95,89% a 96,68% frente a BF16.
- El MTP draft head esta fijado a 4 bpw en todas las variantes, lo que puede limitar la calidad de la decodificacion especulativa en `5bpw` y `6bpw`.
- Licencia Apache 2.0 del modelo base; conviene verificar las condiciones del runtime `shelf` y del drafter DFlash2 antes de uso comercial.
- El proyecto tiene 57 descargas y 0 likes, con actualizacion reciente (diciembre de 2026); el ecosistema de soporte es muy reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Revision del modelo base (MTP actualizado): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Runtime `shelf`: https://github.com/kusuriya-labs/shelf
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
