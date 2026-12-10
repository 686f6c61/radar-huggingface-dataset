# jeanjean38/qwen4-35b-heretic-gguf-t8-q5km

## Resumen

Qwen4-35B-A3B heretic-abliterated GGUF (trial T8, cuantización Q5_K_M) es una exportación GGUF de un checkpoint derivado de Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 55.518.065.792 parámetros totales. El autor de la ficha, jeanjean38, publica esta variante como artefacto de investigación dentro de un estudio de abliteración (eliminación de comportamiento de rechazo) denominado ARA, en el que el trial T8 corresponde a una de las tres direcciones de ablación Pareto-óptimas (reducción de rechazos frente a deriva KL).

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba; la variante aquí descrita ha sido modificada mediante técnicas de abliteración para reducir la tasa de respuestas de rechazo, y posteriormente cuantizada a Q5_K_M con llama.cpp. El repositorio incluye únicamente el fichero GGUF en Q5_K_M (39,22 GiB, 6,07 bits por peso), con un perfil de rechazos de 5/100 y una deriva KL frente a su gemelo f16 de 0,1346, la más baja de toda la escalera de cuantizaciones publicada.

La relevancia de esta ficha es doble: por un lado documenta el comportamiento de una cuantización Q5_K_M sobre un modelo MoE de gran tamaño, con métricas de drift y benchmarks estándar; por otro, advierte de que se trata de un artefacto de investigación con comportamiento de rechazo reducido, no apto para despliegue directo en producción sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según modelo base Qwen4-35B-A3B; detalles de capas y atención no disponibles |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta ficha); en la familia de repositorios hermanos: f16, Q4_K_M, Q4_K_M-imatrix, Q3_K_M, Q2_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 39,22 GiB (6,07 BPW) |
| Vocabulario | n_vocab 248320, eos 248046 |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 55,5 mil millones de parámetros totales. La información proporcionada no detalla el número de capas, la dimensión oculta, el número de expertos ni la composición exacta del dataset de entrenamiento original de Qwen4. Tampoco se especifican los tokens de entrenamiento ni si hubo fases de RLHF o DPO en el modelo base.

Sobre ese checkpoint se aplicó un proceso de abliteración (eliminación de la dirección de rechazo en el espacio de activaciones) correspondiente al trial T8 del estudio ARA, con anclas declaradas de 6/100 rechazos y 0,0419 de deriva KL. Posteriormente se exportó a GGUF en f16 y se cuantizó con `llama-quantize Q5_K_M`. La evaluación se realizó en llama.cpp con backend CUDA (pin 74e7f4465), offload completo sobre una GPU H200 de 143,8 GB, usando `mlabonne/harmful_behaviors` (test[:100]) para contar rechazos por palabras clave y `mlabonne/harmless_alpaca` para medir la divergencia KL de primeras distribuciones de token.

## Capacidades

- Generación de texto en inglés (único idioma declarado en la model card).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Comportamiento de rechazo reducido por abliteración: 5/100 rechazos en `harmful_behaviors` frente a 7/100 del gemelo f16.
- Cuantización Q5_K_M con paridad de precisión casi total respecto a f16: delta de accuracy medio de -0,0004 en la batería PIQA/ARC-Easy/HellaSwag/WinoGrande.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo sirve como artefacto controlado para estudiar cómo varía la tasa de rechazo y la deriva KL entre cuantizaciones (Q5_K_M frente a f16 y Q4_K_M) sobre un mismo checkpoint.
- Evaluación de cuantizaciones en MoE: permite medir el impacto real de Q5_K_M (6,07 BPW) frente a Q4_K_M (5,38 BPW) en un modelo de 55,5 mil millones de parámetros, con datos de PIQA, ARC-Easy, HellaSwag y WinoGrande.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: con 39,22 GiB de pesos, cabe en GPUs de 48 GB o superiores con offload completo, útil para prototipado interno.
- Generación de texto en inglés para tareas de investigación que requieran menor tasa de rechazo que el modelo base, siempre en entornos controlados y con revisión humana.
- Comparación de metodologías de cuantización: el repositorio publica una escalera completa (f16, Q4_K_M, Q4_K_M-imatrix, Q3_K_M, Q2_K) que permite reproducir experimentos de drift.
- Base para estudios de robustez: al conocerse las métricas exactas de KL y accuracy por rung, se puede usar como referencia en trabajos sobre degradación por cuantización en arquitecturas MoE.

