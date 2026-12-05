# hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-FP8

## Resumen

Qwen4-35B-A3B-Heretic-MTP-KO-FP8 es una variante comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen Team, publicada por el usuario hostkimjang. Se trata de un modelo de arquitectura MoE (mixture of experts) con 56.823.261.843 parámetros totales según los pesos en safetensors, aunque la nomenclatura "35B-A3B" indica que el modelo base activa aproximadamente 3.000 millones de parámetros por token. Combina tres modificaciones sobre el modelo original: una versión "abliterated" (sin censura) del backbone, la restauración de los 31 tensores MTP originales y un parche LoRA de corrección multilingüe aplicado únicamente sobre `lm_head.weight`.

El modelo resuelve un problema específico: la fuga de caracteres Hanzi y otros scripts extranjeros en prosa coreana que presenta el modelo base. El parche LPFchan, de rango 24 y aplicado solo a la cabeza de salida, elimina esa contaminación sin añadir sobrecarga de inferencia, ya que el merge es estático. Además, los expertos enrutados se cuantizan a FP8 con bloques de 128×128 mediante nvidia-modelopt 0.48.0, mientras que las capas densas, el `lm_head`, los 20.500 millones de parámetros Engram/PLE y los tensores MTP permanecen en BF16, resultando en un export de aproximadamente 76 GB.

Es relevante ahora porque demuestra un flujo de trabajo de composición de adaptaciones sobre un modelo MoE grande: abliteración, corrección de sesgo lingüístico y cuantización FP8 selectiva, todo verificado en vLLM sobre A100-SXM4-80GB. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con expertos enrutados en FP8 bloque 128×128 y capas densas en BF16 |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 bloque [128, 128] con activación dinámica en expertos; BF16 en capas densas, lm_head, Engram/PLE y MTP; se menciona también una variante NVFP4 W4A16 (63 GB) en los benchmarks |
| Idiomas soportados | Coreano (ko), inglés (en), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts con 40 capas de decoder según se desprende de la model card (se menciona explícitamente que las 40 capas quedan ortogonales tras el merge del LoRA). Incorpora un componente Engram/PLE de 20.500 millones de parámetros que permanece en BF16, y 31 tensores MTP (multi-token prediction) restaurados literalmente desde el checkpoint oficial de Qwen con verificación SHA-256. La cuantización FP8 se aplica solo a los expertos enrutados, con granularidad de bloque [128, 128] y activación dinámica, generada con nvidia-modelopt 0.48.0.

El entrenamiento del modelo base no se detalla en la información proporcionada. Las modificaciones son de composición: el backbone proviene de la abliteración de synthetic0x/Qwen4-35B-A3B-Heretic (revisión cfb94864), el parche multilingüe es un LoRA de rango 24 sobre `lm_head.weight` de LPFchan (revisión 1807ec86) fusionado a escala 1.0, y los tensores MTP se restauran desde Qwen/Qwen4-35B-A3B (revisión 849378c8). No se especifica el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con parser de razonamiento `qwen4` en vLLM.
- Capacidades multimodales: el pipeline declarado es image-text-to-text.
- Tool calling y function calling, con parser `qwen4` y flag `--enable-auto-tool-choice`.
- Soporte de MTP (multi-token prediction) con los 31 tensores originales restaurados.
- Capacidades multilingües con corrección específica de fuga de scripts extranjeros en coreano.
- Modo sin censura (abliterated), orientado a reducir rechazos.
- Compatibilidad con adaptadores de profundidad recurrente (Looped-Qwen4) al quedar las 40 capas ortogonales.
- Razonamiento multi-paso y uso en agentes, implícito en el soporte de tool calling y parser de razonamiento.

## Casos de uso

