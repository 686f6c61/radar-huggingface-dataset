# geudrik/Qwen3.8-27B-EXL3-2.50bpw-fp8head

## Resumen

`Qwen3.8-27B-EXL3-2.50bpw-fp8head` es una cuantización de 2,5 bits por peso (bpw) del modelo `Qwen/Qwen3.8-27B`, publicada por el usuario geudrik en Hugging Face. El objetivo es claro: comprimir un modelo de 27 000 millones de parámetros hasta poco más de 9 GiB en VRAM para que pueda servirse en GPUs de 16 GiB con vLLM, manteniendo una fidelidad de distribución (KL) notablemente superior a la de otras cuantizaciones de la misma tasa. El checkpoint es una conversión EXL3 (dense) con tronco de 2,50 bpw, cabeza de salida en FP8 (`float8_e4m3fn`) y embeddings en 4 bits simétricos con grupo de 64 (`q4_g64_sym`).

La relevancia técnica no está en el modelo base, sino en el proceso de cuantización: el autor documenta una comparativa de 60 433 tokens en seis estratos (código, matemáticas, hechos raros en CJK, contexto largo hasta 128k, multimodal y tokens de control) frente al profesor BF16, con un KL medio de 0,20775, un 35,6 % inferior al de `NariQ 2.5bpw` (0,32254) y un 31,9 % inferior al de `SCP_2.20bpw` (0,30500). El checkpoint incluye soporte de decodificación especulativa mediante MTP (multi-token prediction) y está afinado para GPUs Blackwell (SM120).

