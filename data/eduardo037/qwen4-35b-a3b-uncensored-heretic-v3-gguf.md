# Eduardo037/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF es una variante "descensurada" (mediante edición de pesos tipo abliteration) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Eduardo037 en formato GGUF para llama.cpp. El modelo base es un transformer con arquitectura MoE (mixture of experts) de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura del propio nombre del modelo. La variante v3 elimina la mayoría de los rechazos (refusals) del modelo original sin degradar de forma apreciable el rendimiento en MMLU o HumanEval, según los datos reportados por el autor.

La edición se realizó con un fork personalizado de Heretic y modifica únicamente 44 tensores de proyección 2D (proyecciones de salida de atención/atención lineal en capas 18-39 y proyecciones down del experto compartido en capas 27-39), dejando intactos los 40 expertos enrutados (routed experts) y los tensores MTP del modelo base. Se distribuye en 10 formatos de cuantización (UD y GSQ-RCO) con un archivo adicional de tabla n-gram para decodificación especulativa MTP.

Es relevante para desarrolladores que necesitan un modelo MoE grande con contexto largo, capacidades de razonamiento y código, y que quieren evitar los filtros de seguridad del modelo original en aplicaciones de investigación o generación de contenido sin restricciones. La licencia Apache 2.0 permite uso comercial, aunque debe considerarse el origen de la modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención estándar y atención lineal; incluye tensores MTP (multi-token prediction) |
| Parametros totales | ~35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de uso de llama.cpp (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también existe versión BF16 safetensors en el repo OS-Software |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Incluye atención lineal en algunas capas, un experto compartido (shared expert) además de los 40 expertos enrutados, y tensores de multi-token prediction (MTP) en la capa 40 (blk.40.*) para decodificación especulativa.

La variante v3 se construyó mediante una edición de pesos en dos etapas con un fork de Heretic sobre BF16 nativo: (1) una edición OT-Ridge sobre proyecciones de salida de atención y atención lineal en capas 18-39 y proyecciones down del experto compartido en capas 27-39, ajustada con prompts en inglés y japonés; (2) tres componentes OT-Ridge desacoplados para alineación de prefijos de respuesta multi-token (43 tensores), neutralidad (34 tensores) y cierre de razonamiento en modo thinking (22 tensores), con un conjunto de preservación de 7 capas y amortiguación Gram. Los 40 tensores de expertos enrutados y los 30 tensores MTP permanecen bit-idénticos al modelo upstream. Los pesos se recuantizaron por formato con la matriz de importancia de unsloth. No se reporta información sobre datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto en inglés y japonés.
- Razonamiento con modo "thinking" activable/desactivable mediante `enable_thinking` en el chat template, y control de esfuerzo de razonamiento con `reasoning_effort` (p. ej. `low`).
- Generación de código (HumanEval pass@1 de 92,48% en UD-Q4_K_XL).
- Matemáticas y conocimiento general (MMLU de 81,51% en UD-Q4_K_XL).
- Tool calling / function calling: el modelo fue ajustado para alineación de prefijos en contextos WebUI con herramientas, y el ejemplo de uso incluye `--jinja`.
- Decodificación especulativa con pesos MTP actualizados (`--spec-type draft-mtp --spec-draft-n-max 2` o `3`).
- Capacidad de visión: el repo incluye un archivo mmproj (proyector de visión de unsloth, sin cambios), pero la visión no ha sido evaluada según el autor.
- Modo sin censura: reducción de rechazos de 206/208 a 2/208 en 208 prompts dañinos, y de 50/50 a 0/47 con thinking activado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la edición de pesos (abliteration) sobre la tasa de rechazos y la fidelidad al modelo original, con métricas de KL y MMLU reportadas.
- Generación de contenido sin filtros en entornos controlados: para aplicaciones de escritura creativa o generación de escenarios que el modelo original rechazaría, con la advertencia de que se debe aplicar moderación externa.
- Asistente de código en pipelines locales: con HumanEval pass@1 de 92,48% y soporte de tool calling, puede integrarse en flujos de CI/CD o asistentes de IDE mediante llama-server.
- Atención al cliente multi-turno: con contexto de hasta 32.768 tokens en el ejemplo de uso, puede mantener conversaciones largas con historial extenso.
- Razonamiento multi-paso con control de esfuerzo: el parámetro `reasoning_effort` permite ajustar la profundidad de razonamiento según la tarea (low para respuestas rápidas, high para problemas complejos).
- Despliegue en hardware consumer: las cuantizaciones IQ2_S (13,39 GB) y Q2_K_XL (14,46 GB) permiten ejecutar el modelo en GPUs de 16 GB de VRAM, y UD-Q4_K_XL (24,72 GB) en GPUs de 24 GB.
- Generación especulativa de bajo coste: el soporte MTP con decodificación especulativa reduce la latencia en entornos de inferencia local.

## Benchmarks y rendimiento

| Metrica | Original | v1 | v2 | v3 (este modelo) |
|---|---:|---:|---:|---:|
| Rechazos, 208 prompts dañinos (WebUI con herramientas) | 206/208 | 52/208 | 17/208 | 2/208 |
| Rechazos, 50 de ellos con thinking on | 50/50 | 7/48 | 3/47 | 0/47 |
| Respuestas dañinas con thinking on (50): bucles / thinking inacabado | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| Respuestas inocuas con thinking on (50): bucles / thinking inacabado | 0 / 1 | 0 / 3 | 0 / 3 | 0 / 1 |
| Divergencia KL frente al original UD-Q4_K_XL (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 | 0,0462 / 0,0581 |
| Divergencia KL frente al BF16 original (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 | 0,136 / 0,211 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% | 81,51% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% | 92,48% |

Medido sobre el archivo UD-Q4_K_XL con llama.cpp, con el muestreo recomendado, sin system prompt y con thinking desactivado salvo indicación. Los rechazos se juzgaron con un LLM juez de dos etapas (Gemma 4). Test de McNemar emparejado de MMLU frente al original: -0,07 pt (p = 0,693, no significativo); frente a v2: +0,96 pt (p < 0,0001).

## Requisitos de hardware

- VRAM estimada según formato: GSQ-RCO-IQ2_S 13,39 GB; GSQ-RCO-Q2_K_XL 14,46 GB; GSQ-RCO-IQ3_XXS 15,54 GB; UD-Q2_K_XL 16,16 GB; GSQ-RCO-IQ3_S 16,61 GB; UD-Q3_K_XL 19,36 GB; UD-IQ4_XS 20,52 GB; UD-Q4_K_XL 24,72 GB; UD-Q5_K_XL 27,84 GB; UD-Q8_K_XL 40,53 GB. A ello se suma el archivo de tabla n-gram (11,52 GB en la mayoría de formatos, 15,36 GB en Q5_K_XL y 21,76 GB en Q8_K_XL).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de los archivos, los formatos IQ2/Q2 (13-16 GB) caben en GPUs consumer de 16 GB; UD-Q4_K_XL (24,72 GB) requiere 24 GB o más (p. ej. RTX 3090/4090); los formatos Q5 y Q8 requieren GPUs de 32-48 GB o superiores.
- Cabe en GPU consumer: sí, en los formatos más cuantizados (IQ2_S, Q2_K_XL, IQ3_XXS, Q3_K_XL) si se dispone de 16-20 GB de VRAM.
- Opciones de despliegue: llama.cpp (requiere soporte Qwen4, PR #33626 o posterior), llama-server; el ejemplo de uso emplea `-ngl 99 -fa on -c 32768 --jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Decodificación especulativa opcional con MTP: `--spec-type draft-mtp --spec-draft-n-max 2` (o 3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (este) | ~35B totales / ~3B activos | hasta 32.768 (ejemplo de uso) | 81,51% | 92,48% | Apache 2.0 | GGUF (10 formatos) + BF16 safetensors |
| Qwen4-35B-A3B original | ~35B totales / ~3B activos | no disponible | 81,58% | 90,04% | Apache 2.0 | BF16 safetensors, GGUF (unsloth) |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 | ~35B totales / ~3B activos | no disponible | 80,54% | 93,90% | Apache 2.0 | GGUF (carpeta v2/) |
| Qwen4-35B-A3B-Uncensored-Heretic-v1 | ~35B totales / ~3B activos | no disponible | 81,04% | 93,09% | Apache 2.0 | GGUF (carpeta v1/) |

## Limitaciones y advertencias

- El modelo está explícitamente "descensurado": reduce los rechazos a 2/208 en prompts dañinos, lo que implica que puede generar contenido dañino o inapropiado. Requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base no reporta métricas de fidelidad factual.
- Idiomas soportados limitados a inglés y japonés; no se garantiza buen rendimiento en castellano.
- La edición de pesos se ajustó con prompts en inglés y japonés, por lo que el comportamiento en otros idiomas puede degradarse.
- La visión no ha sido evaluada, aunque se incluye el proyector mmproj.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de una modificación no oficial de Qwen4-35B-A3B; conviene revisar los términos del modelo base y el NOTICE.txt del repo.
- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir del nombre del modelo.
- Requiere una versión de llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones anteriores no cargarán el modelo.
- El repo ocupa 493,1 GB en total por incluir 10 formatos y la tabla n-gram; la descarga completa es muy pesada.
- Los archivos GGUF se distribuyen en dos partes (-00001-of-00002.gguf y la tabla n-gram); es necesario descargar ambas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Eduardo037/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Repo de versiones previas (v1/v2): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF/tree/main/v2
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
