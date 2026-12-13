# asf0/Qwen4-35B-A3B-Strix-W4-G16

## Resumen

Qwen4-35B-A3B-Strix-W4-G16 es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario asf0. Se trata de un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto. La particularidad de este checkpoint es que no es una cuantización genérica: está diseñada específicamente para el acelerador integrado AMD Strix Halo (arquitectura gfx1151) y requiere un fork propio de vLLM denominado `strix-vllm` con la librería `libstrix`.

El problema que resuelve es el de ejecutar un modelo MoE multimodal de 35B en hardware de consumo con memoria unificada, reduciendo el peso de los expertos enrutados a 4 bits mientras se mantienen en bf16 la atención, los expertos compartidos, los routers, las hyper-connections, la cabeza MTP y la torre de visión. Según la model card, esto deja 40,25 GiB de caché KV libre con `GPU_UTIL=0.80`, suficiente para 2,72 millones de tokens de contexto agregado.

Es relevante ahora porque demuestra una ruta de cuantización calibrada por experto (GPTQ sobre activaciones de enrutamiento capturadas) con rotaciones Walsh-Hadamard en línea y codebook gaussiano Lloyd-Max de 16 niveles, manteniendo la degradación de perplejidad por debajo del 1 % en varios dominios. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención, GDN, hyper-connections y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible de forma explícita; la model card reporta pruebas NIAH hasta 120k tokens y 2,72M tokens de caché KV agregada |
| Tipos de cuantizacion | W4A16-G16-H128-LUT16 (solo expertos enrutados: `gate_up_proj`, `down_proj`); resto en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes híbridos: atención, capas GDN (probablemente una variante de atención lineal o de estado), expertos compartidos, routers, hyper-connections, una cabeza MTP (multi-token prediction) para decodificación especulativa y una torre de visión para entrada de imágenes. El checkpoint cuantizado conserva en bf16 todos esos componentes y solo aplica 4 bits a las proyecciones `gate_up_proj` y `down_proj` de los expertos enrutados.

La cuantización se generó con GPTQ calibrado sobre activaciones de enrutamiento capturadas por experto (196.608 tokens por capa, shrinkage k=128,0), aplicando transformadas Walsh-Hadamard de 128 puntos en línea sobre entradas e intermedios, un codebook simétrico gaussiano Lloyd-Max de 16 niveles y escalas empaquetadas con granularidad de grupo 16. Los embeddings n-gram PLE se toman en `float8_e4m3fn` del checkpoint oficial FP8. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Modo de razonamiento explícito (thinking mode), evaluado en MATH-500 con thinking activado y 4096 tokens.
- Razonamiento matemático: 97,6 % en GSM8K y 67,4 % en MATH-500 según la model card.
- Generación de código: 92,7 % en HumanEval.
- Seguimiento de instrucciones: 79,5 % de prompt accuracy y 85,4 % de instruction accuracy en IFEval.
- Contexto largo verificado: 100 % en NIAH a 32k, 64k y 120k tokens (15/15 en cada uno).
- Decodificación especulativa mediante cabeza MTP con MTP=2.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo AMD Strix Halo: el modelo cabe en memoria unificada con 40,25 GiB de caché KV libre, permitiendo conversaciones con imágenes y contexto largo sin GPU discreta.
- Análisis de documentos extensos con imágenes: gracias a la ventana de contexto verificada hasta 120k tokens en NIAH y a la caché KV de 2,72M tokens agregada, se pueden procesar informes, contratos o manuales con figuras en una sola sesión.
- Generación de código en entornos de desarrollo locales: el 92,7 % en HumanEval y la decodificación especulativa MTP=2 (hasta 200,2 tok/s con n=8) lo hacen viable para autocompletado y revisión de código en el puesto de trabajo.
- Tutoría y resolución de problemas matemáticos: el modo thinking con 4096 tokens y el 97,6 % en GSM8K permiten desplegar un asistente educativo paso a paso sin depender de la nube.
- Procesamiento por lotes de imágenes con texto asociado: al ser un modelo image-text-to-text, sirve para etiquetado, descripción y extracción de información de capturas, diagramas o documentos escaneados.
- Evaluación de calidad de cuantizaciones: este checkpoint es útil como referencia para investigadores que comparan W4A16 con GPTQ, rotaciones Hadamard y codebooks Lloyd-Max frente a BF16 y FP8 en hardware ROCm.
- Prototipado de agentes con contexto largo: la ventana verificada y la caché KV amplia permiten mantener historiales de herramientas y observaciones extensos en un solo prompt.

