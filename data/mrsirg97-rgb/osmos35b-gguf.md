# mrsirg97-rgb/osmos35b-GGUF

## Resumen

osmos35b-GGUF es la distribución cuantizada del modelo mrsirg97-rgb/osmos35b, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.896.231.808 parámetros totales, derivado de la arquitectura Qwen4-35B-A3B. El autor publica dos variantes GGUF híbridas construidas mediante Quantization-Aware Training (QAT) sobre una rejilla Q2_0, pensadas para ejecutarse en libosmos (v0.26.1+) con requisitos de memoria muy reducidos: 15,45 GiB en la variante Q8_0 densa y 17,96 GiB en la variante BF16 densa, frente a los 39,8 GB del modelo FP8 original.

La propuesta central es mantener 34 capas del backbone en Q2_0 (aproximadamente 2,25 bits) entrenadas con STE dentro de la rejilla exacta de ggml, mientras se preservan en FP8_128 sin pérdida 6 capas identificadas como outliers de sensibilidad ([0, 1, 3, 4, 14, 39]) más la capa MTP 40. Las 250 proyecciones densas BF16 se adaptan conjuntamente. El resultado es un modelo que, según la model card, supera al Qwen4-35B-A3B-FP8 completo en texto general no visto (-1,7% de perplejidad) y en código Go de etcd no visto (-0,4%).

Es relevante ahora porque demuestra que la cuantización extrema combinada con QAT y una selección quirúrgica de capas puede reducir el peso a menos de la mitad sin degradar el rendimiento en tareas de agente y código, habilitando despliegue en GPUs de 16-24 GB y en plataformas de memoria unificada como Strix Halo. La model card reporta 80,90% en Terminal-Bench 2.1, 62,83% en DeepSWE v1.1 y 87,98% en GPQA-Diamond avg@5 para el modelo profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con capas GDN, QSA, PLE Engram e inline MTP |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 QAT (34 capas backbone), FP8_128 (6 capas outlier + MTP), Q8_0 y BF16 densos, F32 en normas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con atención híbrida que combina capas GDN (Gated DeltaNet) y QSA, además de una inyección PLE Engram en la capa 1 y una capa MTP inline en la posición 40. La variante GGUF conserva 34 capas del backbone en Q2_0 y 6 capas en FP8_128 sin pérdida, seleccionadas tras un barrido de sensibilidad KL capa a capa sobre 40 capas. El layout híbrido se eligió en el punto de Pareto keep_top6: mantener esas 6 capas sin pérdida reduce el KL de Step-0 PTQ un 26% (kl_text de 0,2016 a 0,1489; held de 0,4128 a 0,3036), y más allá de 6 capas la recuperación marginal de KL por GB cae entre 2,5 y 6 veces.

