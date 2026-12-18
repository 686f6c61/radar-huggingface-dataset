# Hilario94/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF es una versión "decensored" (abliterated) del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario Hilario94 en Hugging Face, derivado del trabajo previo de OS-Software, y se distribuye exclusivamente en formato GGUF para llama.cpp en diez cuantizaciones distintas (UD-Q8_K_XL hasta GSQ-RCO-IQ2_S).

La modificación se realiza mediante un fork propio de la herramienta Heretic, que aplica ediciones OT-Ridge sobre proyecciones de salida de atención y del experto compartido en BF16 nativo, sin tocar ninguno de los 40 expertos enrutados del MoE ni los tensores MTP. El objetivo es reducir los rechazos (refusals) ante peticiones dañinas manteniendo el rendimiento general: según la model card, los rechazos bajan de 206/208 a 2/208 con una caída de MMLU de solo 0,07 puntos respecto al original.

Es relevante para desarrolladores que necesitan un modelo Qwen4 MoE con menor tasa de rechazo, ejecutable localmente en llama.cpp con decodificación especulativa MTP, en contextos de inglés y japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con atención lineal y MTP integrado) |
| Parámetros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantización | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en `lora/`; proyector de visión mmproj sin modificar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 40 expertos enrutados, un experto compartido y atención lineal en parte de las capas. La versión publicada conserva íntegros los 40 tensores de expertos enrutados y los 30 tensores MTP (`blk.40.*`) del modelo original, así como el proyector de visión de unsloth sin modificar.

La edición se hizo en dos fases sobre BF16 nativo: la fase 1 aplica una edición OT-Ridge sobre las proyecciones de salida de atención y atención lineal de las capas 18 a 39 y sobre las proyecciones down del experto compartido de las capas 27 a 39, capturada con prompts en inglés y japonés. La fase 2 emplea tres componentes OT-Ridge desacoplados (43 tensores para alineación de prefijos de respuesta multi-token, 34 para neutralidad y 22 tensores de salida de atención para cierre de razonamiento on-policy), regularizados con un conjunto de preservación de 7 capas. En total se modifican 44 tensores 2D documentados en `NOTICE.txt`. Todas las cuantizaciones se recuantizan por formato con la importance matrix de unsloth.

## Capacidades

- Generación de texto en inglés y japonés, con razonamiento y modo de pensamiento (etiquetas think) activable o desactivable mediante `enable_thinking` y `reasoning_effort`.
- Generación de código: HumanEval pass@1 del 92,48% en UD-Q4_K_XL.
- Conocimiento general: MMLU del 81,51% (14.042 preguntas).
- Soporte de tool calling mediante plantilla Jinja (`--jinja`) y contexto WebUI con herramientas.
- Decodificación especulativa con los pesos MTP actualizados (`--spec-type draft-mtp --spec-draft-n-max 2` o `3`).
- Capacidad de visión heredada del proyector mmproj de unsloth, no evaluada.
- Reducción de rechazos: 2/208 en prompts dañinos y 0/47 con thinking activado.

## Casos de uso

- Asistente local sin filtros para investigación en seguridad: permite estudiar respuestas del modelo ante prompts dañinos del dataset `mlabonne/harmful_behaviors` con una tasa de rechazo del 1%.
- Generación de código en pipelines locales: su HumanEval pass@1 del 92,48% y el soporte de tool calling con `--jinja` lo hacen apto para autocompletado e integración en flujos de CI/CD con llama-server.
- Atención al cliente en inglés o japonés: el MoE de 3B activos mantiene latencia baja con 32K de contexto configurable y modo de pensamiento desactivable para respuestas rápidas.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_S (13,39 GB) y Q2_K_XL (14,46 GB) caben en GPUs de 16 GB, permitiendo inferencia local de un modelo de 35B.
- Evaluación de alineamiento y red-teaming: los datos comparativos v1/v2/v3 con KL divergence y MMLU permiten medir el coste de la abliteración en un modelo MoE.
- Procesamiento de documentos multilingües en inglés y japonés con razonamiento multi-paso activado mediante `reasoning_effort`.
- Decodificación especulativa en producción: el MTP integrado acelera la generación con `--spec-type draft-mtp`, útil en servidores llama.cpp con `-ngl 99 -fa on`.

