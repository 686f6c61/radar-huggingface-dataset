# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4 es una cuantización de 4 bits del modelo Qwen/Qwen4-35B-A3B, un transformer MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token. La ficha pertenece al usuario davetha y se publica bajo licencia Apache 2.0. El objetivo del proyecto es empaquetar el modelo en un único contenedor de aproximadamente 20,5 GiB para que quepa en una sola GPU de 32 GB (por ejemplo, una Radeon AI PRO R9700) manteniendo un contexto de unos 200.000 tokens con KV cache en int8.

La cuantización se realiza con el formato Radiance (IQR-V4), un esquema de trellis de 4 bits aplicado a los expertos enrutados, con GPTQ sobre hessianos calibrados con 148 documentos y 1.057.295 tokens, más una rotación Hadamard de 128 puntos. El tronco usa trellis de 5 bits en las dos entradas más anchas (atención q/gate y entrada de delta-net), int8 rotado en el resto de lineales y el experto compartido, e int8 en el lm_head. Se conservan la torre de visión y la cabeza MTP (multi-token prediction).

Es relevante ahora porque demuestra que un MoE de 35B puede servirse en una única tarjeta de consumo profesional con contexto largo, decodificación especulativa y tool calling, con métricas de rendimiento medidas en hardware real (Radeon AI PRO R9700 con ROCm), no estimadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con delta-net y multi-token prediction (MTP) |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | ~200.000 tokens con KV cache int8 |
| Tipos de cuantizacion | IQR-V4 (trellis 4 bits) en expertos enrutados; trellis 5 bits en q/gate y delta-net; int8 rotado en lineales y experto compartido; int8 en lm_head; E4M3 en mixers y tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`), con fichero de configuración `.radiance.yaml` y receta `.recipe` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE: 35.000 millones de parámetros totales de los que 3.000 millones se activan por token. Incorpora mecanismos delta-net en la atención y una cabeza MTP para decodificación especulativa, además de una torre de visión que se conserva en esta cuantización.

La cuantización de davetha aplica IQR-V4 (trellis de 4 bits) a las matrices gate_up y down de los expertos enrutados, usando GPTQ con hessianos registrados sobre el modelo bf16 y un corpus de calibración de 148 documentos (1.057.295 tokens), seguido de una rotación Hadamard de 128 puntos. Las dos entradas más anchas del tronco (atención q/gate y entrada de delta-net) se cuantizan a trellis de 5 bits; el resto de lineales y el experto compartido pasan a int8 rotado. El lm_head queda en int8, los mixers de hyper-connection y la tabla n-gram en E4M3 (esta última se mantiene en RAM del host). El resultado ocupa ~20,5 GiB en la GPU con `tp: 1` y permite unos 200.000 tokens de contexto con KV cache int8.

## Capacidades

- Generación de texto y prosa limpia en pruebas de sanity check.
- Razonamiento aritmético exacto: en la prueba codiciosa, 48271 × 9137 = 441052127.
- Tool calling en formato OpenAI, verificado con una llamada `get_weather {"city":"Lisbon"}`.
- Recuperación de información en contexto largo: needle-in-a-haystack resuelto en un prompt de 73.386 tokens en 8,5 s.
- Decodificación especulativa mediante la cabeza MTP (profundidad configurable; la configuración publicada usa profundidad 2).
- Capacidades de visión (la torre de visión se conserva en el contenedor).
- Soporte multilingüe: no disponible en la información proporcionada.
- Modo de razonamiento: no disponible explícitamente; el benchmark incluye una tarea de reasoning.

## Casos de uso

- Asistente de código en una sola GPU: el modelo alcanza 207-226 tok/s de decodificación en tareas de código y edición de ficheros sobre una Radeon AI PRO R9700, suficiente para autocompletado interactivo y revisión de parches en un puesto de trabajo local.
- Atención al cliente con contexto largo: los ~200.000 tokens de ventana con KV int8 permiten mantener historiales de conversación extensos y documentación de producto en el mismo prompt sin truncar.
- Agentes con tool calling: la llamada a funciones en formato OpenAI verificada en la model card permite integrar el modelo en pipelines de agentes que consultan APIs externas (por ejemplo, clima, bases de datos o sistemas de tickets).
- Análisis de documentos extensos: la prueba de needle-in-a-haystack a 73.386 tokens con recuperación en 8,5 s lo hace adecuado para resumen y extracción sobre contratos, informes o expedientes largos.
- Procesamiento por lotes en local: con concurrencia 4 el rendimiento agregado llega a 455 tok/s (profundidad especulativa 2), útil para clasificación, extracción de JSON y generación de resúmenes en volumen.
- Despliegue en estaciones de trabajo con GPU de consumo profesional: al caber en 32 GB con `tp: 1`, permite servir el modelo en una única Radeon AI PRO R9700 sin infraestructura multi-GPU.
- Tareas de matemáticas y razonamiento estructurado: la exactitud aritmética verificada y los 221 tok/s en la tarea de math del benchmark lo hacen apto para cálculo y validación de expresiones en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de rendimiento medidas en una Radeon AI PRO R9700 con ROCm, Radiance 2.4.1 + PR 801, `tp: 1` e int8 KV:

BetterBench quick (un solo stream, mediana de tok/s en decodificación):

| chat | code | file_edit | json | math | prose | reasoning | summarization |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 168 | 207 | 226 | 231 | 221 | 168 | 208 | 207 |

Prefill en tok/s según profundidad de contexto: 2K 9.404 · 8K 9.085 · 16K 8.908 · 32K 8.786 · 64K 8.682.

Decodificación agregada en tok/s según concurrencia: 1 → 199, 2 → 295, 4 → 426, 8 → 422 (con profundidad MTP 3).

Profundidad especulativa (BetterBench quick, misma tarjeta):

| `num-speculative-tokens` | media decodificación tok/s | chat | prose | code | agregado @1/2/4/8 |
|---|---:|---:|---:|---:|---|
| 0 | 138 | 139 | 138 | 138 | 136 / 225 / 338 / 330 |
| 2 | 215 | 203 | 178 | 225 | 206 / 322 / 455 / 450 |
| 3 | 204 | 168 | 168 | 207 | 199 / 295 / 426 / 422 |
| 4 | 192 | 173 | 157 | 200 | 183 / 270 / 386 / 382 |
| `spec-ngram: 4` | 147 | 137 | 135 | 151 | 142 / 228 / 331 / 334 |

## Requisitos de hardware

- VRAM: ~20,5 GiB en la GPU para el contenedor con `tp: 1` y KV cache int8; el modelo está dimensionado para una tarjeta de 32 GB.
- RAM del host: ~21 GiB libres, con `memlock` ilimitado, porque la tabla n-gram y el embedding de tokens se fijan en memoria del host.
- GPU probada: una Radeon AI PRO R9700 (RDNA4) con ROCm; el modelo está etiquetado para ROCm y RDNA4.
- Otras GPU: no se han probado ni documentado en la información disponible; el formato Radiance es específico de este runtime, por lo que no se indica compatibilidad con CUDA ni con GPUs de consumo de gama alta como RTX 4090.
- Despliegue: runtime Radiance 2.4.1 con el PR 801 (soporte Qwen4); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 9.404 tok/s a 2K y 8.682 tok/s a 64K; decodificación de 168-231 tok/s según tarea con profundidad 2; agregado de hasta 455 tok/s con concurrencia 4.
- Decodificación especulativa: la configuración publicada usa profundidad 2, que maximiza la media (215 tok/s) frente a profundidad 0 (138 tok/s), 3 (204 tok/s) y 4 (192 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-V4 (esta ficha) | 35B totales / 3B activos | ~200K con KV int8 | 215 tok/s medios en R9700; sanity checks superados | Apache 2.0 | Contenedor Radiance en HF |
| davetha/Qwen4-35B-A3B-Radiance-IQ8R | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Requiere dos tarjetas (int8) |
| davetha/Qwen4-35B-A3B-Radiance-IQ4-RTN-Preview | 35B totales / 3B activos | no disponible | no disponible (preview sin calibrar) | Apache 2.0 | Contenedor Radiance en HF |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Pesos originales en HF |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada para comparar rendimiento de calidad.

## Limitaciones y advertencias

- La model card indica que los números de calidad (KL frente a bf16) se añadirán más adelante; no hay evaluación publicada de la degradación por cuantización.
- El formato Radiance es un runtime específico y requiere el PR 801 de Radiance 2.4.1 para el soporte de Qwen4; no es portable a vLLM, llama.cpp u Ollama.
- El despliegue exige ~21 GiB de RAM libre en el host y `memlock` ilimitado; sin ello, la tabla n-gram y el embedding no se pueden fijar en memoria.
- Solo se ha probado en una Radeon AI PRO R9700 con ROCm; no hay datos de compatibilidad con otras GPU.
- La cuantización a 4 bits en expertos enrutados puede introducir degradación en tareas sensibles; no se han publicado métricas de calidad que lo cuantifiquen.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que herede el modelo base.
- Riesgo de alucinación no evaluado en la información disponible; el sanity check de tool calling y la prueba needle no sustituyen una evaluación de fiabilidad en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de licencia del modelo base y de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte Qwen4 en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/801
- Build IQ8R (dos tarjetas): https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ8R
- Preview IQ4-RTN sin calibrar: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4-RTN-Preview
- Comunidad Launch80 (Discord): https://discord.gg/launch80
