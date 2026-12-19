# kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF

## Resumen

Particle Muse Glimmer 1.5 30B GGUF es una cuantización de terceros del modelo Muse Glimmer 1.5 30B de Meta, publicada por Kinetic Forge en formato GGUF para su uso con llama.cpp. El repositorio ofrece dos variantes de precisión mixta, Q3_K_S (12,51 GB) y Q3_K_M (13,68 GB), generadas directamente desde la conversión BF16 del modelo base sin fine-tuning posterior. El objetivo es reducir el espacio en disco y la memoria de GPU necesarios para ejecutar un modelo de 27.854.794.240 parámetros en hardware de consumo.

La relevancia de esta publicación radica en que permite ejecutar un modelo de ~27,9 mil millones de parámetros en GPU de 16 GB de VRAM o en Mac de 16 GB de memoria unificada, algo inviable con la referencia INT4 de Meta (15,69 GB). Según las mediciones del autor, Q3_K_S alcanza 96,6 tokens/s de decodificación en una RTX 5090 con un pico de 13,96 GiB de VRAM, frente a 80,4 tokens/s y 16,75 GiB de la referencia INT4.

Se trata de un modelo de generación de texto conversacional con modo de razonamiento configurable mediante etiquetas think y esfuerzo de razonamiento ajustable (`low` o `high`). La model card no documenta la arquitectura interna, los datos de entrenamiento ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en las pruebas del autor; ejemplo de ejecución con 8.192 |
| Tipos de cuantizacion | Q3_K_S (12,51 GB), Q3_K_M (13,68 GB); se probó también Q2_K (10,69 GB) y se descartó |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso de Meta adicional) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Muse Glimmer 1.5 30B: no se indica si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas de atención o dimensión de embeddings. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

Lo que sí se detalla es el proceso de cuantización: Kinetic Forge partió de la conversión BF16 fijada por ggml-org y aplicó los presets de precisión mixta Q3_K_S y Q3_K_M con llama.cpp build b12977. Se verificaron nombres de tensores, formas, tokenizador y plantilla de chat contra la fuente. Los nombres de preset describen una mezcla de tipos de tensor, no una precisión uniforme. No se realizó fine-tuning.

El modelo base soporta decodificación especulativa mediante un asistente DFlash y capacidades de visión mediante un proyector, ambos descargables por separado desde Meta; el autor de la cuantización no los ha probado con estos archivos GGUF.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados.
- Modo de razonamiento con etiquetas think y esfuerzo ajustable mediante `reasoning_effort` (`low` para respuestas rápidas, `high` para código).
- Generación de código: la comprobación de sanidad incluye una función Python que encuentra el segundo valor distinto más grande sin modificar la entrada en siete casos.
- Salida JSON estricta: la comprobación exige claves exactas y nombres ordenados sin texto adicional.
- Razonamiento matemático: la comprobación pide una fracción exacta.
- Compatibilidad con la API OpenAI de llama-server en `/v1`.
- Capacidades de visión y decodificación especulativa disponibles en el modelo base mediante descargas separadas (no verificadas con estas cuantizaciones).
- Soporte de tool calling: no se menciona en la model card; las pruebas se hicieron sin herramientas.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q3_K_S y 8K de contexto cabe en una GPU de 16 GB, lo que permite desplegar un chatbot privado sin conexión a servicios externos mediante `llama-server` y su endpoint compatible con OpenAI.
- Generación de código en pipelines de desarrollo: el modo `reasoning_effort: high` está orientado a código y la cuantización supera la prueba de función Python, por lo que puede integrarse en herramientas de autocompletado o revisión local.
- Extracción de datos estructurados: la prueba de JSON estricto con claves exactas y sin prosa adicional indica que el modelo puede usarse para convertir texto en registros JSON validables en procesos ETL.
- Resolución de problemas matemáticos con verificación: el modo de razonamiento con esfuerzo alto y una ventana de 65.536 tokens permite cadenas de razonamiento largas para problemas que requieren respuesta exacta.
- Despliegue en Mac de 16 GB: el autor recomienda Q3_K_S con contexto de 4K u 8K como primera opción en equipos Apple de 16 GB, aunque advierte de que no ha verificado presión de memoria, swap ni velocidad en macOS.
- Servicio de inferencia con múltiples slots: `llama-server` con `-np` permite atender varias peticiones concurrentes; con un solo slot y flash attention las mediciones del autor sirven de referencia para dimensionar el throughput.
- Evaluación comparativa de cuantizaciones: los archivos de mediciones (JSON) y los hashes SHA256 permiten reproducir las pruebas de sanidad y comparar Q3_K_S, Q3_K_M y la referencia INT4 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor incluye mediciones de velocidad y comprobaciones de sanidad en una RTX 5090 con Linux, contexto de 65.536 tokens, cachés K y V en FP16, flash attention, un slot, sin herramientas ni drafting, y límite de 10.000 tokens de salida incluyendo razonamiento:

