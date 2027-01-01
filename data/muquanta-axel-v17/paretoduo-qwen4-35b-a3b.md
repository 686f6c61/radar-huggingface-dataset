# muquanta-axel-v17/ParetoDuo-Qwen4-35B-A3B

## Resumen

ParetoDuo-Qwen4-35B-A3B es una cuantización mixta de precisión del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) publicada por el usuario de Hugging Face muquanta-axel-v17. El objetivo es reducir drásticamente la VRAM necesaria para ejecutar el modelo: pasa de unos 67,3 GiB en BF16 eager (A100 80 GB) a 20,3 GiB de VRAM de driver CUDA en una GPU L4 de 24 GB, una reducción aproximada del 70 %.

Se distribuye con dos perfiles: el perfil A (validado, prioridad de calidad, 19,6 GiB en disco) cuantiza todos los expertos MoE enrutados a 4 bits y el resto a 8 o 16 bits; el perfil B (experimental, 13,8 GiB en disco) asigna 2, 3 o 4 bits a los expertos y hace offload automático de `embed_tokens` a CPU en tarjetas de 16 GB. La tabla de n-gramas PLE de 21,0 GB en FP8 se mantiene fuera de la VRAM y se sirve desde RAM anfitriona (19,1 GiB) o mmap en SSD.

