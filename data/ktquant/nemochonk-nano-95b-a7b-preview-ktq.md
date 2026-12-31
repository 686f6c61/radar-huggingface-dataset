# ktquant/nemochonk-nano-95B-a7b-preview-ktq

## Resumen

`ktquant/nemochonk-nano-95B-a7b-preview-ktq` es una cuantización de la familia KTQ-v1 (trellis-coded MXFP4, formato HEPH) del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario ktquant. El work de cuantización está pensado específicamente para el motor Radiance sobre tarjetas AMD RDNA 4 (`gfx1201`), es decir, GPU Radeon RX 9000 / R9700 con software ROCm, y se distribuye en cuatro ficheros con distintos niveles de compresión.

El modelo base es un MoE de 95B de parámetros totales con 7B activos (A7B) y capacidad de imagen-a-texto, procedente de Mistral AI. La cuantización KTQ-v1 permite ejecutar el modelo en dos tarjetas de 32 GB con contexto de millones de tokens agregados, algo imposible en el formato original de pesos. Es relevante ahora porque habilita inferencia multimodal de un MoE de 95B en hardware AMD de consumo/prosumer, un nicho tradicionalmente dominado por el stack CUDA.

Los ficheros ocupan entre 46,5 GB (`m313`) y 54,3 GB (`m382`), frente a los ~57 GB de la versión legacy `h406`. El fichero recomendado para equilibrio calidad/tamaño es `m357` (51,5 GB, 21,8 GiB de pesos por tarjeta en TP2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) sobre transformer; parámetros exactos por capa no disponibles |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (según nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens por sesión; 1,10M a 1,70M tokens agregados con caché KV fp8 en dos GPU de 32 GB (según fichero) |
| Tipos de cuantizacion | KTQ-v1 trellis-coded MXFP4 (HEPH); 4 ficheros: m382 (3,82 bits/peso), m357 (3,57), m332 (3,32), m313 (3,13) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Ficheros HEPH para el motor Radiance (no safetensors/GGUF); requiere `stilldeadcode/radiance:2.13.0` y plugin `radiance-ktq` >= `ktq-2.13.0-r0.7.10` |

Datos adicionales de la ficha del repo:

| Campo | Valor |
|---|---|
| ID del repo | ktquant/nemochonk-nano-95B-a7b-preview-ktq |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | image-text-to-text |
| Libreria | radiance |
| Tamano del repo | 587,5 GB |
| Descargas | 13.184 |
| Likes | 10 |
| Creado | 2026-12-18 |
| Actualizado | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral AI con 95B de parámetros totales y 7B activos, orientado a tareas image-text-to-text. La cuantización KTQ-v1 aplica codificación trellis sobre bloques MXFP4 en los expertos enrutados: el número del fichero (`m382`, `m357`, `m332`, `m313`) indica los bits reales por peso de los expertos enrutados, escalas incluidas, multiplicados por 100, y la `m` denota la media sobre todas las capas de expertos. El prefijo legacy `h` usaba otro criterio de cuantización.

No hay información sobre el dataset de entrenamiento del modelo base, el número de tokens, si hubo RLHF/DPO ni detalles de la arquitectura interna (número de expertos, capas, atención). La model card de la cuantización solo documenta la tecnología de compresión y las métricas de fidelidad respecto a los pesos originales.

Innovaciones técnicas destacadas de la cuantización:

- Codificación trellis-coded MXFP4 (HEPH) con decodificación acelerada en RDNA 4 (`gfx1201`).
- Soporte de borrador MTP (multi-token prediction) para decodificación especulativa: 2,35 a 2,45 tokens aceptados por paso frente a 2,39 de la versión `h382` (104 textos de prueba).
- Los ficheros `m*` sustituyen a los legacy `h382` y `h406`: a igual tamaño se mantienen más cerca del modelo original y decodifican más rápido.

## Capacidades

- Generación de texto y razonamiento de gran escala (95B totales, 7B activos).
- Capacidad multimodal imagen-a-texto (pipeline `image-text-to-text`).
- Ventana de contexto muy larga: hasta 1.048.576 tokens en sesión única, y millones de tokens agregados en despliegue multi-sesión con caché KV fp8.
- Decodificación especulativa con borrador MTP para acelerar la inferencia.
- El modelo base está etiquetado como orientado a chats, agentes, código y herramientas (la evaluación KL se hace sobre documentos de chat, agentes, código, tools y texto plano).
- Soporte de tool calling / function calling y agentes multi-paso: no documentado explícitamente en la model card, aunque el conjunto de evaluación incluye textos de agentes y tools.
- Capacidades multilingües: no disponibles (idiomas no listados).
- No se documentan modos especiales (thinking, audio) en la información disponible.

## Casos de uso

- **Sesiones de agente de larga duración**: el modelo admite hasta 1.048.576 tokens por sesión y la evaluación incluye una sesión de agente de 536k a 761k tokens con KL de cuantización de 0,00271 en `m382` (98,00 % de top-1 coincidente). Adecuado para agentes que acumulan historial extenso sin truncar.
- **Análisis de repositorios completos**: el conjunto de evaluación de contexto largo incluye un repositorio de código de 536k-761k tokens; el modelo mantiene KL bajo sobre esos textos, lo que lo hace viable para revisión y comprensión de codebases enteros.
- **Procesamiento de libros y documentos extensos**: con hasta 1M de tokens por sesión, permite resumir o consultar obras completas; la model card valida con un libro de 536k-761k tokens.
- **Asistentes multimodales imagen-texto**: el pipeline `image-text-to-text` permite construir asistentes que responden preguntas sobre imágenes combinándolas con contexto textual largo.
- **Atención al cliente y chat multisesión**: en TP2 con caché fp8 se soportan de 1,10M (`m382`) a 1,70M (`m313`) tokens agregados entre sesiones concurrentes, con 8 usuarios concurrentes a 766-834 tok/s de decodificación sobre dos R9700.
- **Despliegue en infraestructura AMD con ROCm**: el único stack validado es Radiance sobre RDNA 4 (`gfx1201`); es la opción a considerar si la infraestructura es AMD y no hay acceso a GPUs NVIDIA.
- **Tareas de código y uso de herramientas**: la ficha evalúa KL específicamente sobre textos de código, tools y agentes, con `m357` comparable o mejor que la legacy `h406` en calidad global.

## Benchmarks y rendimiento

No hay benchmarks de tarea estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica métricas de fidelidad de cuantización (KL respecto a los pesos originales) y de rendimiento en el hardware de referencia (dos R9700 a 210 W, `--quick` de BetterBench, MTP activo, prefilling a 8k de profundidad).

Fidelidad en textos cortos (618 documentos de hasta 8k tokens):

| Fichero | Tamano | KL | Sobre el suelo | Mismo top token | 99 % / 99,9 % tokens |
|---|---:|---:|---:|---:|---:|
| m382 | 54,3 GB | 0,00316 | 0,00045 | 97,81 % | 0,034 / 0,123 |
| m357 | 51,5 GB | 0,00423 | 0,00152 | 97,49 % | 0,046 / 0,171 |
| m332 | 48,7 GB | 0,00601 | 0,00330 | 97,04 % | 0,067 / 0,256 |
| m313 | 46,5 GB | 0,00788 | 0,00517 | 96,65 % | 0,089 / 0,356 |
| Legacy h406 | 57,0 GB | 0,00444 | 0,00174 | 97,40 % | 0,045 / 0,154 |
| Legacy h382 | 54,4 GB | 0,00622 | 0,00351 | 97,00 % | 0,067 / 0,252 |
| Suelo | - | 0,00271 | - | 98,01 % | 0,029 / 0,109 |

Fidelidad en textos largos:

| Fichero | KL (34k-180k) | Top-1 (34k-180k) | KL (536k-761k) | Top-1 (536k-761k) |
|---|---:|---:|---:|---:|
| m382 | 0,00225 | 98,26 % | 0,00271 | 98,00 % |
| m357 | 0,00283 | 98,08 % | 0,00339 | 97,78 % |
| m332 | 0,00382 | 97,79 % | 0,00454 | 97,49 % |
| m313 | 0,00472 | 97,59 % | 0,00569 | 97,21 % |
| Legacy h406 | 0,00318 | 97,97 % | 0,00389 | 97,64 % |
| Legacy h382 | 0,00431 | 97,70 % | 0,00518 | 97,31 % |
| Suelo | 0,00188 | 98,47 % | 0,00228 | 98,19 % |

Rendimiento (tok/s, dos R9700 a 210 W, MTP activo, plugin r0.7.13 es un 5-10 % más rápido que lo mostrado):

| Fichero | Prefill (8k) | 1 usuario | 8 usuarios | Contexto FP8 total |
|---|---:|---:|---:|---:|
| m382 | 13,3k | 288 | 766 | 1,10M |
| m357 | 13,3k | 287 | 793 | 1,32M |
| m332 | 13,3k | 289 | 826 | 1,54M |
| m313 | 13,2k | 292 | 834 | 1,70M |
| Legacy h406 | 12,1k | 274 | 690 | 0,87M |
| Legacy h382 | 11,8k | 267 | 724 | 1,07M |

Contexto que cabe en dos tarjetas de 32 GB (tokens totales agregados):

| Fichero | Pesos por tarjeta (TP2) | KV cache fp8 | KV cache bf16 |
|---|---:|---:|---:|
| m382 | 23,1 GiB | 1.097.280 | 678.784 |
| m357 | 21,8 GiB | 1.316.256 | 814.240 |
| m332 | 20,5 GiB | 1.535.216 | 949.696 |
| m313 | 19,5 GiB | 1.699.440 | 1.051.296 |
| Legacy h406 | 24,3 GiB | 869.184 | 537.792 |
| Legacy h382 | 23,1 GiB | 1.068.608 | 661.152 |

## Requisitos de hardware

- GPU objetivo: AMD RDNA 4 (`gfx1201`), validado en dos Radeon RX 9700 (32 GB cada una) a 210 W. No hay datos de despliegue en NVIDIA, Apple Silicon ni CPU.
- VRAM: con dos tarjetas de 32 GB y tensor parallelism 2, los pesos ocupan entre 19,5 GiB y 23,1 GiB por tarjeta según fichero, dejando espacio para caché KV.
- Cabe en dos GPU de consumo/prosumer de 32 GB; según la model card no hay cifras para configuraciones de menos VRAM o una sola tarjeta.
- Software obligatorio: imagen `stilldeadcode/radiance:2.13.0` y plugin `radiance-ktq` >= `ktq-2.13.0-r0.7.10` (recomendado `ktq-2.13.0-r0.7.13`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput publicado: prefill ~13,2-13,3k tok/s a 8k de profundidad; decodificación 287-292 tok/s con 1 usuario y 766-834 tok/s con 8 usuarios concurrentes, con borrador MTP activo.
- Latencia: no disponible de forma explícita (solo throughput).

## Comparativa con modelos similares

La única comparativa directa publicada es entre los cuatro ficheros KTQ-v1 y las dos cuantizaciones legacy del mismo modelo base:

| Version | Tamano | KL corto | Top-1 corto | 8 usuarios (tok/s) | Contexto FP8 (2x32 GB) |
|---|---:|---:|---:|---:|---:|
| KTQ m382 | 54,3 GB | 0,00316 | 97,81 % | 766 | 1,10M |
| KTQ m357 | 51,5 GB | 0,00423 | 97,49 % | 793 | 1,32M |
| KTQ m332 | 48,7 GB | 0,00601 | 97,04 % | 826 | 1,54M |
| KTQ m313 | 46,5 GB | 0,00788 | 96,65 % | 834 | 1,70M |
| Legacy h406 | 57,0 GB | 0,00444 | 97,40 % | 690 | 0,87M |
| Legacy h382 | 54,4 GB | 0,00622 | 97,00 % | 724 | 1,07M |

- m382 reduce el KL un 28 % respecto a h406 y un 48 % respecto a h382 en un documento corto típico.
- m357 reduce el KL un 4 % respecto a h406 y un 30 % respecto a h382.
- h406 tiene mejores peores casos que m357 en textos cortos: el valor del percentil 99,9 % de m357 es un 11 % superior; en textos de 34k a 180k tokens están empatados.
- m332 en textos de uso de herramientas es ligeramente peor que h382 (7 % más en documento típico).

No hay comparación pública con modelos de otros formatos (por ejemplo, GGUF o safetensors de Mistral) en la información disponible.

## Limitaciones y advertencias

- **Solo hardware AMD RDNA 4**: el repo está construido para `gfx1201` con el motor Radiance; no hay pesos en safetensors, GGUF ni otros formatos, por lo que no es usable directamente con vLLM, llama.cpp, Ollama o TGI.
- **Versión de software estricta**: requiere `stilldeadcode/radiance:2.13.0` y plugin `radiance-ktq` >= `ktq-2.13.0-r0.7.10`; versiones anteriores pueden fallar o degradar el rendimiento.
- **Degradación por cuantización**: los KL medidos incluyen un "suelo" (0,00271 en corto) causado por el enrutado de expertos del MoE. Los ficheros comprimidos están por encima de ese suelo; `m313` es claramente más lejano al original que `h382`.
- **KL no comparable con otras fichas**: las métricas provienen de documentos de evaluación propios, no de WikiText; no deben compararse directamente con números de otras model cards.
- **Licencia**: `mistral-5-ecosystem-open-weight-license`; hay que revisar sus términos antes de uso comercial o redistribución. No es una licencia permisiva estándar.
- **Idiomas**: no se listan idiomas soportados; no hay garantía documentada de cobertura multilingüe.
- **Riesgo de alucinación y sesgos**: no disponible; la model card de la cuantización no documenta evaluación de sesgos ni tasas de alucinación del modelo base.
- **Calidad en tool-use**: `m332` es ligeramente peor que `h382` en textos de herramientas; si el caso de uso es tool calling intensivo, preferir `m357` o `m382`.
- **Falta de información del modelo base**: no se documentan arquitectura interna, datos de entrenamiento, RLHF/DPO ni benchmarks de tarea; habría que consultar la card de `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-preview-ktq
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Release recomendada del plugin `radiance-ktq` (`ktq-2.13.0-r0.7.13`): https://git.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.7.13
- Herramienta de benchmark BetterBench: https://github.com/GGZ14/BetterBench
