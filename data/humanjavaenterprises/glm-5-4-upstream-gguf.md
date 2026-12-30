# HumanjavaEnterprises/GLM-5.4-upstream-GGUF

## Resumen

GLM-5.4-upstream-GGUF es una cuantización GGUF del modelo GLM-5.4 de Z.AI, publicada por HumanjavaEnterprises el 24 de diciembre de 2026. El modelo original es un MoE de 754.000 millones de parámetros (743,4 mil millones según los metadatos del Hub) y se presenta como el primer "Loop Transformer" de Z.AI: las capas 26 a 53 se ejecutan dos veces por cada token generado. Esta build concreta redistribuye la precisión para que ese bucle no degrade la calidad, asignando 3,06 bits por peso a los expertos de las capas que se ejecutan dos veces y 2,75 bits de media al resto de expertos enrutados, con todo lo demás en Q8_0.

El objetivo de la publicación es hacer viable el modelo completo, sin poda, en una sola GPU de 96 GB de VRAM más memoria del sistema: el repo ocupa 279,2 GB y el autor reporta 10,9 tok/s en ese escenario, 11,5 tok/s añadiendo la cabeza de borrador (draft head) y 26,5 tok/s con dos tarjetas. Incluye una matriz de importancia (imatrix) calculada específicamente sobre este modelo y que cubre los 256 expertos de cada capa MoE.

Su relevancia práctica reside en que permite ejecutar un modelo de escala frontera con llama.cpp estándar (build b13688 o superior) sin forks ni parches, mediante descarga selectiva de expertos a CPU con `-ot` y una caché de expertos configurable. Es una build solo de texto, con licencia propia `glm-5.4-license` y soporte declarado de inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas ("Loop Transformer"): las capas 26-53 se ejecutan dos veces por token; 78 capas en total |
| Parámetros totales | 743.377.032.194 (~743,4 B); la model card cita 754 B para el modelo original |
| Parámetros activos | No disponible |
| Longitud de contexto | Medido hasta 7k tokens en esta build; el contexto mayor exige más VRAM (reducir `--moe-cache-mib`) |
| Tipos de cuantización | IQ2_XS (expertos enrutados a 2,75 bits/peso de media, 3,06 bits/peso en capas 26-53; resto en Q8_0); cabeza de borrador MTP en Q4_K |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | `glm-5.4-license` (licencia "other", incluida en el repositorio) |
| Formato de pesos | GGUF (7 ficheros shard `-00001-of-00007`), más `mtp-GLM-5.4-Q4_K.gguf` opcional |

## Arquitectura y entrenamiento

El modelo base es un transformador con mezcla de expertos (MoE) de 743 mil millones de parámetros y 78 capas. Su rasgo distintivo es el bucle de capas: las capas 26 a 53 se aplican dos veces por token, de modo que cualquier error de cuantización en esa región se acumula dos veces. La build lo compensa asignando a los expertos de esas capas 3,06 bits por peso frente a los 2,75 bits de media del resto, mientras que atención, normas y proyecciones no expertas quedan en Q8_0. La cuantización emplea una imatrix calculada sobre el propio modelo que cubre los 256 expertos de todas las capas MoE.

La model card no documenta datos de entrenamiento (número de tokens, composición del corpus) ni si hubo RLHF o DPO; la información publicada se limita a la cuantización, sin fine-tuning, merging ni modificaciones de comportamiento respecto al release BF16 de Z.AI. Sí se describe un mecanismo de decodificación especulativa mediante una cabeza MTP (layer 78) empaquetada aparte en `mtp-GLM-5.4-Q4_K.gguf` y activable con `--spec-type draft-mtp --spec-draft-n-max 1`. El chat template no permite desactivar el razonamiento; se controla con `reasoning_effort` en `low`, `high` o `max` (valor por defecto), mediante etiquetas think.

## Capacidades

- Generación de texto y conversación multi-turno con razonamiento explícito configurable (`reasoning_effort` low/high/max).
- Razonamiento matemático y de sentido común (evaluado en las pruebas del autor con GSM8K y MMLU).
- Generación y copia de código dentro de tareas de chat (incluido en el set de 8 tareas medidas).
- Decodificación especulativa opcional con cabeza MTP propia, compatible con llama.cpp estándar.
- Ejecución con descarga selectiva de expertos a CPU y caché de expertos en VRAM (`--moe-cache-mib`, `--moe-cache-cpu-share`).
- Capacidades multilingües en inglés y chino.
- Tool calling: no probado en esta build según el autor.
- Visión: no incluida; el modelo es solo texto y la parte de visión no está en estos ficheros.
- Agentic/multi-step: no disponible documentación específica en la información proporcionada.

## Casos de uso

- Servicio de razonamiento intensivo en una sola GPU de 96 GB: el modelo completo cabe en una tarjeta más ~256 GB de RAM a 10,9-11,5 tok/s, útil para cargas asíncronas (análisis, informes, evaluación de respuestas) donde el throughput no es crítico.
- Inferencia de alta velocidad en dos GPU: con dos tarjetas y la cabeza de borrador se alcanzan 26,5 tok/s, adecuado para asistentes interactivos internos con latencia tolerable.
- Generación de código en pipelines internos: forma parte del set de tareas de chat y copia evaluado por el autor (8,9-13,0 tok/s en esta build con borrador); integrable vía API compatible con endpoints de llama-server.
- Procesamiento de documentos en inglés y chino: el bilingüismo declarado y el contexto medido de 7k tokens permiten resumir y clasificar documentos técnicos y contratos en ambos idiomas.
- Evaluación y benchmarking de cuantizaciones: el repositorio publica el recetario completo en GitHub, de modo que es un banco de pruebas útil para estudiar el impacto de IQ2_XS frente a IQ2_S o frente a BF16.
- Despliegue on-premise con hardware heterogéneo: el patrón `-ot` expertos=CPU + caché de expertos en tarjeta permite montar inferencia sobre una Workstation con una GPU grande y RAM abundante, sin depender de servicios en la nube.
- Decodificación especulativa con cabeza MTP: caso concreto de upscaling de throughput (hasta ~19% adicional sobre IQ2_S) reutilizando la cabeza de este repo junto al quant IQ2_S de Xylolabs.

