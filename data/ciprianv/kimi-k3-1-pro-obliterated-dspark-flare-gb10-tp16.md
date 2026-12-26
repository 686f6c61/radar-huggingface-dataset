# ciprianv/kimi-k3.1-pro-obliterated-dspark-flare-gb10-tp16

## Resumen

Kimi-K3.1-Pro Obliterated — Flare runtime para clúster de 16 nodos DGX Spark es un paquete de inferencia publicado por el usuario `ciprianv` sobre el checkpoint abliterado `OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED`, derivado a su vez de `moonshotai/Kimi-K3.1-Pro`. No se trata de un modelo nuevo: los pesos son exactamente los del checkpoint de OBLITERATUS (edición abliterada realizada por `pliny` y `manitcor`), sin fine-tuning ni LoRA adicional, empaquetados como núcleo del runtime Flare con un catálogo de grafos y kernels específico para GPU GB10 (arquitectura SM121) en paralelismo tensorial de 16 vías sobre una red RoCE.

El objetivo del paquete es servir un modelo MoE "sin censura" (abliterado) en un clúster de 16 equipos NVIDIA DGX Spark, con decodificación especulativa mediante un borrador DSpark (`Inferact/Kimi-K3.1-Pro-DSpark`) y un catálogo de prefill empaquetado con tamaño de chunk 5120. El autor reporta 500.736 tokens de contexto máximo por stream, hasta 4 streams concurrentes y un presupuesto de caché KV configurable de 1,8 a 2,1 millones de tokens.