## Benchmarks y rendimiento

Datos reportados en la model card sobre AMD Strix Halo con caché KV fp8, comparando BF16 oficial, FP8 oficial y W4-G16:

| Benchmark | BF16 oficial | FP8 oficial | W4-G16 |
|---|---|---|---|
| WikiText-2 8k PPL (Δ) | 3,166 (ref.) | +0,70 % | +0,59 % (3,185) |
| WikiText-2 32k PPL (Δ) | 3,334 (ref.) | +0,29 % | -0,51 % (Top-1 93,59 %) |
| Multi-Domain 8k PPL | 1,460 (ref.) | -0,23 % | +0,41 % (Top-1 97,30 %) |
| GSM8K (n=250, greedy) | 240/250 (96,0 %) | 239/250 (95,6 %) | 244/250 (97,6 %, p=0,219) |
| HumanEval (n=164) | 151/164 (92,1 %) | 152/164 (92,7 %) | 152/164 (92,7 %, p=1,000) |
| IFEval (541 prompt / 834 inst) | 78,7 % / 85,5 % | 80,4 % / 86,6 % | 79,5 % / 85,4 % (p=0,712) |
| MATH-500 (thinking ON, 4096 tok) | 343/500 (68,6 %) | 344/500 (68,8 %) | 337/500 (67,4 %, p=0,327) |
| NIAH (32k/64k/120k × 5) | 15/15 (100 %) | 15/15 (100 %) | 15/15 (100 %) |

Rendimiento de decodificación con MTP=2: 80,5 tok/s con n=1, 149,1 tok/s con n=4 y 200,2 tok/s con n=8. Caché KV libre con `GPU_UTIL=0.80`: 40,25 GiB (2,72M tokens, factor 20,74x a 131k).

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (gfx1151) con memoria unificada; no funciona en CUDA estándar ni en ROCm upstream vLLM.
- Software obligatorio: fork `strix-vllm` con `libstrix`, `--trust-remote-code`, `--kv-cache-dtype=fp8`, `MTP=2` y `STRIX_LM_HEAD_W8=w4rescore`.
- VRAM/memoria estimada: el repo pesa 48,9 GB; con `GPU_UTIL=0.80` quedan 40,25 GiB libres para caché KV, lo que implica un presupuesto de memoria unificada en torno a 64 GiB o superior (estimación a partir de los datos de la model card, no confirmada).
- GPU consumer: no cabe en GPUs discretas de 24 GB; está pensado para el SoC Strix Halo con memoria unificada.
- GPUs de datacenter (A100, H100): no soportadas por este checkpoint al requerir `libstrix` y ROCm gfx1151.
- Opciones de despliegue: únicamente vLLM con el fork `strix-vllm`; no se mencionan llama.cpp, Ollama ni TGI.
- Throughput: 80,5 / 149,1 / 200,2 tok/s con MTP=2 para n=1 / 4 / 8.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strix-W4-G16 (este) | 35B totales / 3B activos | Verificado hasta 120k en NIAH | Apache 2.0 | AMD Strix Halo (gfx1151) | safetensors W4A16 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | Apache 2.0 | GPU con suficiente memoria | safetensors bf16 |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | No disponible | Apache 2.0 | GPU con soporte FP8 | safetensors FP8 |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: el checkpoint solo funciona con `libstrix`/`strix-vllm` en AMD Strix Halo (gfx1151); no arranca en CUDA ni en ROCm upstream.
- Dependencia de un fork no oficial de vLLM, con riesgo de mantenimiento y de divergencia respecto a upstream.
- La cuantización introduce degradación medible: +0,59 % de perplejidad en WikiText-2 8k y -1,2 puntos en MATH-500 respecto a BF16.
- Solo se cuantizan los expertos enrutados; el resto en bf16 implica un peso total de repo de 48,9 GB, elevado para memoria unificada de 64 GiB.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; aplican los riesgos habituales de un modelo generativo multimodal.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe más allá de lo que ofrezca el modelo base.
- El recuento de parámetros (35B/3B) proviene del nombre del modelo y está marcado como sin verificar.
- Uso comercial permitido por Apache 2.0, pero la viabilidad práctica depende de hardware AMD Strix Halo y del fork de vLLM.
- Sin descargas ni likes en el momento de la consulta; modelo muy reciente y sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W4-G16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
