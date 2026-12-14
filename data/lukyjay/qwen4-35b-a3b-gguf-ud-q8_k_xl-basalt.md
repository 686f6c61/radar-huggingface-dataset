# lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta ficha corresponde a un empaquetado nativo en formato `.basalt` del GGUF UD-Q8_K_XL de Unsloth, publicado por el usuario lukyjay bajo el nombre `Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT`, que incorpora el proyector de visión oficial en BF16, un borrador DFlash 2 para decodificación especulativa y una ventana de contexto de 256K tokens.

El pack está orientado a maximizar la fidelidad respecto al modelo base BF16 y la recuperación de información en contextos largos, sacrificando velocidad frente a alternativas como NVFP4 o MXFP8. Según los datos del autor, el pack Q8 alcanza un 59,4% de recall en NoLiMa 2-hop a 230K de contexto (frente al 51,6% de NVFP4) y un acuerdo top-1 con BF16 del 95,72%, con una perplejidad solo un 0,71% superior al modelo original. Requiere el motor Basalt v0.7.1 o superior sobre GPU NVIDIA Blackwell.

La relevancia de este empaquetado radica en que permite ejecutar un modelo MoE multimodal de 35B en GPUs de consumo (probado en una RTX 5060 Ti de 16 GB con 128 GB de RAM DDR5), manteniendo un contexto efectivo de 256K tokens y capacidades de visión, algo habitualmente restringido a hardware de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con 40 capas; 30 capas con Gated DeltaNet y 10 con KV cache |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, segun el sufijo A3B) |
| Longitud de contexto | 256K tokens (262.144; soporta hasta 512K con KV en INT8) |
| Tipos de cuantizacion | UD-Q8_K_XL (Q8_0 en densos y expertos enrutados); comparado con NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack nativo construido desde GGUF UD-Q8_K_XL) |
| Proyector de vision | BF16 multimodal oficial |
| Decodificacion especulativa | RadixArk DFlash 2 (BF16, single-GPU) |
| Motor requerido | Basalt v0.7.1 o superior |
| Hardware GPU | NVIDIA Blackwell |
| Tamano del repositorio | 61,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 40 capas, de las cuales 30 utilizan Gated DeltaNet (una variante de atención lineal/SSM que no requiere KV cache) y solo 10 mantienen KV cache tradicional. Esta hibridación reduce drásticamente el coste de memoria del contexto largo: con 16 GB de VRAM, el KV cache en FP16 a 256K ocupa unos 5,2 GiB, y en INT8 a 512K unos 5,2 GiB. El pack añade el proyector de visión oficial en BF16 y un borrador DFlash 2 para decodificación especulativa en una sola GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que la model card del empaquetado no los detalla. La innovación técnica destacable de este pack es la combinación de cuantización Q8_0 con el motor Basalt, que permite descargar los expertos enrutados a RAM del sistema (`ple-io: ram`) mientras mantiene los pesos calientes en VRAM, logrando una fidelidad cercana a BF16 (95,72% de acuerdo top-1, +0,71% de perplejidad) a costa de aproximadamente el doble de tiempo de ejecución frente a NVFP4.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo configurable (`reasoning-effort`: high, xhigh).
- Procesamiento multimodal image-text-to-text mediante el proyector de visión BF16 oficial.
- Comprensión de contexto largo: ventana de 256K tokens con recall medido a 230K (NoLiMa 2-hop).
- Decodificación especulativa con DFlash 2 para acelerar la generación.
- Soporte de gramáticas (`grammar: true`) para salidas estructuradas.
- Caché de conversación persistente en disco y slots configurables para sesiones multi-turno.
- Cambio entre modelos en caliente mediante configuración multi-modelo (por ejemplo, alternar con Qwen3.8 Flash Next).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes o codebases de hasta 256K tokens manteniendo un recall del 59,4% en pruebas de aguja a 230K, lo que lo hace adecuado para resúmenes y extracción de información en documentos muy largos.
- Revisión de código en pipelines de CI/CD: con la configuración multi-modelo documentada, el pack se usa junto a Qwen3.8 Flash Next para revisiones de código, aprovechando su contexto largo y su fidelidad cercana a BF16 en tareas de razonamiento.
- Asistentes con memoria de conversación persistente: la caché de conversación en disco (8 slots, mínimo 8.192 tokens) permite mantener sesiones multi-turno largas sin reprocesar el historial completo.
- Procesamiento de imágenes con descripción textual: el pipeline image-text-to-text con proyector BF16 habilita tareas de captioning, VQA y extracción de información de capturas o diagramas.
- Despliegue en estaciones de trabajo con GPU de consumo: probado en RTX 5060 Ti de 16 GB con 128 GB de RAM, permite servir un MoE de 35B en hardware asequible descargando expertos a RAM.
- Generación estructurada con gramáticas: el soporte de `grammar: true` lo hace apto para producir JSON o formatos estrictos en integraciones de API.
- Investigación en cuantización y evaluación de fidelidad: el pack incluye benchmarks comparativos (NoLiMa, Basalt Quality Suite) que lo convierten en referencia para estudiar el impacto de Q8 frente a NVFP4/MXFP8.

## Benchmarks y rendimiento

