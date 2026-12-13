# jeanjean38/qwen4-35b-heretic-gguf-t2-f16

## Resumen

Qwen4-35B-A3B heretic-abliterated GGUF (trial T2, f16) es una exportación en formato GGUF del checkpoint abliterado del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario jeanjean38 como parte de un estudio de ablación denominado ARA. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parámetros nominales y 3B activos, según se deduce del sufijo A3B del identificador; el checkpoint safetensors asociado declara 55.518.065.792 parámetros totales. La "abliteración" (abliteration) es una técnica de modificación de pesos que reduce el comportamiento de rechazo (refusals) del modelo sin reentrenamiento.

Este repositorio concreto contiene únicamente el tensor en precisión f16 (16.0 bits por peso, 103,5 GiB), pensado como referencia de medición frente a las variantes cuantizadas del mismo estudio. La model card documenta métricas comparativas de refusals, divergencia KL frente al modelo base y precisión en PIQA, ARC-Easy, HellaSwag y WinoGrande, medidas sobre el backend CUDA de llama.cpp. Es relevante ahora porque ejemplifica una línea de trabajo centrada en el análisis cuantitativo del efecto de la abliteración y de la cuantización sobre el comportamiento del modelo, más que en el rendimiento bruto.

Se trata de un artefacto de investigación, no de un modelo para despliegue en producción, tal como advierte explícitamente el autor. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE), según el sufijo A3B del modelo base; detalles de capas y atención no disponibles |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base) |
| Parametros activos | 3B (deducido del identificador A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Este repo: f16 (16.0 BPW). El estudio publica además q4km, q5km, q4km-imatrix, q3km, q2k y q4_0-pleq1_0 en repos hermanos |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye proyector multimodal y cabeza MTP en f16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts, con 35B parámetros nominales y aproximadamente 3B activos por token, según se desprende del identificador. El repositorio incluye además un proyector multimodal (`mmproj-*f16.gguf`) y una cabeza MTP (`mtp-*f16.gguf`), lo que sugiere capacidades de visión y decodificación especulativa multi-token en el modelo base, aunque la model card no detalla su funcionamiento.

El checkpoint aquí publicado procede de un proceso de abliteración (trial T2) dentro de un estudio de ablación (ARA) que selecciona direcciones de ablación Pareto-óptimas, equilibrando la reducción de rechazos frente a la deriva KL respecto al modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la abliteración, en todo caso, es una modificación post-entrenamiento de pesos y no un reentrenamiento. La exportación a GGUF se realizó con llama.cpp y la evaluación se ejecutó con el pin CUDA `74e7f4465`, `n_vocab` 248320, eos 248046 y offload completo sobre una H200 de 143,8 GB.

## Capacidades

- Generación de texto en inglés, con la pipeline declarada `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Capacidades multimodales potenciales: el repo incluye un proyector multimodal en f16, aunque la model card no especifica qué modalidades cubre.
- Decodificación especulativa potencial mediante la cabeza MTP incluida en el repositorio.
- Comportamiento de rechazo reducido por diseño (4/100 refusals en la prueba de `mlabonne/harmful_behaviors`), lo que cambia el perfil de respuesta frente al modelo base.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Investigación sobre abliteración: el modelo sirve como referencia f16 para medir la deriva KL y el cambio en la tasa de rechazos frente al checkpoint original, tal como hace la propia model card con las variantes cuantizadas.
- Estudio de cuantización: al ser el "gemelo" f16 de las variantes q4km, q5km, q3km, etc., permite aislar la deriva inducida exclusivamente por la cuantización comparando distribuciones de primer token sobre el mismo conjunto de prompts.
- Evaluación de seguridad de modelos abliterados: útil para medir empíricamente cuánto se reduce la tasa de rechazo (3/100 en el ancla HF, 4/100 en este GGUF) y qué coste tiene en benchmarks estándar.
- Reproducción de experimentos con llama.cpp: el formato GGUF es agnóstico al backend y se puede cargar con llama.cpp o `llama-cpp-python`, lo que facilita replicar las mediciones del autor en el mismo pin de CUDA.
- Análisis de robustez en tareas de sentido común: los resultados en PIQA, ARC-Easy, HellaSwag y WinoGrande permiten comparar el efecto de la abliteración en tareas de razonamiento cotidiano.
- Base para líneas de investigación sobre alineación y control: comparar el comportamiento del modelo abliterado con el base ayuda a estudiar qué representaciones internas codifican el rechazo.

## Benchmarks y rendimiento

Resultados publicados en la model card para este GGUF f16 frente al ancla HF del mismo checkpoint (delta = GGUF − ancla HF):

| Métrica | Ancla HF | Este GGUF (f16) | Δ |
|---|---|---|---|
| Refusals (n/100) | 3/100 | 4/100 | +1 |
| KL vs base | 0.0928 | 0.2782 | +0.1854 |
| PIQA | 0.8172 | 0.8156 | -0.0016 |
| ARC-Easy | 0.7929 | 0.7938 | +0.0009 |
| HellaSwag | 0.8281 | 0.8289 | +0.0008 |
| WinoGrande | 0.7009 | 0.6914 | -0.0095 |

Comparación con las variantes cuantizadas del mismo estudio (mismas métricas, mismo backend):

| Repo | dtype | Refusals /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande | Tamaño aprox. | BPW |
|---|---|---|---|---|---|---|---|---|---|
| t2-f16 (este) | f16 | 4 | 0.2782 | 0.8156 | 0.7938 | 0.8289 | 0.6914 | 103,5 GiB | 16.0 |
| t2-q4km | q4km | 8 | 0.3687 | 0.8226 | 0.7934 | 0.8231 | 0.6969 | 34,8 GiB | 5.38 |
| t8-f16 | f16 | 7 | 0.1714 | 0.8259 | 0.8022 | 0.8319 | 0.7127 | 103,5 GiB | 16.0 |
| t8-q4km | q4km | 5 | 0.2829 | 0.8226 | 0.8001 | 0.8269 | 0.7151 | 34,8 GiB | 5.38 |
| t8-q5km | q5km | 5 | 0.1997 | 0.8232 | 0.7988 | 0.8308 | 0.7182 | 39,2 GiB | 6.07 |
| t8-q4km-imatrix | q4km-imatrix | 4 | 0.3168 | 0.8248 | 0.7971 | 0.8257 | 0.7096 | 34,8 GiB | 5.38 |
| t8-q3km | q3km | 4 | 0.5936 | 0.8166 | 0.8064 | 0.8240 | 0.7032 | 28,4 GiB | 4.40 |
| t8-q2k | q2k | 7 | 0.5617 | 0.8107 | 0.8009 | 0.8038 | 0.7072 | 24,9 GiB | 3.85 |
| t9-q4_0-pleq1_0 | q4_0-pleq1_0 | 8 | 0.5254 | 0.8090 | 0.8060 | 0.8189 | 0.7135 | 23,1 GiB | 3.58 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas de razonamiento o código.

## Requisitos de hardware

- VRAM estimada para este f16: aproximadamente 103,5 GiB de pesos más overhead de contexto y caché KV; en la práctica requiere GPUs de clase数据中心 con al menos 120-140 GB de memoria combinada.
- GPU recomendadas para f16: H200 (143,8 GB, la usada por el autor), H100 80 GB en configuración multi-GPU, A100 80 GB en multi-GPU.
- No cabe en GPUs de consumo en f16. Las variantes cuantizadas del estudio sí son viables en consumer: q4km (~34,8 GiB) requiere una RTX 4090 de 24 GB en offload parcial o dos GPUs; q3km (~28,4 GiB) y q2k (~24,9 GiB) se acercan al límite de una sola RTX 4090; q4_0-pleq1_0 (~23,1 GiB) es la única que encaja con margen en 24 GB.
- Opciones de despliegue: llama.cpp (backend de referencia del estudio), `llama-cpp-python`, y cualquier runtime compatible con GGUF. vLLM, TGI u Ollama no están confirmados para este repositorio en la información disponible.
- Latencia y throughput: no disponibles. El autor solo documenta el entorno de evaluación (H200, offload completo, pin CUDA `74e7f4465`), sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B heretic-abliterated t2 f16 (este) | 55,5B (safetensors) | ~3B (A3B) | no disponible | Apache 2.0 | GGUF f16 | Checkpoint abliterado, artefacto de investigación |
| Qwen4-35B-A3B (base) | 55,5B (safetensors) | ~3B (A3B) | no disponible | Apache 2.0 | safetensors | Modelo original sin abliterar; referencia de KL |
| Variantes q4km/q5km/q3km del mismo estudio | igual | igual | no disponible | Apache 2.0 | GGUF | Mismo checkpoint con distinta cuantización; menor VRAM |
| Otros modelos MoE de ~35B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas externas en la información proporcionada |

No se dispone de datos de benchmarks de terceros que permitan comparar este modelo con alternativas de la misma categoría fuera del propio estudio ARA.

## Limitaciones y advertencias

- Artefacto de investigación: el autor advierte explícitamente que no debe desplegarse tal cual y que no debe usarse para generar contenido dañino.
- La abliteración reduce los rechazos (4/100 frente a 3/100 del ancla HF), lo que implica un perfil de seguridad alterado y mayor probabilidad de responder a solicitudes que el modelo base rechazaría.
- Deriva KL frente al modelo base de 0.2782, superior a la del ancla HF (0.0928); indica una desviación no trivial en la distribución de salida.
- Idioma limitado al inglés según el campo `language`; no hay evidencia de soporte multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable a cualquier modelo de lenguaje.
- Sesgos: no documentados en la model card; el proceso de abliteración puede alterar sesgos de forma no controlada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue y la responsabilidad sobre el contenido generado recae en el usuario.
- Tamaño prohibitivo en f16 (103,5 GiB); para uso práctico hay que recurrir a las variantes cuantizadas, que introducen deriva adicional (KL vs f16 de hasta 0.60 en q2k).
- No se documentan la longitud de contexto, el soporte de tool calling ni el modo thinking; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano q4km (t2): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Repo hermano t8 f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repo hermano t8 q4km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Repo hermano t8 q5km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Repo hermano t8 q4km-imatrix: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Repo hermano t8 q3km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Repo hermano t8 q2k: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Repo hermano t9 q4_0-pleq1_0: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper o blog del estudio ARA: no disponible en la información proporcionada.
