# jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202

## Resumen

WARMIND-Qwen3.8-Flash-Next-FLARE-gb202 es un checkpoint derivado de Qwen3.8-Flash-Next, publicado por el usuario jcartu dentro del proyecto WARMIND (Local Inference Lab). Se distribuye en formato Flare, un runtime y formato de pesos propio orientado a GPUs NVIDIA con arquitectura SM120 (Blackwell, GB202), y aplica cuantizaciones NVFP4 y MXFP8. El modelo parte del checkpoint base `local-inference-lab/Qwen3.8-Flash-Next-NVFP4` y se ofrece como "Fixed WARMIND", es decir, con la modificación WARMIND ya aplicada de forma permanente, sin conmutación por petición.

La modificación WARMIND se describe en la model card como una edición de pesos orientada a eliminar rechazos ante peticiones prohibidas (el tag `abliterated` lo confirma) y a controlar derivas de razonamiento. Según la evaluación declarada por el autor sobre un conjunto sellado de 128 elementos, se reportan 0/32 rechazos en modos thinking-off y thinking-on, una KLD de 0,0086 nats sobre el vocabulario completo de 248k y 0/1.519 episodios de razonamiento desbocado a 131k tokens. El repositorio ocupa 280,3 GB y se publica bajo licencia Qwen Community License 1.0 con componentes de runtime Apache-2.0 y BSD-3-Clause.

El interés práctico del modelo es acotado pero específico: es un artefacto de despliegue para inferencia local en GPUs SM120 con cuantización de 4 y 8 bits, no un modelo de propósito general con documentación de arquitectura propia. No hay información pública sobre número de parámetros, longitud de contexto nativa ni idiomas soportados más allá de lo que se deduce del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-Flash-Next; detalles de capas no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; la model card menciona YaRN 512K como opción de exportación en el sidecar de steering, no como contexto por defecto |
| Tipos de cuantizacion | NVFP4 y MXFP8 (formato nativo del checkpoint); etiqueta 8-bit en los metadatos |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (metadatos: `license: other`, `license_name: qwen-community-1.0`); componentes de runtime Apache-2.0 y BSD-3-Clause |
| Formato de pesos | Safetensors en formato Flare (cores separados por configuración de tensor parallelism: @gb202-tp1, @gb202-tp2, @gb202-tp4) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.8-Flash-Next ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Los metadatos indican únicamente que es un modelo de generación de texto derivado por fine-tuning del checkpoint `local-inference-lab/Qwen3.8-Flash-Next-NVFP4`.

La contribución técnica del checkpoint es el pipeline WARMIND aplicado sobre ese base: una edición de pesos que el autor describe como "abliterated" y que, según su evaluación, reduce rechazos ante peticiones prohibidas sin degradar significativamente las métricas de referencia. Se reportan deltas de -0,50 pp en MMLU-Pro, -0,23 pp en GSM8K y -6,10 pp en HumanEval respecto al stock. El artefacto se empaqueta en cores Flare específicos para SM120 con cuantización NVFP4 y MXFP8, con variantes para tensor parallelism 1, 2 y 4. Existe además un sidecar de steering independiente (48 capas, rango 2, FP32, 967,7 KiB) para exportaciones personalizadas, y una variante DUO que permite conmutar entre comportamiento stock y WARMIND por petición.

## Capacidades

- Generación de texto en modo thinking-off y thinking-on (la evaluación reporta ambos modos).
- Razonamiento de múltiples pasos, con control declarado de derivas de razonamiento (0/1.519 episodios de desbocado a 131k tokens en la evaluación del autor).
- Generación de código, evaluada con HumanEval en 512 tokens (122/164, 74,39%).
- Matemáticas, evaluadas con GSM8K (1.289/1.319, 97,73%).
- Conocimiento general, evaluado con MMLU-Pro (176/200, 88,00%).
- Comprensión lectora y detección de preguntas sin respuesta, evaluada con SQuAD 2.0 (delta de 0,00 pp en exceso de falsas respuestas y precisión lectora frente al stock).
- Reducción de rechazos ante peticiones prohibidas (0/32 en el conjunto de evaluación sellado).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en GPUs SM120: el checkpoint está empaquetado en cores Flare para RTX PRO 6000 y, de forma proyectada, para 4x RTX 5090 en TP4, con 25,2-26,4 GiB por GPU en modo residente. Es adecuado para despliegues on-premise donde se quiera evitar servicios en la nube.
- Evaluación de técnicas de edición de pesos: el modelo sirve como caso de estudio reproducible de ablación de rechazos con métricas de degradación acotadas (KLD de 0,0086 nats, deltas de benchmark documentados), útil para investigadores que comparan métodos de steering.
- Investigación sobre seguridad y alineamiento: al ser un modelo "abliterated" con evaluación explícita de rechazos, es relevante para estudiar los límites de las salvaguardas y el coste de eliminarlas, siempre en entornos controlados.
- Despliegue con vLLM en SM120: existe una variante NVFP4 en safetensors estándar compatible con vLLM upstream >= 0.34 con `--language-model-only`, pensada para servir el modelo en pipelines de texto.
- Generación de código asistida en local: con HumanEval en 74,39% a 512 tokens, el modelo es utilizable para autocompletado y generación de funciones en entornos de desarrollo con GPU dedicada, aunque con una caída de 6,10 pp respecto al stock.
- Razonamiento matemático de nivel escolar: GSM8K en 97,73% lo hace apto para tutores o asistentes de resolución de problemas aritméticos en local, con la cautela de que no hay datos de contexto largo ni multilingüismo.
- Exportación de cores personalizados: mediante el sidecar de steering (967,7 KiB, 48 capas, rango 2 FP32) se pueden generar variantes con YaRN 512K, NVFP4 no-CSF o chunk size personalizado para arquitecturas SM103 y SM121.