Incluye un runtime independiente en Python/PyTorch/Triton (v2.3.2) orientado a accesibilidad de VRAM e inspeccionabilidad, no a máximo throughput. En L4 sostiene unos 7,0 tok/s en `transformers.generate()` de flujo único, frente a 63-69 tok/s de la alternativa EXL3 con motor C++/CUDA compilado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), cuantización mixta de precisión |
| Parámetros totales | 35B (según nombres del modelo base; desglose no disponible) |
| Parámetros activos | 3B (según nombre A3B del modelo base; no detallado) |
| Longitud de contexto | Hasta 128K en el modelo base; en 24 GB con perfil A pasa NIAH de 4K y generaciones de 8K, pero falla por OOM en 16K-128K por prefill sin trocear |
| Tipos de cuantización | Perfil A: expertos MoE enrutados 4 bits, resto 8/16 bits (bfloat16); Perfil B: expertos de 2/3/4 bits, resto 8/16 bits; tabla PLE externa en FP8 (21,0 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible explícitamente; checkpoints en PyTorch (perfil A 19,6 GiB en disco, perfil B 13,8 GiB); repo total 31,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros con 3.000 millones activos y prefijo en el nombre que indica un perfil aproximado de activación. ParetoDuo no entrena el modelo: aplica cuantización mixta post-entrenamiento con distintos niveles por componente. Los expertos MoE enrutados reciben compresión agresiva (4 bits en perfil A; 2-4 bits en perfil B), mientras que el resto de pesos permanece en 8 o 16 bits para preservar calidad. El mecanismo PLE (tabla de n-gramas precalculada) se almacena de forma separada en FP8 (21,0 GB) y se sirve desde RAM del sistema o SSD vía mmap, evitando ocupar VRAM.

El runtime que acompaña a los checkpoints es un proyecto autónomo en Python/PyTorch/Triton versión 2.3.2. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; estas características corresponden al modelo base Qwen4-35B-A3B y no se detallan en la model card. La decodificación no emplea técnicas de decodificación especulativa según lo descrito; el enfoque es explícitamente la reducción de VRAM, no el throughput máximo.

## Capacidades

- Generación de texto en modo texto-solo.
- Razonamiento y matemáticas: MATH Level 4-5 con 90,00 % en perfil A (45/50).
- Generación de código: EvalPlus HumanEval+ 89,63 % (147/164) en perfil A.
- Seguimiento de instrucciones: IFEval estratificado 64 % estricto en perfil A.
- Ventana de contexto: NIAH a 4K con 87,50 % (35/40) en perfil A.
- Modo de esfuerzo de razonamiento configurable (effort=high, low, off) en las evaluaciones publicadas.
- Razonamiento en múltiples pasos y encadenamiento de instrucciones con etiquetas think en la salida (extracción post-etiqueta para respuestas finales).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agentes: no disponibles explícitamente.
- Multilingüismo: no disponible; el modelo solo se documenta como text-generation en inglés en las métricas.

## Casos de uso

- Inferencia local en GPU de 24 GB: ejecutar un modelo MoE de 35B en RTX 3090, RTX 4090 o L4 con 20,3 GiB de VRAM es el escenario principal del perfil A; adecuado para prototipos y desarrollo en hardware asequible.
- Investigación sobre cuantización: el runtime en Python/PyTorch/Triton y los checkpoints inspeccionables permiten analizar el impacto de distintos niveles de bits por componente (4 bits frente a 2-4 bits) sobre la perplejidad y las tareas.
- Evaluación de robustez de cuantización: permite comparar perfil A y perfil B en tareas de código, matemáticas e instrucciones para medir la degradación (perplejidad 3,965 frente a 4,134, +1,7 % y +6,0 % respecto a BF16 3,900).
- Generación de código asistida en local: con EvalPlus HumanEval+ 89,63 % y soporte de contexto de 4K-8K en L4, es viable para autocompletado o revisión de fragmentos de código en entornos con VRAM limitada.
- Razonamiento matemático en entornos educativos o de análisis: 90 % en MATH Level 4-5 permite resolver problemas de nivel avanzado en local sin cloud.
- Procesamiento por lotes en tarjeta T4 de 16 GB: el perfil B (13,1 GiB de VRAM PyTorch con offload de `embed_tokens` a CPU, requiere 51 GiB de RAM anfitriona) permite servir el modelo en cloud de bajo coste, aunque la calidad de tareas está pendiente de validar.
- Despliegue con contexto corto en producción: para consultas con prompts acotados (hasta 4K tokens verificados), el perfil A ofrece una alternativa sin dependencia de llama.cpp o engines propietarios.

## Benchmarks y rendimiento

Evaluación con semilla única (seed=20261229, Python 3.13, torch 2.14.1+cu130) usando tokenizador Qwen4 (commit c93e56b88723044caa5fb44d752795e41f7a0cc8) y extracción de respuesta final tras la posición 248069 (etiqueta think). Comparación entre BF16 en A100 80 GB, ParetoDuo perfil A y Mia-AiLab EXL3-v3-24GB, ambos en L4 con 22,03 GiB usables.

| Benchmark / métrica | Qwen4-35B-A3B BF16 (A100 80 GB) | ParetoDuo perfil A (L4 24 GB) | EXL3-v3-24GB (L4 24 GB) |
|---|---:|---:|---:|
| VRAM tras carga (driver CUDA) | 67,3 GiB (+38,2 GiB PLE en host) | 20,3 GiB (+19,1 GiB PLE en host/mmap) | 20,9 GiB (+host mmap Engram) |
| Divergencia KL top-64 + cola (500 seq, 158.526 tok) ↓ | 0 (referencia) | 0,0572 nats | 0,0440 nats |
| Acuerdo top-1 logit (158.526 tok) ↑ | referencia | 92,77 % (147.075) | 93,68 % (148.513) |
| EvalPlus HumanEval+ (164, effort=high) ↑ | 149/164 (90,85 %) | 147/164 (89,63 %) | 149/164 (90,85 %) |
| MATH Level 4-5 (50, effort=high, greedy) ↑ | 47/50 (94,00 %) | 45/50 (90,00 %) | 47/50 (94,00 %) |
| IFEval estratificado (100, effort=low, strict) ↑ | 71/100 (71,00 %) | 64/100 (64,00 %) | 74/100 (74,00 %) |
| NIAH @ 4K (40, effort=off, greedy) ↑ | 38/40 (95,00 %) | 35/40 (87,50 %) | 36/40 (90,00 %) |
| NIAH @ 16K-32K (80, capacidad operativa) | 80/80 (100 %) | OOM (80/80, prefill sin trocear) | 80/80 (100 %) |
| NIAH @ 128K (40, capacidad operativa) | OOM (40/40, prefill sin trocear) | OOM (40/40, prefill sin trocear) | 40/40 (100 %) |
| Agregado conjunto secundario (354 ítems sin 16K-128K NIAH) | 305/354 (86,15 %) | 291/354 (82,20 %) | 306/354 (86,44 %) |

Rendimiento: perfil A alcanza ~7,0 tok/s en `transformers.generate()` de flujo único en L4; EXL3 con ExLlamaV3 1.7.5 alcanza 63-69 tok/s en el mismo hardware. Perplejidad sobre 8.176 tokens en A100: BF16 3,900; perfil A 3,965 (+1,7 %); perfil B 4,134 (+6,0 %). Las tasas de perfil B no están disponibles (evaluación de tareas pendiente).

## Requisitos de hardware

- VRAM inferencia: perfil A 20,3 GiB de VRAM de driver CUDA (20,0 GiB pico PyTorch en L4); perfil B 14,2 GiB pico PyTorch en GPU de 24 GB y 13,1 GiB en T4 16 GB con offload de `embed_tokens` a CPU.
- RAM anfitriona adicional: 19,1 GiB para PLE en modo full_ram_fp8; 51 GiB en configuración T4 16 GB; modo `ple_mode="auto"` usa mmap en SSD.
- GPU recomendadas: NGC L4 24 GB y RTX 3090/4090 24 GB (perfil A); T4 16 GB high-RAM (perfil B); A100 80 GB como referencia BF16 (67,3 GiB).
- Cabida en consumer GPU: sí, en RTX 3090 y RTX 4090 (24 GB) con perfil A; en T4 16 GB con perfil B (experimental).
- Opciones de despliegue: runtime propio Python/PyTorch/Triton v2.3.2; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~7,0 tok/s en L4 con perfil A; 63-69 tok/s con EXL3/ExLlamaV3 en el mismo hardware. No hay datos de inter-token latency.
- Limitación de contexto en hardware: OOM en prompts de 16K-128K en L4 por prefill no troceado de `transformers`; NIAH 4K y generaciones 8K operativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (L4 24 GB) | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ParetoDuo-Qwen4-35B-A3B (perfil A) | 35B totales / 3B activos | 4K-8K operativo en L4; hasta 128K no verificado por OOM | HumanEval+ 89,63 %; MATH L4-5 90 %; IFEval 64 %; agregado 82,20 % | 20,3 GiB driver + 19,1 GiB host | Apache-2.0 | Hugging Face, runtime Python/Triton |
| Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB | 35B totales / 3B activos | 128K verificado (NIAH 40/40) | HumanEval+ 90,85 %; MATH L4-5 94 %; IFEval 74 %; agregado 86,44 %; 63-69 tok/s | 20,9 GiB + host mmap | no disponible en la información | Hugging Face, ExLlamaV3 1.7.5 |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 16K-32K verificado; 128K OOM en A100 por prefill | HumanEval+ 90,85 %; MATH L4-5 94 %; IFEval 71 %; agregado 86,15 % | 67,3 GiB en A100 80 GB | Apache-2.0 (modelo base) | Hugging Face |

ParetoDuo perfil A ocupa menos VRAM de driver que EXL3 (20,3 frente a 20,9 GiB) pero rinde por debajo en todas las tareas y en throughput (7 frente a 63-69 tok/s), y no soporta 128K en L4. Sus ventajas son un runtime Python/PyTorch/Triton inspeccionable y un perfil B experimental de 13,8 GiB para tarjetas de 16 GB.

## Limitaciones y advertencias

- El perfil B está en estado experimental: su evaluación de tareas está pendiente y la perplejidad empeora un 6,0 % frente a BF16.
- El perfil A degrada la calidad frente al BF16: HumanEval+ cae 1,2 puntos, MATH L4-5 cae 4 puntos, IFEval cae 7 puntos y NIAH 4K cae 7,5 puntos.
- La divergencia KL top-64 + cola de 0,0572 nats y el acuerdo top-1 de 92,77 % implican que un 7,23 % de tokens divergen del modelo de referencia.
- El contexto efectivo en 24 GB está limitado a 4K de entrada y 8K de generación en L4; los prompts de 16K-128K fallan por OOM por prefill sin trocear.
- Requiere 19,1 GiB de RAM anfitriona para el PLE (51 GiB en T4 16 GB), lo que descarta configuraciones con poca memoria del sistema.
- Throughput muy bajo (~7 tok/s en L4) para uso interactivo o servidores de alta concurrencia.
- Sesgos conocidos: no disponibles en la información; hereda los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; las evaluaciones publicadas son en inglés.
- Licencia Apache-2.0 permite uso comercial, pero el runtime y el perfil B no tienen garantía de在生产; el proyecto no está afiliado a Qwen ni Alibaba Cloud.
- Riesgo de alucinación: no cuantificado en la model card; la degradación de IFEval y MATH sugiere mayor probabilidad de errores de seguimiento de instrucciones.
- No se especifica soporte de tool calling ni de agentes; validar antes de integrar en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa EXL3: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB
- Commit del tokenizador Qwen4: c93e56b88723044caa5fb44d752795e41f7a0cc8 (repositorio Qwen, sin URL directa en la información)
- Repositorio del runtime, papers y demos: no disponible en la información
