# 1bit-MONSTER/Zamba-7B-v1-GGUF

## Resumen

Zamba-7B-v1-GGUF es la conversión a formato GGUF del modelo Zamba-7B-v1 de Zyphra, un transformer híbrido que combina bloques de espacio de estados (Mamba) con un único bloque de atención compartido entre todas las capas. El repositorio lo publica el usuario 1bit-MONSTER como parte de su catálogo de modelos cuantizados para el motor 1bit, que ejecuta GGUF sobre su fork de llama.cpp. El modelo base tiene 7.232.490.496 parámetros y licencia Apache 2.0.

La relevancia de esta ficha radica en dos aspectos: por un lado, Zamba-7B-v1 es una arquitectura híbrida SSM-atención que reduce el coste de atención a un solo bloque compartido, lo que la hace interesante para despliegues con memoria limitada; por otro, el repositorio documenta de forma inusualmente detallada el proceso de conversión, incluyendo la corrección de un bug upstream en el tokenizador (`LlamaHfVocab`) que afectaba a modelos BPE con `tokenizer.json` únicamente, y mediciones de calidad (KLD frente a BF16) y velocidad de inferencia en hardware concreto (AMD Ryzen AI Max+ 395, Strix Halo).

El repositorio publica únicamente el archivo `Zamba-7B-v1-Q8_0.gguf` (7484 MiB), aunque el autor recomienda `Q6_K` (6943 MiB) como el archivo más pequeño que cumple su umbral de calidad (KLD medio ≤ 0.03 y mismo top-1 ≥ 95 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba (SSM) + atención, con un único bloque de atención compartido entre capas |
| Parametros totales | 7.232.490.496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (publicado en este repo); Q6_K (recomendado por el autor, no publicado aquí) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Zyphra/Zamba-7B-v1) |

## Arquitectura y entrenamiento

Zamba-7B-v1 es un modelo híbrido que combina capas de espacio de estados (Mamba) con un bloque de atención que se comparte entre todas las capas, en lugar de replicar atención en cada una. Esta decisión reduce el número de parámetros dedicados a atención: el bloque compartido se almacena una sola vez en el checkpoint, y duplicarlo ingenuamente inflaría el recuento en aproximadamente 4.600 millones de parámetros. La conversión a GGUF requirió manejar particularidades de la arquitectura: `in_proj` intercala filas `[x, gate]`, y `ssm_n_group` debe permanecer en 0 para evitar inflar el estado de convolución.

El repositorio no documenta datos de entrenamiento del modelo base (número de tokens, composición del dataset, ni si hubo RLHF/DPO). La información disponible se centra en el proceso de conversión y cuantización: los pesos originales se descargaron en la revisión `b8c9e7ede2f6`, se convirtieron a BF16 GGUF (13.821 MiB, 784 tensores) y cada variante se cuantizó desde ese BF16 con `llama-quantize`. La validación incluyó 96/96 de acuerdo de tokens en teacher-forcing frente a transformers en FP32 sobre CPU. Además, se corrigió un bug upstream en `LlamaHfVocab` que puntuaba todos los merges como -1000, haciendo que los merges BPE se resolvieran en orden arbitrario; antes del arreglo solo 318/1500 líneas de wikitext hacían round-trip correctamente, y después 1500/1500.

## Capacidades

- Generación de texto autoregresiva con arquitectura híbrida SSM-atención.
- Razonamiento y generación de código: capacidades heredadas del modelo base Zyphra/Zamba-7B-v1, no detalladas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- Capacidad especial: el bloque de atención compartido reduce el coste computacional de atención frente a un transformer denso equivalente.
- Compatibilidad con endpoints: el repositorio está marcado como `endpoints_compatible`.

## Casos de uso

