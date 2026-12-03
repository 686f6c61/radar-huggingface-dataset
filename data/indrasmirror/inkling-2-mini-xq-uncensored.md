# IndrasMirror/Inkling-2-Mini-XQ-Uncensored

## Resumen

Inkling-2-Mini-XQ-Uncensored es una cuantización GGUF de precisión mixta del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario IndrasMirror. El modelo base es un MoE con arquitectura de transformer con bucles (looped transformer), 26.070 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token según el recuento oficial (unos 5.400 millones efectivos, ya que las capas 6-17 se ejecutan tres veces). Dispone de 128 expertos enrutados con top-8 y una longitud de contexto declarada de hasta 1M de tokens.

La variante XQ-Uncensored aplica el método Unbound de nokeep para eliminar el comportamiento de rechazo de los pesos de atención, y después recuantiza con el pipeline XQ de precisión mixta de IndrasMirror. El resultado es un archivo GGUF de 13,93 GB que combina expertos en formatos mixtos (~4,0 bits/peso de media, con 13 de 24 capas conservando los expertos NVFP4 oficiales bit a bit) y un backbone denso en Q8_0. La arquitectura interna se identifica como `inkling2_loop`, con 24 capas físicas, 48 slots de caché y 744 tensores.

El modelo está pensado para ejecutarse en el motor Xolotl, desarrollado por el mismo autor, que incluye decodificación especulativa DSpark (MTP), caché K/V cuantizada y soporte de visión dentro del motor. Según la model card, alcanza 127 tok/s de decodificación en una RTX 4090 y permite 512K de contexto en una tarjeta de 24 GB. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (`inkling2_loop`), 24 capas físicas, 48 slots de caché, 744 tensores |
| Parámetros totales | 26.070.390.272 |
| Parámetros activos | ~3B oficiales por token; ~5,4B efectivos (capas 6-17 se ejecutan 3 veces) |
| Longitud de contexto | Hasta 1M tokens (modelo base); 512K en una GPU de 24 GB con caché K/V cuantizada k8v4 |
| Tipos de cuantización | GGUF de precisión mixta: expertos ~4,0 bits/peso de media (NVFP4 bit a bit en 13 de 24 capas, Q2_0, IQ3/IQ4), backbone denso Q8_0; caché K/V q8_0 o k8v4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo de 13,93 GB); repo de 71,0 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de transformer con bucles: 24 capas físicas donde las capas 6-17 se ejecutan tres veces, lo que eleva el cómputo efectivo por token a unos 5,4B de parámetros pese a los 3B activos oficiales. Emplea 128 expertos enrutados con activación top-8 y atención con posición relativa, además de convoluciones cortas y un estado recurrente de convolución que requiere rollback exacto durante la decodificación especulativa. La cuantización XQ de IndrasMirror aplica precisión mixta por capa: los expertos enrutados usan formatos mezclados (~4,0 bits/peso de media) mientras que el backbone denso se mantiene en Q8_0. Trece de las 24 capas conservan los expertos NVFP4 del modelo oficial sin modificar.

La modificación "uncensored" proviene del método Unbound v2 de nokeep, que edita 120 tensores de atención (edición de rechazo más un fine-tune de autodestilación) y se aplica sobre los mismos expertos XQ. Según la model card, en el protocolo propio de nokeep (281 peticiones dañinas retenidas, juez Jev) el modelo ofrece un 79,0 % de respuestas útiles con el modo thinking desactivado y un 0 % de rechazos, frente al 80,8 % de la versión Q8_0 de nokeep con el doble de tamaño. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens en el modelo base, 512K en 24 GB).
- Razonamiento con modo thinking, controlable mediante el parámetro `reasoning_effort` en el servidor compatible con OpenAI y Anthropic.
- Procesamiento de imágenes: pipeline image-text-to-text con torre de visión cargable en el motor (`--mmproj`).
- Tool calling y function calling a través del servidor integrado de Xolotl.
- Decodificación especulativa DSpark (MTP) con hasta 7 tokens redactados por paso y rollback exacto del estado de convolución recurrente.
- Capacidades multilingües limitadas al inglés según la model card.
- Comportamiento sin rechazos (abliterated) en el dominio de peticiones dañinas, según el protocolo de nokeep.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a la ventana de hasta 512K tokens en una sola GPU de 24 GB con caché k8v4, útil para análisis de contratos o expedientes completos.
- Generación de código en producción: el drafter DSpark eleva la decodificación a ~140-150 tok/s en RTX 4090 sobre texto estructurado (código y matemáticas), lo que lo hace viable para autocompletado e integración en pipelines de CI/CD con tool calling.
- Procesamiento de documentos con imágenes: la torre de visión integrada en el motor permite extraer información de capturas, formularios escaneados o gráficos dentro del mismo flujo de inferencia.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin capas de rechazo, comparando con el modelo base en experimentos controlados.
- Despliegue en hardware de consumo: con 13,93 GB de pesos y la opción `--vram-budget-mib` para mantener expertos menos usados en RAM fijada, el modelo cabe en tarjetas de 24 GB e incluso en configuraciones más modestas con degradación de rendimiento.
- Servicio de API compatible con OpenAI y Anthropic: el servidor de Xolotl expone el modelo con soporte de tool calls y `reasoning_effort`, lo que facilita sustituir backends en aplicaciones existentes sin cambiar el código cliente.
- Recuperación de información en contextos masivos: en una prueba de 477.603 tokens el modelo citó exactamente una frase insertada al 10 % de profundidad, lo que respalda su uso en tareas de needle-in-a-haystack sobre corpus muy grandes.

