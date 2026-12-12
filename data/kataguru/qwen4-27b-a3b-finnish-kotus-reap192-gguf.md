# kataguru/Qwen4-27B-A3B-Finnish-Kotus-REAP192-GGUF

## Resumen

Kataguru Qwen4-27B-A3B Finnish-Kotus REAP-192 es una variante podada y cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, adaptada al finlandés y a dominios de automatización industrial (PLC, CNC, IEC 61131-3) por el investigador independiente Jari Katajisto (Kataguru Research). El modelo parte de una arquitectura MoE con capacidades de visión (image-text-to-text) y aplica una poda estructurada de expertos denominada REAP-192, que reduce de 256 a 192 expertos enrutados por capa en las 40 capas del decodificador y en la capa MTP-40, eliminando únicamente los 64 expertos de menor saliencia para finlandés e inglés.

El resultado es un modelo de 27,6B parámetros no-PLE (3,0B activos) más una tabla PLE de 20,48B en la capa 1, empaquetado en GGUF con cuantizaciones de 2 bits (IQ2_S / IQ2_XS) para caber en GPUs de consumo de 12 GB de VRAM, como la RTX 3060 12 GB o la RTX 4070. Incluye visión nativa mediante `mmproj-Q8_0` y decodificación especulativa MTP en la capa 40, con velocidades reportadas de 254-274 tok/s.

Es relevante porque demuestra que un MoE de gran tamaño con capacidades multimodales puede ejecutarse íntegramente en GPU de consumo manteniendo un rendimiento en código estadísticamente equivalente al modelo completo de 35B, a costa de una degradación notable en la fluidez del finlandés por la cuantización agresiva a 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (GDN/QSA/GR), visión ViT y capa MTP para decodificación especulativa |
| Parametros totales | 48.116.926.336 (según safetensors); 27,6B no-PLE + 20,48B PLE en capa 1 |
| Parametros activos | 3,0B (no-PLE) |
| Longitud de contexto | Hasta 32K verificado en telemetría (16K y 32K con KV `q4_0` + MTP) |
| Tipos de cuantizacion | IQ2_S, IQ2_XS (expertos enrutados a 2,2-2,5 bits); resto hasta Q6_K; PLE en IQ4_NL; visión en Q8_0 (`mmproj`) |
| Idiomas soportados | Inglés (en), finlandés (fi) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `mmproj-Q8_0` para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de tipo vision-language con 40 capas de decodificador, 256 expertos enrutados por capa y 512 neuronas intermedias por experto, además de una tabla PLE (probablemente "Per-Layer Embedding" o módulo de n-gramas) de 20,48B parámetros alojada en la capa 1. La variante Finnish-Kotus añade ajuste fino sobre datos finlandeses (referencia a Kotus, el centro de investigación del finlandés) y datos de automatización industrial (PLC, CNC, IEC 61131-3). Sobre esa base, Kataguru aplica la poda REAP-192: elimina los 64 expertos de menor saliencia (medida como `p_e * ||h_e||_2` en BF16) por capa, conservando el 96,76% de la "energía" bilingüe/código/STEM/visión y el 97,54% de la energía de la capa MTP-40, sin fusionar expertos y manteniendo intactas las 512 neuronas intermedias de cada experto conservado.

La cuantización se realizó con una imatrix bilingüe específica de REAP-192 (100 chunks, con `--nextn --process-output`), limitando el techo a Q6_K, con hyper-conexiones GR de 4 streams en BF16 y PLE en IQ4_NL para CPU/mmap (0 GiB de VRAM). Se preservan bit a bit los 333 tensores del ViT de visión, la tabla PLE de n-gramas, los expertos compartidos y el `chat_template.jinja` original. La model card menciona "selective uncensoring" mediante Kataguru-ATLAS v3, así como dos papers en Zenodo sobre el proceso. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés y finlandés.
- Generación y ejecución de código: HumanEval 87,20%, HumanEval+ 82,32% y FI-Coder-Exec-20 (low) 65,0% según la model card.
- Capacidades de visión nativa (image-text-to-text) mediante `mmproj-Q8_0`, incluyendo OCR verificado en la telemetría.
- Decodificación especulativa MTP (Multi-Token Prediction) en la capa 40, con 254-274 tok/s reportados.
- Soporte de dominios de automatización industrial: PLC, CNC, IEC 61131-3.
- Etiquetas think para modo de razonamiento (según la model card, "deep-thinking" localizado en MoE).
- Capacidades multilingües limitadas a inglés y finlandés; el resto de idiomas fue podado.
- "Selective uncensoring" según la model card (no se detalla el alcance).
- No se confirma soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de código en producción para Python: con HumanEval 87,20% y HumanEval+ 82,32%, puede integrarse en pipelines de CI/CD para generación y verificación de tests ejecutables, con un rendimiento estadísticamente equivalente al modelo completo de 35B (McNemar p = 0,845 en n = 184).
- Programación de autómatas PLC y CNC: el ajuste fino sobre IEC 61131-3 y dominios industriales permite generar lógica de control y documentación técnica en este lenguaje específico.
- Atención al cliente en finlandés: el modelo mantiene un 66,00% en Kotus-Unseen-200 (IQ2S), 13 puntos por encima del modelo completo en su versión Step 1A v1.3, adecuado para conversaciones multi-turno con contexto de hasta 32K tokens.
- Procesamiento de documentos técnicos con OCR: la visión nativa con `mmproj-Q8_0` permite extraer texto de esquemas eléctricos, planos o manuales industriales escaneados.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 12 GB de VRAM (RTX 3060 12 GB, 4070, 4070 Super, 5070), es viable en entornos de desarrollo locales sin infraestructura de servidor.
- Generación de código asistida en local con llama.cpp, LM Studio u Ollama: los tags del repo indican compatibilidad con estas herramientas, útil para entornos con requisitos de privacidad.
- Traducción y redacción técnica inglés-finlandés en documentación de producto, aprovechando el ajuste bilingüe.