## Benchmarks y rendimiento

Resultados publicados en la model card para esta cuantización (Q5_K_M, trial T8) frente a su gemelo f16:

| Metrica | f16 twin | Q5_K_M (esta ficha) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 5/100 | -2 |
| KL vs base | 0,1714 | 0,1997 | +0,0283 |
| KL vs f16 twin | 0,0000 | 0,1346 | +0,1346 |
| KL vs Q4_K_M publicado | — | 0,3578 | — |
| PIQA | 0,8259 | 0,8232 | -0,0027 |
| ARC-Easy | 0,8022 | 0,7988 | -0,0034 |
| HellaSwag | 0,8319 | 0,8308 | -0,0011 |
| WinoGrande | 0,7127 | 0,7182 | +0,0055 |
| Tamano aproximado | 103,46 GiB | 39,22 GiB | 2,64× menor |

Comparación dentro de la escalera de cuantizaciones del mismo trial T8:

| Rung | Tamano | Delta accuracy medio | KL vs f16 | Rechazos |
|---|---|---|---|---|
| f16 | 103,46 GiB | +0,0000 | 0,0000 | 7/100 |
| Q4_K_M | 34,80 GiB | -0,0020 | 0,2362 | 5/100 |
| Q5_K_M | 39,22 GiB | -0,0004 | 0,1346 | 5/100 |
| Q4_K_M-imatrix | 34,80 GiB | -0,0039 | 0,2522 | 4/100 |
| Q3_K_M | 28,43 GiB | -0,0056 | 0,5492 | 4/100 |
| Q2_K | 24,91 GiB | -0,0125 | 0,6013 | 7/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento o código en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~40 GB para los pesos en Q5_K_M (39,22 GiB) más overhead de contexto y caché KV; con offload completo se recomienda 48 GB o más.
- GPU recomendadas: H200 (usada en la evaluación, 143,8 GB), A100 80 GB, H100 80 GB; en GPUs de 48 GB (RTX 6000 Ada, A6000, L40S) cabe con offload completo ajustando el contexto.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con offload completo en Q5_K_M; sería necesario offload parcial a CPU o bajar a Q2_K (24,91 GiB, aún al límite) o Q3_K_M (28,43 GiB).
- Opciones de despliegue: llama.cpp (backend CUDA verificado en la model card), Ollama y otros runners compatibles con GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B heretic-abliterated Q5_K_M (esta ficha) | 55,5 mil millones | no disponible | apache-2.0 | GGUF | 39,22 GiB, 5/100 rechazos, KL vs f16 0,1346 |
| Qwen4-35B-A3B heretic-abliterated Q4_K_M (t8) | 55,5 mil millones | no disponible | apache-2.0 | GGUF | 34,80 GiB, 5/100 rechazos, KL vs f16 0,2362 |
| Qwen4-35B-A3B heretic-abliterated f16 (t8) | 55,5 mil millones | no disponible | apache-2.0 | GGUF | 103,46 GiB, 7/100 rechazos, referencia |
| Qwen4-35B-A3B (modelo base) | 55,5 mil millones | no disponible | no disponible | safetensors (presumible) | sin abliterar; métricas de rechazo no disponibles |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE de ~50B) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que no debe desplegarse tal cual y que no debe usarse para generar contenido dañino.
- Abliteración: reduce el comportamiento de rechazo (5/100 frente a 7/100 del f16), lo que implica menor protección frente a solicitudes problemáticas; requiere salvaguardas externas en cualquier uso real.
- Solo inglés: el único idioma declarado es `en`; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto no documentado: se desconoce la longitud de contexto soportada, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos: no se documentan sesgos específicos en la model card.
- Licencia apache-2.0: permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado, ya que la información proporcionada no la detalla.
- Cuantización Q5_K_M: aunque la deriva es baja (KL 0,1346 frente a f16), existe degradación medible; para usos sensibles a la precisión se recomienda el f16.
- Sin datos de MMLU, HumanEval o GSM8K: no se puede evaluar el rendimiento en razonamiento o código con la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano f16 (t8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repositorio hermano Q4_K_M (t8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Repositorio hermano Q4_K_M-imatrix (t8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Repositorio hermano Q3_K_M (t8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Repositorio hermano Q2_K (t8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Repositorio hermano f16 (t2): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Repositorio hermano Q4_K_M (t2): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp: https://github.com/ggml-org/llama.cpp
