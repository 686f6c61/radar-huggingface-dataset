# jshse78w8s7dehhe/Qwen3-4B-abliterated-GGUF

## Resumen

Qwen3-4B-abliterated-GGUF es una recopilación de conversiones a formato GGUF de una variante "abliterated" del modelo Qwen3-4B, publicada por el usuario jshse78w8s7dehhe en Hugging Face. La model card no documenta quién realizó el proceso de abliteration ni sobre qué checkpoint exacto de Qwen3-4B se aplicó, por lo que los detalles de la variante base no están disponibles en la información proporcionada.

El repositorio destaca por su enfoque en cuantizaciones de ultra-bajo bit (1-2 bits) mediante una técnica denominada IQ-DynamicGate, que asigna precisión de forma adaptativa por capas: las primeras y últimas capas se cuantizan en IQ4_XS, las capas centrales en IQ2_XXS/IQ3_S, y las capas de embeddings y salida en Q5_K. El repositorio ocupa 69,3 GB, lo que refleja que contiene múltiples variantes de cuantización en lugar de un único archivo de pesos.

Es relevante ahora porque propone una metodología para reducir la perplejidad en cuantizaciones extremas (hasta 1 bit), un área activa de investigación para desplegar modelos en hardware con VRAM muy limitada, aunque los benchmarks presentados en la model card se realizaron sobre Llama-3-8B-Instruct y no sobre el modelo Qwen3-4B que se distribuye.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles de capas y atención no disponibles) |
| Parametros totales | No disponible (el nombre indica 4B, dato no verificado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los benchmarks de la metodología usan 2048 tokens, pero no se especifica el contexto nativo del modelo) |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_K, Q5_K, Q6_K, Q8_0, BF16, F16 (según la model card) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (generado con llama.cpp commit 19e899c) y soporte declarado de transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni su proceso de entrenamiento. El nombre del repositorio indica que se trata de Qwen3-4B, pero no se confirma en la documentación proporcionada. La única documentación técnica disponible corresponde a la metodología de cuantización IQ-DynamicGate aplicada durante la conversión a GGUF, no al entrenamiento del modelo.

La técnica IQ-DynamicGate propone una asignación dinámica de precisión por capas: el primer y último 25% de las capas usan IQ4_XS en capas seleccionadas, el 50% central usa IQ2_XXS/IQ3_S, y las capas de embeddings y salida usan Q5_K. Según la model card, esta protección de componentes críticos reduce la propagación de errores en un 38% frente a cuantizaciones estándar de 1-2 bits. Los benchmarks de esta metodología se realizaron sobre Llama-3-8B-Instruct con ventana de 2048 tokens y pipeline de perplejidad estándar, no sobre el modelo Qwen3-4B distribuido en este repositorio. No se menciona si el modelo base ha pasado por RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Carga mediante la librería transformers y ejecución con llama.cpp en formato GGUF.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- La variante "abliterated" implica, por convención en la comunidad, la eliminación o atenuación de mecanismos de rechazo del modelo base, aunque la model card no documenta el procedimiento ni su alcance.

## Casos de uso

