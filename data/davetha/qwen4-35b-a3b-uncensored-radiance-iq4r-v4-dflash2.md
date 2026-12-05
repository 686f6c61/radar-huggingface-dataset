# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2

## Resumen

Este repositorio contiene una cuantización de un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado de la familia Qwen4, concretamente una versión "uncensored" (abliterated) del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario davetha. El nombre indica una arquitectura con 35 mil millones de parámetros totales y 3 mil millones activos por token, cuantizada en formato IQ4R-V4 e integrada con un drafter de decodificación especulativa DFlash2 de RadixArk. El resultado es un contenedor optimizado para el runtime Radiance 2.5.0 sobre una única GPU de 32 GB.

El modelo resuelve el problema de ejecutar un MoE de 35B con contexto largo en hardware de consumo profesional, en concreto una Radeon AI PRO R9700 (arquitectura RDNA4 con ROCm). La integración del drafter DFlash2 permite acelerar la decodificación un 29% respecto a la cabeza MTP por defecto, alcanzando medias de 276,9 tokens por segundo en decodificación y prefill de hasta 9.554 tok/s a 2K de contexto. El contexto configurado es de 200K tokens con KV cache en int8.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo abliterated (sin los rechazos del modelo original), una cuantización de 4 bits con rotación para preservar calidad, y decodificación especulativa con drafter de difusión por bloques. Todo ello empaquetado en un único contenedor `.rad` de 42,8 GB con licencia Apache 2.0. El modelo base no dispone de información pública sobre idiomas, pipeline ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con drafter de difusión por bloques DFlash2 |
| Parametros totales | 35B (según denominación del modelo) |
| Parametros activos | 3B (según denominación del modelo, A3B) |
| Longitud de contexto | 200K tokens (configuración de servicio incluida) |
| Tipos de cuantizacion | IQ4R-V4 (4 bits con rotación), lineales del drafter en int8 rotado, KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (runtime Radiance 2.5.0), receta `.recipe`, configuración `.yaml` |
| Tamano del repositorio | 42,8 GB |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Drafter | RadixArk/Qwen4-35B-A3B-Dflash2 (profundidad 7) |
| Hardware objetivo | 1 GPU de 32 GB (p. ej. Radeon AI PRO R9700, RDNA4) |
| RAM de host requerida | ~23 GiB libres, `memlock` ilimitado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, según la nomenclatura del repositorio. Sobre esa base, el autor aplica una cuantización IQ4R-V4 (4 bits con rotación de pesos) y le superpone un drafter de decodificación especulativa DFlash2 entrenado por RadixArk sobre el Qwen4-35B-A3B original. La fusión se realiza con `rad-convert --reuse`, de modo que los pesos base no se recuantizan y los lineales propios del drafter se rotan a int8. El contenedor resultante no incluye la cabeza MTP (multi-token prediction) del modelo original; en su lugar, la decodificación especulativa se realiza con DFlash2 a profundidad 7.

El aspecto "uncensored" o "abliterated" procede del modelo base OpenUncensored, que elimina los mecanismos de rechazo mediante técnicas de abliteration (modificación de direcciones de activación asociadas a la negativa). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable es la integración del drafter de difusión por bloques con ventana adaptativa (`draft-window: adaptive`), que según el autor mantiene su aceleración completa sobre los pesos uncensored y alcanza 276,9 tok/s de decodificación frente a 214,5 tok/s de la cabeza MTP por defecto.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (reasoning) activo según los benchmarks internos del autor.
- Generación de código y edición de ficheros (file_edit), con rendimiento destacado en tareas de código (309 tok/s) y JSON (370 tok/s).
- Matemáticas: el autor reporta una multiplicación exacta en modo greedy (48271 × 9137 = 441052127).
- Tool calling / function calling: el autor verifica una llamada de herramienta OpenAI correcta.
- Recuperación en contexto largo: needle retrieval correcto sobre un prompt de 73.386 tokens en 8,6 s.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo uncensored: el modelo cumple peticiones que el original rechaza (advertencia explícita del autor).
- Decodificación especulativa integrada (DFlash2) para acelerar la inferencia.

## Casos de uso

