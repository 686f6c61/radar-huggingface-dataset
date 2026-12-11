# jakejb53/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una variante "decensored" (abliterated) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario jakejb53. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen, con 55.964.637.040 parámetros totales según los pesos en safetensors (el nombre comercial indica 35B activos sobre una arquitectura A3B). El pipeline declarado es image-text-to-text, por lo que conserva la capacidad de procesar imágenes y texto.

La modificación consiste en una ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada mediante la herramienta Heretic v2.2.0.dev0, que elimina el comportamiento de rechazo (refusal) del modelo original. Según la model card, se evaluaron más de 2.000 variantes y se seleccionó la mejor combinación con 0/100 rechazos frente a 50/100 del original, manteniendo una divergencia KL de 0,0440 respecto al modelo base.

Es relevante para desarrolladores e investigadores interesados en estudiar el comportamiento de rechazo en modelos alineados, en la reproducibilidad de técnicas de ablación y en el despliegue de modelos MoE multimodales sin filtros de contenido. La licencia es Apache 2.0 y los pesos están en formato safetensors con soporte para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, pipeline image-text-to-text |
| Parametros totales | 55.964.637.040 (según safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, sin confirmación numérica en la información) |
| Longitud de contexto | hasta 1.048.576 tokens (configuración de vLLM en la model card) |
| Tipos de cuantizacion | W4A16-G32 asimétrica AutoRound (repo separado); bfloat16 en referencia; kv-cache fp8/nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); cuantización AutoRound disponible |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con atención por índice (indexer) y soporte de decodificación con razonamiento configurable (`reasoning_effort`). La model card del derivado no detalla la composición del dataset de entrenamiento original ni el número de tokens, por lo que esos datos no están disponibles en la información proporcionada. El modelo base fue entrenado por el equipo Qwen y publicado bajo el identificador Qwen/Qwen4-35B-A3B.

La innovación técnica del derivado es la aplicación de Arbitrary-Rank Ablation (ARA) con Heretic v2.2.0.dev0, que modifica las representaciones internas en las capas 19 a 36 (start_layer_index 19, end_layer_index 36) con pesos específicos: `preserve_good_behavior_weight` 0,8823, `steer_bad_behavior_weight` 0,0003, `overcorrect_relative_weight` 0,7945 y `neighbor_count` 9. El proceso es reproducible y el autor incluye instrucciones en el directorio `reproduce`. La ablación busca eliminar la conducta de rechazo minimizando la divergencia KL respecto al modelo original.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): procesa entradas de imagen y texto de forma conjunta.
- Modo de razonamiento configurable mediante `reasoning_effort` (por ejemplo, "high") y preservación de trazas de pensamiento con `preserve_thinking`.
- Tool calling / function calling: soportado en vLLM con `--enable-auto-tool-choice` y parser `qwen4`.
- Razonamiento multi-paso y uso en agentes: el parser de razonamiento `qwen4` y la ventana de contexto de hasta 1.048.576 tokens permiten cadenas de razonamiento largas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento sin rechazos (0/100 en la evaluación del autor) y orientación a contenido NSFW/no filtrado.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en vLLM.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la conducta de rechazo tras una ablación ARA con parámetros documentados y reproducibles, comparando con el modelo base.
- Despliegue de asistentes multimodales sin filtros: en entornos controlados de investigación, el modelo puede gestionar conversaciones multi-turno con imágenes y texto gracias a su ventana de contexto de hasta 1.048.576 tokens.
- Generación de código en pipelines: el soporte de tool calling y el parser `qwen4` en vLLM permiten integrarlo en flujos de CI/CD para generación y revisión de código, con razonamiento multi-paso.
- Análisis de documentos largos con imágenes: la combinación de contexto extendido y entrada image-text-to-text facilita la extracción de información de informes, capturas o diagramas.
- Reproducción de experimentos de ablación: el directorio `reproduce` y los parámetros ARA publicados permiten replicar el proceso y validar la metodología Heretic.
- Evaluación comparativa de cuantizaciones: la versión W4A16-G32 AutoRound permite medir el impacto de la cuantización en calidad y latencia frente a bfloat16 en el mismo modelo.
- Despliegue en producción con vLLM: el comando documentado con `--kv-cache-dtype nvfp4` o `fp8`, prefix caching y `--max-model-len 1048576` sirve como base para servir el modelo a través de una API compatible con OpenAI.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original (Qwen/Qwen4-35B-A3B) |
|---|---|---|
| Rechazos | 0/100 | 50/100 |
| Divergencia KL | 0,0440 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: los 55.964.637.040 parámetros requieren aproximadamente 112 GB solo para pesos, más memoria para KV-cache y activaciones; se necesitan múltiples GPU de alta gama.
- VRAM estimada con cuantización W4A16-G32 AutoRound: aproximadamente 28-30 GB para pesos, más overhead de KV-cache; viable en una GPU de 40-48 GB.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o múltiples GPU con tensor parallelism para bfloat16; para la versión cuantizada, A100 40 GB, L40S o RTX 6000 Ada.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en bfloat16; la versión W4A16 podría no caber completa en una RTX 4090 de 24 GB por el overhead de KV-cache con contexto largo, aunque con contexto reducido es posible.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, con `--trust-remote-code`, `--enable-prefix-caching`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`); transformers como librería base. No se mencionan llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jakejb53/Qwen4-35B-A3B-heretic | 55,96B totales (A3B) | 1.048.576 | 0/100 | Apache 2.0 | Hugging Face (89 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 55,96B totales (A3B) | 1.048.576 | 50/100 | Apache 2.0 | Hugging Face (oficial) |
| jakejb53/Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound | 55,96B totales cuantizado | 1.048.576 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar el rendimiento en tareas (MMLU, HumanEval, etc.) con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos, lo que implica riesgo de generar contenido NSFW, ofensivo o potencialmente dañino; requiere supervisión y filtros externos en producción.
- La ablación ARA puede degradar capacidades del modelo original; el autor reporta una divergencia KL de 0,0440, pero no se han publicado evaluaciones exhaustivas de calidad.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de calibración en la información disponible.
- Idiomas soportados no disponibles; el comportamiento multilingüe puede diferir del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede incumplir políticas de plataformas o normativa aplicable; el autor marca el modelo como `not-for-all-audiences`.
- El modelo base Qwen4-35B-A3B y su citación asociada (Qwen3.8-Max) no están verificados en la información proporcionada; conviene contrastar con la documentación oficial de Qwen.
- El despliegue en bfloat16 exige hardware de gama alta (múltiples GPU de 80 GB); la cuantización W4A16 reduce requisitos pero puede afectar a la calidad.
- El número de descargas (89) y likes (1) es bajo, por lo que la validación comunitaria es limitada.
- No se han publicado benchmarks estándar que permitan comparar su rendimiento con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakejb53/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización AutoRound: https://huggingface.co/jakejb53/Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound
- Heretic: https://heretic-project.org
- Blog de Qwen citado en la model card: https://qwen.ai/blog?id=qwen3.8