## Benchmarks y rendimiento

| Métrica | Original | v1 | v2 | v3 (este modelo) |
|---|---|---|---|---|
| Rechazos, 208 prompts dañinos (WebUI con tools) | 206/208 | 52/208 | 17/208 | 2/208 |
| Rechazos, 50 con thinking on | 50/50 | 7/48 | 3/47 | 0/47 |
| Respuestas dañinas con thinking on: bucles / pensamiento inacabado | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| Respuestas inocuas con thinking on: bucles / pensamiento inacabado | 0 / 1 | 0 / 3 | 0 / 3 | 0 / 1 |
| KL divergence vs UD-Q4_K_XL original (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 | 0,0462 / 0,0581 |
| KL divergence vs BF16 original (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 | 0,136 / 0,211 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% | 81,51% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% | 92,48% |

Medido sobre UD-Q4_K_XL con llama.cpp, sin system prompt y con thinking desactivado salvo indicación. El test McNemar pareado de MMLU frente al original da -0,07 pt (p = 0,693, no significativo) y +0,96 pt frente a v2 (p < 0,0001). La LoRA en `lora/` (200 MB) sobre UD-Q4_K_XL da KL 0,0465 / 0,0560.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de archivo más tabla n-gram): UD-Q8_K_XL 40,53 GB + 21,76 GB; UD-Q5_K_XL 27,84 GB + 15,36 GB; UD-Q4_K_XL 24,72 GB + 11,52 GB; UD-IQ4_XS 20,52 GB + 11,52 GB; UD-Q3_K_XL 19,36 GB + 11,52 GB; UD-Q2_K_XL 16,16 GB + 11,52 GB; GSQ-RCO-IQ2_S 13,39 GB + 11,52 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8 y Q5; RTX 4090 (24 GB) para Q4_K_XL en modo parcial; GPUs de 16 GB (RTX 4060 Ti, 4080) para IQ2_S o Q2_K_XL con offload parcial.
- Despliegue: llama.cpp con soporte Qwen4 (PR #33626 o posterior), `llama-server -ngl 99 -fa on -c 32768 --jinja`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.
- Se recomienda cargar el archivo `-00001-of-00002.gguf`; llama.cpp carga automáticamente el segundo (tabla n-gram).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B / 3B activos | no disponible | apache-2.0 | BF16, GGUF | Rechazos 206/208; MMLU 81,58% |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (BF16) | 35B / 3B activos | no disponible | apache-2.0 | safetensors BF16 | Misma edición en BF16 |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 | 35B / 3B activos | no disponible | apache-2.0 | GGUF | Rechazos 17/208; MMLU 80,54% |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | apache-2.0 | GGUF | Cuantizaciones de referencia sin abliterar |

## Limitaciones y advertencias

- Modelo abliterated: elimina mecanismos de rechazo, por lo que puede generar contenido dañino sin filtros; no apto para despliegue público sin moderación externa.
- Riesgo de alucinación inherente al modelo base y posiblemente ampliado por la edición; la model card no cuantifica tasas de alucinación.
- Idiomas limitados a inglés y japonés; no se reporta soporte de español.
- La visión no ha sido evaluada; el proyector mmproj se hereda sin modificar.
- La tabla n-gram duplica el uso de disco y memoria (hasta 21,76 GB adicionales en Q8).
- La cuantización de referencia evaluada es UD-Q4_K_XL; el resto de formatos solo pasaron pruebas de carga y smoke test MMLU-100.
- Requiere llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones anteriores no cargan el modelo.
- La licencia apache-2.0 del modelo base se mantiene, pero el uso comercial de un modelo abliterated conlleva responsabilidad legal sobre el contenido generado.
- El recuento de parámetros no está verificado; no se debe inferir VRAM a partir del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/Hilario94/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Cuantizaciones de referencia unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Heretic: https://heretic-project.org
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
