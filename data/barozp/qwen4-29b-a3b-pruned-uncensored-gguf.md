# barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-29B-A3B-Pruned-Uncensored-GGUF es una cuantización GGUF de un modelo de lenguaje tipo Mixture-of-Experts (MoE) derivado de Qwen4-35B-A3B, publicado por el usuario barozp en Hugging Face. El autor ha aplicado una poda de expertos enrutados (expert pruning): conserva 205 de los 256 expertos enrutados en cada capa, lo que elimina el 19,9 % de los expertos y reduce el modelo de 35B a 29,31B parámetros totales. Sobre esa base podada se ha fusionado una LoRA de eliminación de rechazos (abliteration) procedente de AtomicChat/Qwen4-35B-A3B-Uncensored, con recuantización de los tensores afectados.

El resultado es un modelo "uncensored": responde a peticiones que el modelo original rechaza, incluidas solicitudes de contenido dañino, ilegal o peligroso, y no incorpora filtro de seguridad propio. Está pensado para ejecución local en llama.cpp mediante archivos GGUF, con un nivel de cuantización principal IQ1_M (9,03 GB) que, según el autor, cabe en GPUs de 10 GB a 16k de contexto con caché KV q8_0, con un pico medido de 9.106 MiB.

La relevancia actual del modelo reside en su estrategia de despliegue: combina poda de expertos, cuantización agresiva y una tabla de n-gramas (engram) que se mapea en memoria desde disco y no consume VRAM, lo que permite ejecutar un MoE de ~29B en hardware de consumo. La licencia declarada es Apache 2.0, pero el modelo incorpora modificaciones de terceros que conviene revisar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con poda de expertos enrutados y capa MTP |
| Parámetros totales | 29.314.232.192 (29,31B) |
| Parámetros activos | 3B (denominación A3B; no se detalla el reparto por token en la información disponible) |
| Longitud de contexto | No disponible de forma explícita; el autor mide encaje a 16k y 32k de contexto |
| Tipos de cuantización | IQ1_M (backbone principal); engram en IQ4_NL y Q2_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tabla engram en archivos `.gguf_file` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados por capa y una capa MTP (multi-token prediction) que se usa para decodificación especulativa (`--spec-type draft-mtp`). La modificación principal es la poda de expertos: se conservan 205 de los 256 expertos en cada capa (40 capas más la capa MTP), con los índices guardados en `keep_l205.json`. Esto reduce el número de parámetros totales de 35B a 29,31B sin cambiar el número de parámetros activos por token de forma significativa (la denominación A3B se mantiene).

Sobre el modelo podado se fusiona una LoRA de eliminación de rechazos procedente de AtomicChat/Qwen4-35B-A3B-Uncensored y se recuantizan los tensores afectados. Además, el modelo requiere una tabla de n-gramas o engram (`per_layer_token_embd`) que se carga con `--ple` en llama.cpp; sin ella el backbone no arranca. Esta tabla no se poda ni se ve afectada por la LoRA y es byte-idéntica a la de los repos estándar del autor. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato de chat (pipeline text-generation, tag conversational).
- Razonamiento de múltiples pasos y decodificación especulativa mediante la capa MTP integrada.
- Ejecución local en llama.cpp con soporte de cuantización GGUF y mapeo en memoria de la tabla engram.
- Respuestas sin rechazo a peticiones que el modelo original declina (comportamiento "uncensored"), incluyendo contenido dañino, ilegal o peligroso.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo responde un MoE podado y "abliterado" frente a peticiones sensibles, comparando su tasa de rechazo con la del modelo original en entornos controlados y aislados.
- Evaluación de técnicas de poda de expertos: sirve para medir el impacto de eliminar el 19,9 % de los expertos enrutados sobre calidad (MMLU-Pro) y latencia, usando `keep_l205.json` para reproducir la poda.
- Despliegue local en GPU de consumo: con IQ1_M (9,03 GB) y una GPU de 10 GB se puede ejecutar el modelo a 16k de contexto con caché KV q8_0, útil para prototipos y pruebas offline en estaciones de trabajo.
- Pruebas de decodificación especulativa: la capa MTP integrada permite experimentar con `--spec-type draft-mtp` en llama.cpp para medir aceleración de generación en hardware limitado.
- Generación de texto creativo sin restricciones: escritura de ficción, guiones o contenido narrativo que el modelo base rechazaría, siempre en un entorno privado y con revisión humana posterior.
- Benchmarking de cuantizaciones extremas: comparar IQ1_M frente a IQ2_XXS o IQ2_XS de los repos hermanos (29B, 31B, 33B) para estudiar la degradación de calidad por nivel de cuantización.
- Análisis de robustez de filtros de seguridad: estudiar qué tipos de peticiones dejan de rechazarse tras la fusión de la LoRA de abliteration, como base para diseñar salvaguardas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. El autor menciona únicamente que el nivel IQ1_M del 29B no alcanzó su umbral pre-registrado de MMLU-Pro (−2,13 puntos frente al modelo estándar) y que el 33B IQ1_M quedó en −1,73 puntos, pero no se incluyen las puntuaciones absolutas.

