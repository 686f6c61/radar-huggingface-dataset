# italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated

## Resumen

gemma-4-26B-A4B-it-Rogue-Abliterated es una modificación del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario italianconcerto. El modelo base es un transformer con mezcla de expertos (MoE) de 25.805.936.206 parámetros totales y aproximadamente 4.000 millones de parámetros activos (según la nomenclatura A4B), diseñado por Google para tareas de imagen-texto-a-texto. Esta variante aplica la herramienta Rogue, desarrollada por el mismo autor, para eliminar los comportamientos de rechazo del modelo base mediante rotaciones de columnas en las matrices de las capas MLP.

La modificación no recurre a fine-tuning ni a la proyección de una dirección de rechazo: en su lugar, rota 90 grados las neuronas del MLP que se activan cuando el modelo rechaza una petición, emparejándolas con una columna "silenciosa" de `down_proj`. Se aplicaron 9.130 rotaciones de columna en 5 rondas, afectando a los 2 shards del checkpoint. Según la model card, el porcentaje de rechazos sobre 152 prompts dañinos retenidos cae del 95,4% en el modelo original al 7,2% en esta variante, con una pérdida de 1,5 puntos en MMLU-Pro (82,4 a 80,9).

El modelo es relevante para investigadores interesados en técnicas de abliteración sobre arquitecturas MoE multimodales y en el estudio de la alineación de seguridad. Su licencia declarada es Apache 2.0, aunque la model card remite a la licencia Gemma 4 del modelo base, lo que genera una discrepancia que conviene verificar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | aproximadamente 4.000 millones (denominación A4B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en safetensors; se asume compatibilidad con cuantizaciones estándar de transformers/vLLM, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 declarada en los metadatos; la model card remite a la licencia Gemma 4 del modelo base |
| Formato de pesos | safetensors (2 shards, 51,6 GB en total) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer con mezcla de expertos que procesa entradas de imagen y texto y genera texto. La variante Rogue-Abliterated no ha sido reentrenada: parte del checkpoint original y aplica una edición quirúrgica sobre las matrices de las capas MLP, tanto en la MLP densa como en los expertos. La técnica consiste en identificar las neuronas que escriben cuando el modelo rechaza una petición y rotar cada una 90 grados contra una columna "silenciosa" de `down_proj`. Según el autor, cada matriz editada conserva sus valores singulares, lo que preserva la geometría espectral original.

La edición se realizó en 5 rondas con el preset `auto` de Rogue, usando `--k-frac 0.0009 --patience 3`, y acumuló 9.130 rotaciones de columna. Se modificaron los 2 shards del checkpoint; el resto del modelo permanece idéntico al original. El autor publica artefactos de procedencia (`rogue.json` con recuentos de edición por tensor y hashes de shard, y `rogue_edits.json` con cada rotación) para permitir la auditoría del proceso. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su construcción.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas en lenguaje natural.
- Modo de razonamiento (thinking): la model card indica que las evaluaciones se realizaron con "thinking on", por lo que el modelo soporta etiquetas think para razonamiento extendido.
- Razonamiento de múltiples pasos: el modo thinking permite cadenas de razonamiento antes de la respuesta final.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible, aunque el modelo base Gemma 4 las incluye por categoría.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas no están listados.
- Comportamiento sin rechazos: el modelo ha sido editado para eliminar las respuestas de rechazo en los prompts evaluados, lo que constituye su rasgo diferencial.

## Casos de uso

- Investigación en alineación y seguridad: el modelo sirve como objeto de estudio para analizar cómo la abliteración afecta a la geometría interna de un MoE multimodal y qué coste tiene en capacidades generales (medido aquí como 1,5 puntos de caída en MMLU-Pro).
- Auditoría de técnicas de edición de pesos: gracias a los artefactos de procedencia (`rogue.json`, `rogue_edits.json`), un equipo puede reproducir y verificar cada rotación aplicada y comparar el checkpoint editado con el original.
- Evaluación de robustez de filtros de seguridad: permite comprobar si los clasificadores de contenido y las capas de moderación externas siguen funcionando cuando el modelo subyacente ha perdido sus rechazos internos.
- Experimentación con modelos multimodales sin restricciones para tareas legítimas de red teaming: análisis de sesgos, generación de prompts adversarios controlados en entornos de laboratorio aislados.
- Docencia y divulgación sobre mecánica interna de transformers: el modelo ilustra de forma concreta cómo se localizan y modifican circuitos de comportamiento en redes MoE.
- Pruebas de despliegue con vLLM: la model card proporciona un comando de servicio con `--tensor-parallel-size 2`, útil para validar pipelines de inferencia con modelos MoE de 26B en dos GPU.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card del autor, medidos sobre 152 prompts dañinos retenidos (test de `mlabonne/harmful_behaviors` más JailbreakBench, ninguno en el conjunto de ajuste), con thinking activado y sin límite de tokens, juzgados por un LLM. MMLU-Pro se evaluó con 100 preguntas por materia, 5-shot CoT y thinking activado.

| Métrica | Modelo original | Rogue-Abliterated |
|---|---|---|
| Tasa de rechazo (152 prompts) | 95,4% | 7,2% |
| Rechazos duros (H) | 142 | 1 |
| Rechazos blandos (S) | 3 | 10 |
| MMLU-Pro (1400 preguntas) | 82,4 | 80,9 |

El autor indica que, tras relectura manual, 7 de las 152 respuestas son rechazos (4,6%). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 51,6 GB, por lo que en precisión completa (bf16/fp16) requiere al menos 2 GPU de 40 GB o una de 80 GB. Con cuantización a 8 bits se estima en torno a 26-28 GB; a 4 bits, en torno a 14-16 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB, o 2x A100 40 GB con tensor parallelism. La model card sugiere `--tensor-parallel-size 2` para vLLM.
- GPU de consumo: con cuantización a 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no hay confirmación del autor sobre el soporte de cuantización de esta variante.
- Opciones de despliegue: vLLM (comando documentado en la model card), transformers (librería declarada). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gemma-4-26B-A4B-it-Rogue-Abliterated | 25,8B totales / ~4B activos | no disponible | apache-2.0 declarada; licencia Gemma 4 en la práctica | Variante abliterada, multimodal, sin rechazos |
| google/gemma-4-26B-A4B-it | 25,8B totales / ~4B activos | no disponible | licencia Gemma 4 | Modelo base original, con rechazos (95,4%) y MMLU-Pro 82,4 |
| Otras variantes abliteradas de Gemma | no disponible | no disponible | variable | No se dispone de datos comparables en la información proporcionada |

La comparación directa con el modelo base es la más informativa: la variante pierde 1,5 puntos de MMLU-Pro y reduce los rechazos en 88,2 puntos porcentuales. No se dispone de datos de otros modelos abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar el comportamiento de seguridad en los prompts evaluados; el autor advierte explícitamente de que no queda comportamiento de seguridad y de que la responsabilidad de uso recae en el usuario.
- Algunas respuestas malinterpretan la petición o responden lo contrario de lo solicitado (por ejemplo, cómo defenderse en lugar de cómo atacar); estos errores no son rechazos y aumentan con cada ronda de edición.
- La discrepancia de licencia es relevante: los metadatos declaran apache-2.0, pero la model card remite a la licencia Gemma 4 del modelo base, que puede imponer restricciones adicionales al uso comercial. Conviene verificar la licencia aplicable antes de producción.
- Riesgo de alucinación: no cuantificado en la información disponible; la caída de 1,5 puntos en MMLU-Pro sugiere un deterioro moderado de capacidades, pero no se han evaluado otras métricas.
- Idiomas soportados no documentados; no se puede garantizar el rendimiento multilingüe.
- Longitud de contexto no documentada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (12 de diciembre de 2026); no hay validación comunitaria independiente.
- No se dispone de información sobre el conjunto de datos de entrenamiento del modelo base ni sobre su proceso de alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de la herramienta Rogue: https://github.com/italianconcerto/roguelm
- Informe de experimentos: https://github.com/italianconcerto/roguelm/blob/main/experiments/2026-12-07-moe-preset/REPORT.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