| Archivo | Tamano | Pico de VRAM | Decodificacion (tok/s) | Tokens generados | Tiempo de peticion |
|---|---:|---:|---:|---:|---:|
| Q3_K_M | 13,68 GB (12,74 GiB) | 15,05 GiB | 89,6 | 2.685 | 30,3 s |
| Q3_K_S | 12,51 GB (11,65 GiB) | 13,96 GiB | 96,6 | 3.017 | 31,5 s |
| Referencia INT4 de Meta | 15,69 GB (14,61 GiB) | 16,75 GiB | 80,4 | 2.800 | 35,1 s |

Comprobaciones de sanidad (tres por archivo, con esfuerzo de razonamiento alto):

| Archivo | Probabilidad condicional | Funcion Python | JSON estricto |
|---|---|---|---|
| Q3_K_M | pasa | pasa | pasa |
| Q3_K_S | pasa | pasa | pasa |
| Referencia INT4 de Meta | pasa | pasa | pasa |

El autor advierte de que estas comprobaciones detectan exportaciones defectuosas, pero no permiten clasificar la calidad de los modelos. Una conversión Q2_K de 10,69 GB se descartó porque seguía trabajando en la primera pregunta matemática al superar el minuto de corte.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,96 GiB de pico con Q3_K_S y 15,05 GiB con Q3_K_M en las mediciones del autor, incluyendo uso de fondo de la GPU; el contexto y la caché KV añaden memoria adicional.
- GPU recomendadas: RTX 5090 (mediciones oficiales); cualquier GPU con 16 GB o más de VRAM para Q3_K_S con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB como RTX 4090 o RTX 5080 con Q3_K_S y contexto de 4K u 8K; Q3_K_M requiere más margen.
- Mac: el autor sugiere Q3_K_S en Mac de 16 GB con 4K u 8K de contexto, sin verificar memoria, swap ni velocidad.
- Opciones de despliegue: llama.cpp (build b12977 probado) mediante `llama-server`; compatible con API OpenAI en `/v1`.
- Latencia y throughput: 96,6 tok/s (Q3_K_S) y 89,6 tok/s (Q3_K_M) en RTX 5090; tiempo de petición de 30,3 s y 31,5 s para las tres comprobaciones combinadas, excluyendo la carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion (RTX 5090) | Pico VRAM | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Particle Q3_K_S | ~27,9 B | 65.536 en pruebas | 96,6 tok/s | 13,96 GiB | Apache 2.0 | GGUF en este repo |
| Particle Q3_K_M | ~27,9 B | 65.536 en pruebas | 89,6 tok/s | 15,05 GiB | Apache 2.0 | GGUF en este repo |
| Muse Glimmer 1.5 30B INT4 de Meta | ~27,9 B | no disponible | 80,4 tok/s | 16,75 GiB | Apache 2.0 + politica de uso | GGUF en meta-models |

La comparativa se limita a las tres variantes medidas por el autor; no hay datos de otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no evaluado; las comprobaciones de sanidad no miden fiabilidad factual.
- Calidad de cuantización: el autor no ha medido cuánta calidad pierden Q3_K_S y Q3_K_M en un benchmark completo; Q3_K es una cuantización agresiva y puede degradar tareas sensibles a precisión.
- Contexto: las pruebas usaron 65.536 tokens, pero el ejemplo de ejecución usa 8.192 para reducir memoria; el razonamiento consume parte del contexto disponible.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingüe.
- Visión y decodificación especulativa: requieren descargas separadas (proyector y asistente DFlash) y no se han probado con estas cuantizaciones.
- Licencia: Apache 2.0, pero el modelo base de Meta añade una política de uso (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- Hardware: las mediciones son de una única ejecución con prompts cortos en Linux RTX 5090; no hay datos verificados en macOS ni en otras GPU.
- La conversión Q2_K se descartó por lentitud en una pregunta matemática; no se recomienda bajar de Q3_K_S.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- GGUF INT4 de referencia de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Conversión BF16 de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Mediciones Q3_K_M: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF/blob/main/Q3_K_M-checks.json
- Mediciones Q3_K_S: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF/blob/main/Q3_K_S-checks.json
- Hashes SHA256: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF/blob/main/LICENSE
- Política de uso de Meta: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF/blob/main/USAGE_POLICY.md
