# mxfp0/Swift-Qwen4-35B-A3B-NVFP4-MXFP8

## Resumen

Swift-Qwen4-35B-A3B-NVFP4-MXFP8 es un checkpoint cuantizado y fusionado del modelo Qwen4-35B-A3B, publicado por el usuario mxfp0. Combina los pesos del modelo oficial de NVIDIA (nvidia/Qwen4-35B-NVFP4) con la variante optimizada de UkisAI (ukisai/Swift-Qwen4-35B-A3B), aplicando una mezcla de precisiones NVFP4 y MXFP8 pensada para inferencia en una unica GPU Blackwell (RTX 5090, SM120/SM121/SM100).

El modelo es un transformer MoE con 35B parametros totales y 3B activos por token, disenado para tareas de imagen-texto-a-texto (pipeline image-text-to-text) con capacidad de razonamiento extendido. La propuesta principal es reducir el coste de tokens de razonamiento (protocolo Swift con `reasoning_effort: "xhigh"`) manteniendo la calidad de NVIDIA, consiguiendo hasta 990.272 tokens de cache KV NVFP4 en una GPU de 32 GB.

Su relevancia actual radica en que demuestra que es posible servir un modelo MoE de 35B con contexto de hasta 900K tokens y vision habilitada en hardware de consumo (RTX 5090), con throughputs de prefill superiores a 30K tok/s y decodificacion concurrente de hasta 1.553 tok/s en C=8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GDN y QSA (40 capas, 256 expertos enrutados por capa) |
| Parametros totales | 35B (etiqueta del modelo; recuento sin verificar) |
| Parametros activos | 3B (etiqueta A3B) |
| Longitud de contexto | Hasta 900K tokens verificados (500K, 750K y 900K con recuperacion exacta); 990.272 tokens de cache KV NVFP4 |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos MoE enrutados; MXFP8 (E4M3 + E8M0) en proyecciones GDN y QSA; FP8 en tabla PLE; BF16 en vision, expertos compartidos y lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 45,7 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE con 40 capas y 256 expertos enrutados por capa, con 3B parametros activos de 35B totales. Sobre esta base se aplican dos tecnicas de cuantizacion combinadas: los expertos enrutados conservan los pesos NVFP4 W4A4 originales de NVIDIA (ModelOpt) sin modificar, mientras que las 130 proyecciones de atencion GDN y QSA (capas L0-L39) provienen de la variante Swift en MXFP8 (E4M3 + E8M0), con GPTQ-MXFP8 y una tecnica denominada `ExactLeftNull` aplicada en L36-L39 (gamma=20, reduccion de eL_dW entre -57,7% y -86,0%, error de round-trip MXFP8 de 0,0e+00). La tabla PLE, el codificador de vision, los expertos compartidos y `lm_head` se mantienen intactos de NVIDIA (FP8 PLE / BF16).

La verificacion bit-exacta reportada indica que la exportacion con Hyperflare (sin parches de exportacion ni paso de merge) produce 42/42 ficheros de pesos compilados identicos por SHA-256 a la build `AMX_WIDE_ELN20` verificada, incluida la tabla PLE FP8 de 20,5 GB y 124.008 tensores sin modificar. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento extendido con niveles de esfuerzo (`reasoning_effort`, incluido `xhigh`).
- Razonamiento multimodal imagen-texto-a-texto (pipeline image-text-to-text, vision habilitada en los benchmarks).
- Generacion de codigo y resolucion de problemas matematicos (GSM8K-200 con 199/200 aciertos).
- Tool calling y function calling (9/10 en `tool_code_eval`, 6/6 en strict tools).
- Agentes multi-turno y coding agents (30 turnos evaluados sobre vllm/v1).
- Contexto largo con recuperacion exacta hasta 900K tokens.
- Decodificacion especulativa DFlash2.
- Cache KV en NVFP4 inline (990.272 tokens en 32 GB).
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes de codigo en produccion: el modelo mantiene 412-515 tok/s en decodificacion de coding agents con 8K-100K de contexto en 30 turnos, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE con sesiones largas.
- Razonamiento cientifico de alta precision: con 87,63% en GPQA Diamond (dev) y 86,74% en pooled 4-seed, es adecuado para preguntas de nivel doctorado en fisica, quimica y biologia donde se requiere precision y no solo velocidad.
- Atencion al cliente con contexto largo: la cache KV de 990.272 tokens NVFP4 permite mantener historiales de conversacion de cientos de miles de tokens en una sola RTX 5090, con TTFT p50 de 0,111 s en C=8.
- Analisis de documentos extensos y recuperacion: recuperacion exacta verificada en 32K-254K y hasta 900K tokens, util para RAG sobre contratos, expedientes o bases de codigo completas.
- Automatizacion con tool calling: 9/10 en `tool_code_eval` y 6/6 en strict tools permiten construir agentes que invocan APIs y funciones externas con fiabilidad razonable.
- Evaluacion de instrucciones complejas: 53,17% en IFBench `prompt_loose_accuracy` y 44,33% en `prompt_strict_accuracy`, adecuado para tareas de seguimiento estricto de instrucciones.
- Despliegue en hardware de consumo: al caber en una RTX 5090 de 32 GB con 31,25 GiB de uso estable y 0 OOMs, sirve para prototipado, demos y entornos de investigacion sin infraestructura de datacenter.
- Procesamiento multimodal: el pipeline image-text-to-text con vision habilitada permite tareas de descripcion de imagenes y QA visual combinadas con razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 5090 de 32 GB, Hyperflare, cache KV NVFP4, DFlash2):