El dato de parámetros en safetensors (6 095 116 160) no coincide con los 27 000 millones del nombre del modelo; es coherente con un checkpoint cuantizado a ~2,5 bpw sobre el tronco, donde el recuento de tensores empaquetados no refleja el número de parámetros lógicos del modelo base. Conviene tratar esa cifra como el tamaño físico del checkpoint, no como el número de parámetros del modelo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 48 bloques recurrentes Gated DeltaNet + 16 bloques de atención completa (transformer híbrido con estado recurrente) |
| Parametros totales | 27 000 millones (modelo base); 6 095 116 160 en safetensors del checkpoint cuantizado |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | hasta 128k tokens (evaluado en el estrato `s3_long_ctx`) |
| Tipos de cuantizacion | EXL3 dense 2,50 bpw (tronco, `mul1`, `min_k = 2.0`), cabeza `lm_head` en FP8 `float8_e4m3fn`, embeddings `q4_g64_sym`; existe companion a 3,00 bpw |
| Idiomas soportados | no disponible (la model card menciona datos multilingües y CJK en calibración, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.8-27B` emplea una arquitectura híbrida que intercala 48 bloques Gated DeltaNet (recurrentes con estado) con 16 bloques de atención completa. Esta mezcla es la que hace especialmente delicada la cuantización: los estados recurrentes de Gated DeltaNet no alcanzan su covarianza de régimen estacionario en ventanas cortas, de modo que las Hessianas de activación capturadas en rodajas de 2048 tokens no representan el comportamiento real en contexto largo. El autor lo aborda calibrando con 720 896 tokens limpios (288 secuencias de 2048 tokens de código, matemáticas, uso de herramientas y multilingüe, más 8 secuencias de 16 384 tokens) y usando `exllamav3` v1.6.8 con `--scaled_hessian` y LDLQ secuencial en línea de una cara.

La conversión parte de pesos BF16 prístinos con los parámetros de decaimiento `A_log` preservados en FP32 (los 48 tensores verificados como `torch.float32`), en lugar de recuantizar desde un checkpoint ya comprimido, lo que evita acumular ruido de redondeo. El autor compara además su enfoque con las dos variantes de YAQA de `exllamav3` (diagonal de una cara y Kronecker de dos caras `ldlq_2hess`), y concluye que el LDLQ en línea supera a ambas: a 2,50 bpw la diferencia es de 0,04655 nats (0,20775 frente a 0,25430). El checkpoint incorpora MTP para decodificación especulativa, con `MTP=k3` en las pruebas de servicio.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y matemáticas: el estrato `s1_math_physics` forma parte de la suite de evaluación del autor.
- Generación de código y uso de herramientas: estrato `s0_code_tools` evaluado explícitamente.
- Contexto largo: evaluado hasta 128k tokens con medición de deriva del estado recurrente Gated DeltaNet.
- Capacidades multimodales: el estrato `s4_multimodal` aparece en la suite de evaluación, lo que sugiere que el modelo base es multimodal, aunque la model card no detalla modalidades soportadas.
- Decodificación especulativa con MTP (multi-token prediction), con configuración `MTP=k3` validada en vLLM.
- Multilingüe: la calibración incluye secuencias multilingües y un estrato de hechos raros en CJK, pero no se publica lista de idiomas.
- Tool calling / function calling: no confirmado explícitamente en la información proporcionada; la etiqueta `s0_code_tools` sugiere soporte, pero no se detalla.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de alto rendimiento en GPUs de 16 GiB: el checkpoint ocupa 9,37 GiB de pesos de lenguaje y MTP en VRAM (9,58 GiB en disco), dejando margen para caché KV y servir 26 788 tokens de contexto a 109,67 tok/s con MTP=k3. Adecuado para despliegues en RTX 4090, RTX 5080 o similares con 16 GiB.
- Atención al cliente multi-turno: la ventana de 128k tokens permite mantener historiales largos de conversación y documentación de producto en el mismo contexto sin truncar.
- Generación de código en pipelines: el estrato `s0_code_tools` se evalúa específicamente y el modelo soporta decodificación especulativa, lo que reduce la latencia en autocompletado y revisión de código.
- Procesamiento de documentos largos: con 128k de contexto y una deriva de estado recurrente medida (0,2149 en el estrato de 128k), es viable para resumen y extracción sobre contratos, informes o expedientes extensos.
- Razonamiento matemático y físico en entornos con recursos limitados: el estrato `s1_math_physics` de la suite de evaluación confirma que la cuantización preserva esta capacidad con un KL bajo.
- Despliegue en vLLM con concurrencia multi-stream: el autor lo describe como construido para "high-concurrency multi-stream serving", con 14,30 GiB de VRAM total de proceso en `nvidia-smi` sirviendo 26 788 tokens de contexto.
- Evaluación comparativa de cuantizaciones: útil como referencia para investigadores que quieran reproducir la metodología de calibración con contexto largo sobre arquitecturas híbridas SSM/atención.

## Benchmarks y rendimiento

Resultados publicados por el autor frente al profesor BF16 de `Qwen/Qwen3.8-27B` sobre 60 433 tokens en seis estratos. KL menor es mejor.

| Checkpoint | Tasa tronco | Cabeza / embed | Huella disco | KL global 6 estratos | KL texto-5 | `s0` código/herramientas | `s3` contexto 128k | Deriva GDN 128k |
|---|---|---|---|---|---|---|---|---|
| `EXL3-3.00bpw-fp8head` | 3,00 bpw | FP8 / q4 | 10,60 GiB LM+MTP | 0,12630 | 0,12728 | 0,18878 | 0,08496 | 0,1608 |
| `NariQ 3.0bpw` (GGUF trellis) | 3,00 bpw | GGUF / GGUF | 9,43 GiB texto | 0,19662 | 0,20097 | 0,25639 | 0,14691 | 0,2133 |
| Control cabeza EXL3 4 bits a 2,50 bpw | 2,50 bpw | EXL3 4b / q4 | 8,78 GiB LM+MTP | 0,20698 | 0,20867 | 0,30430 | 0,18811 | 0,2149 |
| **Este modelo (2,50bpw-fp8head)** | **2,50 bpw** | **FP8 e4m3fn / q4** | **9,37 GiB LM+MTP (9,58 disco)** | **0,20775** | **0,20958** | **0,30519** | **0,18794** | **0,2149** |
| Control byte-locked `<= NariQ 2.5b` | 2,36 bpw | EXL3 3b / q4 | 7,813 GiB texto | 0,22684 | 0,22823 | 0,32707 | 0,18755 | 0,2557 |
| `2,50bpw-fp8head` con YAQA `-h1` | 2,50 bpw | FP8 / q4 | 9,37 GiB LM+MTP | 0,25430 | 0,25873 | 0,36942 | 0,21218 | 0,2424 |
| `2,38bpw` con YAQA `-h1` | 2,38 bpw | EXL3 3b / q4 | 7,86 GiB texto | 0,26755 | 0,26757 | 0,38201 | 0,22915 | 0,2706 |
| `2,50bpw-fp8head` + Arm 2A ventana 2k (rechazado) | 2,50 bpw | FP8 / q4 | 9,37 GiB LM+MTP | 0,28775 | 0,29152 | 0,24432 | 0,31973 | 0,2667 |
| `SCP_2.20bpw` (upstream) | 2,20 bpw | EXL3 / q4 | 7,54 GiB texto | 0,30500 | 0,30650 | 0,41200 | 0,24900 | 0,2840 |
| `NariQ 2.5bpw` (GGUF trellis) | 2,50 bpw | GGUF / GGUF | 7,863 GiB texto | 0,32254 | 0,32538 | 0,39230 | 0,31093 | 0,2999 |
| `SCP_2.00bpw` (upstream) | 2,00 bpw | EXL3 6b / q4 | 6,80 GiB texto | 0,36616 | 0,36679 | 0,48912 | 0,29510 | 0,3210 |

Datos adicionales de servicio publicados: 109,67 tok/s con MTP=k3 sirviendo 26 788 tokens de contexto, 14,30 GiB de VRAM de proceso en `nvidia-smi`, y KL `short4` estricto en vLLM en vivo de 0,19704. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM de pesos: 9,37 GiB para pesos de lenguaje y MTP en VRAM; 9,58 GiB de `.safetensors` en disco.
- VRAM total de proceso: 14,30 GiB en `nvidia-smi` sirviendo 26 788 tokens de contexto con MTP=k3, es decir, cabe en GPUs de 16 GiB con margen para caché KV moderada.
- GPUs objetivo: 16 GiB (RTX 4090, RTX 5080, A4000 Ada de 16 GiB). El autor menciona específicamente GPUs Blackwell SM120, lo que incluye RTX 50xx; el soporte de FP8 en cabecera requiere hardware con esa capacidad.
- GPUs de gama alta: A100, H100 y H200 pueden servirlo con contextos mayores y mayor concurrencia, aunque el checkpoint está optimizado para el régimen de 16 GiB.
- Cabe en GPU de consumo: sí, en cualquier GPU de 16 GiB o más con soporte FP8.
- Despliegue: vLLM es la librería declarada. No se mencionan llama.cpp, Ollama ni TGI; el formato EXL3 dense requiere el soporte correspondiente en vLLM o en el runtime de ExLlamaV3, no es un GGUF estándar.
- Throughput: 109,67 tok/s con MTP=k3 y 26 788 tokens de contexto en el hardware de referencia del autor (no especificado en detalle).
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KL global (6 estratos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo (2,50bpw-fp8head)** | 27B (base) | 128k | 0,20775 | Apache 2.0 | Hugging Face, vLLM |
| `Qwen3.8-27B-EXL3-3.00bpw-fp8head` | 27B (base) | 128k | 0,12630 | Apache 2.0 | Hugging Face, vLLM |
| `NariQ 3.0bpw` (GGUF trellis) | 27B (base) | 128k | 0,19662 | Apache 2.0 (heredada) | GGUF |
| `NariQ 2.5bpw` (GGUF trellis) | 27B (base) | 128k | 0,32254 | Apache 2.0 (heredada) | GGUF |
| `SCP_2.20bpw` (upstream) | 27B (base) | 128k | 0,30500 | Apache 2.0 (heredada) | EXL3 |

La comparación relevante es dentro de la misma familia de cuantizaciones del mismo modelo base: este checkpoint a 2,50 bpw logra un KL de 0,20775, a solo 0,011 nats del `NariQ 3.0bpw` (0,19662) que ocupa 9,43 GiB en texto, y muy por debajo del `NariQ 2.5bpw` (0,32254) con huella similar. El companion a 3,00 bpw del mismo autor baja a 0,12630 a cambio de 10,60 GiB. No se dispone de comparación con cuantizaciones de otros modelos de 27B en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización agresiva a 2,50 bpw: la pérdida de fidelidad frente al BF16 es medible (KL 0,20775 global), con mayor degradación en el estrato de código y herramientas (0,30519) que en contexto largo (0,18794).
- El estrato `s0_code_tools` es el peor de la suite, lo que sugiere que tareas de código y uso de herramientas son las más sensibles a esta tasa de bits.
- La deriva del estado recurrente Gated DeltaNet a 128k es de 0,2149, superior a la del companion a 3,00 bpw (0,1608); en conversaciones muy largas puede acumularse desviación.
- Requiere hardware con soporte FP8 para la cabeza de salida; no es un checkpoint portable a runtimes sin esa capacidad.
- El formato EXL3 dense no es GGUF: no se puede cargar directamente en llama.cpp u Ollama sin conversión adicional no documentada.
- No se publica lista de idiomas soportados ni evaluación de sesgos; el modelo base Qwen puede heredar sesgos de sus datos de entrenamiento, no auditados aquí.
- Riesgo de alucinación: no evaluado en la información proporcionada; la cuantización puede amplificarlo en tareas de hechos raros, precisamente el estrato `s2_rare_facts_cjk`.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la fidelidad en dominios no cubiertos por la suite de calibración.
- El recuento de parámetros en safetensors (6 095 millones) no refleja los 27 000 millones lógicos del modelo base; no debe usarse para estimar requisitos de cómputo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-2.50bpw-fp8head
- Companion a 3,00 bpw: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-3.00bpw-fp8head
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de exllamav3 (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
