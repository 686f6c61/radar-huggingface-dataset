# amadoungom/activation-context

## Resumen

`amadoungom/activation-context` es un repositorio de checkpoints de investigación publicado por Amadou Latyr Ngom y Tim Kraska (MIT CSAIL) que acompaña al artículo "Harness/Model Co-Design at the Architectural Level via Programmable Latent Context". No es un modelo generativo convencional, sino un conjunto de pesos entrenados que implementan *Activation Context* (AC): valores latentes (embeddings de entrada, residuales de capas ocultas o pares clave-valor) que un harness externo escribe dentro de un modelo congelado ("el reader") en lugar de texto.

El repositorio contiene 40 checkpoints (unos 101 GB) organizados por experimento del artículo: recuperación aumentada sobre HotpotQA, compresión de corpus con LongHealth, compactación de trayectorias de agentes con Long Code Arena y síntesis multiagente con DeepMath-103K. Los readers son modelos Qwen congelados (Qwen3.5-9B, Qwen3-4B-Instruct-2507) y los encoders son modelos pequeños (Qwen3.5-2B, Qwen3 de 0,6B/1,7B/4B) con adaptadores LoRA, o bien tablas entrenadas directamente sin encoder.

Su relevancia radica en que propone sustituir contexto textual por contexto latente programable, con ganancias medidas frente a texto plano en las tareas evaluadas (por ejemplo, 60,5% en HotpotQA con k=200 frente a 57,6% con texto). Es material de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: harness de Activation Context sobre readers Qwen congelados (Qwen3.5-9B, Qwen3-4B-Instruct-2507) y encoders Qwen3.5-2B / Qwen3 (0,6B, 1,7B, 4B) con LoRA |
| Parametros totales | No disponible (depende del checkpoint; el repo completo ocupa 101,1 GB en 40 checkpoints) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32 según la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (los modelos base mantienen sus licencias Qwen) |
| Formato de pesos | `.pt` (PyTorch, `weights_only=True`), adaptadores PEFT LoRA y `card.json` por checkpoint |

## Arquitectura y entrenamiento

El mecanismo consiste en un *Activation Context*: un conjunto de valores latentes que un harness escribe en un modelo congelado en lugar de texto. Los valores pueden ser embeddings de la capa de entrada, residuales de capas ocultas o pares clave-valor. Un *AC encoder* es un modelo pequeño que los produce; los AC *encoder-free* se entrenan directamente como tablas por capa y cabeza (o filas de entrada), almacenadas en ficheros `.pt` con claves, valores y sesgos.

Los experimentos cubren cinco bloques del artículo: recuperación Q/A sobre HotpotQA (reader Qwen3.5-9B, encoder Qwen3.5-2B + LoRA), compresión de corpus sobre LongHealth (reader Qwen3-4B-Instruct-2507, sin encoder), compactación de trayectorias de agentes sobre Long Code Arena (reader Qwen3.5-9B, encoder Qwen3.5-2B + LoRA), síntesis multiagente sobre DeepMath-103K (mismo reader y encoder) y ablaciones de entrenamiento sobre HotpotQA controlado (reader Qwen3-4B-Instruct-2507 con LoRA y encoders Qwen3 de 4B, 1,7B o 0,6B con LoRA).

Las cadenas de entrenamiento están documentadas en la model card: por ejemplo, para §3.1 se parte de `R_res_rq9fr` (reconstrucción sobre FineWeb-Edu), se continúa con `T_res_rq9fr_20I_KL` (etapa 1) y se termina en `T_res_rq9fr_kI_KL` (etapa 2). El repositorio incluye checkpoints finales, intermedios y puntos de partida, pero no estados del optimizador ni cachés de entrenamiento.

## Capacidades

- Escritura de contexto latente en un modelo congelado: embeddings de entrada, residuales de capas ocultas o pares clave-valor, según el modo de escritura del checkpoint.
- Recuperación Q/A con contexto latente: el checkpoint `retrieval_qa/T_res_rq9fr_kI_KL_final` responde preguntas de HotpotQA con contexto comprimido.
- Compresión de corpus: el checkpoint `corpus_compression/KV_NonUniform_G2n_final` comprime documentos de LongHealth en tablas KV no uniformes.
- Compactación de trayectorias de agentes: `compaction/S2_ce_r10_c20_s012_final` resume trayectorias de Long Code Arena en contexto latente.
- Síntesis multiagente: `multi_agent/P3_M_pk_rd_fixed_canon_final` combina salidas de tres subagentes en DeepMath-103K.
- Encoders reutilizables: los módulos `ac/ac_modules.pt` (cabezas, mixer, readouts y configuración) se cargan con `torch.load(..., weights_only=True)`.
- Adaptadores PEFT LoRA para encoder y, cuando procede, para reader.
- No se documentan capacidades de tool calling, visión, audio, modo de razonamiento ni multilingüismo específicas.

## Casos de uso

