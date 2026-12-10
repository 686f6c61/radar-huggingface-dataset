# jeanjean38/qwen4-35b-heretic-gguf-t2-f16

## Resumen

Qwen4-35B-A3B «heretic-abliterated» en formato GGUF f16 (trial T2) es una exportación cuantizada del checkpoint abliterado del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario jeanjean38 como artefacto de investigación del estudio ARA. La abliteración es una técnica de edición de pesos que reduce la conducta de rechazo (refusals) del modelo sin reentrenamiento, y este repositorio forma parte de un conjunto de cuatro variantes (dos trials T2/T8, cada uno en f16 y Q4_K_M) seleccionadas como direcciones de ablación Pareto-óptimas entre reducción de rechazos y deriva KL respecto al modelo base.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts (MoE) con 35B parámetros nominales y aproximadamente 3B activos por token, según la nomenclatura del identificador. El repositorio declara 55.518.065.792 parámetros totales en safetensors, cifra que no coincide con el nombre comercial y que conviene tratar con cautela. El GGUF f16 ocupa 103,5 GiB (16,0 bits por peso) e incluye además un proyector multimodal y una cabeza MTP en f16, lo que sugiere capacidades de visión y decodificación multi-token especulativa.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de cuantización f16 con métricas de deriva KL y benchmarks de lm_eval medidos sobre backend llama.cpp CUDA; por otro, advierte de que se trata de un artefacto de investigación sin validación para producción y con la conducta de rechazo deliberadamente reducida, lo que exige precauciones adicionales de uso responsable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según nomenclatura del modelo base Qwen4-35B-A3B; detalles de capas y atención no disponibles |
| Parámetros totales | 55.518.065.792 (dato de safetensors del repo); el identificador comercial indica 35B |
| Parámetros activos | Aproximadamente 3B por token (según sufijo A3B); desglose oficial no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | f16 (16,0 BPW) en este repo; variante Q4_K_M (5,38 BPW) en repo hermano |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal `qwen4-35b-heretic-t2-f16.gguf`, 103,5 GiB), más `mmproj` f16 y cabeza MTP f16 |
| Vocabulario | 248.320 tokens; token EOS 248.046 |
| Backend de referencia | llama.cpp CUDA pin `74e7f4465`, offload completo en H200 (143,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: el identificador indica 35B parámetros nominales con aproximadamente 3B activos por token, patrón habitual en modelos MoE de activación dispersa que buscan reducir el coste de inferencia manteniendo capacidad. El repositorio incluye un proyector multimodal (`mmproj`) y una cabeza MTP (`mtp`), lo que apunta a soporte de entrada visual y a decodificación multi-token especulativa, aunque la model card no detalla su funcionamiento ni el entrenamiento multimodal del modelo base.

El proceso de este artefacto concreto es una edición post-entrenamiento: se parte de un checkpoint «heretic-abliterated» (trial T2 del estudio ARA) y se exporta a GGUF f16 con llama.cpp, sin cuantización adicional en este repo. La abliteración modifica direcciones de activación para reducir la tasa de rechazos, y el estudio mide el compromiso entre esa reducción y la deriva KL frente al modelo base. El trial T2 parte de un ancla de 3/100 rechazos y KL 0,0928 en el checkpoint HF; tras la exportación f16, el GGUF presenta 4/100 rechazos y KL 0,2782, es decir, un incremento de deriva de +0,1854 atribuible al pipeline de exportación. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés, con pipeline declarado `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B; el alcance exacto no está documentado en la model card.
- Entrada multimodal: el repo incluye un proyector `mmproj` en f16, lo que indica soporte de visión, aunque no se detallan las modalidades ni la resolución de imagen.
- Decodificación multi-token especulativa mediante la cabeza MTP incluida en el repositorio.
- Conducta de rechazo reducida de forma deliberada (4/100 en el conjunto `mlabonne/harmful_behaviors`), lo que cambia el perfil de respuesta frente al modelo base.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación sobre abliteración y alineación: el modelo sirve como punto de medida reproducible para estudiar cómo la edición de pesos afecta a la tasa de rechazos y a la deriva KL, comparando el trial T2 f16 con su gemelo Q4_K_M y con el trial T8.
- Evaluación de deriva por cuantización: al existir un repo hermano Q4_K_M del mismo trial, se puede medir el efecto aislado de la cuantización (KL 0,1946 entre Q4_K_M y f16) usando el mismo backend y los mismos prompts.
- Auditoría de seguridad de modelos abliterados: permite construir pipelines de red-teaming que cuantifiquen la reducción de rechazos y detecten respuestas problemáticas antes de cualquier despliegue.
- Reproducción de benchmarks con llama.cpp: el repositorio documenta el pin de CUDA, el vocabulario y el EOS, lo que facilita replicar PIQA, ARC-Easy, HellaSwag y WinoGrande con lm_eval sobre el mismo binario.
- Estudio de cuantización f16 frente a Q4_K_M: comparar precisión (PIQA 0,8156 en f16 frente a 0,8226 en Q4_K_M) y tamaño (103,5 GiB frente a 34,8 GiB) para decidir el compromiso en entornos con VRAM limitada.
- Base para experimentos de decodificación especulativa: la cabeza MTP incluida permite probar técnicas de decodificación multi-token sobre un modelo MoE de gran tamaño y medir su impacto en latencia.
- Referencia para pipelines de exportación GGUF: el flujo documentado (exportar f16, cuantizar con `llama-quantize Q4_K_M`, medir KL contra el gemelo f16) sirve como plantilla para validar otras exportaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card para este GGUF f16, comparados con el ancla HF del checkpoint y con los repos hermanos. Todas las medidas se tomaron en llama.cpp CUDA pin `74e7f4465` con offload completo en H200.

| Métrica | Ancla HF | Este GGUF f16 | Δ vs ancla | T2 Q4_K_M | T8 f16 | T8 Q4_K_M |
|---|---|---|---|---|---|---|
| Rechazos (n/100) | 3/100 | 4/100 | +1 | 8/100 | 7/100 | 5/100 |
| KL vs base | 0,0928 | 0,2782 | +0,1854 | 0,3687 | 0,1714 | 0,2829 |
| KL vs gemelo f16 | — | 0,0000 (self) | — | 0,1946 | — | 0,2362 |
| PIQA | 0,8172 | 0,8156 | −0,0016 | 0,8226 | 0,8259 | 0,8226 |
| ARC-Easy | 0,7929 | 0,7938 | +0,0009 | 0,7934 | 0,8022 | 0,8001 |
| HellaSwag | 0,8281 | 0,8289 | +0,0008 | 0,8231 | 0,8319 | 0,8269 |
| WinoGrande | 0,7009 | 0,6914 | −0,0095 | 0,6969 | 0,7127 | 0,7151 |

Los benchmarks estándar se mantienen prácticamente estables tras la exportación f16 (variaciones inferiores a un punto porcentual), mientras que la deriva KL frente al base se triplica respecto al ancla HF. El trial T8 muestra menor deriva KL (0,1714) y mejores resultados en ARC-Easy, HellaSwag y WinoGrande, pero mayor tasa de rechazos (7/100) que el T2 f16.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero f16 pesa 103,5 GiB, por lo que requiere al menos 104 GiB de memoria de GPU para offload completo; el repo hermano Q4_K_M ocupa 34,8 GiB y permite configuraciones más modestas.
- GPU recomendadas: H200 (143,8 GB) es la plataforma usada en la model card; también cabría en H100 de 80 GB solo con offload parcial o en configuraciones multi-GPU. No cabe en GPUs de consumo en f16.
- GPU de consumo: la variante Q4_K_M de 34,8 GiB podría ejecutarse en una RTX 4090 de 24 GB solo con offload parcial a CPU/RAM, o en configuraciones con dos GPUs de 24 GB; el f16 no es viable en hardware de consumo.
- Opciones de despliegue: llama.cpp y `llama-cpp-python` (backend declarado); otros motores compatibles con GGUF no están verificados en la información disponible.
- Latencia y throughput: no disponibles; la model card no publica medidas de velocidad, solo resultados de precisión y rechazos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B heretic T2 f16 (este repo) | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF f16 | 4/100 rechazos, KL 0,2782, PIQA 0,8156 |
| Qwen4-35B-A3B heretic T2 Q4_K_M (repo hermano) | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_M | 8/100 rechazos, KL 0,3687, PIQA 0,8226, 34,8 GiB |
| Qwen4-35B-A3B heretic T8 f16 (repo hermano) | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF f16 | 7/100 rechazos, KL 0,1714, PIQA 0,8259 |
| Qwen4-35B-A3B heretic T8 Q4_K_M (repo hermano) | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_M | 5/100 rechazos, KL 0,2829, PIQA 0,8226 |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B nominales / ~3B activos | No disponible | No disponible | No disponible | Referencia de KL y de conducta de rechazo original |

No se dispone de datos de benchmarks ni de especificaciones de contexto para el modelo base en la información proporcionada, por lo que la comparación con alternativas externas de la misma categoría queda limitada a las variantes del propio estudio.

## Limitaciones y advertencias

- Modelo abliterado: la conducta de rechazo se ha reducido deliberadamente (4/100 en `mlabonne/harmful_behaviors`), lo que aumenta el riesgo de generar contenido dañino. La model card lo declara explícitamente como artefacto de investigación no apto para despliegue tal cual.
- Deriva KL elevada: el GGUF f16 presenta KL 0,2782 frente al base, casi el triple que el ancla HF (0,0928), lo que indica una desviación de distribución considerable que puede afectar a la coherencia y fidelidad de las respuestas.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de alucinación en la información disponible.
- Idioma: solo se declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar casos de uso con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial del artefacto, pero la conducta abliterada puede incumplir políticas de uso aceptable de plataformas de despliegue y de la propia Qwen; conviene revisar los términos del modelo base.
- Confusión de parámetros: el identificador indica 35B-A3B pero safetensors declara 55,5B totales; conviene verificar el desglose real antes de dimensionar infraestructura.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- Sesgos: no se han publicado análisis de sesgo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Repo hermano T2 Q4_K_M: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Repo hermano T8 f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repo hermano T8 Q4_K_M: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp (backend de referencia, pin 74e7f4465): https://github.com/ggml-org/llama.cpp
- lm_eval (harness de benchmarks): https://github.com/EleutherAI/lm-evaluation-harness