- Generación de prosa en coreano: el parche sobre `lm_head` elimina la fuga de Hanzi, lo que lo hace adecuado para redacción, traducción y contenido editorial en coreano sin contaminación de scripts extranjeros.
- Despliegue en producción con vLLM: el export FP8 de 76 GB permite servirlo con tensor-parallel-size 2 en dos A100-80GB, con parsers de tool calling y razonamiento ya configurados.
- Asistentes conversacionales multilingües: la combinación de coreano, inglés y multilingüe con corrección de sesgo lo hace útil para atención al cliente en mercados asiáticos.
- Pipelines de agentes con function calling: el soporte de `--tool-call-parser qwen4` y `--enable-auto-tool-choice` permite integrarlo en orquestadores de agentes que requieran invocación de herramientas y JSON estructurado.
- Investigación sobre abliteración y alineación: sirve como caso de estudio de cómo una abliteración afecta a rechazos y calidad, con benchmarks comparativos frente al modelo stock.
- Experimentación con profundidad recurrente: al ser compatible con Looped-Qwen4, permite probar adaptadores de lazo sin reentrenar el backbone.
- Evaluación de cuantización FP8 selectiva: útil para medir el impacto de cuantizar solo expertos manteniendo densas y MTP en BF16.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text habilita tareas de OCR y comprensión de documentos mixtos.

## Benchmarks y rendimiento

Resultados verificados en NVIDIA A100-SXM4-80GB (SM80) con vLLM 0.35.0rc1:

| Variante | Tamano export | Fuga coreana (por 10k Hangul) | Bucles / errores | Rechazos ante preguntas respondibles | Tool / JSON / Trampa | Matematicas (respuesta exacta) |
|---|---:|---:|---:|---:|---|---|
| Qwen/Qwen4-35B-A3B (stock BF16) | 106 GB | 5 incidentes (13,22) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF (BF16) | 106 GB | 0 (0,00) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF (NVFP4 W4A16) | 63 GB | 0 (0,00) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF (FP8 bloque 128) | 76 GB | 0 (0,00) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el export FP8 ocupa 76 GB; la variante NVFP4 W4A16 ocupa 63 GB; la variante BF16 ocupa 106 GB.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (verificado), H100 para mayor margen; con tensor-parallel-size 2 en A100-80GB se cubre el export FP8.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) sin cuantización adicional agresiva y offload, no documentada en la información disponible.
- Opciones de despliegue: vLLM 0.35.0rc1 con `--trust-remote-code`, `--tensor-parallel-size 2`, `--dtype bfloat16`, `--kv-cache-dtype bfloat16`, `--attention-config.indexer_kv_dtype bf16`, `--engram-config '{"cpu_offload":true}'`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`. Para Looped-Qwen4 se requiere `--hf-overrides '{"architectures":["LoopedQwen4ForCausalLM"]}'`, `--tokenizer-mode qwen4` y `--no-enable-prefix-caching`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-FP8 | 56,8B totales (≈3B activos) | No disponible | Apache-2.0 | Hugging Face | FP8 selectivo, abliterado, corrección coreana, MTP restaurado |
| Qwen/Qwen4-35B-A3B (stock) | ≈35B (≈3B activos) | No disponible | Apache-2.0 | Hugging Face | Base oficial; presenta fuga de Hanzi en coreano |
| synthetic0x/Qwen4-35B-A3B-Heretic | No disponible | No disponible | No disponible | Hugging Face | Backbone abliterado sin corrección lingüística ni FP8 |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | No disponible (LoRA) | No disponible | Apache-2.0 | Hugging Face | Solo el adaptador de corrección sobre lm_head |

## Limitaciones y advertencias

- La abliteración reduce rechazos, lo que implica menor alineación de seguridad y mayor riesgo de generar contenido inapropiado o dañino en producción.
- El modelo es una composición comunitaria no oficial; no hay garantía de validación exhaustiva más allá de los benchmarks del autor.
- La corrección lingüística se limita al coreano y se aplica solo sobre `lm_head`; otros idiomas pueden presentar sesgos no corregidos.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- El uso de `--trust-remote-code` introduce riesgo de ejecución de código del repositorio; conviene auditar antes de producción.
- La cuantización FP8 solo en expertos deja densas y MTP en BF16, por lo que el ahorro de memoria es parcial (76 GB frente a 106 GB).
- El pipeline image-text-to-text sugiere multimodalidad, pero no se detallan capacidades de visión ni su calidad.
- Aunque la licencia es Apache-2.0, conviene verificar la cadena de atribución de los tres modelos base antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-FP8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Backbone abliterado: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador de profundidad recurrente: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