| Dato reportado | Valor |
|---|---|
| MMLU-Pro (IQ1_M 29B) | −2,13 pts frente al modelo estándar (no cumple el umbral del autor) |
| MMLU-Pro (IQ1_M 33B) | −1,73 pts frente al modelo estándar (no cumple el umbral del autor) |
| Pico de VRAM IQ1_M a 16k (KV q8_0) | 9.106 MiB (medido en Colab CUDA) |
| VRAM libre en GPU de 10 GB | 1.134 MiB |

## Requisitos de hardware

- VRAM estimada: 9.106 MiB de pico para IQ1_M a 16k de contexto con caché KV q8_0 (medido en Colab CUDA, no en una GPU física de 10 GB).
- GPU recomendadas: tarjetas de 10 GB o más para IQ1_M; el autor aplica la regla de que el pico medido debe ser ≤ VRAM de la tarjeta − 768 MiB (reservados para SO y escritorio).
- Cabe en GPU de consumo: sí, según el autor, en una tarjeta de 10 GB con IQ1_M a 16k y 32k de contexto (q8_0 KV); no se ha verificado en hardware físico de 10 GB.
- La tabla engram (11,52 GB en IQ4_NL o 5,77 GB en Q2_0) no consume VRAM: se mapea en memoria desde disco y se lee bajo demanda con `--ple`.
- Opciones de despliegue: llama.cpp (requerido, con `--ple` para la tabla engram y `--spec-type draft-mtp` para decodificación especulativa); compatible con endpoints según los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización principal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-29B-A3B-Pruned-Uncensored (este) | 29,31B (205/256 expertos) | 16k–32k medido | IQ1_M (9,03 GB) | Apache 2.0 | Con abliteration, sin filtro de seguridad |
| barozp/Qwen4-29B-A3B-Pruned-GGUF | 29,31B (205/256 expertos) | 16k–32k medido | IQ1_M | Apache 2.0 | Versión estándar sin abliteration |
| barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF | 33B (más expertos conservados) | 16k–32k medido | IQ2_XXS (10,9 GB) | Apache 2.0 | Requiere 12 GB de VRAM; mejor MMLU-Pro que el 29B IQ1_M |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (sin poda) | No disponible | No disponible | No disponible | Modelo base de la abliteration, sin poda de expertos |

## Limitaciones y advertencias

- Modelo "uncensored": responde a peticiones de contenido dañino, ilegal o peligroso y no tiene filtro de seguridad propio; el autor advierte explícitamente de no desplegarlo donde terceros puedan acceder sin salvaguardas adicionales.
- Riesgo elevado de alucinación y de respuestas incorrectas: el autor aclara que los recuentos de rechazo miden la negativa a responder, no la corrección ni la seguridad de la respuesta.
- El nivel IQ1_M del 29B no cumple el umbral de calidad pre-registrado del autor (MMLU-Pro −2,13 pts); se publica solo para ofrecer una opción "uncensored" de ~9 GB.
- La cuantización IQ1_M es extremadamente agresiva y puede degradar la coherencia y el razonamiento frente a niveles superiores.
- Requiere obligatoriamente la tabla engram y el flag `--ple`; sin ella el backbone no arranca, lo que complica el despliegue en herramientas que no soporten esta opción.
- Las mediciones de VRAM se hicieron en Colab CUDA, no en tarjetas físicas de 10 GB; el encaje real puede variar según drivers y sistema operativo.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0 declarada, pero el modelo incorpora una LoRA de terceros (AtomicChat) y pesos derivados de Qwen; conviene verificar las condiciones de uso comercial de toda la cadena de modelos base.
- No se documentan sesgos conocidos, capacidades de tool calling ni soporte multilingüe; tratarlo como un modelo exclusivamente de texto conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Repo estándar 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Repo estándar 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Repo estándar 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Repo uncensored 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Repo uncensored 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo uncensored de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