## Benchmarks y rendimiento

Resultados publicados por el autor (bloque de pensamiento vacío; valores sobre 250 y 500 preguntas):

| Eval | Esta build | Esta build + draft head | Xylolabs IQ2_S + draft head |
|---|---|---|---|
| GSM8K (250) | 244 | 246 | 242 |
| MMLU (500) | 438 | 439 | 433 |
| Misma respuesta MMLU que esta build | - | 498/500 (99,6 %) | 466/500 (93,2 %) |
| MMLU con acierto/fallo invertido vs. esta build | - | 1 | 27 |
| Misma respuesta GSM8K que esta build | - | 248/250 (99,2 %) | 246/250 (98,4 %) |
| GSM8K con acierto/fallo invertido vs. esta build | - | 2 | 4 |
| Spot check de rechazos (20) | 16 declinados | 16 declinados | 16 declinados |

Rendimiento (misma máquina y sesión, una tarjeta):

| Medida | Esta build | IQ2_S sin draft | Esta build + draft | IQ2_S + draft |
|---|---|---|---|---|
| Test de velocidad (3 × 256 tokens), tok/s | 11,00 | 14,86 | 11,89 | 17,53 |
| 8 tareas de chat, código y copia (segunda pasada), tok/s | 8,9-11,3 | 11,8-15,3 | 10,3-13,0 | 13,8-19,7 |

El autor indica que IQ2_S + draft head es un 44,8 % más rápida (media geométrica, 34-53 % por tarea) y que las diferencias de calidad no son estadísticamente significativas (McNemar exacto: p = 0,63 en GSM8K y p = 0,44 en MMLU frente a esta build; 0,13 y 0,33 frente a esta build con borrador). La cercanía a BF16 fue medida por Xylolabs, no por este repositorio: su IQ2_M del mismo tamaño queda más cerca del original BF16 en los cinco textos probados.

## Requisitos de hardware

- VRAM: una GPU de 96 GB junto con ~256 GB de RAM para esta build; para IQ2_S de Xylolabs se reportan ≈86 GiB de VRAM y ≈201 GiB de RAM libres.
- GPU recomendadas: tarjeta de 96 GB (el autor habla de "one 96 GB card"); el escenario de dos tarjetas alcanza 26,5 tok/s con la cabeza de borrador.
- Consumer GPU: no cabe en GPU de consumo; requiere el esquema de caché de expertos en disco/RAM y una tarjeta grande o varias.
- Despliegue: llama.cpp de upstream build b13688 o superior, con `llama-server`, `--jinja`, `-fa on`, `-ub 2048`, `--moe-cache-mib` (29.500 en la configuración de una tarjeta, 23.000 con draft head, 57.000-58.500 en IQ2_S) y `--moe-cache-cpu-share 0.7`.
- Latencia y throughput: 10,9 tok/s (una tarjeta), 11,5 tok/s con draft head, 26,5 tok/s con dos tarjetas y draft head; 17,5 tok/s usando IQ2_S + draft head en una tarjeta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (datos disponibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-upstream-GGUF (esta build) | 743,4 B (MoE) | Medido hasta 7k tokens | GSM8K 244/250; MMLU 438/500; 10,9-11,5 tok/s en 1 tarjeta | glm-5.4-license | HF, 279,2 GB, 3404 descargas |
| Xylolabs/GLM-5.4-GGUF (IQ2_S) | Mismo modelo cuantizado a 217 GiB | No disponible | GSM8K 242/250; MMLU 433/500; 17,5 tok/s con draft head | No disponible en la información proporcionada | HF (revisión 77f2c069...) |
| zai-org/GLM-5.4-BF16 (original) | 754 B (MoE) | No disponible | Referencia de precisión completa; base de la medición de cercanía de Xylolabs | No disponible en la información proporcionada | HF |

## Limitaciones y advertencias

- Solo texto: la parte de visión no está incluida en estos ficheros.
- Longitud de contexto limitada en la práctica: medido hasta 7k tokens en esta build; contextos mayores exigen bajar `--moe-cache-mib` y más VRAM.
- Razonamiento siempre activo: el chat template no tiene interruptor de apagado; con `reasoning_effort` en `low` el modelo respondió directamente a tres preguntas fáciles de prueba.
- Tool calling no probado en esta build, por lo que no hay garantía documentada de funcionamiento.
- Riesgo de alucinación no cuantificado en la información disponible; el spot check de rechazos muestra 16 de 20 declinaciones en las tres configuraciones.
- La cercanía a BF16 se midió en un tercero (Xylolabs) con su IQ2_M, no con esta build; la medición KL contra BF16 para este repositorio está en construcción.
- Licencia `glm-5.4-license` de tipo "other": es necesario revisar el fichero LICENSE del repositorio antes de uso comercial; no se detallan las restricciones en la información proporcionada.
- Hardware exigente: no es viable en GPU de consumo; requiere ~256 GB de RAM además de la tarjeta de 96 GB.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HumanjavaEnterprises/GLM-5.4-upstream-GGUF
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Página de Z.AI del modelo: https://huggingface.co/zai-org/GLM-5.4
- Recetario, herramientas y datos de evaluación (GitHub): https://github.com/HumanjavaEnterprises/glm54-upstream
- Cuantización alternativa IQ2_S: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
