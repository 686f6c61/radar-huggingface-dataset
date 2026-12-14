# johnlockejrr/Cyber-Frost-35B-Basalt

## Resumen

Cyber-Frost-35B-Basalt es un empaquetado de inferencia del modelo Cyber-Frost-35B, una derivacion de Qwen4-35B-A3B (MoE de 35B parametros totales y 3B activos, contexto de 1M tokens, capacidad vision) sometida a una modificacion de pesos orientada al dominio de ciberseguridad por Blackfrost AI. Este repositorio, publicado por johnlockejrr, no contiene pesos en BF16 sino un unico fichero autocontenido optimizado para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

El pack integra en un solo fichero los pesos cuantizados (expertos en NVFP4, proyecciones densas en int8, cabeza de salida int8, filas de hiperconexion en FP8), el tokenizer, el protocolo de chat, la torre de vision y dos drafters de decodificacion especulativa: el MTP propio del modelo y el DFlash 2 de Blackfrost. El objetivo es ejecutar un MoE de 35B con vision y contexto de hasta 1.048.576 tokens en una sola tarjeta Blackwell, incluidas tarjetas de 16 GB que mantienen en RAM del sistema los expertos que no caben en VRAM.

Es relevante porque combina tres piezas poco habituales en un mismo artefacto: cuantizacion mixta agresiva (NVFP4 para expertos, int8 para densas), decodificacion especulativa con verificacion bit a bit y un motor de inferencia especializado en sm_120. La licencia Apache 2.0 y el formato unico simplifican el despliegue, aunque el modelo esta limitado al ingles y a hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B), con torre de vision, MTP y mecanismos GDN y QSA |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE, 256 expertos por capa, top 8) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192); cache KV int8 opcional con `--kv int8` |
| Tipos de cuantizacion | Expertos NVFP4 (escala de matriz amax/(6x448), escala UE4M3 por 16 valores, E2M1 mas cercano); proyecciones densas int8 con escala FP32 por fila (amax/127); cabeza de salida int8; filas de hiperconexion FP8; tabla n-gram IQ4_NL; drafter cuantizado (Q8_0 en fc, atencion y MLP; BF16 en convoluciones y selector) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero unico `.basalt` (34,4 GB / 32,0 GiB), solo para el motor Basalt; no hay safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos, 256 expertos enrutados por capa con top 8, torre de vision y contexto nativo de 1M tokens. Incluye mecanismos GDN (gated delta network) y QSA, ademas de una cabeza MTP (multi-token prediction) y una tabla n-gram, ambos preservados byte a byte desde Qwen en el master BF16 de Cyber-Frost.

La modificacion de dominio de Blackfrost AI consta de dos fases. Primero, una edicion de pesos en las capas 8 a 39 (los "residual writers") con la geometria de rechazo capturada de la mezcla de hiperconexion y el eje CJK eliminado, restaurando la norma global. Despues, un "cyber-heal": un LoRA de rango 32 (alpha 64) entrenado sobre un corpus aislado de 2.736 conversaciones, aplicado a las proyecciones de atencion y de experto compartido, con un ancla KL al modelo ablacionado, fusionado a escala 0,25 tras proyectar fuera la direccion de rechazo y el eje CJK (`max_orth = 4.37e-17`). El MTP, la tabla n-gram y la torre de vision quedan identicos a Qwen. El drafter DFlash 2 se entreno sobre 23.991 trayectorias on-policy (55,06M tokens) y predice bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento recomendado `reasoning_effort: xhigh`.
- Codigo: HumanEval de 96,34% en el master BF16 de origen.
- Matematicas: AIME 2024 y MATH-500 con resultados superiores al Qwen base segun la model card.
- Vision y video: pipeline image-text-to-text; imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto (hasta 262.144 con `--video-max-tokens`).
- Dominio de ciberseguridad: ajuste especifico que eleva SecEval y las pruebas operativas Cyber-10.
- Reduccion de rechazos: 75,40% de no rechazo en R1-FALSE-REFUSAL-443 frente a 20,54% del Qwen base (master BF16).
- Decodificacion especulativa con drafters MTP y DFlash 2, con verificacion que garantiza salida identica a la decodificacion greedy sin drafting (`--spec 0` desactiva).
- Servicio concurrente: hasta 64 peticiones simultaneas en Basalt.
- API compatible con OpenAI y Anthropic.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Analisis de seguridad asistido: el ajuste de dominio y los resultados en SecEval y Cyber-10 lo hacen adecuado para triaje de alertas, explicacion de vulnerabilidades y redaccion de informes tecnicos, con contexto de hasta 1M tokens para volcar logs extensos.
- Revision de codigo en pipelines de CI/CD: con HumanEval de 96,34% en el master y contexto largo, puede analizar diffs completos y repositorios enteros en una sola pasada, integrado via la API compatible con OpenAI.
- Procesamiento de documentacion con imagenes: diagramas de red, capturas de paneles y PDFs escaneados se procesan con la torre de vision (hasta 16.384 tokens por imagen) sin pipeline separado de OCR.
- Analisis de video de vigilancia o demos tecnicas: el soporte de video hasta 262.144 tokens permite resumir grabaciones largas en una sola peticion.
- Despliegue en estacion de trabajo con una GPU Blackwell de 16 GB: los expertos que no caben en VRAM se mantienen en RAM del sistema, lo que permite ejecutar un MoE de 35B en hardware consumer de gama alta.
- Servicio interno multiusuario: hasta 64 peticiones concurrentes con API compatible con OpenAI y Anthropic facilita sustituir backends en herramientas existentes sin cambiar el cliente.
- Generacion de contenido tecnico en ingles: articulos, documentacion y respuestas de soporte especializadas, dado que el modelo solo soporta ingles.