| Benchmark | NVIDIA local (NX) | Swift local (SX) | Este checkpoint |
|---|---:|---:|---:|
| GPQA Diamond dev seeds 0/1 (n=396) | 88,13% (349) | 87,12% (345) | 87,63% (347/396) |
| GPQA Diamond confirmation seeds 2/3 (n=396) | - | - | 85,86% (340/396) |
| GPQA Diamond pooled 4-seed (n=792) | - | - | 86,74% (687/792) |
| GPQA mean / median tokens (dev) | 7.835 / 1.514,5 | 4.984 / 1.082,5 | 5.200 / 1.059,5 |
| IFBench `prompt_loose_accuracy` (n=600) | 51,33% (308) | 51,50% (309) | 53,17% (319/600) |
| IFBench `prompt_strict_accuracy` (n=600) | 43,33% (260) | 42,17% (253) | 44,33% (266/600) |
| IFBench mean / median tokens | 10.582 / 3.972,5 | 6.984 / 3.040 | 6.827 / 3.257,5 |
| PPL full-vocab (60 pasajes, 7.680 pos) | 3,0339 (+2,39%) | 2,9630 (ref) | 2,9849 (+0,74%) |
| GSM8K-200 (C=8, xhigh) | - | - | 199/200 (99,5%) en 27,2 s |
| Tool calling y checks de codigo | - | - | 9/10 `tool_code_eval`, 6/6 strict tools, 7/7 smoke |

Throughput y contexto largo:

| Carga | Resultado |
|---|---|
| Prefill en frio (16K / 32K / 131K / 254K) | 32.678 / 33.231 / 31.329 / 28.561 tok/s (0,99 s en 32K, 4,18 s en 131K, 8,90 s en 254K) |
| Decodificacion T=1 (prosa / codigo / razonamiento) | 355 / 510 / 855 tok/s (5,82-6,26 ms/step) |
| Decodificacion T=0 (prosa / codigo / razonamiento) | 374 / 533 / 902 tok/s (5,86-6,27 ms/step) |
| Decodificacion concurrente (C=1/2/4/8) | 335 / 595 / 922 / 1.553 tok/s agregados (TTFT p50 de 0,111 s en C=8) |
| Coding agent (8K / 32K / 100K, 30 turnos) | 515 / 443 / 412 tok/s (449 tok/s pooled) |
| Decodificacion por profundidad (1K-500K) | 294 / 297 / 312 / 305 / 280 / 215 tok/s |
| Recuperacion en contexto largo | 9/9 exacto (32K-254K); exacto en 500K (20,5 s), 750K (35,0 s) y 900K (45,6 s) |
| Memoria GPU y pool KV | 32.002 / 32.607 MiB (31,25 GiB, 0 OOMs), 990.272 tokens KV NVFP4 |

## Requisitos de hardware

- VRAM estimada: 31,25 GiB de uso estable en RTX 5090 de 32 GB (32.002 / 32.607 MiB), con 0 OOMs.
- GPU recomendadas: RTX 5090 (32 GB) como objetivo principal; compatible con arquitecturas Blackwell SM120, SM121 y SM100.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no se ha verificado en GPUs de 24 GB o inferiores.
- Opciones de despliegue: Hyperflare (perfil por defecto, con exportacion Docker y scripts de serving en el repo de GitHub), vLLM/v1 (usado en los benchmarks de coding agent). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill en frio de 28.561-33.231 tok/s; decodificacion single-stream de 355-902 tok/s; concurrente C=8 de 1.553 tok/s agregados con TTFT p50 de 0,111 s.
- Requiere hardware Blackwell para las instrucciones NVFP4/MXFP8; no es portable a generaciones anteriores sin re-cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4-MXFP8 (este) | 35B totales / 3B activos | Hasta 900K verificados; 990.272 tokens KV | GPQA 87,63% (dev); IFBench loose 53,17% | Apache 2.0 | Hugging Face (55 descargas) |
| nvidia/Qwen4-35B-NVFP4 | 35B totales / 3B activos (inferido) | no disponible | GPQA 88,13%; IFBench loose 51,33% | no disponible en la informacion | Hugging Face (modelo base) |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (inferido) | no disponible | GPQA 87,12%; IFBench loose 51,50%; PPL 2,9630 | no disponible en la informacion | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El recuento de parametros (35B totales, 3B activos) procede de la etiqueta del modelo y esta marcado como no verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- La cuantizacion NVFP4/MXFP8 depende de hardware Blackwell (SM100/SM120/SM121); no funciona en GPUs Ampere, Ada o anteriores sin re-cuantizacion.
- El protocolo de reduccion de tokens requiere enviar `reasoning_effort: "xhigh"`; la plantilla de chat de Qwen4 usa `high` por defecto, por lo que sin ese ajuste el comportamiento difiere del evaluado.
- La nota de protocolo de la model card advierte de que el 52,58% de IFBench publicado por NVIDIA usa `prompt_loose_accuracy`, metrica distinta de `prompt_strict_accuracy`; las comparaciones entre ambos numeros no son equivalentes.
- El PPL full-vocab de este checkpoint (2,9849) es un +0,74% peor que la referencia Swift (2,9630), aunque mejor que NVIDIA local (3,0339).
- El modelo tiene solo 55 descargas y 0 likes en el momento de la consulta; es un checkpoint experimental sin validacion comunitaria amplia.
- No hay informacion sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La fusion de dos modelos base (NVIDIA y Swift) puede introducir comportamientos no documentados fuera de los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/mxfp0/Swift-Qwen4-35B-A3B-NVFP4-MXFP8
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio de despliegue y benchmarks: https://github.com/mxfp0/Qwen4-35B-A3B-NVFP4-RTX-5090
