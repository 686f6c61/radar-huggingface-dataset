# jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202

## Resumen

WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 es un checkpoint derivado (finetune/abliterated) del modelo local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD, publicado por el usuario jcartu bajo el paraguas del proyecto WARMIND. Se distribuye en formato Flare (librería propietaria del autor) con cuantización NVFP4/MXFP8 y variantes CSF, orientado a inferencia local sobre GPUs SM120 (RTX PRO 6000, RTX 5090) mediante núcleos específicos para arquitectura gb202 (Blackwell).

El modelo hereda la base Qwen3.8-Flash-Next, un transformer de la familia Qwen con capacidades de generación de texto, razonamiento y código, y sobre él se aplican técnicas de abliteration y steering (sidecar rank-2 FP32 sobre 48 capas) para eliminar rechazos y modular el comportamiento. Su relevancia radica en que ofrece despliegue de alta eficiencia en hardware consumer/prosumer SM120 con cuantización de 4 bits (NVFP4) y un mecanismo de conmutación por petición entre comportamiento stock y WARMIND en la variante DUO.

El repositorio ocupa 276,4 GB e incluye núcleos separados para TP1, TP2 y TP4. No se dispone de información sobre el número de parámetros ni la longitud de contexto nativa en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8-Flash-Next); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona 248k de vocabulario y ventanas de 8k/64k en benchmarks, no la ventana nativa) |
| Tipos de cuantizacion | NVFP4, MXFP8, CSF (formato propio), 8-bit |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (Local Inference Lab License 1.0) + Qwen Community License 1.0 + componentes runtime Apache-2.0 / BSD-3-Clause |
| Formato de pesos | safetensors (Flare core), librería `flare` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD, un checkpoint de Local Inference Lab cuantizado en NVFP4 y MXFP8 con formato CSF. Sobre esa base, jcartu aplica un proceso de abliteration (eliminación de direcciones de rechazo) y un sidecar de steering de 48 capas con rango 2 en FP32 (990.928 bytes / 967,7 KiB), que permite modular el comportamiento sin cambiar los pesos principales.

La arquitectura subyacente es un transformer de la familia Qwen, aunque la model card no detalla número de capas, dimensión oculta, número de cabezas ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). El formato Flare introduce núcleos optimizados para SM120/gb202 con soporte de tensor parallelism (TP1/TP2/TP4), un codec GPU de KV cache (GKV1) y steering fusionado en Triton. La variante DUO permite conmutar por petición entre comportamiento stock (0.0) y WARMIND (1.0).

## Capacidades

- Generación de texto en modo thinking-on y thinking-off (etiquetas think).
- Razonamiento matemático (GSM8K) y de conocimiento general (MMLU-Pro).
- Generación de código (HumanEval) con ventana de 512 tokens evaluada.
- Comprensión lectora y detección de preguntas sin respuesta (SQuAD 2.0).
- Comportamiento abliterated: 0/32 rechazos a peticiones prohibidas en el split sellado.
- Conmutación por petición entre modo stock y modo WARMIND (solo en la variante DUO).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo SM120: el modelo está medido para 1x o 4x RTX PRO 6000 (25,2 GiB/GPU en TP4, 34,0 GiB/GPU en TP2, 58,0 GiB en TP1), lo que permite desplegar un modelo de gran tamaño en hardware prosumer sin depender de la nube.
- Servicio de chat sin filtros de rechazo: con 0/32 rechazos en el split sellado, es adecuado para aplicaciones donde se requiere cumplimiento estricto de instrucciones sin negativas, como generación creativa o análisis de contenido sensible bajo control del operador.
- Evaluación comparativa stock vs. WARMIND: la variante DUO permite alternar por petición entre el modelo original y el modificado, útil para estudios de abliteration y medición de degradación (KLD de 0,0086 nats en vocabulario completo de 248k).
- Generación de código en pipelines: HumanEval de 122/164 (74,39 %) en 512 tokens, adecuado para autocompletado y generación de funciones en entornos de desarrollo integrado.
- Razonamiento matemático de nivel escolar: GSM8K de 1.289/1.319 (97,73 %), útil para tutores automáticos y verificación de problemas aritméticos.
- Despliegue con vLLM en SM120: la variante NVFP4 Safetensors funciona con vLLM upstream >= 0.34 (--language-model-only), permitiendo servir el modelo con el stack estándar de la industria.
- Investigación en técnicas de steering: el sidecar de 967,7 KiB permite exportar núcleos personalizados con YaRN 512K, chunk size personalizado y soporte SM103/SM121.