El QAT se realizó con destilación KL de secuencia completa (KL(teacher || student)) desde el profesor FP8 osmos35b, usando LoRA de expertos con rank 16 y alpha 32 plegada cada paso mediante el kernel Triton _fold_q2_kernel en las 34 capas Q2_0, y LoRA de rank 16 y alpha 32 en las 250 proyecciones densas BF16. El conjunto de entrenamiento consta de 1.152 secuencias balanceadas (2,62M tokens) con WikiText-103, Alpaca, código multilingüe, sesiones on-policy de coding/thinking/voice de osmos35b y respuestas de osmos35b a OR-Bench; 288 pasos de optimizador con lr 2e-4 coseno y 0 NaNs. La exportación se verificó bit a bit: 102/102 tensores de expertos Q2_0 sin discrepancias, 248.320 tokens del tokenizer validados y comprobación de la permutación de cabezas V de DeltaNet, normas centradas en cero con +1.0f, split QK del indexer y eh_proj del MTP inline contra weights.c de libosmos.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general.
- Codificación y tareas de ingeniería de software, con énfasis en agentes de terminal (Terminal-Bench 2.1) y tareas de desarrollo (DeepSWE v1.1).
- Razonamiento científico y de dominio experto (GPQA-Diamond).
- Soporte de agentes y razonamiento multi-paso, con capa MTP inline para decodificación especulativa.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en libosmos.
- Modo thinking y sesiones de voz mencionados en el dataset de entrenamiento on-policy; la model card no detalla la interfaz exacta más allá de las etiquetas think.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Agentes de terminal y automatización de DevOps: el modelo reporta 80,90% en Terminal-Bench 2.1, por lo que puede ejecutar tareas multi-paso de shell, diagnóstico y reparación en entornos Linux con un peso de 15,45 GiB que cabe en GPUs de 16-24 GB.
- Asistencia de codificación en producción: con 62,83% en DeepSWE v1.1 y entrenamiento sobre código multilingüe, es adecuado para generación y revisión de parches en pipelines de CI/CD, siempre que se valide la salida.
- Razonamiento científico y respuesta experta: 87,98% en GPQA-Diamond avg@5 lo sitúa como candidato para asistentes de dominio técnico donde se requiere precisión y no solo fluidez.
- Despliegue en hardware de consumo y memoria unificada: la variante Q8_0 densa de 15,45 GiB está pensada para GPUs de 16-24 GB y Strix Halo, permitiendo inferencia local de un MoE de 35.900 millones de parámetros.
- Servicio de chat multilingüe inglés-chino: útil para atención al cliente o soporte interno bilingüe, con la salvedad de que solo se declaran esos dos idiomas.
- Investigación en cuantización extrema: el paquete sirve como referencia reproducible de QAT Q2_0 con layout híbrido y verificación bit a bit, útil para estudiar el impacto de la cuantización por capas.
- Streaming de Engram en SSD: la tabla PLE Engram de la capa 1 es byte-idéntica a la de Qwen4-35B-A3B, por lo que se puede reutilizar el archivo engram existente con --stream-ngram y reducir aún más la memoria residente.

## Benchmarks y rendimiento

Perplejidad en suites estrictamente no vistas durante el QAT (menor es mejor):

| Suite | Qwen4-35B-A3B-FP8 (39,8 GB) | osmos35b FP8 teacher (39,8 GB) | Step-0 PTQ | osmos35b-Q2_0-QAT (15,45 / 17,96 GiB) | Δ vs PTQ | Δ vs FP8 bruto |
|---|---:|---:|---:|---:|---:|---:|
| general (40 × 512) | 5,3396 | 5,1164 | 5,5503 | 5,2497 | -5,4% | -1,7% |
| evt (16 × 1024) | 2,6720 | 2,5637 | 2,8079 | 2,6887 | -4,2% | +0,6% |
| nginx (12 × 1024) | 1,6887 | 1,6277 | 1,7942 | 1,7388 | -3,1% | +3,0% |
| libuv (12 × 1024) | 2,4767 | 2,3431 | 2,6284 | 2,5239 | -4,0% | +1,9% |
| bbolt (12 × 1024) | 2,3731 | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible |

Recuperación de KL frente al profesor FP8:

| Etapa | kl_text PPL | kl_text KL vs FP8 | held PPL | held KL vs FP8 |
|---|---:|---:|---:|---:|
| osmos35b FP8 teacher (39,8 GB) | 5,1159 | 0,00000 | 4,3323 | 0,00000 |
| Step-0 PTQ (34L Q2_0 + 6L FP8_128) | 5,5503 | 0,14932 | 4,6064 | 0,30289 |
| ckpt.72 | 5,2640 | 0,09539 | 4,4731 | 0,18782 |
| ckpt.144 | 5,2408 | 0,09112 | 4,4185 | 0,17951 |
| ckpt.288 (Q2_0-QAT publicado) | 5,2497 | 0,08907 (-40,3%) | 4,3918 | 0,17431 (-42,5%) |