- Asistencia de código en producción: con 309 tok/s de decodificación en tareas de código y soporte de tool calling, el modelo puede integrarse en pipelines de CI/CD o en asistentes de edición de ficheros (303 tok/s en file_edit) para autocompletar y refactorizar sobre repositorios reales.
- Generación de JSON estructurado: el mayor rendimiento por tarea (370 tok/s) corresponde a la salida JSON, lo que lo hace adecuado para extracción de datos, generación de APIs y rellenado de formularios en backend.
- Razonamiento matemático y verificación: la exactitud en aritmética greedy y los 364 tok/s en matemáticas permiten usarlo en tutores automáticos o validadores de cálculos, con la cautela de que conviene verificar resultados en producción.
- Análisis de documentos largos: con 200K de contexto y prefill de 8.586 tok/s a 64K, es apto para resumir contratos, informes o expedientes completos en una sola pasada (251 tok/s en summarization).
- Atención al cliente multi-turno: el contexto de 200K y los 208 tok/s en chat permiten conversaciones largas con historial extenso, aunque el rendimiento en chat es el más bajo de las tareas medidas.
- Despliegue en una sola GPU de consumo profesional: al caber en 32 GB (Radeon AI PRO R9700) con 23 GiB de RAM de host, sirve para prototipado y despliegue en estaciones de trabajo sin clúster.
- Servicio con concurrencia moderada: el throughput agregado escala de 251 tok/s (1 stream) a 500-502 tok/s (4-8 streams), adecuado para equipos pequeños o entornos de investigación.
- Investigación sobre modelos sin censura: útil para estudiar comportamientos de modelos abliterated y comparar con el original, siempre bajo responsabilidad del usuario.

## Benchmarks y rendimiento

Datos de rendimiento reportados por el autor (una Radeon AI PRO R9700, Radiance 2.5.0, `tp: 1`, KV int8, BetterBench quick, un solo stream):

| Metrica | Valor |
|---|---|
| Decodificación media, DFlash2 adaptive (este yaml) | 276,9 tok/s |
| Decodificación media, cabeza MTP profundidad 2 (por defecto) | 214,5 tok/s (+29% con DFlash2) |
| Chat (mediana) | 208 tok/s |
| Code (mediana) | 309 tok/s |
| File_edit (mediana) | 303 tok/s |
| JSON (mediana) | 370 tok/s |
| Math (mediana) | 364 tok/s |
| Prose (mediana) | 185 tok/s |
| Reasoning (mediana) | 234 tok/s |
| Summarization (mediana) | 251 tok/s |
| Concurrencia 1 / 2 / 4 / 8 (agregado) | 251 / 364 / 500 / 502 tok/s |
| Prefill 2K / 8K / 16K / 32K / 64K | 9.554 / 8.975 / 8.819 / 8.686 / 8.586 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: una GPU de 32 GB (el autor cita la Radeon AI PRO R9700 como referencia; el contenedor ocupa 42,8 GB en disco pero el modelo IQ4R-V4 se sirve en 32 GB).
- RAM de host: ~23 GiB libres, con `memlock` ilimitado (la tabla n-gram y el embedding de tokens se fijan en memoria de host).
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4) con ROCm; no se confirma compatibilidad con otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en una tarjeta de 32 GB; no se indica compatibilidad con tarjetas de 24 GB o menos.
- Opciones de despliegue: runtime Radiance 2.5.0 o superior mediante contenedor Docker (`stilldeadcode/radiance:2.5.0`) con acceso a `/dev/kfd` y `/dev/dri`, grupos `video` y `render` y `seccomp=unconfined`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 185-370 tok/s según tarea; prefill de 8.586-9.554 tok/s según profundidad de contexto; recuperación de needle en 73.386 tokens en 8,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (IQ4R-V4 + DFlash2) | 35B totales / 3B activos | 200K | IQ4R-V4, KV int8 | DFlash2, 276,9 tok/s | Apache 2.0 | 1 GPU 32 GB |
| Uncensored IQ4R-V4 (repo base, sin DFlash2) | 35B / 3B | 200K (config) | IQ4R-V4 | MTP, 214,5 tok/s | Apache 2.0 | 1 GPU 32 GB |
| Uncensored IQ8R + DFlash2 (dos tarjetas) | 35B / 3B | 200K (config) | IQ8R | DFlash2 | Apache 2.0 | 2 GPU |
| Stock IQ4R-V4 + DFlash2 | 35B / 3B | 200K (config) | IQ4R-V4 | DFlash2 | Apache 2.0 | 1 GPU 32 GB |

No se dispone de datos de benchmarks académicos ni de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: elimina los rechazos del original y "cumplirá peticiones que el original rechaza"; el usuario es responsable del uso.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; los datos de rendimiento son del autor y no verificados de forma independiente.
- Idiomas soportados: no disponibles; no se confirma calidad multilingüe.
- Contexto: aunque se configura a 200K, el prefill decae con la profundidad (de 9.554 a 8.586 tok/s) y solo se verifica recuperación en 73.386 tokens.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y éticas del contenido sin censura recaen sobre el usuario.
- Dependencia de hardware y software muy específicos: Radiance 2.5.0, ROCm, RDNA4 y 23 GiB de RAM de host con `memlock` ilimitado; no hay soporte documentado para otros runtimes.
- Sin datos de descargas ni likes (0/0) y creado en diciembre de 2026; no hay validación comunitaria.
- El contenedor no incluye la cabeza MTP; la decodificación especulativa depende exclusivamente de DFlash2.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Build IQ4R-V4 sin drafter: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build IQ8R + DFlash2 (dos tarjetas): https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-DFlash2
- Build stock IQ4R-V4 + DFlash2: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
