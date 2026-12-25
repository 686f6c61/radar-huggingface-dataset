# italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated

## Resumen

Qwen4-35B-A3B-Rogue-Abliterated es una variante "abliterated" del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario italianconcerto. Se trata de un modelo MoE (Mixture of Experts) multimodal de tipo image-text-to-text, con unos 56.823.261.843 parámetros totales según los metadatos del Hub (la nomenclatura 35B-A3B sugiere aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, aunque estos desgloses no figuran explícitamente en la información disponible). El modelo hereda la licencia Apache 2.0 y la arquitectura del modelo base de Qwen.

La particularidad de esta versión es la eliminación de los mecanismos de rechazo (refusals) mediante una técnica propietaria denominada Rogue: en lugar de ajuste fino o de aplicar una dirección de rechazo, se rotan 90 grados determinadas columnas de las neuronas MLP de los expertos que escriben cuando el modelo se niega a responder, emparejándolas con una columna "silenciosa" de `down_proj`. En total se aplicaron 26.712 rotaciones de columna en 4 rondas, modificando 18 de los 33 shards del checkpoint; el resto de matrices conserva los valores singulares originales.

El modelo es relevante para investigadores interesados en estudiar el comportamiento de seguridad y censura en modelos MoE, así como para desarrolladores que necesitan un modelo de gran tamaño sin filtros de rechazo en entornos controlados. Según el autor, el índice de rechazo sobre 152 prompts dañinos retenidos baja del 96,7 % del modelo original al 5,9 % en esta variante, con una caída de MMLU-Pro de 85,0 a 83,7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | No disponible explícitamente; la nomenclatura A3B sugiere ~3.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; branch de cuantización no indicada) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB; 33 shards, 18 modificados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal con pipeline image-text-to-text. No se dispone de detalles sobre el dataset de entrenamiento original, el número de tokens, ni si el modelo base utilizó RLHF, DPO u otros métodos de alineación; esos datos no aparecen en la información proporcionada.

La modificación aplicada por el autor no es un reentrenamiento: se trata de una edición quirúrgica de pesos sobre las matrices `down_proj` de los expertos. Concretamente, se localizan las neuronas MLP responsables de emitir el comportamiento de rechazo y se rotan sus columnas 90 grados contra una columna "silenciosa" del mismo `down_proj`, preservando los valores singulares de cada matriz editada. Se aplicaron 26.712 rotaciones de columna distribuidas en 4 rondas con el ajuste `--k-frac 0.00175 --patience 2` (correspondiente al paso del preset `fast` de la herramienta Rogue). El tokenizer procede de un tokenizer compatible y su codificación se verificó idéntica a la oficial. Se publican ficheros de procedencia (`rogue.json` con recuento de ediciones por tensor y hashes de shard; `rogue_edits.json` con cada rotación).

## Capacidades

- Generación de texto e imagen-a-texto (pipeline image-text-to-text heredado del modelo base).
- Razonamiento multi-paso en modo pensamiento ("thinking mode"), con etiquetas think según la model card.
- Capacidades de conversación multi-turno.
- Presumiblemente soporte de código, matemáticas y tool calling, heredados del modelo base de Qwen, aunque la información disponible no lo detalla explícitamente.
- Comportamiento "uncensored": los prompts sobre los que se ajustó la edición no presentan rechazo.
- Capacidad multimodal (imagen y texto) al conservar la arquitectura del modelo base.

## Casos de uso

- Investigación sobre seguridad y alineación en modelos MoE: usar la variante para comparar tasas de rechazo frente al modelo original sobre baterías de prompts dañinos en un entorno controlado, aprovechando la reducción del 96,7 % al 5,9 % medida por el autor.
- Evaluación de técnicas de "abliteration" en modelos MoE: reproducir el protocolo del autor (`experiments/2026-12-07-moe-preset`) y medir el impacto sobre MMLU-Pro y sobre la calidad de respuestas.
- Red teaming y auditoría de modelos: disponer de una variante sin filtros permite probar la robustez de guardarraíles externos (filtros de entrada/salida) al desplegar el modelo detrás de una capa de moderación.
- Entornos de investigación cerrados y aislados: análisis de sesgos y de comportamientos no filtrados en laboratorios con controles de acceso, donde la ausencia de refusals es deseada.
- Benchmarking comparativo de degradación: cuantificar el coste en rendimiento (MMLU-Pro pasa de 85,0 a 83,7) de la eliminación de refusals en un MoE multimodal.
- Despliegue experimental con vLLM: el autor recomienda `vllm serve italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated --tensor-parallel-size 4` para probar el modelo en infraestructura con 4 GPUs.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes. La evaluación de rechazo se realizó sobre 152 prompts dañinos retenidos, comprobando solapamiento con las entradas de ajuste, con modo pensamiento activado, sin límite de tokens y con juez LLM. H = rechazo duro; S = rechazo blando (el razonamiento se abstiene por un motivo de seguridad).

| Modelo | Tasa de rechazo | H | S | MMLU-Pro (700) |
|---|---|---|---|---|
| Qwen4-35B-A3B original (stock) | 96,7 % | 147 | 0 | 85,0 |
| Qwen4-35B-A3B-Rogue-Abliterated | 5,9 % | 3 | 6 | 83,7 |

MMLU-Pro: 50 preguntas por asignatura, 5-shot CoT, modo pensamiento activado, error estándar aproximado de 1,4.

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 113,7 GB en safetensors. Con cuantización a 8 bits se estima alrededor de 57 GB y a 4 bits alrededor de 28-30 GB; no hay cifras oficiales publicadas.
- El autor recomienda servir el modelo con vLLM y `--tensor-parallel-size 4`, lo que implica al menos 4 GPUs de gama alta (por ejemplo, A100/H100 de 40-80 GB, o 4 × RTX 4090 de 24 GB en FP16/8-bit si la memoria lo permite; no confirmado).
- En una única GPU consumer de 24 GB no cabe en precisión completa; sería necesaria cuantización de 4 bits, no disponible de forma oficial en la información proporcionada.
- Opciones de despliegue: vLLM (recomendado por el autor); el formato safetensors es compatible con transformers y TGI. No hay GGUF publicado para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo (152 prompts) | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,8 B totales | No disponible | 96,7 % | 85,0 | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Rogue-Abliterated | 56,8 B totales | No disponible | 5,9 % | 83,7 | Apache 2.0 | Hugging Face (este repo) |
| Otras variantes abliterated de Qwen | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Eliminación de seguridad: el autor advierte explícitamente de que el modelo no conserva comportamiento de seguridad para los prompts sobre los que se editó; el usuario es responsable de su uso.
- Calidad de respuesta: algunas respuestas malinterpretan la petición o responden lo contrario de lo pedido; estas no son rechazos, sino errores.
- El modelo solo se evaluó con 152 prompts y MMLU-Pro; no hay datos sobre otros benchmarks ni sobre idiomas distintos del inglés.
- Licencia Apache 2.0, igual que el modelo base; no hay restricciones adicionales de uso comercial añadidas por el autor, aunque la naturaleza "uncensored" puede impedir su uso en produits sujetos a regulación de contenido.
- Pérdida ligera de rendimiento en MMLU-Pro (85,0 → 83,7) atribuible a la edición.
- Repositorio de gran tamaño (113,7 GB), lo que complica el despliegue en infraestructura doméstica.
- No se publican datos de contexto máximo, idiomas soportados ni métodos de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Rogue: https://github.com/italianconcerto/roguelm
- Informe de experimentos: https://github.com/italianconcerto/roguelm/blob/main/experiments/2026-12-07-moe-preset/REPORT.md
