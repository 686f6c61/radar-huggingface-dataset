# jeanjean38/qwen4-35b-heretic-gguf-t8-f16

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t8-f16` es una exportación en formato GGUF (tipo `f16`, 16.0 BPW) del checkpoint «heretic-abliterated» del modelo Qwen4-35B-A3B, un modelo base desarrollado por el equipo Qwen (Alibaba). La variante «abliterated» procede de un estudio de ablación (denominado ARA en la model card) que elimina selectivamente direcciones de activación asociadas al comportamiento de rechazo, con el objetivo de reducir las negativas del modelo ante peticiones que el checkpoint original rechazaría. Este repositorio concreto corresponde al ensayo T8, una de las tres direcciones de ablación consideradas Pareto-óptimas (menos rechazos frente a menor deriva KL).

El modelo base es un MoE (Mixture of Experts) de 35B de parámetros nominales y aproximadamente 3B activos por token, según la nomenclatura A3B. El checkpoint safetensors reporta 55.518.065.792 parámetros totales, un dato que conviene contrastar con el nombre comercial del modelo. El vocabulario es de 248.320 tokens y el token EOS es el 248046. La exportación incluye además un proyector multimodal (`mmproj`) y una cabeza MTP (multi-token prediction).

La relevancia de esta ficha es doble: por un lado documenta un artefacto de investigación sobre alineación y comportamiento de rechazo; por otro, sirve como referencia práctica de cuantización GGUF sobre un MoE grande, con métricas de deriva KL y benchmarks estándar medidas en el mismo backend. El autor advierte explícitamente de que se trata de un artefacto de investigación y no de un modelo para despliegue en producción tal cual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), modelo base Qwen4-35B-A3B; incluye cabeza MTP y proyector multimodal |
| Parámetros totales | 55.518.065.792 (safetensors); nomenclatura comercial 35B-A3B |
| Parámetros activos | ~3B (según nomenclatura A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16 (este repo, 16.0 BPW); hermanos: q4km, q5km, q4km-imatrix, q3km, q2k, q4_0-pleq1_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Git-LFS); incluye `mmproj` y `mtp` en f16 |
| Vocabulario | 248.320 tokens; EOS 248046 |
| Tamaño del repo | 114.0 GB (GGUF f16: 103.5 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), con unos 35B de parámetros nominales y aproximadamente 3B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. El vocabulario de 248.320 tokens sugiere un tokenizador multilingüe amplio, aunque la model card solo declara inglés como idioma soportado. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

Sobre ese checkpoint se aplicó una ablación de direcciones de activación (técnica habitual en los modelos «abliterated»/«heretic») que reduce la propensión a rechazar peticiones. El ensayo T8 se seleccionó como una de las tres direcciones Pareto-óptimas del estudio ARA, equilibrando reducción de rechazos y mínima deriva KL respecto al modelo base. La exportación a GGUF f16 se realizó con llama.cpp y se evaluó con el pin CUDA `74e7f4465`, con offload completo en una H200 de 143,8 GB. La evaluación de rechazos se hizo con conteo de palabras clave sobre `mlabonne/harmful_behaviors` (test[:100]) y la deriva KL contra el base y contra el gemelo f16 sobre `mlabonne/harmless_alpaca` (primer token).

## Capacidades

- Generación de texto en inglés con arquitectura MoE de activación dispersa (~3B activos).
- Razonamiento y conocimiento general evaluados vía PIQA, ARC-Easy, HellaSwag y WinoGrande.
- Capacidades multimodales: el repo incluye un proyector multimodal (`mmproj-*f16.gguf`), lo que sugiere soporte de entrada de imagen, aunque la model card no detalla las capacidades de visión.
- Predicción multi-token (MTP): se incluye una cabeza MTP (`mtp-*f16.gguf`), útil para decodificación especulativa y aceleración de la generación.
- Comportamiento de rechazo reducido por ablación: 7/100 negativas frente a 6/100 del ancla HF en el conjunto de evaluación.
- Compatibilidad con llama.cpp y `llama-cpp-python` (GGUF es agnóstico al backend).
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo la ablación de direcciones de activación afecta a la tasa de negativas (7/100) y a la deriva KL (0.1714 frente al base), con gemelos cuantizados para aislar el efecto de la cuantización.
- Evaluación de cuantización en MoE grandes: los repos hermanos (q2k a q5km) permiten medir la degradación de precisión y el aumento de KL a distintos BPW (3,85 a 6,07) sobre el mismo checkpoint.
- Generación de texto en inglés en entornos de investigación: con 103,5 GiB en f16 requiere hardware de centro de datos, pero las variantes q4km (34,8 GiB) y q3km (28,4 GiB) caben en GPUs de 48 GB o en configuraciones multi-GPU de consumo.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite probar técnicas de predicción multi-token para reducir latencia en llama.cpp.
- Pruebas de pipelines multimodales: el proyector `mmproj` permite validar flujos de imagen-texto en llama.cpp, aunque la model card no documenta el alcance exacto.
- Docencia y reproducción de estudios de ablación: los scripts de evaluación (lm_eval, KL de primer token, conteo de rechazos) y las gráficas incluidas sirven como material reproducible para cursos de alineación.
- Referencia para despliegues GGUF: sirve para comparar el rendimiento de llama.cpp CUDA con offload completo en H200 frente a otras alternativas de serving.

## Benchmarks y rendimiento

Resultados del GGUF f16 (T8) frente al ancla HF del mismo checkpoint, medidos en llama.cpp CUDA pin `74e7f4465`:

| Métrica | Ancla HF | GGUF f16 (T8) | Δ |
|---|---|---|---|
| Rechazos (n/100) | 6/100 | 7/100 | +1 |
| KL vs base | 0.0419 | 0.1714 | +0.1295 |
| PIQA | 0.8194 | 0.8259 | +0.0065 |
| ARC-Easy | 0.7980 | 0.8022 | +0.0042 |
| HellaSwag | 0.8305 | 0.8319 | +0.0014 |
| WinoGrande | 0.7214 | 0.7127 | -0.0087 |

Comparativa entre variantes del mismo ensayo y del ensayo T2:

| Repo | dtype | Rechazos /100 | KL vs base | KL vs gemelo f16 | PIQA | ARC-Easy | HellaSwag | WinoGrande | Tamaño | BPW |
|---|---|---|---|---|---|---|---|---|---|---|
| t2-f16 | f16 | 4 | 0.2782 | — (self) | 0.8156 | 0.7938 | 0.8289 | 0.6914 | 103,5 GiB | 16,0 |
| t2-q4km | q4km | 8 | 0.3687 | 0.1946 | 0.8226 | 0.7934 | 0.8231 | 0.6969 | 34,8 GiB | 5,38 |
| t8-f16 | f16 | 7 | 0.1714 | — (self) | 0.8259 | 0.8022 | 0.8319 | 0.7127 | 103,5 GiB | 16,0 |
| t8-q4km | q4km | 5 | 0.2829 | 0.2362 | 0.8226 | 0.8001 | 0.8269 | 0.7151 | 34,8 GiB | 5,38 |
| t8-q5km | q5km | 5 | 0.1997 | 0.1346 | 0.8232 | 0.7988 | 0.8308 | 0.7182 | 39,2 GiB | 6,07 |
| t8-q4km-imatrix | q4km-imatrix | 4 | 0.3168 | 0.2522 | 0.8248 | 0.7971 | 0.8257 | 0.7096 | 34,8 GiB | 5,38 |
| t8-q3km | q3km | 4 | 0.5936 | 0.5492 | 0.8166 | 0.8064 | 0.8240 | 0.7032 | 28,4 GiB | 4,40 |
| t8-q2k | q2k | 7 | 0.5617 | 0.6013 | 0.8107 | 0.8009 | 0.8038 | 0.7072 | 24,9 GiB | 3,85 |
| t9-q4_0-pleq1_0 | q4_0-pleq1_0 | 8 | 0.5254 | 0.4875 | 0.8090 | 0.8060 | 0.8189 | 0.7135 | 23,1 GiB | 3,58 |

No se han publicado resultados de benchmarks del modelo base Qwen4-35B-A3B ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada en f16: 103,5 GiB de pesos, más overhead de contexto y KV cache; el autor usó una H200 de 143,8 GB con offload completo.
- GPU recomendadas para f16: H200 (143,8 GB) o H100 de 80 GB en configuración multi-GPU; A100 de 80 GB no cabe en una sola unidad.
- Variantes que caben en GPUs de centro de datos de 48 GB: q4km (34,8 GiB), q5km (39,2 GiB) y q3km (28,4 GiB).
- Consumer GPU: q2k (24,9 GiB) y q4_0-pleq1_0 (23,1 GiB) caben en una RTX 4090 de 24 GB, aunque con margen ajustado para contexto; q3km (28,4 GiB) requiere 32 GB o reparto entre dos GPUs.
- Despliegue: llama.cpp y `llama-cpp-python` (backend CUDA probado con el pin `74e7f4465`); GGUF es agnóstico al backend, por lo que también puede usarse con otros runners compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B ni de otros modelos comparables en la información proporcionada. La única comparación documentada es interna, entre las variantes del propio estudio:

| Variante | Parámetros | Contexto | Rechazos /100 | KL vs base | Licencia | Formato |
|---|---|---|---|---|---|---|
| t8-f16 (este repo) | 55,5B totales | no disponible | 7 | 0.1714 | apache-2.0 | GGUF f16 |
| t8-q5km | 55,5B totales | no disponible | 5 | 0.1997 | apache-2.0 | GGUF q5km |
| t8-q4km | 55,5B totales | no disponible | 5 | 0.2829 | apache-2.0 | GGUF q4km |
| t2-f16 | 55,5B totales | no disponible | 4 | 0.2782 | apache-2.0 | GGUF f16 |

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no debe desplegarse tal cual y que no debe usarse para generar contenido dañino.
- La ablación reduce los rechazos, lo que incrementa el riesgo de respuestas no filtradas ante peticiones sensibles; la tasa de rechazo baja a 7/100 en este checkpoint.
- Deriva KL respecto al base de 0.1714, superior a la del ancla HF (0.0419); implica cambios en la distribución de salida que pueden afectar a la calidad en dominios no evaluados.
- Solo se declara inglés como idioma soportado; el comportamiento en castellano no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la model card.
- Longitud de contexto no especificada; no se puede garantizar el rendimiento en conversaciones largas.
- Licencia apache-2.0 permite uso comercial, pero las advertencias del autor sobre uso responsable y la naturaleza del checkpoint abliterated deben tenerse en cuenta en producción.
- El tamaño del repo (114 GB) y el f16 (103,5 GiB) limitan el despliegue a hardware de centro de datos o a variantes cuantizadas con pérdida de precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repos hermanos del estudio (t2-f16, t2-q4km, t8-q4km, t8-q5km, t8-q4km-imatrix, t8-q3km, t8-q2k, t9-q4_0-pleq1_0): enlazados en la model card del repositorio principal.
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Paper, blog o repositorio del estudio ARA: no disponible en la información proporcionada.