- Despliegue en hardware con memoria unificada: el archivo Q8_0 (7484 MiB) cabe en equipos como AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada, donde el autor midió 100,54 tok/s de prefill a 512 tokens y 11,40 tok/s de decodificación, lo que permite ejecutar el modelo localmente sin GPU dedicada de gran VRAM.
- Investigación de arquitecturas híbridas SSM-atención: el repositorio documenta los detalles de conversión (bloque de atención compartido, intercalado de `in_proj`, `ssm_n_group`) y sirve como referencia para quienes quieran portar Zamba a otros runtimes o estudiar el comportamiento de la arquitectura.
- Evaluación de cuantización con métricas de fidelidad: el autor publica KLD medio frente a BF16 (0,000962 para Q8_0, 0,002685 para Q6_K) y porcentaje de mismo top-1 (97,97 % y 97,16 %), útil para decidir qué cuantización usar en producción según el presupuesto de memoria y la pérdida de calidad aceptable.
- Integración en pipelines con llama.cpp: al ser GGUF compatible con el fork de llama.cpp del motor 1bit, puede servirse mediante `1bit serve -m Zamba-7B-v1-Q8_0.gguf --device hrx` y consumirse a través de una API compatible con endpoints.
- Prototipado de asistentes de texto en local: con 7,2B parámetros y licencia Apache 2.0, es adecuado para experimentar con generación de texto en entornos de desarrollo sin restricciones de licencia comercial.
- Benchmarking de rendimiento en GPUs integradas: las mediciones publicadas (pp512, pp4096, tg128) permiten comparar el rendimiento de la ruta GGUF en Strix Halo frente a otras arquitecturas y cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí publica métricas de fidelidad de cuantización y velocidad de inferencia:

| Metrica | Zamba-7B-v1-Q8_0.gguf |
|---|---|
| Tamano | 7484 MiB |
| KLD medio vs BF16 | 0,000962 |
| Mismo top-1 | 97,97 % |
| Prefill pp512 (HRX) | 100,54 tok/s |
| Prefill pp4096 (HRX) | 89,14 tok/s |
| Decode tg128 (HRX) | 11,40 tok/s |
| Temperatura | 63 C |

Mediciones adicionales en Strix Halo (AMD Ryzen AI Max+ 395, Radeon 8060S) con `llama-bench -p 512 -n 128 -r 3`: pp512 289 ± 22 tok/s y tg128 14 ± 0,2 tok/s para Q8_0 en una ejecución posterior; para Q6_K, pp512 305 ± 52 tok/s y tg128 16,2 ± 0,04 tok/s. El autor señala que la decodificación es más lenta que en un transformer denso de tamaño comparable porque el escaneo SSM de Zamba v1 no ha recibido la misma optimización en Vulkan que su hermano Zamba2.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 7484 MiB en disco; en memoria unificada o VRAM se necesita aproximadamente esa cantidad más el overhead del runtime. El Q6_K recomendado ocupa 6943 MiB.
- GPU recomendadas: el autor valida en AMD Ryzen AI Max+ 395 (Radeon 8060S, Strix Halo) con memoria unificada. No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM para Q8_0 (7484 MiB) o 7 GB para Q6_K, aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: motor 1bit (`1bit serve -m Zamba-7B-v1-Q8_0.gguf --device hrx`), fork de llama.cpp del proyecto 1bit-MONSTER, y presumiblemente llama.cpp estándar si soporta la arquitectura Zamba (no confirmado en la información disponible).
- Latencia y throughput: ver tabla de benchmarks; en Strix Halo, decodificación entre 11,40 y 16,2 tok/s según cuantización y ejecución, y prefill entre 100,54 y 305 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zamba-7B-v1-GGUF (este) | 7,23B | No disponible | Apache 2.0 | GGUF en este repo | Híbrido Mamba + atención compartida |
| Zamba2 (mencionado por el autor) | No disponible | No disponible | No disponible | No disponible | El autor indica que su escaneo SSM tiene optimizaciones Vulkan que Zamba v1 no tiene |
| Transformer denso de ~7B | ~7B | No disponible | Variable | Variable | El autor señala que la decodificación de Zamba v1 es más lenta que en un transformer denso comparable en Strix Halo |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo de 7B, existe riesgo, pero no hay evaluación publicada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en el repositorio.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base Zyphra/Zamba-7B-v1.
- Caveat importante: los GGUF convertidos antes del arreglo del bug de `LlamaHfVocab` necesitan reconvertirse; este repositorio indica que su conversión es posterior al arreglo.
- Caveat de rendimiento: la decodificación es más lenta que en transformers densos comparables en el hardware medido, porque el escaneo SSM de Zamba v1 no está optimizado en Vulkan.
- Caveat de cuantización: el repositorio solo publica Q8_0; el autor recomienda Q6_K como el archivo más pequeño que cumple su umbral de calidad, pero no está incluido aquí.
- Caveat de arquitectura: duplicar el bloque de atención compartido infla el recuento de parámetros en ~4,6B; cualquier conversión debe manejar este detalle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba-7B-v1-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba-7B-v1
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Documentación de la familia Zyphra en el motor: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Catálogo de familias del autor: https://huggingface.co/1bit-MONSTER#families