Resultados del modelo profesor reportados en la model card: Terminal-Bench 2.1 80,90%, DeepSWE v1.1 62,83%, GPQA-Diamond 87,98% avg@5. No se detallan en el extracto los resultados de estos benchmarks para la variante cuantizada.

## Requisitos de hardware

- VRAM estimada: 15,45 GiB para osmos35b-Q2_0-QAT-Q8_0.gguf y 17,96 GiB para osmos35b-Q2_0-QAT-BF16.gguf, más overhead de contexto y caché KV.
- GPUs recomendadas: 16-24 GB para la variante Q8_0 (RTX 4090, RTX 4080, A5000, L4 de 24 GB); 24-32 GB o más para la variante BF16 (RTX 3090/4090 de 24 GB con margen ajustado, A6000, L40S, A100 40 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en plataformas de memoria unificada como Strix Halo; en GPUs de 16 GB la variante Q8_0 queda muy justa y requiere contexto reducido.
- Opciones de despliegue: libosmos v0.26.1+ (motor de referencia, con soporte de QUANT_BF16R WMMA prefill y --stream-ngram para Engram), y cualquier runtime GGUF compatible con la rejilla Q2_0 y FP8_128; no se confirma compatibilidad con llama.cpp, vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que la variante Q8_0 densa reduce aproximadamente a la mitad el ancho de banda de decodificación densa frente a BF16 y es 7,1 GB más pequeña que UD-Q4_K_M, lo que se traduce en mayor velocidad de decodificación, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / tamaño | Rendimiento reportado |
|---|---|---|---|---|---|
| osmos35b-Q2_0-QAT (este) | 35,896 mil M | no disponible | apache-2.0 | GGUF 15,45 / 17,96 GiB | PPL general 5,2497; Terminal-Bench 2.1 80,90% (profesor) |
| osmos35b (FP8 teacher) | 35,896 mil M | no disponible | apache-2.0 | FP8, 39,8 GB | PPL general 5,1164; GPQA-Diamond 87,98% |
| Qwen4-35B-A3B-FP8 | 35,896 mil M (A3B activos) | no disponible | no disponible | FP8, 39,8 GB | PPL general 5,3396 |
| Qwen4-35B-A3B-GGUF (unsloth) | 35,896 mil M | no disponible | no disponible | GGUF con Engram BF16 | no disponible |

La comparación se limita a las variantes de la misma familia Qwen4-35B-A3B presentes en la información; no se dispone de datos de benchmarks de modelos de otros autores para contrastar.

## Limitaciones y advertencias

- Idiomas declarados únicamente inglés y chino; el rendimiento en castellano no está validado y probablemente sea inferior.
- La cuantización Q2_0 en 34 capas introduce una pérdida medible: el KL frente al profesor FP8 es 0,08907 en kl_text y 0,17431 en held, y la perplejidad en nginx y libuv es entre un 1,9% y un 3,0% peor que el FP8 bruto.
- Riesgo de alucinación inherente a un modelo de 35.900 millones de parámetros destilado; no se han publicado evaluaciones de factualidad ni de sesgos.
- El paquete es solo texto: se omite model.visual.*, por lo que no hay capacidades de visión.
- Requiere libosmos v0.26.1+ para aprovechar las optimizaciones previstas (QUANT_BF16R, --stream-ngram); otros runtimes pueden no soportar la rejilla Q2_0 o FP8_128 y fallar al cargar.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del tokenizer de Qwen4-35B-A3B antes de producción.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validación independiente de la comunidad; los resultados provienen exclusivamente de la model card del autor.
- El uso de la tabla Engram requiere descargar un archivo externo de unsloth/Qwen4-35B-A3B-GGUF y configurar streaming desde SSD, lo que añade complejidad operativa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mrsirg97-rgb/osmos35b-GGUF
- Modelo base: https://huggingface.co/mrsirg97-rgb/osmos35b
- Repositorio libosmos: https://github.com/mrsirg97-rgb/libosmos
- Engram de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