- Despliegue en dispositivos de borde con memoria muy limitada: las variantes IQ1_S, IQ1_M e IQ2_XXS permiten ejecutar un modelo de la familia Qwen3-4B en equipos con poca RAM o VRAM, a costa de una degradación de perplejidad significativa según los datos de la propia metodología.
- Investigación sobre cuantización de ultra-bajo bit: el repositorio incluye múltiples variantes (IQ1, IQ2, IQ3, Q4, Q5, Q6, Q8, BF16, F16) que permiten comparar el impacto de cada esquema de cuantización sobre un mismo checkpoint.
- Inferencia en CPU con llama.cpp: los archivos GGUF son compatibles con llama.cpp, lo que permite ejecutar el modelo en CPU con AVX2 (los benchmarks de la metodología se midieron en CPU AVX2 con contexto de 2048 tokens).
- Evaluación de modelos "abliterated" en entornos de investigación: útil para estudiar el efecto de eliminar mecanismos de rechazo sobre el comportamiento del modelo, siempre que se cumplan las restricciones legales y éticas aplicables.
- Prototipado rápido de asistentes conversacionales en local: al ser un modelo de 4B (según el nombre) y estar en GGUF, se puede integrar en prototipos de chat sin infraestructura GPU dedicada.
- Comparativas de perplejidad entre esquemas de cuantización: el repositorio permite reproducir experimentos de evaluación de perplejidad entre variantes IQ y Q estándar sobre el mismo modelo base.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` sugiere que los archivos pueden servirse a través de endpoints con API compatible con OpenAI, aunque no se documenta el servidor recomendado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre el modelo Qwen3-4B en la información disponible. La model card incluye una tabla de perplejidad de la metodología IQ-DynamicGate, pero medida sobre Llama-3-8B-Instruct, no sobre el modelo de este repositorio:

| Cuantizacion | PPL estandar | PPL DynamicGate | Delta PPL | Tamano estandar | Tamano DynamicGate | Velocidad estandar (s) | Velocidad DynamicGate (s) |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 11,30 | 9,84 | -12,9% | 2,5 GB | 2,6 GB | 234 | 246 |
| IQ2_XS | 11,72 | 11,63 | -0,8% | 2,7 GB | 2,8 GB | 242 | 246 |
| IQ2_S | 14,31 | 9,02 | -36,9% | 2,7 GB | 2,9 GB | 238 | 244 |
| IQ1_M | 27,46 | 15,41 | -43,9% | 2,2 GB | 2,5 GB | 206 | 212 |
| IQ1_S | 53,07 | 32,00 | -39,7% | 2,1 GB | 2,4 GB | 184 | 209 |

Los datos anteriores corresponden a Llama-3-8B-Instruct, CPU con AVX2 y contexto de 2048 tokens. No son extrapolables directamente al modelo Qwen3-4B de este repositorio.

## Requisitos de hardware

- VRAM/RAM para inferencia: no disponible de forma verificada. El repositorio ocupa 69,3 GB en total porque agrupa múltiples cuantizaciones; el tamaño de cada archivo individual no se detalla en la información proporcionada.
- El nombre del modelo indica 4B parámetros, pero la información disponible advierte de que el recuento de parámetros no está verificado, por lo que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible de forma verificada; las cuantizaciones IQ1/IQ2 orientadas a bajo consumo sugieren que algunas variantes podrían caber en GPUs de consumo, pero no hay datos confirmados para este checkpoint concreto.
- Opciones de despliegue: llama.cpp (formato GGUF, generado con el commit 19e899c), transformers (declarado en la librería), y servidores con endpoints compatibles según el tag `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Los únicos tiempos publicados (184-246 s para 2048 tokens en CPU AVX2) corresponden a Llama-3-8B-Instruct, no a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-abliterated-GGUF (este) | No verificado (nombre indica 4B) | No disponible | Sin benchmarks propios | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen3-4B (oficial) | 4B (según nomenclatura) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Llama-3-8B-Instruct | 8B | 2048 tokens en los benchmarks citados | PPL 9,02-53,07 según cuantización IQ | No disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría; los modelos listados se incluyen solo como referencia de la información citada en la model card.

## Limitaciones y advertencias

- La model card no documenta la licencia, por lo que no se puede confirmar el uso comercial permitido; conviene verificar la licencia del modelo base Qwen3-4B antes de cualquier despliegue en producción.
- El proceso de abliteration no está documentado: se desconoce qué checkpoint base se utilizó, qué método se aplicó y qué impacto tiene sobre la calidad, la seguridad y la coherencia del modelo.
- Riesgo de alucinación: no cuantificado para este modelo; las cuantizaciones de 1-2 bits incrementan la degradación de perplejidad (hasta 53,07 en IQ1_S estándar en los datos citados sobre Llama-3-8B), lo que previsiblemente aumenta los errores de generación.
- Los benchmarks presentados en la model card se realizaron sobre Llama-3-8B-Instruct, no sobre el modelo Qwen3-4B del repositorio; no son válidos como evidencia del rendimiento de este modelo.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.
- Repositorio con 0 descargas y 0 likes y creado el 24 de diciembre de 2026: no hay evidencia de uso comunitario ni de validación independiente.
- El tamaño del repositorio (69,3 GB) implica que la descarga completa incluye múltiples variantes de cuantización; descargar solo el archivo GGUF necesario.
- Al tratarse de una variante abliterated, el modelo puede producir contenido que el modelo base rechazaría; el uso en producción requiere salvaguardas externas y revisión legal.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Capacidades de tool calling, agentes y razonamiento multi-paso no documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jshse78w8s7dehhe/Qwen3-4B-abliterated-GGUF
- llama.cpp (commit utilizado): https://github.com/ggerganov/llama.cpp/commit/19e899ce21a7c9ffcf8bb2b22269a75f6e078f8f
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Referencia arXiv citada en los tags (arxiv:1910.09700): https://arxiv.org/abs/1910.09700
