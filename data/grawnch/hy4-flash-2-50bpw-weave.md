# Grawnch/Hy4-Flash-2.50bpw-Weave

## Resumen

Hy4-Flash-2.50bpw-Weave es una cuantización de precisión extrema (clase 2,50 bits por peso) del modelo multimodal tencent/Hy4-flash, publicada por el usuario Grawnch. El modelo base es un MoE multimodal de 283.000 millones de parámetros totales con 156.000 millones de parámetros activos no-Engram, un módulo Engram de 127.000 millones, un borrador especulativo DFly2 de 0,85.000 millones y un codificador visual SigLIP2 ViT. La cuantización WV-v6.6 reduce el backbone a unos 2,50 bpw y el MoE enrutado a 2,425 bpw, empaquetada con el servidor qfn_sm120_unified (v22.6.0) compatible con OpenAI y Open-WebUI.

El paquete está orientado a GPUs Blackwell con SASS nativo sm_120, y su interés principal es la huella de memoria: 53,98 GB en GPU (incluyendo DFly2 y ViT) más 64,68 GB de sidecars Engram en host-mmap, para un total de 118,66 GB en disco. Esto permite ejecutar un modelo de 283B en una sola GPU de 96 GB y, con offload, en consumer de 32 GB como la RTX 5090. Incluye decodificación especulativa calibrada con paridad greedy exacta 96/96 y validación de esquemas JSON con FSM en GPU.

La relevancia actual reside en que demuestra que la cuantización agresiva con runtime especializado puede hacer viable la inferencia de MoE multimodales masivos en hardware de gama alta no empresarial, con métricas de calidad medidas frente al BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone transformer + modulo Engram + borrador especulativo DFly2 + ViT SigLIP2) |
| Parametros totales | 283B (156B no-Engram + 127B Engram + 0,85B DFly2 + ViT SigLIP2) |
| Parametros activos | 156B no-Engram (MoE enrutado, cuantizado a 2,425 bpw) |
| Longitud de contexto | 8.192 tokens (configurado en ejemplo; soporta hasta 32.768 en prefill medido) |
| Tipos de cuantizacion | WV-v6.6: 2,50 bpw backbone / 2,425 bpw MoE enrutado |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" con nombre tencent-hy-license) |
| Formato de pesos | Runtime propietario Weave (wv_runtime v1.5.24), no safetensors/GGUF estándar |
| Tamano del repo | 118,7 GB |
| Hardware objetivo | Blackwell sm_120 (SASS-only), sm_70 y sm_75..sm_120a en runtime universal |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un MoE multimodal que combina un backbone transformer con un módulo Engram de 127B, un borrador especulativo DFly2 de 0,85B y un codificador visual SigLIP2 ViT. La cuantización WV-v6.6 aplica 2,50 bits por peso al backbone y 2,425 bpw a los expertos enrutados, manteniendo el borrador DFly2 y el ViT en el paquete GPU. El runtime Weave (wv_runtime v1.5.24) es un wheel universal con binario nativo wv-serve sin dependencia de Python para servir el modelo, con soporte para Linux y Windows y kernels sm_70 más sm_75..sm_120a.

Innovaciones técnicas destacables: decodificación especulativa DFly2 que comparte la caché KV MLA dispersa del modelo objetivo (0,00 GB de KV adicional para el borrador) con paridad greedy exacta 96/96 y muestreo estocástico sin pérdida (0,0-KLD, con tau medio de 2,714 a 512 tokens y 5,222 a 21,6K); prefill con Tensor Core MLA en v22.6.0; optimizaciones de streaming SSE; y validación de esquemas JSON mediante FSM en GPU. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multimodal (image-text-to-text) con entrada de imágenes vía SigLIP2 ViT.
- Razonamiento de múltiples pasos con decodificación especulativa calibrada.
- Generación de código, matemáticas y JSON estructurado, con validación de esquemas mediante FSM en GPU (4/4 casos válidos medidos: financial_summary, k8s_autoscale, compiler_diag, db_migration).
- Recuperación exacta de agujas en contexto largo: 3/3 (100%) en prueba multi-needle de 21.606 tokens.
- Decodificación por lotes (B=1 hasta B=32) con throughput escalable.
- Soporte de servidor compatible con OpenAI y Open-WebUI mediante qfn_sm120_unified v22.6.0.
- Capacidad de offload de memoria: sidecars Engram en host-mmap sin consumo de VRAM.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos) gracias a su ventana de contexto de 8.192 tokens configurable hasta 32.768 y al codificador SigLIP2 ViT, con throughput de prefill de 2.064 tok/s a 8K tokens.
- Generación de código en producción con salida JSON garantizada: la validación FSM en GPU asegura esquemas válidos (100% en las 4 pruebas medidas), adecuado para integración en pipelines de CI/CD que requieran respuestas estructuradas.
- Análisis de documentos largos con recuperación exacta: la prueba multi-needle de 21.606 tokens con 3/3 de recall demuestra capacidad para tareas de extracción de información en contextos extensos, útil en revisión legal o auditoría.
- Asistentes de razonamiento matemático: el modo de decodificación especulativa alcanza 82,36 tok/s en matemáticas a B=1, lo que lo hace viable para tutoría interactiva o resolución de problemas paso a paso.
- Despliegue en hardware consumer de gama alta: con offload de Engram en host-mmap, el modelo cabe en una RTX 5090 de 32 GB, permitiendo prototipado y desarrollo local de aplicaciones multimodales sin infraestructura de centro de datos.
- Servicio de inferencia por lotes en una sola GPU de 96 GB: throughput de decodificación de 246,92 tok/s a B=32 en RTX PRO 6000 permite servir múltiples usuarios concurrentes con un solo nodo.
- Automatización de agentes con tool calling: el servidor compatible con OpenAI facilita la integración en frameworks de agentes, con decodificación especulativa que acelera las respuestas en código (59,12 tok/s) y JSON (77,81 tok/s).

