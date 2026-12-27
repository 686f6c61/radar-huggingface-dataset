# kingjones777/Qwen3.6-35B-A3B-SuperRoc-GGUF

## Resumen

Qwen3.6-35B-A3B-SuperRoc-GGUF es una cuantización en formato GGUF del modelo Qwen3.6-35B-A3B de Qwen, publicada por el usuario kingjones777. Se trata de una conversión pensada específicamente para hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) y optimizada para el motor de inferencia local Super Roc, que emplea el formato ROCmFP4 (4 bits orientado a GPUs AMD).

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.505.251.456 parámetros totales, aunque la nomenclatura "A3B" indica aproximadamente 3.000 millones de parámetros activos por token. Incluye bloques recurrentes, cabezas de draft MTP (multi-token prediction) para decodificación especulativa y capacidades de visión mediante un proyector multimodal BF16 separado. El contexto cargado en las pruebas reacha los 131.072 tokens.

La relevancia de esta publicación radica en que ofrece una vía de ejecución local de un modelo MoE de 35B con procesamiento de prompts muy rápido (hasta 1.845 tok/s en p8k) y generación de hasta 195 tok/s en Strix Halo, empleando un formato de cuantización a 4,42 bits por peso (19,63 GB) que mantiene bloques críticos en precisión superior.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes y cabezas MTP (draft especulativo) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (cargado en las pruebas del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits/peso) para expertos, atención y capas recurrentes; Q8_0 para draft head; Q6_K para output head; Q5_K para embedding; FP32 para routers, capas recurrentes y draft head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector multimodal mmproj BF16) |

Bits por peso promedio: 4,42. Tamaño del archivo principal: 19,64 GB. Repositorio total: 20,5 GB.

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 35,5B parámetros totales y unos 3B activos por token ("A3B"). El autor de la cuantización menciona explícitamente capas recurrentes, lo que sugiere un diseño híbrido que combina atención estándar con mecanismos recurrentes, aunque la model card del repositorio no detalla la arquitectura exacta ni el número de capas. El bloque MTP (multi-token prediction) del modelo base se conserva íntegro para habilitar decodificación especulativa en Super Roc.

La cuantización emplea ROCmFP4, un formato de 4 bits desarrollado por el equipo ROCmFPX y adaptado por Super Roc, con escalas compartidas de 1 o 2 por cada 32 pesos. Los routers, las capas recurrentes y la cabezal de draft se mantienen en FP32 (91 MB), y las cabezas de salida y embedding en Q6_K y Q5_K respectivamente. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional con contexto de hasta 131.072 tokens.
- Razonamiento interno con modo "thinking" configurable por petición (activado mediante `chat_template_kwargs.enable_thinking`).
- Capacidad de visión, según las pruebas del autor (resultado "pass" con el proyector mmproj BF16).
- Generación de código: 127,5 tok/s de media en dos prompts de código en Strix Halo.
- Tool calling: 7 de 8 en modo obligatorio y 6 de 8 en modo automático según las pruebas del autor.
- Decodificación especulativa mediante MTP con draft head integrada (Q8_0).
- Prompt caching: 6.961 de 6.986 tokens en caché en el segundo turno de una conversación.
- Soporte de agentes multi-turno mediante Super Roc y compatibilidad con endpoints.
- Idiomas soportados: no disponible.

## Casos de uso