- Investigación reproducible en contexto latente: cargar un checkpoint con `ActivationContextModel.load(<folder>/ac)` y reproducir las filas del artículo (HotpotQA, LongHealth, Long Code Arena, DeepMath) para validar el método frente a contexto textual.
- Compresión de contexto en pipelines RAG: usar `corpus_compression/KV_NonUniform_G2n_final` para representar documentos largos como tablas KV por capa y cabeza en lugar de tokens, reduciendo el coste de contexto en el reader congelado.
- Compactación de historiales de agentes: aplicar `compaction/S2_ce_r10_c20_s012_final` para resumir trayectorias largas de agentes de código en valores latentes y continuar la tarea con menos tokens de continuación (17,6k en el test-200 del artículo).
- Orquestación multiagente: usar `multi_agent/P3_M_pk_rd_fixed_canon_final` para agregar respuestas parciales de varios subagentes en problemas matemáticos donde solo algunos aciertan.
- Diseño de harness personalizado: entrenar un AC encoder pequeño (Qwen3.5-2B + LoRA) contra un reader Qwen3.5-9B congelado para una tarea propia, siguiendo las cadenas de reconstrucción y ajuste documentadas.
- Estudio de ablaciones: reutilizar los checkpoints de `ablations/` (encoders de 4B, 1,7B y 0,6B con LoRA) para medir el efecto del tamaño del encoder y del modo de escritura.
- Evaluación de latencia y coste: comparar el coste de inyectar valores latentes frente a concatenar texto en el prompt en un reader congelado, usando los checkpoints como referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card para las filas principales del artículo:

| Checkpoint | Tarea | Resultado |
|---|---|---|
| `retrieval_qa/T_res_rq9fr_kI_KL_final` | HotpotQA test, k=100 | 58,0% (texto: 54,4%) |
| `retrieval_qa/T_res_rq9fr_kI_KL_final` | HotpotQA test, k=200 | 60,5% (texto: 57,6%) |
| `corpus_compression/KV_NonUniform_G2n_final` | LongHealth, 400 preguntas | 81,75% |
| `compaction/S2_ce_r10_c20_s012_final` | Long Code Arena test-200 | 69,5% resueltos, 17,6k tokens de continuación |
| `multi_agent/P3_M_pk_rd_fixed_canon_final` | DeepMath test, problemas donde solo algunos de 3 subagentes aciertan | 86,6% |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Depende del reader y del encoder elegidos; el repo completo ocupa 101,1 GB en disco, pero cada checkpoint se descarga por separado.
- GPU recomendadas: no disponible. Los readers son Qwen3.5-9B y Qwen3-4B-Instruct-2507, y los encoders Qwen3.5-2B o Qwen3 de 0,6B a 4B; el tamaño de los readers condiciona la VRAM.
- Cabe en GPU consumer: no confirmado en la información proporcionada; los readers de 9B y 4B requieren evaluar cuantización, que no está documentada.
- Opciones de despliegue: carga mediante el código del repositorio `activation/ac_model/ac_model.py` (`ActivationContextModel.load`) y adaptadores PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay una categoría estándar equivalente: el repositorio no es un modelo base sino un conjunto de checkpoints de un método de contexto latente. La comparación más directa es frente al uso de texto plano en los mismos readers, según los datos del artículo:

| Enfoque | Reader | Tarea | Resultado |
|---|---|---|---|
| Activation Context (`T_res_rq9fr_kI_KL_final`) | Qwen3.5-9B | HotpotQA, k=200 | 60,5% |
| Contexto textual | Qwen3.5-9B | HotpotQA, k=200 | 57,6% |
| Activation Context (`T_res_rq9fr_kI_KL_final`) | Qwen3.5-9B | HotpotQA, k=100 | 58,0% |
| Contexto textual | Qwen3.5-9B | HotpotQA, k=100 | 54,4% |

Frente a otros modelos de la misma categoría (contexto latente o compresión de contexto) no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es material de investigación: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no está pensado como modelo listo para producción.
- No es un modelo autónomo: requiere el código del repositorio `amlatyrngom/activation_context` y los modelos base Qwen para cargarse.
- Los pesos están en float32 y no se documentan formatos cuantizados; el despliegue en GPU consumer no está verificado.
- No se documentan idiomas soportados ni evaluaciones multilingües.
- Riesgo de alucinación: no evaluado en la información disponible; los resultados de HotpotQA y LongHealth son métricas de tarea, no de fiabilidad general.
- Licencia Apache 2.0 para los pesos, pero los modelos base Qwen mantienen sus propias licencias, que deben revisarse para uso comercial.
- Los checkpoints están atados a tareas y readers concretos; no hay evidencia de generalización fuera de los experimentos del artículo.
- Algunos checkpoints incluyen adaptadores LoRA del reader y otros no; con reader congelado, el adaptador se omite porque sus matrices B son cero.

## Enlaces

- Hugging Face: https://huggingface.co/amadoungom/activation-context
- Código: https://github.com/amlatyrngom/activation_context
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
