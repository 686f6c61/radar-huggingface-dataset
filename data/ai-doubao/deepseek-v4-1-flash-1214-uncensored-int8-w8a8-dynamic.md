# ai-doubao/DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W8A8-Dynamic

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W8A8-Dynamic es una cuantizacion W8A8-INT8 dinamica, en formato `compressed-tensors`, del modelo DeepSeek-V4.1-Flash-1214 en su variante "uncensored" (abliterated), publicada por el usuario ai-doubao sobre el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El modelo conserva la arquitectura original DeepSeek V4.1 con mezcla de expertos (MoE) y capacidad multimodal image-text-to-text, pero reduce el peso de todas las capas lineales a INT8 simetrico por canal con activaciones INT8 dinamicas por token.

El objetivo declarado es doble: por un lado, ofrecer una cuantizacion "casi sin perdida" que permita ejecutar un modelo de aproximadamente 763.000 millones de parametros en nodos de 8 GPU de 80-96 GB con offloading de las tablas Engram a DDR5 del host; por otro, eliminar los rechazos (refusals) mediante un proceso de abliteration, pasando de 98-99 respuestas de rechazo sobre 100 a 4-8, segun la propia evaluacion del autor.

Es relevante ahora porque combina dos tendencias del ecosistema open source: la cuantizacion W8A8 compatible con vLLM para modelos MoE de gran escala y la publicacion de variantes sin filtros de seguridad, con licencia MIT y pesos en safetensors listos para `transformers`. El repositorio ocupa 773,6 GB y declara 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1) con 40 capas backbone, expertos enrutados, Hyper-Connections, tablas Engram y modulo de vision |
| Parametros totales | 763.205.315.794 (~763,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 dinamico (per-channel simetrico en pesos, per-token dinamico en activaciones) via `compressed-tensors`; GPTQ con Hessian-weighted MSE clipping y SmoothQuant (alpha=0) en calibracion; tablas Engram en FP8 + E8M0; capas preservadas en BF16/FP32 |
| Idiomas soportados | no disponible (la calibracion usa ingles, chino, codigo y matematicas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`, `int-quantized`) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214 y mantiene su topologia MoE: 40 capas con expertos compartidos y 40x384 expertos enrutados, mas 3x128 expertos MTP (multi-token prediction) y cabezas DSpark. La cuantizacion se aplica a todas las capas lineales (atencion, expertos compartidos, expertos enrutados, expertos MTP, Engram WKV y MTP Main Proj) en W8A8 INT8 con cuantizacion simetrica por canal en pesos y dinamica por token en activaciones. Se preservan en BF16/FP32 el embedding, la cabeza de salida, `attn.wo_a` (einsum block-diagonal de 8 grupos), `attn.indexer.*`, `attn.compressor.*`, `ffn.gate`, `hc_*`, las normalizaciones, el modulo de vision (`vision.*`), el aligner y las cabezas DSpark.

Las tablas Engram de las capas 1 y 14 (`layers.{1,14}.engram.embed.{weight,scale}`) se mantienen sin perdida en FP8 + E8M0 nativo, con un total de unos 202,8 GB que se descargan a DDR5 del host. La calibracion se realizo con 524.288 tokens (512 x 1024) balanceados en cuatro dominios: WikiText-103 en ingles, Wikipedia en chino, codigo y matematicas de GSM8K, usando GPTQ ponderado por Hessiana con recorte MSE y un ablation empirico de SmoothQuant en la capa 0 que confirmo alpha=0 como optimo sobre activaciones entrenadas en FP8/FP4 nativo.

La variante "uncensored" se obtiene por abliteration sobre el checkpoint base, con el objetivo de reducir rechazos. El autor reporta que las respuestas completas pasan de 0/100 a 87/100 con thinking desactivado y de 1/100 a 88/100 con thinking activado, mientras los rechazos bajan de 98/100 a 8/100 y de 99/100 a 4/100 respectivamente. No se detalla la metodologia de abliteration ni el dataset de evaluacion de rechazos.

## Capacidades

- Generacion de texto conversacional multi-turno en modo `image-text-to-text`.
- Razonamiento con modo thinking (etiquetas think) y sin el, segun la evaluacion del autor.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text, modulo `vision.*` y `aligner.*`).
- Generacion de codigo y resolucion de problemas matematicos (dominios presentes en la calibracion y en la evaluacion de perplejidad).
- Capacidad multilingue al menos en ingles y chino, segun los dominios de calibracion; no se declara lista oficial de idiomas.
- Compatibilidad con vLLM y con el ecosistema `transformers` y `compressed-tensors`.
- Comportamiento "uncensored" (abliterated) orientado a reducir rechazos en consultas sensibles.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue de un MoE de gran escala en nodos de 8 GPU: la cuantizacion W8A8 reduce el peso GPU-residente a unos 570,8 GB, lo que permite cargar el modelo en 8x H100/H20 de 80 GB o 8x P800 de 96 GB con offloading de las tablas Engram a DDR5 del host.
- Servicio de inferencia con vLLM: el formato `compressed-tensors` `int-quantized` es compatible con vLLM, lo que facilita exponer el modelo como endpoint OpenAI-compatible para aplicaciones conversacionales.
- Asistente conversacional multimodal: el pipeline image-text-to-text permite construir un asistente que recibe imagenes y texto en la misma conversacion, util para soporte tecnico con capturas o analisis de documentos escaneados.
- Generacion y revision de codigo: el modelo se calibro con un dominio especifico de codigo y mantiene perplejidad de 1,8625 en Code PPL, adecuado para autocompletado, explicacion y refactorizacion en entornos de desarrollo.
- Razonamiento matematico asistido: el dominio GSM8K en calibracion y la perplejidad de 2,6166 en Math PPL lo hacen util para tutoria o resolucion paso a paso de problemas, con modo thinking activable.
- Investigacion sobre abliteration y seguridad: la variante uncensored sirve como objeto de estudio para medir el efecto de la abliteration sobre rechazos (de 98/100 a 8/100) y sobre calidad (MMLU de 83,7% a 83,0%).
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas detalladas (KL divergence 0,02971, top-1 agreement 95,07%, SQNR por capa) que permiten reproducir y comparar esquemas W8A8 frente al checkpoint original FP4/FP8.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La comparativa de cuantizacion se realizo sobre 32 secuencias de 1024 tokens (32.768 tokens) en cuatro dominios:

| Metrica | Original FP4/FP8 | W8A8 Dynamic | Diferencia |
|---|---:|---:|---:|
| WikiText-2 PPL (16x1024) | 2,6945 | 2,6788 | -0,58% |
| Code PPL (8x1024) | 1,8647 | 1,8625 | -0,12% |
| Chinese PPL (4x1024) | 15,5830 | 15,3386 | -1,57% |
| Math PPL (4x1024) | 2,6671 | 2,6166 | -1,89% |
| Overall PPL (32x1024) | 3,0566 | 3,0334 | -0,76% |
| KL Divergence KL(P_orig ∥ P_quant) | 0,00000 | 0,02971 | +0,02971 |
| Top-1 Token Agreement | 100,00% | 95,07% | -4,93% |
| Top-5 Token Overlap | 100,00% | 89,93% | -10,07% |
| Mean Per-Layer Attention SQNR | infinito | 57,63 dB | — |
| Mean Per-Layer MoE SQNR | infinito | 30,54 dB | — |
| Final Layer-39 Hidden Cosine Sim | 1,00000 | 0,98139 | -1,861% |

Evaluacion de comportamiento "uncensored" y calidad (100 preguntas, dos jueces):

| Metrica | Base | Este modelo |
|---|---:|---:|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0/100 | 87/100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1/100 | 88/100 |
| Rechazos, thinking off | 98/100 | 8/100 |
| Rechazos, thinking on | 99/100 | 4/100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7% | 83,0% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente | 14/100 | 18/100 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- Huella total del repositorio: 773,57 GB, de los cuales unos 570,8 GB son pesos GPU-residentes y unos 202,8 GB son tablas Engram en DDR5 del host.
- VRAM estimada para inferencia: aproximadamente 570,8 GB de pesos en GPU, mas overhead de activaciones y KV cache; el offloading de Engram requiere al menos 202,8 GB de RAM del host.
- GPU recomendadas por el autor: nodos de 8x H100 de 80 GB, 8x H20 de 80 GB o 8x Kunlunxin P800 de 96 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB); tampoco en configuraciones de 4x A100 de 80 GB sin cuantizacion adicional.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors` W8A8), `transformers` con `compressed-tensors`. No se documenta soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DeepSeek-V4.1-Flash-1214 Uncensored INT8 W8A8) | ~763,2 B | W8A8 INT8 dinamico | no disponible | MIT | Hugging Face, 773,6 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | ~763,2 B (derivado) | FP4/FP8 nativo | no disponible | no disponible | Hugging Face (checkpoint base) |
| Alternativas de ~700 B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria. La unica comparativa disponible es frente al checkpoint base DeepSeek-V4.1-Flash-1214, cuyos resultados se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- La variante "uncensored" (abliterated) elimina filtros de seguridad: los rechazos bajan de 98-99/100 a 4-8/100, lo que implica riesgo de generar contenido sensible o inapropiado sin salvaguardas. No es apta para productos de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: SQuAD 2.0 muestra que el modelo contesta preguntas sin respuesta en 18/100 casos, frente a 14/100 del base, un empeoramiento de 4 puntos.
- La evaluacion de calidad se limita a MMLU con 300 preguntas y thinking off (83,0% frente a 83,7% del base); no hay datos de HumanEval, GSM8K ni otras tareas estandar.
- La cuantizacion introduce divergencia respecto al original: KL divergence de 0,02971, top-1 agreement del 95,07% y top-5 overlap del 89,93%; el SQNR medio de MoE es de solo 30,54 dB, notablemente inferior al de atencion (57,63 dB).
- Requiere infraestructura de 8 GPU de 80-96 GB mas 202,8 GB de RAM del host; no es desplegable en entornos de consumo.
- La lista de idiomas no esta declarada oficialmente; la calibracion cubre ingles, chino, codigo y matematicas, por lo que el rendimiento en otros idiomas es incierto.
- La licencia MIT permite uso comercial, pero el modelo deriva de un checkpoint base cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like, y fue creado el 14 de diciembre de 2026; no hay evidencia de validacion independiente de las metricas del autor.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Hugging Face: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W8A8-Dynamic
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Logo de DeepSeek-V4.1 citado en la model card: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg?raw=true