## Benchmarks y rendimiento

| Benchmark | REAP192-12GB-IQ2S | APEX-16GB (35B completo) | APEX-Medium (4-bit) |
|---|---|---|---|
| Código ejecutable (n = 184) | 80,43% (148/184) | 81,52% (p = 0,845) | no disponible |
| HumanEval | 87,20% | no disponible | no disponible |
| HumanEval+ | 82,32% | no disponible | no disponible |
| FI-Coder-Exec-20 (low) | 65,0% | no disponible | 65,0% (p = 1,000) |
| Kotus-Unseen-200 (off), IQ2S | 66,00% (132/200) | 53,0% (Step 1A v1.3) | no disponible |
| Kotus-Unseen-200 (off), IQ2XS | 65,00% (130/200) | 53,0% (Step 1A v1.3) | no disponible |
| Retención de energía REAP (bilingüe/código/STEM/visión) | 96,76% | 100% | no disponible |
| Retención de energía MTP-40 | 97,54% | 100% | no disponible |

Telemetría de rendimiento en llama.cpp b13029 sobre RTX 5090: `pp512`/`tg128` y velocidad MTP de 254-274 tok/s (los valores exactos de pp512/tg128 no están completos en la información disponible).

## Requisitos de hardware

- VRAM estimada: 10,97-11,17 GiB (IQ2S a 16K-32K con KV `q4_0` + MTP) y 10,51-10,71 GiB (IQ2XS a 16K-32K); 11,52 GiB con visión `mmproj-Q8_0` en IQ2XS.
- Tamaño en disco: 20,84 GiB para `APEX-12GB-IQ2S` (incluye 10,73 GiB de PLE en CPU/mmap, que no consume VRAM).
- GPUs objetivo: RTX 3060 12 GB, RTX 4070, RTX 4070 Super, RTX 5070. Verificado en RTX 5090 para la telemetría.
- Cabe en GPU de consumo de 12 GB; para 4 bits (APEX-Medium) se recomienda un mínimo de 22 GB de VRAM.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (según tags); versiones NVFP4 para SGLang en el repo hermano.
- Throughput: 254-274 tok/s con MTP en RTX 5090 según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru Qwen4-27B-A3B REAP-192 (este) | 27,6B no-PLE + 20,48B PLE | 3,0B | 32K | Apache-2.0 | GGUF, 12 GB VRAM |
| Qwen4-35B-A3B Finnish-Kotus APEX-16GB | 35B | 3,0B | no disponible | Apache-2.0 | GGUF, 16 GB VRAM |
| Qwen4-35B-A3B Finnish-Kotus APEX-Medium | 35B | 3,0B | no disponible | Apache-2.0 | GGUF 4-bit, ≥22 GB VRAM |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3,0B | no disponible | Apache-2.0 | BF16 |

Los tres primeros son variantes del mismo linaje; no se dispone de datos de benchmarks frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits (IQ2_S / IQ2_XS) degrada notablemente la fluidez, gramática y naturalidad del finlandés frente a la versión de 4 bits APEX-Medium; la propia model card lo advierte.
- Solo soporta inglés y finlandés; los expertos de otros idiomas fueron eliminados en la poda.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones específicas.
- La poda REAP elimina el 3,24% de la energía bilingüe y el 2,46% de la MTP-40, con posible impacto en tareas no cubiertas por los benchmarks.
- El "selective uncensoring" puede producir respuestas sin los filtros habituales; requiere evaluación propia antes de uso en producción orientada al público.
- El PLE de 20,48B en IQ4_NL se ejecuta en CPU/mmap; el rendimiento depende del ancho de banda de memoria del sistema, no solo de la GPU.
- Licencia Apache-2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen4-35B-A3B.
- No se confirma soporte de tool calling ni de agentes multi-paso; verificar antes de diseñar pipelines que dependan de ello.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-27B-A3B-Finnish-Kotus-REAP192-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4
- Variante GGUF completa: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF
- Paper I (Zenodo, concepto): https://doi.org/10.5281/zenodo.24850888
- Paper I (v1.1.0): https://doi.org/10.5281/zenodo.24964375
- Paper II (Zenodo, concepto): https://doi.org/10.5281/zenodo.24967282
- Paper II (v1.0.1): https://doi.org/10.5281/zenodo.24967532
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