## Benchmarks y rendimiento

Calidad frente a BF16 de referencia (Gate 1, medido directamente):

| Split | Tokens | BF16 PPL | WV-v6.6 PPL (Delta) | KLD | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| Blind-Val 2K Overall | 16.376 | 13,3976 | 10,3273 (-3,0702) | 0,40875 | 84,593% | 95,976% |
| 2K WikiText-2 Prose | 4.094 | 29,2078 | 19,4025 (-9,8053) | 0,47994 | 81,143% | 95,896% |
| 2K Held-Out Code | 4.094 | 42,3502 | 29,4143 (-12,9359) | 0,87631 | 74,963% | 90,303% |
| 2K Self-Gen Math/Code | 8.188 | 5,1036 | 4,4644 (-0,6391) | 0,13938 | 91,133% | 98,852% |
| Blind-Val 8K Overall | 16.382 | 34,8908 | 22,2144 (-12,6764) | 0,724 | 75,058% | 93,505% |

Throughput medido en RTX PRO 6000 (96 GB, sm_120a, v1.5.2):

| Métrica | Contexto / Batch | Medido |
|---|---|---|
| Greedy parity (DFly2 + SAM) | B=1 | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decode plano M=1 | B=1 | 50,05 tok/s |
| Decode especulativo | B=1 | code 59,12; math 82,36; json 77,81; prose 57,29 tok/s |
| Decode por lotes | B=4 / 8 / 16 (2K ctx) | 121,7 / 168,7 / 224,5 tok/s |
| Prefill S=512 | 512 tokens | 1.943,8 tok/s (263,41 ms) |
| Prefill S=2048 | 2.048 tokens | 2.388,1 tok/s (857,58 ms) |
| Prefill S=8192 | 8.192 tokens | 2.064,0 tok/s (3.969,00 ms) |
| Prefill S=32768 | 32.768 tokens | 1.665,9 tok/s (19.670,32 ms) |

Verificación adicional (Gate 2): multi-needle de 21.606 tokens con 3/3 (100%) de recall exacto; paridad greedy especulativa vs M=1 de 96/96 (100%); validez JSON Schema FSM de 4/4 (100%); decodificación especulativa a 512 tokens con B=1/4/8/16/32: 40,51 / 126,6 / 174,57 / 211,17 / 246,92 tok/s (tau medio 2,714, VRAM pico 60,871 GiB).

## Requisitos de hardware

- VRAM estimada para inferencia: 53,98 GB en GPU (50,27 GiB, incluye DFly2 y ViT) más 64,68 GB de sidecars Engram en host-mmap (0,00 GiB de VRAM).
- GPU recomendadas: RTX PRO 6000 (96 GB, sm_120a) para ejecución completa en una sola GPU; RTX 5090 (32 GB) con offload de Engram en host-mmap.
- Hardware objetivo: Blackwell sm_120 (SASS-only); el runtime universal soporta sm_70 y sm_75..sm_120a.
- Cabe en consumer GPU: sí, en RTX 5090 de 32 GB con offload de cold/Engram (presupuesto VRAM configurable con --vram-budget-gb).
- Opciones de despliegue: runtime Weave (wv_runtime v1.5.24) con binario nativo wv-serve; servidor qfn_sm120_unified v22.6.0 compatible con OpenAI y Open-WebUI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: prefill de 263,41 ms a 512 tokens y 3.969 ms a 8K tokens; decode de 50,05 tok/s (M=1) hasta 246,92 tok/s (B=32) en RTX PRO 6000.
- Requisito de disco: 118,66 GB totales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-2.50bpw-Weave | 283B totales / 156B activos no-Engram | 8.192 (hasta 32.768 en prefill) | tencent-hy-license | Runtime Weave propietario | Hugging Face (145 descargas) |
| tencent/Hy4-flash (BF16) | 283B totales / 156B activos no-Engram | no disponible | tencent-hy-license | BF16 (referencia) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada; la única referencia directa es el modelo base BF16 tencent/Hy4-flash, frente al cual la cuantización WV-v6.6 reporta PPL inferior en todos los splits medidos (por ejemplo, 22,2144 vs 34,8908 en 8K WikiText-2).

## Limitaciones y advertencias

- Licencia tencent-hy-license: restricciones de uso comercial no detalladas en la información proporcionada; es necesario revisar el archivo LICENSE antes de usar en producción.
- Hardware restringido: el paquete está compilado para Blackwell sm_120 (SASS-only); no funciona en GPUs anteriores sin el runtime universal, y el rendimiento medido solo aplica a RTX PRO 6000.
- Runtime propietario: requiere el wheel wv_runtime y el servidor qfn_sm120_unified; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Riesgo de alucinación: no se han publicado evaluaciones de sesgo ni de alucinación en la información disponible; la cuantización a 2,50 bpw introduce degradación medible (KLD de 0,40875 en 2K y 0,724 en 8K frente a BF16).
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Dependencia de offload: en GPUs de 32 GB, los sidecars Engram (64,68 GB) residen en host-mmap, lo que introduce latencia dependiente del ancho de banda de memoria del host.
- Modelo base de terceros: la calidad final depende de tencent/Hy4-flash; los datos de entrenamiento y posibles sesgos del modelo base no están documentados en la información proporcionada.
- Repositorio con pocas descargas (145) y un solo like: madurez de la comunidad limitada; conviene validar en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-2.50bpw-Weave
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Runtime universal (binarios): https://huggingface.co/Grawnch/wv-runtime-binaries
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