Long-context recall (NoLiMa 2-hop, 230K, 64 ejecuciones por modelo, RTX 5060 Ti 16 GB + 128 GB DDR5, Basalt v0.7.1, `ple-io: ram`, DFlash 2):

| Modelo | Cuantizacion | 50% profundidad | 90% profundidad | Combinado |
|---|---|---|---|---|
| Qwen4-35B-A3B (este pack) | UD-Q8_K_XL | 18/32 (56,3%) | 20/32 (62,5%) | 38/64 (59,4%) |
| Qwen4-35B-A3B | NVFP4 | 16/32 (50,0%) | 17/32 (53,1%) | 33/64 (51,6%) |
| Qwen3.8-Flash-Next | UD-Q6_K_XL | 17/32 (53,1%) | 7/32 (21,9%) | 24/64 (37,5%) |
| Qwen3.8-Flash-Next | UD-Q5_K_XL | 15/32 (46,9%) | 9/32 (28,1%) | 24/64 (37,5%) |
| Qwen3.8-Flash-Next | UD-Q4_K_XL | 14/32 (43,8%) | 9/32 (28,1%) | 23/64 (35,9%) |

Tiempo medio por ejecución: 105,3 s (Q8) frente a 51,6 s (NVFP4). Longitud media de completado: 3.024 frente a 3.348 tokens. El pack Q8 resolvió 11 prompts que NVFP4 falló; NVFP4 resolvió 6 que el Q8 falló.

Fidelidad de cuantización (Basalt Quality Suite v2, 410 conversaciones, 201.448 filas, `max_context=5120`, 7 omitidas):

| Metrica | Este pack (Q8) | Basalt MXFP8 | Basalt NVFP4 |
|---|---|---|---|
| Recall 230K (NoLiMa 2-hop) | 59,4% | Proximamente | 51,6% |
| Recall 90% profundidad | 62,5% | Proximamente | 53,1% |
| Acuerdo top-1 con BF16 | 95,72% | 95,37% | 93,67% |
| Perplejidad vs BF16 | +0,71% | +1,2% | +4,7% |
| Velocidad a 230K | ~2x mas lento | Proximamente | baseline |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack está probado en 16 GB de VRAM (RTX 5060 Ti). El KV cache a 256K ocupa ~2,6 GiB en INT8 o ~5,2 GiB en FP16; a 512K, ~5,2 GiB en INT8 o ~10,3 GiB en FP16.
- RAM del sistema: 128 GB recomendados con `"ple-io": "ram"` (~47-52 GiB para expertos Q8_0 enrutados, ~20,3 GiB para la tabla PLE, más cachés y checkpoints). Con menos de 64-96 GB libres, usar `"ple-io": "direct"`.
- GPU recomendadas: NVIDIA Blackwell (arquitectura requerida por Basalt v0.7.1+). Probado en RTX 5060 Ti 16 GB con Intel Core Ultra 5 225 y 128 GB DDR5.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB con suficiente RAM del sistema.
- Opciones de despliegue: motor Basalt v0.7.1 o superior (servidor HTTP integrado en el puerto 10000); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: ~105,3 s por ejecución en NoLiMa a 230K (Q8) frente a 51,6 s (NVFP4), aproximadamente 2x más lento. Las mediciones son direccionales porque durante las pruebas corrían modelos de transcripción en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NoLiMa 230K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-Q8_K_XL (este pack) | 35B MoE (3B activos) | 256K (hasta 512K INT8) | 59,4% combinado | Apache 2.0 | Basalt, `.basalt` |
| Qwen4-35B-A3B NVFP4 | 35B MoE (3B activos) | 256K | 51,6% combinado | Apache 2.0 | Basalt, `.basalt` |
| Qwen4-35B-A3B MXFP8 | 35B MoE (3B activos) | 256K | Proximamente | Apache 2.0 | Basalt, `.basalt` |
| Qwen3.8-Flash-Next UD-Q6_K_XL | no disponible | 256K | 37,5% combinado | no disponible | Basalt, `.basalt` |

El pack Q8 supera a NVFP4 en 7,8 puntos porcentuales de recall combinado y a Qwen3.8 Flash Next (Q6) en 21,9 puntos, a cambio de aproximadamente el doble de tiempo de ejecución.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell y el motor Basalt v0.7.1+; no es portable a otros motores de inferencia documentados.
- El formato `.basalt` no es estándar (no es GGUF directo ni safetensors), lo que limita la interoperabilidad con herramientas habituales.
- Velocidad aproximadamente 2x inferior a NVFP4 en contexto largo; para máximo throughput el autor recomienda NVFP4.
- Consumo de RAM elevado: 128 GB recomendados para mantener los expertos enrutados en memoria del sistema.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks generales de razonamiento o código publicados para este pack.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Las mediciones de latencia son direccionales (había modelos de transcripción en CPU durante las pruebas).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias del motor Basalt deben verificarse por separado.
- El contexto de 512K requiere KV en INT8 y satura 16 GB de VRAM en FP16.

## Enlaces

- Hugging Face: https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Unsloth (GGUF UD-Q8_K_XL): no disponible en la información proporcionada
- Motor Basalt: no disponible en la información proporcionada
- Paper NoLiMa: no disponible en la información proporcionada