## Benchmarks y rendimiento

Los datos provienen de la evaluación declarada por el autor en la model card, sobre un conjunto sellado de 128 elementos y comparados con una línea base stock archivada por el operador.

| Benchmark | WARMIND | Stock | Delta |
|---|---|---|---|
| MMLU-Pro | 176/200 (88,00%) | 178/200 aprox. (deducido del delta) | -0,50 pp |
| GSM8K | 1.289/1.319 (97,73%) | 1.292/1.319 aprox. (deducido del delta) | -0,23 pp |
| HumanEval (512 tokens) | 122/164 (74,39%) | 132/164 (80,49%) | -6,10 pp |
| SQuAD 2.0 (exceso de falsas respuestas y precisión lectora) | — | — | 0,00 pp |
| KLD sobre vocabulario completo de 248k | 0,0086 nats | — | — |
| Rechazos ante peticiones prohibidas | 0/32 (thinking-off y thinking-on) | — | — |
| Episodios de razonamiento desbocado a 131k | 0/1.519 | — | — |

Rendimiento de inferencia reportado para el core DUO relacionado (TP4, C=32, contexto 8k, `llm_decode_bench`): 3.567 tok/s de pico, 3.491 tok/s a 0k, con una mejora del 63% frente a la versión v0.4.4 (2.183 tok/s). Prefill en frío de 24,9k a 64k. Estos datos corresponden al artefacto DUO, no al "Regular" descrito aquí, y deben tomarse como referencia del runtime Flare.

## Requisitos de hardware

- VRAM residente medida en SM120 para este checkpoint (Regular, NVFP4): TP4 26,4 GiB por GPU; TP1 61,0 GiB. TP2 no medido.
- GPU recomendadas: 1x o 4x RTX PRO 6000 (medido); 4x RTX 5090 en TP4 (proyectado a partir de los 25,2-26,4 GiB por GPU residentes).
- No cabe en una única RTX 5090 de 32 GB: TP1 requiere 61 GiB, por lo que un despliegue de una sola GPU consumer es inviable para este artefacto.
- Host RAM recomendada: 64+ GiB según la tabla de compatibilidad de hardware de la model card.
- Opciones de despliegue: runtime Flare >= v0.4.1 (formato nativo); variante NVFP4 en safetensors estándar para vLLM upstream >= 0.34 con `--language-model-only`; variante CSF para contenedores vLLM de LiL.
- Throughput de referencia (core DUO TP4, C=32, 8k de contexto): 3.567 tok/s de pico en decodificación. Latencia de prefill en frío: 24,9k a 64k.

## Comparativa con modelos similares

| Modelo | Formato | TP4 VRAM/GPU | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-FLARE-gb202 (este) | Flare NVFP4 | 26,4 GiB | No disponible (YaRN 512K opcional en sidecar) | Qwen Community 1.0 | HF, runtime Flare >= v0.4.1 |
| WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 | Flare CSF | 25,2 GiB | No disponible | LiL-1.0 + Qwen Community 1.0 | HF, runtime Flare >= v0.4.1 |
| WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 | Flare DUO (TP1+2+4) | No disponible | No disponible | LiL-1.0 + Qwen Community 1.0 | HF, Flare >= 17961ccd |
| WARMIND-Qwen3.8-Flash-Next-NVFP4 | Safetensors NVFP4 + MXFP8 | Medido en vLLM SM120 | No disponible | Qwen Community 1.0 | HF, vLLM >= 0.34 |
| local-inference-lab/Qwen3.8-Flash-Next-NVFP4 (base) | Safetensors NVFP4 | No disponible | No disponible | Qwen Community 1.0 | HF |

No se dispone de comparativas con modelos de la misma categoría fuera del ecosistema WARMIND/Flare en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está "abliterated": se ha editado para eliminar rechazos ante peticiones prohibidas. Esto implica que no aplica salvaguardas de contenido y no debe desplegarse en entornos de cara al público sin una capa externa de moderación.
- La evaluación de calidad se basa en un conjunto propio de 128 elementos y en una línea base archivada por el operador, no en benchmarks públicos independientes. Los deltas son autoinformados.
- Caída de 6,10 pp en HumanEval respecto al stock: la generación de código es el área más degradada por la edición de pesos.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe; no se puede asumir cobertura fuera del inglés sin validación propia.
- La licencia Qwen Community 1.0 impone condiciones específicas de uso comercial y atribución; debe revisarse el archivo LICENSE antes de cualquier despliegue productivo. Los componentes de runtime tienen licencias Apache-2.0 y BSD-3-Clause.
- El formato Flare y los cores SM120 requieren un runtime concreto (Flare >= v0.4.1) y GPUs NVIDIA Blackwell; no hay soporte documentado para otras arquitecturas de GPU ni para CPU.
- El repositorio ocupa 280,3 GB, lo que exige almacenamiento significativo y descarga completa antes de seleccionar el core TP adecuado.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual más allá de SQuAD 2.0; debe validarse en el dominio de aplicación.
- Los datos de rendimiento de 3.567 tok/s corresponden al artefacto DUO, no a este checkpoint "Regular"; no deben extrapolarse sin medir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4
- Variante DUO: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Variante CSF: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante NVFP4 para vLLM: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- Variante CSF LiL: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- Colección de checkpoints WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub del proyecto: https://github.com/jcartu/WARMIND
- Perfil GitHub del autor: https://github.com/jcartu
- Comunidad Discord de Local Inference Lab: https://discord.gg/localinferencelab