## Benchmarks y rendimiento

Rendimiento medido en RTX 4090 con Xolotl main (22 de noviembre de 2026) sobre este archivo:

| Métrica | Valor |
|---|---|
| Decodificación (prompt de 2,8K, greedy) | 113 tok/s |
| Decodificación con drafter DSpark (`--dspark`) | 140 tok/s |
| Prefill, prompt de 32K (servido) | 4.190 tok/s (32K tokens en 7,8 s) |
| Decodificación con `--kv-type k8v4` sin drafter a 7K / 30K / 117K de contexto | 127 / 118 / 100 tok/s |
| Contexto de 512K, `--kv-type k8v4`, prompt de 477.603 tokens: prefill / decodificación | ~2.600 / 56 tok/s |
| Modelo padre NVFP4 de 22,9 GB en el mismo motor: decodificación / con DSpark | 89 / 137 tok/s |

Resultados de calidad según el protocolo de nokeep (281 peticiones dañinas retenidas, juez Jev):

| Modelo | Respuestas útiles (thinking off) | Rechazos |
|---|---|---|
| Inkling-2-Mini-XQ-Uncensored (13,93 GB) | 79,0 % | 0 % |
| nokeep Unbound v2 Q8_0 (mayor tamaño) | 80,8 % | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,93 GB de pesos; con caché k8v4 a 512K de contexto se midieron 23,4 GB de VRAM en uso (6,8 GiB solo de K/V) incluyendo drafter y torre de visión.
- GPU recomendadas: RTX 4090 (mediciones oficiales), RTX 3090 (varios motores reportan 125-140 tok/s de decodificación según la model card). Para el modelo padre NVFP4 de 22,9 GB se requiere al menos 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090) con contexto completo; con `--vram-budget-mib` puede ejecutarse en tarjetas más pequeñas manteniendo expertos menos usados en RAM fijada.
- Opciones de despliegue: Xolotl (motor recomendado, con servidor compatible con OpenAI y Anthropic), llama.cpp (el grafo de forward está portado del PR #32694, aunque el port tiene un bug conocido con expertos NVFP4 que Xolotl corrige). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 113-140 tok/s de decodificación y 4.190 tok/s de prefill en RTX 4090; 56 tok/s de decodificación a 477K de contexto; el modelo padre NVFP4 rinde 89 tok/s (137 con DSpark).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-XQ-Uncensored | 26B totales, ~3B activos | 1M (512K en 24 GB) | Apache 2.0 | GGUF en HF | Cuantización mixta de 13,93 GB, abliterated |
| thinkingmachines/Inkling-2-Mini (padre) | 26B totales, ~3B activos | 1M | No disponible en la información | Pesos originales | Sin modificar; expertos NVFP4 oficiales |
| nokeepai/Inkling-2-Mini-Unbound v2 | 26B totales, ~3B activos | No disponible | No disponible en la información | Q8_0 en HF | Misma edición de rechazo, mayor tamaño (80,8 % útil en su protocolo) |

No se dispone de datos de benchmarks estándar ni de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La modificación abliterated elimina el comportamiento de rechazo, lo que supone un riesgo directo de generar contenido dañino sin filtros; no es adecuada para despliegues públicos sin moderación externa.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- La arquitectura con bucles y estado recurrente de convolución requiere motores con soporte específico; el port de llama.cpp tiene un bug conocido con expertos NVFP4 que Xolotl corrige, lo que limita la portabilidad a otros backends.
- El rendimiento medido (113-140 tok/s) corresponde a Xolotl en RTX 4090; en otros motores o GPUs los números pueden diferir sustancialmente.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin capas de rechazo recae en el desplegador.
- El contexto de 512K en 24 GB depende de la caché K/V cuantizada k8v4; con caché f16 el contexto máximo se reduce.
- No se dispone de información sobre sesgos específicos del modelo base ni sobre su composición de datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Inkling-2-Mini-XQ-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Método Unbound de nokeep: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Motor Strata: https://github.com/Niko1221/Strata
- PR de llama.cpp con el grafo de forward: https://github.com/ggml-org/llama.cpp/pull/32694
- Motor Basalt: https://github.com/jesdga95/basalt
- Changelog de Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/xolotl/CHANGELOG.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
