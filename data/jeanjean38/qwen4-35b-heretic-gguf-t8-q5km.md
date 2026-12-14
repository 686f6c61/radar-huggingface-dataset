# jeanjean38/qwen4-35b-heretic-gguf-t8-q5km

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t8-q5km` es una exportación en formato GGUF del checkpoint «heretic-abliterated» del modelo Qwen4-35B-A3B (trial T8 del estudio ARA), cuantizada con llama.cpp en Q5_K_M. El modelo base es un Qwen4-35B-A3B de arquitectura MoE (35B de parámetros nominales, ~3B activos por token según la nomenclatura A3B), aunque los metadatos del Hub reportan 55.518.065.792 parámetros totales en los pesos, lo que sugiere que el recuento incluye componentes adicionales o que la nomenclatura del checkpoint no coincide exactamente con el recuento de tensores. El autor es jeanjean38, un tercero independiente, no el equipo de Qwen.

La particularidad de este checkpoint es la «abliteración»: se ha aplicado una técnica de edición de pesos orientada a reducir el comportamiento de rechazo (refusals) del modelo alineado original. El autor reporta que el f16 de origen reduce los rechazos a 7/100 en `mlabonne/harmful_behaviors` (test[:100]) frente al modelo base, y que esta cuantización Q5_K_M mantiene 5/100. Se trata, por tanto, de un artefacto de investigación, no de un modelo para despliegue en producción tal cual.

La relevancia de esta ficha está en que documenta una cuantización concreta (Q5_K_M, ~39,2 GiB, 6,07 BPW) que el autor presenta como el «rung» con menor deriva de cuantización de toda la escalera (KL vs f16 twin de 0,1346) y una precisión media prácticamente idéntica al f16 (delta medio de -0,0004 en PIQA, ARC-Easy, HellaSwag y WinoGrande). Es, en la práctica, la opción de compromiso entre tamaño y fidelidad dentro de la familia de GGUF publicada por este autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (designación A3B del modelo base); detalles internos del base no disponibles en la información proporcionada |
| Parametros totales | 55.518.065.792 según metadatos del Hub; el nombre del modelo indica 35B-A3B |
| Parametros activos | ~3B por token según la nomenclatura A3B del modelo base (no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta ficha); la familia incluye f16, Q4_K_M, Q4_K_M imatrix, Q3_K_M, Q2_K y Q4_0-pleq1_0 |
| Idiomas soportados | en (inglés) según la model card y los tags del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 3B de parámetros activos por token según la nomenclatura del checkpoint. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card del modelo base, que no se incluye en esta ficha.

Sobre el checkpoint aquí publicado, el autor aplica una abliteración (edición de direcciones de activación para reducir rechazos) en el trial T8, con anclas declaradas de 6/100 rechazos y KL 0,0419 respecto al base. Posteriormente exporta a GGUF f16 y cuantiza con `llama-quantize Q5_K_M`. La evaluación se realizó en un backend llama.cpp CUDA con pin `74e7f4465`, `n_vocab` 248320, `eos` 248046 y offload completo. No se documentan innovaciones arquitectónicas propias de esta cuantización más allá del proceso estándar de cuantización K-quants con importancia por bloques.

## Capacidades

- Generación de texto en inglés, con la pipeline declarada `text-generation`.
- Razonamiento y respuesta multi-turno heredados del modelo base Qwen4-35B-A3B (capacidades específicas del base no detalladas en la información proporcionada).
- Perfil de rechazos reducido por abliteración: 5/100 en `mlabonne/harmful_behaviors` (test[:100]) según el autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue vía infraestructura de inferencia.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada para este checkpoint.
- Capacidades multilingües: limitadas a inglés según la model card; no se declaran otros idiomas.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo sirve para reproducir y comparar el efecto de la edición de pesos sobre la tasa de rechazos (5/100 frente a 7/100 del f16) y sobre la deriva KL, en un entorno controlado con llama.cpp.
- Evaluación de cuantizaciones: al ser el «rung» Q5_K_M de una escalera completa (f16, q4km, q3km, q2k), permite medir empíricamente el compromiso entre tamaño (39,22 GiB) y fidelidad (KL 0,1346 vs f16) en tareas como PIQA o HellaSwag.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: con 39,22 GiB en Q5_K_M y offload completo, encaja en configuraciones de 48 GB de VRAM (A6000, L40S, RTX 6000 Ada) para generación de texto en inglés.
- Generación de texto creativo o de ficción sin filtros de rechazo excesivos: útil en prototipos donde el comportamiento de rechazo del modelo alineado resulta limitante, siempre con revisión humana y dentro de un marco de uso responsable.
- Benchmarking de backend: sirve como referencia para comparar el rendimiento de llama.cpp frente a otros runners (vLLM, TGI) con un checkpoint MoE cuantizado de ~39 GiB.
- Estudio de robustez de cuantización K-quants: la comparación con `q4km-imatrix` y `q4km` publicada por el autor permite analizar el impacto de imatrix y del nivel de bits en la perplejidad y en las métricas de clasificación.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta cuantización frente a su gemelo f16, medidos en llama.cpp CUDA (pin `74e7f4465`):

| Metrica | f16 twin | Este GGUF (q5km) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 5/100 | -2 |
| KL vs base | 0,1714 | 0,1997 | +0,0283 |
| KL vs f16 twin | 0,0000 | 0,1346 | +0,1346 |
| KL vs q4km publicado | — | 0,3578 | — |
| PIQA | 0,8259 | 0,8232 | -0,0027 |
| ARC-Easy | 0,8022 | 0,7988 | -0,0034 |
| HellaSwag | 0,8319 | 0,8308 | -0,0011 |
| WinoGrande | 0,7127 | 0,7182 | +0,0055 |
| Tamano aproximado | 103,46 GiB | 39,22 GiB | 2,64x |

Comparación dentro de la escalera de cuantizaciones del mismo autor:

| Rung | Tamano aprox. | Delta medio de precision | KL vs f16 twin | KL vs q4km publicado | Rechazos (n/100) |
|---|---|---|---|---|---|
| t8 f16 | 103,46 GiB | +0,0000 | 0,0000 | — | 7/100 |
| t8 q4km (publicado) | 34,80 GiB | -0,0020 | 0,2362 | — | 5/100 |
| t8 q5km | 39,22 GiB | -0,0004 | 0,1346 | 0,3578 | 5/100 |
| t8 q4km-imatrix | 34,80 GiB | -0,0039 | 0,2522 | 0,3002 | 4/100 |
| t8 q3km | 28,43 GiB | -0,0056 | 0,5492 | 0,6423 | 4/100 |
| t8 q2k | 24,91 GiB | -0,0125 | 0,6013 | 0,7271 | 7/100 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~39,22 GiB de pesos en Q5_K_M; con offload completo se recomienda al menos 48 GB de VRAM para dejar margen a la caché KV y al contexto.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), RTX 6000 Ada (48 GB), A100 80 GB, H100 80 GB. En GPUs de 24 GB (RTX 4090) no cabe con offload completo; requeriría offload parcial a CPU/RAM.
- Cabe en consumer GPU: no de forma completa en 24 GB; sí en configuraciones multi-GPU o con offload parcial.
- Opciones de despliegue: llama.cpp (backend de referencia usado por el autor), Ollama, y runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con infraestructura de endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `jeanjean38/qwen4-35b-heretic-gguf-t8-q5km` (este) | 35B-A3B nominales; 55,5B en metadatos | no disponible | apache-2.0 | GGUF Q5_K_M | 39,22 GiB, KL vs f16 0,1346, 5/100 rechazos |
| `jeanjean38/qwen4-35b-heretic-gguf-t8-q4km` | 35B-A3B nominales | no disponible | apache-2.0 | GGUF Q4_K_M | 34,80 GiB, KL vs f16 0,2362, 5/100 rechazos |
| `jeanjean38/qwen4-35b-heretic-gguf-t8-f16` | 35B-A3B nominales | no disponible | apache-2.0 | GGUF f16 | 103,46 GiB, referencia de fidelidad, 7/100 rechazos |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | apache-2.0 (según este repo) | safetensors (presumiblemente) | Modelo alineado original; sin abliteración |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: reduce deliberadamente la tasa de rechazos, por lo que puede generar contenido que el modelo base rechazaría. El autor lo declara explícitamente como artefacto de investigación y no apto para despliegue tal cual.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplicable el riesgo habitual de los modelos de lenguaje.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto: la longitud de contexto no se documenta en esta ficha; conviene consultar la model card del base antes de usarlo en tareas de contexto largo.
- Licencia apache-2.0: permite uso comercial según los términos de la licencia, pero la naturaleza abliterada del checkpoint traslada al usuario la responsabilidad sobre el contenido generado y sobre el cumplimiento de políticas de moderación.
- Evaluación limitada: los benchmarks publicados se reducen a PIQA, ARC-Easy, HellaSwag y WinoGrande, más métricas de rechazo y KL; no hay datos de MMLU, HumanEval, GSM8K ni de tareas agénticas.
- Tamaño: 39,22 GiB en disco y en VRAM con offload completo, lo que excluye GPUs de consumo de 24 GB sin offload parcial.
- Reproducibilidad: las métricas dependen del pin de llama.cpp (`74e7f4465`) y de la configuración de evaluación del autor; otros backends pueden arrojar valores distintos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repos hermanos de la escalera (según la model card):
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
  - https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0
- Paper del estudio ARA: no disponible en la información proporcionada.
- Blog o demo del autor: no disponible en la información proporcionada.