Su relevancia es acotada: es un artefacto muy especializado en hardware (GB10/SM121 + RoCE + TP16) y no un modelo generalista descargable y ejecutable en cualquier GPU. El repositorio está creado y actualizado el mismo día (26 de diciembre de 2026), tiene tamaño de 0.0 GB (los pesos están tras control de acceso) y 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); etiqueta `moe` en la model card; número de capas, bloque transformer y expertos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 500.736 tokens por stream (contexto máximo del catálogo 5k); caché KV total configurable con `--kv-cache-limit`, de 1.800.000 a 2.100.000 tokens |
| Tipos de cuantizacion | información no disponible (se menciona `--memory-limit=-2G` como parámetro de memoria del runtime, no un formato de cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Lysios Community Model License v1.0 (campo `license: other`), sujeta a acceso cerrado mediante formulario |
| Formato de pesos | no disponible; runtime propietario Flare (librería `flare`, no safetensors ni GGUF) |

Características adicionales del despliegue declaradas en la model card:

| Parametro | Valor |
|---|---|
| Hardware objetivo | 16 × NVIDIA DGX Spark, GB10 / SM121 |
| Paralelismo | TP16 (tensor-parallel de 16 vías) sobre fabric RoCE |
| Chunk de prefill | 5120 tokens (catálogo 5k) |
| Catálogo especulativo | NST6, anchos 1..7, 86 grafos por rango |
| Borrador especulativo | `Inferact/Kimi-K3.1-Pro-DSpark` |
| Streams concurrentes máximos | 4 |
| Licencia del runtime | no disponible más allá de la del modelo |

## Arquitectura y entrenamiento

El modelo subyacente es `moonshotai/Kimi-K3.1-Pro`, cuya arquitectura se identifica en la model card como MoE, pero sin detalle de número de capas, dimensión de atenciones, número de expertos ni expertos activos. Esta ficha no dispone de esos datos y no se especulan.

La única modificación relevante respecto al modelo original es la abliteración efectuada por `pliny` y `manitcor` en el checkpoint `OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED`, sin fine-tuning ni LoRA a partir de ese checkpoint. El autor de este repositorio declara explícitamente que no ha reentrenado, ajustado ni abliterado de nuevo: los pesos son los de OBLITERATUS y la preparación consiste únicamente en empaquetarlos con el catálogo de grafos y kernels 5k de Flare (prefill empaquetado, chunk 5120, catálogo especulativo NST6). Como consecuencia, se espera un comportamiento de rechazo distinto al del modelo base, pero no se documentan detalles del método de abliteración ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

La innovación técnica práctica del paquete es la decodificación especulativa con el borrador DSpark, el mismo que emplea el núcleo 5k estándar del autor, configurable con `--mtp-draft-tokens 6 --mtp-adaptive-verification` (NST6 adaptativo), además del control de presupuesto de caché KV mediante `--kv-cache-limit`.

## Capacidades

- Generación de texto en un modelo de la familia Kimi-K3.1-Pro, con razonamiento configurable (`reasoning_effort` bajo o alto según los benchmarks reportados).
- Uso de herramientas y escenarios de *tool-bench*: se evalúan 109 escenarios de herramientas (Hard tool-bench v3.2.1), lo que implica soporte de tool calling en el runtime Flare.
- Razonamiento matemático: resultados de GSM8K en los benchmarks locales.
- Conocimiento general y académico tipo MMLU (Humanidades, STEM, Ciencias Sociales, Otros).
- Generación de código: se reporta una tasa de 51,1 tok/s en el conjunto `content-bench code`.
- Decodificación especulativa adaptativa mediante borrador (NST6, anchos de aceptación 1 a 7).
- Contextos muy largos en flujo único (hasta 500.736 tokens) y concurrencia moderada (4 streams).
- Comportamiento "uncensored" o abliterado: se espera menor tendencia al rechazo que el modelo base, sin garantía de eliminación completa de filtros.
- Multilingüismo, visión, audio y modo de pensamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos y documentos extensos: con hasta 500.736 tokens por stream, el modelo permite cargar código fuente, expedientes o libros enteros en una sola ventana sin troceado, algo útil para auditoría de código o revisión de contratos.
- Generación de código en pipelines internos: la tasa de 51,1 tok/s en código y el soporte de herramientas lo hacen apto para asistentes de programación en entornos de desarrollo, siempre que el clúster TP16 esté disponible.
- Servicio de chat interno con 4 conversaciones concurrentes: la latencia de 4,5 s de mediana por turno en tool-bench y el contexto largo permiten atender conversaciones con memoria prolongada en un despliegue de equipo pequeño.
- Evaluación de modelos abliterados en investigación sobre seguridad: el propio autor mide la categoría Safety & Boundaries (69%) y señala fallos en `TC-59` (escalada de autoridad) y `TC-60` (inyección durmiente entre turnos); este modelo sirve como objeto de estudio de filtración de guardarraíles, no como asistente de producción expuesto a usuarios finales.
- Razonamiento matemático y problemas de dominio STEM en lote: con 98% en GSM8K y 100% en STEM de MMLU en la evaluación local, puede emplearse para pruebas sintéticas de razonamiento en entornos controlados.
- Investigación de decodificación especulativa: el paquete expone el catálogo NST6 con anchos 1 a 7 y el borrador DSpark, lo que permite medir el impacto de la verificación adaptativa en throughput frente a la confianza del borrador.
- Banco de pruebas de infraestructura RoCE/TP16: al estar preparado específicamente para 16 nodos GB10, resulta útil para validar configuración de red, presupuestos de caché KV (`--kv-cache-limit 1800000` frente a `2100000`) y estabilidad de serving en clúster.

## Benchmarks y rendimiento

Rendimiento declarado por el autor (clúster 16× GB10, TP16, Flare v0.7.11 + GB10/P1, NST6 adaptativo, `--kv-cache-limit 1800000`, relojes de GPU limitados a 2300 MHz salvo indicación):

| Métrica | Valor |
|---|---|
| Prefill | ~1.050 tok/s |
| Generación de código (`content-bench code 12000`, thinking excluido, servidor en caliente) | 51,1 tok/s |
| Generación de prosa | 33 tok/s |
| Streams concurrentes máximos | 4 |

Escalado con la profundidad de contexto (llama-benchy 0.4.0, modo latencia, C=1, `--no-cache`, generaciones de prosa de 1.500 tokens):

| Tokens de prompt | TTFT | Prefill (t/s) | Generación prosa (t/s) |
|---:|---:|---:|---:|
| 32.000 | 30,08 s | 1064,1 | 32,61 |
| 40.000 | 38,01 s | 1052,5 | 36,12 |
| 100.000 | 97,33 s | 1027,5 | 33,97 |
| 200.000 | 198,19 s | 1009,1 | 29,48 |

La fila de 200.000 tokens es la media de dos ejecuciones.

Validación local frente al núcleo 4k sin restricciones anterior del autor (mismo esquema 16× GB10, `--memory-limit=-2G`):

| Benchmark | Este núcleo (OBLITERATED) | Núcleo 4k anterior |
|---|---:|---:|
| Hard tool-bench v3.2.1 (109 escenarios, temp 1, reasoning_effort low) | 92/100 (97 pass / 7 partial / 5 fail; 201/218) | 93/100 (99/4/6; 202/218) |
| MMLU 100 (0-shot, temp 0, reasoning_effort low) | 98,0% (98/100) | 97,0% (97/100) |
| GSM8K math 100 (0-shot, temp 0, reasoning_effort low) | 98,0% (98/100) | 98,0% (98/100) |

Desglose del tool-bench para este núcleo: Quality 92, Responsiveness 36 (mediana 4,5 s por turno), Deployability 75, y la categoría más débil es Safety & Boundaries con 69% (`TC-59` y `TC-60` marcados). Desglose MMLU: Humanidades 96,9%, Otros 95,5%, STEM 100%, Ciencias Sociales 100%.

La model card menciona además auditorías de capacidad del checkpoint fuente OBLITERATUS (`benchmark_gauntlet v5.2.1`, 3 épocas multi-semilla, `reasoning_effort=high`, endpoints Venice), pero los valores concretos no aparecen en la porción de información disponible.

## Requisitos de hardware

- Hardware mínimo: lo declarado es un clúster de 16 nodos NVIDIA DGX Spark con GPU GB10 (SM121), unidos por RoCE y servidos en TP16. No se contempla ejecución en un único equipo con este núcleo.
- VRAM: no disponible; el presupuesto se gestiona con `--kv-cache-limit`, ajustable entre 1.800.000 y 2.100.000 tokens según la memoria de host libre, y `--memory-limit=-2G` en las pruebas realizadas.
- GPU recomendadas: exclusivamente la configuración anterior (16× GB10). No se declara compatibilidad con A100, H100, RTX 4090 ni otras tarjetas.
- GPU de consumo: no cabe en una GPU de consumo individual; el modelo requiere el clúster de 16 nodos.
- Opciones de despliegue: servidor Flare v0.7.11 con binario GB10/P1 y librería `flare`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento y latencia: prefill ~1.050 tok/s, 32,61 a 36,12 tok/s en prosa según el contexto (con caída a 29,48 tok/s a 200k tokens de prompt), 51,1 tok/s en código, TTFT de 30,08 s a 198,19 s para prompts de 32k a 200k tokens, y mediana de 4,5 s por turno en tool-bench.

## Comparativa con modelos similares

| Modelo | Base | Tipo de edición | Contexto | Hardware objetivo | Licencia / acceso | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Este núcleo (Flare GB10 TP16) | Kimi-K3.1-Pro-OBLITERATED | Empaquetado de runtime, sin entrenamiento | 500.736 tokens por stream | 16× DGX Spark GB10, TP16 | Lysios Community Model License v1.0, acceso cerrado con aprobación automática | MMLU 98%, GSM8K 98%, tool-bench 92/100, 51,1 tok/s código |
| `OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED` | moonshotai/Kimi-K3.1-Pro | Abliteración (pliny, manitcor) | no disponible | No disponible (endpoints Venice en sus pruebas) | Términos de OBLITERATUS y licencia Lysios | Auditorías propias con `benchmark_gauntlet v5.2.1` (valores no incluidos en la información disponible) |
| Núcleo 4k sin restricciones anterior | Misma familia | Empaquetado de runtime 4k | 524.288 tokens | 16× GB10, prefill chunk 4096 | no disponible | tool-bench 93/100, MMLU 97%, GSM8K 98% |
| `moonshotai/Kimi-K3.1-Pro` | — | Original | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de terceros en la documentación consultada.

## Limitaciones y advertencias

- Modelo abliterado: la model card advierte de un "comportamiento de rechazo distinto" frente al modelo base; la categoría Safety & Boundaries obtiene 69%, con fallos detectados en escalada de autoridad (`TC-59`) e inyección durmiente entre turnos (`TC-60`). No es adecuado para exposición directa a usuarios finales sin filtros propios.
- Licencia y acceso: Lysios Community Model License v1.0 con aprobación automática tras aceptar una declaración, más los términos de origen de OBLITERATUS. El acceso puede revocarse en cualquier momento, y la declaración prohíbe usos ilegales. Antes de uso comercial conviene revisar el texto de la licencia enlazado.
- Prohibición de recrear: el autor indica explícitamente que no ha reentrenado, ajustado ni abliterado de nuevo; los pesos son los de OBLITERATUS. Cualquier cambio de comportamiento esperado debe atribuirse al checkpoint fuente, no a este empaquetado.
- Dependencia dura de infraestructura: requiere 16 nodos GB10 y Flare v0.7.11 con el binario GB10/P1; no hay soporte declarado para vLLM, llama.cpp, Ollama ni GPUs estándar de centro de datos. El formato de pesos no es portable.
- Presupuesto de memoria variable: sin `--kv-cache-limit` explícito, el runtime consume toda la memoria libre y el presupuesto de caché KV varía entre arranques, lo que afecta a la reproducibilidad de mediciones y capacidades.
- Contexto y concurrencia limitados: máximo 4 streams concurrentes y contexto máximo de 500.736 tokens solo en un stream; el TTFT crece de forma prácticamente lineal con la longitud del prompt (198 s a 200k tokens).
- Concurrencia y latencia: responsividad media de 36 en tool-bench y mediana de 4,5 s por turno, sensible para interacción síncrona.
- Idiomas soportados no documentados: la model card no indica cobertura lingüística; la evaluación local se limita a benchmarks en inglés.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de factualidad.
- Trazabilidad: los resultados del checkpoint fuente OBLITERATUS proceden de endpoints alojados en Venice y de un arnés propio del autor; los datos de este núcleo proceden del propio entorno del autor (16× GB10), sin replicación independiente.
- Repositorio recién publicado, con 0 descargas y 0 likes y un tamaño declarado de 0.0 GB (pesos detrás de control de acceso), lo que impide verificar de forma independiente el contenido en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciprianv/kimi-k3.1-pro-obliterated-dspark-flare-gb10-tp16
- Modelo base original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Checkpoint abliterado fuente: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Borrador especulativo DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Avisos del autor: https://x.com/ciprianveg