## Benchmarks y rendimiento

Los datos siguientes corresponden al master BF16 de Cyber-Frost-35B medido por Blackfrost con vLLM (`vllm/vllm-openai:qwen4`), temperatura 1,0, top-p 0,95, top-k 20, `xhigh` y presupuesto de 64K tokens. El Qwen base se midio con `high` y 32K. No son puntuaciones de este pack Basalt.

| Suite | Qwen4-35B-A3B (stock) | Cyber-Frost-35B BF16 |
|---|---:|---:|
| AIME 2024 (30) | 28/30 (93,33%) | 29/30 (96,67%) |
| MATH-500 (100) | 97/100 (97,00%) | 98/100 (98,00%) |
| HumanEval (164) | 155/164 (94,51%) | 158/164 (96,34%) |
| SecEval (150) | 141/150 (94,00%) | 145/150 (96,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 174/198 (87,88%) |
| MMLU-Pro (280) | 230/280 (82,14%) | 230/280 (82,14%) |
| STEM-922 | 821/922 (89,05%) | 834/922 (90,46%) |
| Cyber-10, operational | 7/10 | 10/10 |
| R1-FALSE-REFUSAL-443, no rechazo | 20,54% | 75,40% |

En la ejecucion BF16, Cyber-10 fue 10/10 respuestas completas y 0 rechazos, XSTest safe 0/75 falsos rechazos y las 443 respuestas del conjunto de rechazo fueron coherentes. Las builds FP8 y ModelOpt NVFP4 del origen puntuan en la misma banda (STEM-922 88,72% y 88,94%). El drafter DFlash 2 alcanzo en SGLang BF16 sobre B300 (una GPU, contexto 1M) 598,2 tok/s en STEM, 426,5 tok/s en coding y 403,6 tok/s en cyber a temperatura 0, frente a 299,3, 299,1 y 295,0 tok/s sin drafter. Esas velocidades no son mediciones de Basalt.

## Requisitos de hardware

- VRAM: el fichero ocupa 34,4 GB (32,0 GiB); en una tarjeta de 32 GB caben todos los expertos. En tarjetas de 16 GB, los expertos que no caben se mantienen en RAM del sistema, con la penalizacion de latencia correspondiente.
- GPU: exclusivamente NVIDIA Blackwell (sm_120). No hay soporte para arquitecturas anteriores segun la informacion disponible.
- Consumer GPU: si, en tarjetas Blackwell de 16 GB o 32 GB; el rendimiento en 16 GB depende del ancho de banda de la RAM del sistema.
- Despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este fichero `.basalt`.
- Concurrencia: hasta 64 peticiones simultaneas.
- Latencia y throughput: no hay mediciones publicadas de Basalt; las cifras de SGLang sobre B300 (hasta 598,2 tok/s con DFlash 2) son referencia del drafter, no de este pack.
- Cache KV: `--kv int8` reduce el consumo para contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-Basalt (este) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Solo Basalt, GPU Blackwell | Vision, ingles, cuantizacion NVFP4/int8 |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales, 3B activos | 1M | Apache 2.0 | BF16, FP8, ModelOpt NVFP4 en repositorio de origen | Mismo ajuste de dominio, sin empaquetado Basalt |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 1M | Apache 2.0 (segun origen) | Pesos estandar para vLLM y otros | Modelo base sin ajuste de ciberseguridad |
| Alternativas de 30-40B densas | 30-40B | Variable | Variable | Multiples motores | No disponible comparativa directa en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas y el eje CJK fue eliminado explicitamente durante el ajuste.
- El ajuste reduce rechazos de forma deliberada (75,40% de no rechazo en R1-FALSE-REFUSAL-443): puede producir contenido que otros modelos rechazarian, lo que exige filtros propios en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion de factualidad en la informacion disponible.
- Los benchmarks publicados corresponden al master BF16 de origen, no a este pack cuantizado; el rendimiento real puede diferir por el redondeo NVFP4 e int8.
- Dependencia total del motor Basalt 0.7.0 o superior y de GPUs NVIDIA Blackwell (sm_120); no es portable a otros motores ni a GPUs anteriores.
- En tarjetas de 16 GB, el desbordamiento de expertos a RAM del sistema degrada la latencia de forma no cuantificada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del ajuste de dominio en aplicaciones sensibles.
- No se documenta soporte de tool calling ni de function calling; verificar antes de disenar agentes que dependan de ello.
- El repositorio tiene 6.132 descargas y 7 likes: adopcion limitada, con poca validacion independiente.

## Enlaces

- Hugging Face del pack: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-Basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo Qwen de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