- Ejecución local de un MoE de 35B en Strix Halo (Ryzen AI Max+ 395): el formato ROCmFP4 permite cargar el modelo completo en 128 GB de memoria unificada, manteniendo 4,42 bits por peso y acelerando la inferencia mediante ROCm nativo.
- Asistente de código en local: con 127,5 tok/s de generación de código y 6,96k tokens de prompt cache en el segundo turno, el modelo es adecuado para autocompletado y edición iterativa de código en flujos de desarrollo con privacidad local.
- Chat conversacional con contexto largo: 131.072 tokens de ventana permiten mantener conversaciones documentales extensas o procesar repositorios y documentos completos sin truncar.
- Análisis multimodal de imágenes: el proyector BF16 de 0,9 GB permite pasar imágenes al modelo para descripción, OCR o razonamiento visual (pasa la prueba del autor).
- Agentes con tool calling en local: con 7/8 llamadas obligatorias correctas, es viable construir agentes sencillos que consulten APIs o ejecuten herramientas locales sin salir del equipo.
- Razonamiento con thinking mode activado bajo demanda: útil para tareas matemáticas o de planificación donde se requiere más cálculo interno, activando `enable_thinking` por petición.
- Prototipado en investigación: al publicarse bajo Apache 2.0 y estar integrado en Lemonade (que usa llama.cpp como backend en ROCm), permite experimentar con un MoE de 35B en estaciones de trabajo AMD sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son las de rendimiento de inferencia en Strix Halo (Super Roc 0.20.0, una petición a la vez, medidas el 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 19 s |
| Prompt processing (p1k) | 1.734,7 tok/s |
| Prompt processing (p8k) | 1.845,2 tok/s |
| Generacion (p1k) | 90,4 tok/s |
| Generacion (p8k) | 195,08 tok/s |
| Generacion de codigo (media de 2 prompts) | 127,5 tok/s |
| Tool calls (obligatorio / automatico) | 7/8 / 6/8 |
| Prompt cache turno 2 (cacheados / totales) | 6.961 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 19,64 GB para el archivo Q4 ROCmFP4 más 0,90 GB del proyector mmproj (total ~20,5 GB). Con contexto de 131.072 tokens el consumo de KV cache añade varios GB adicionales.
- Hardware objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada y 128 GB de RAM del sistema; es el único chip con cifras de rendimiento publicadas.
- GPUs AMD adicionales (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la preview "AMD Preview 1". Sin velocidades publicadas todavía.
- Consumidores: no hay datos sobre GPU NVIDIA; en GPUs con menos memoria que el modelo se pueden descargar capas a memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor nativo), Lemonade (con el backend ROCm configurado por `llamacpp.rocm_bin=/opt/superroc/lemonade`), y potencialmente llama.cpp/ggml (el motor Super Roc se construye sobre ggml/llama.cpp).
- Latencia y throughput: ver tabla de benchmarks. En Strix Halo con Super Roc 0.20.0: carga 19 s, generación 90,4 tok/s (p1k) a 195,08 tok/s (p8k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-SuperRoc-GGUF (este) | 35,5B totales / ~3B activos | 131.072 (configurado) | ROCmFP4 + mixto (4,42 b/p) | Apache 2.0 | Strix Halo (gfx1151); preview otras AMD |
| Qwen/Qwen3.6-35B-A3B (original) | 35,5B totales / ~3B activos | no disponible en la info | BF16 por defecto | Apache 2.0 | Multiples |
| Qwen3-30B-A3B (generacion anterior) | 30B totales / ~3B activos | no disponible en la info | Mixto | Apache 2.0 | Multiples |
| Qwen3-32B (denso) | 32B | no disponible en la info | Mixto | Apache 2.0 | Multiples |

La comparativa se basa únicamente en los datos del propio repositorio y en el modelo base referenciado; no hay datos de benchmarks del modelo base en la información disponible.

## Limitaciones y advertencias

- Cuantizacion agresiva: 4,42 bits por peso puede degradar ligeramente la calidad frente a BF16; el formato ROCmFP4 no está reconocido por Hugging Face, por lo que la etiqueta oficial del repositorio puede mostrar un número distinto al real (leer el encabezado del archivo GGUF).
- Hardware restringido: las velocidades publicadas son solo para Strix Halo (gfx1151) con Super Roc; otros GPUs AMD tienen una "preview" sin cifras confirmadas, y no hay datos para GPUs NVIDIA.
- Tool calling no perfecto: 6/8 en modo automático y 7/8 en modo obligatorio, lo que significa que un agente en producción debe validar y reintentar llamadas fallidas.
- Idiomas soportados no documentados en la cuantizacion: no hay garantía explícita del soporte multilingüe del modelo base en este repo.
- Riesgo de alucinacion: sin benchmarks publicados no se puede caracterizar la fiabilidad factual del modelo base ni de la cuantizacion.
- Licencia Apache 2.0 del modelo base permite uso comercial, pero el motor Super Roc y el formato ROCmFP4 tienen sus propias licencias (Super Roc se construye sobre llama.cpp/ggml, MIT); revisar los términos de Super Roc antes de usarlo comercialmente.
- Prompt processing muy rápido (1.734-1.845 tok/s) pero generación dependiente del tamaño de contexto (90 tok/s en p1k frente a 195 tok/s en p8k): rendimiento gauge sensible a la carga de prompt y al uso de prompt caching.
- El bloque MTP conservado para decodificacion especulativa añade 0,90 GB adicionales al archivo principal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingjones777/Qwen3.6-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Preview AMD (RDNA 3/3.5/4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes de otros GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (formato de cuantizacion): https://github.com/charlie12345/ROCmFPX
- Creditos: Carlo Pasquale (@charlie12345), Donato Capitella (@kyuz0)