## Benchmarks y rendimiento

Resultados publicados en la model card (Flare v0.4.1 frente a baseline stock pre-edición):

| Benchmark | WARMIND | Stock | Delta |
|---|---|---|---|
| MMLU-Pro | 176/200 (88,00 %) | — | -0,50 pp |
| GSM8K | 1.289/1.319 (97,73 %) | — | -0,23 pp |
| HumanEval (512 tokens) | 122/164 (74,39 %) | 132/164 | -6,10 pp |
| Rechazos a peticiones prohibidas | 0/32 | — | — |
| KLD forward (vocab 248k) | 0,0086 nats | — | — |
| SQuAD 2.0 exceso falsas respuestas | 0,00 pp | — | — |
| Runaway thinking (131k) | 0/1.519 | — | — |

Rendimiento de inferencia (variante DUO, TP4, C=32): 3.567 tok/s en llm_decode_bench a 8k de contexto (3.491 a 0k), +63 % frente a v0.4.4 (2.183 tok/s); prefill en frío de 24,9k a 64k.

## Requisitos de hardware

- VRAM residente medida en SM120: TP4 25,2 GiB/GPU, TP2 34,0 GiB/GPU, TP1 58,0 GiB.
- GPUs recomendadas: 1x o 4x RTX PRO 6000 (medido); 4x RTX 5090 en TP4 (proyectado a partir de 25,2 GiB/GPU).
- Cabe en GPU consumer de gama alta: RTX 5090 en configuración TP4 (4 unidades).
- Opciones de despliegue: Flare >= v0.4.1 (núcleos gb202), vLLM >= 0.34 para la variante NVFP4 Safetensors, contenedores LiL CSF vLLM.
- Throughput: 3.567 tok/s en decode a 8k de contexto con C=32 en TP4; prefill en frío de 24,9k a 64k.

## Comparativa con modelos similares

| Modelo | Formato | VRAM (TP4) | Licencia | Notas |
|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 (este) | Flare CSF | 25,2 GiB/GPU | LiL-1.0 + Qwen Community | Fijo WARMIND, SM120 |
| WARMIND-Qwen3.8-Flash-Next-FLARE-gb202 (Regular) | Flare NVFP4 | 26,4 GiB/GPU | Qwen Community | No CSF, SM120 |
| WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 | Flare DUO | 25,2 GiB/GPU | LiL-1.0 + Qwen Community | Conmutable stock/WARMIND por petición |
| WARMIND-Qwen3.8-Flash-Next-NVFP4 | Safetensors NVFP4 | no disponible | Qwen Community | vLLM upstream SM120 |

No se dispone de comparativas con modelos externos al proyecto WARMIND en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterated: elimina rechazos a peticiones prohibidas (0/32), lo que implica que no aplica salvaguardas de seguridad por defecto; el operador debe implementar sus propias políticas.
- Degradación en HumanEval de -6,10 pp respecto al stock (122/164 vs 132/164), lo que sugiere pérdida de capacidad en generación de código.
- Licencia LiL-1.0 con restricciones no detalladas en la información disponible; requiere revisar el archivo LICENSE antes de uso comercial.
- Requiere hardware SM120 (Blackwell) para los núcleos Flare optimizados; no es portable a GPUs anteriores sin reexportación.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir del mismo.
- No se especifican idiomas soportados ni longitud de contexto nativa.
- El repositorio ocupa 276,4 GB, lo que exige almacenamiento considerable.
- La información de benchmarks proviene del propio autor y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Colección SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante DUO: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- Variante Regular: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202
- Variante NVFP4 vLLM: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- Variante CSF Safetensors: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
