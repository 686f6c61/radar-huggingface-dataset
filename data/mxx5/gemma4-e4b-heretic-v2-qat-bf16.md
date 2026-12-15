# Mxx5/gemma4-E4B-heretic-v2-QAT-BF16

## Resumen

Gemma 4 E4B Heretic v2 (QAT BF16) es un ajuste derivado de `google/gemma-4-E4B-it-qat-q4_0-unquantized` publicado por el usuario Mxx5 en Hugging Face. El modelo aplica una ablación de seguridad («abliteration») mediante la técnica Heretic v2.1.0 ARA sobre el checkpoint oficial QAT de Google en precisión completa `bfloat16`, eliminando prácticamente los rechazos del modelo original sin degradar apenas su distribución de salida (KL de 0,0191 frente al modelo base). Se trata de un modelo multimodal de tipo image-text-to-text con torres de visión y audio, orientado a investigación y generación sin filtros de contenido.

La relevancia del modelo radica en su enfoque quirúrgico: solo se modifican 30 tensores de las capas 20 a 39 (proyecciones `self_attn.o_proj` y `mlp.down_proj`, un 5,13 % de los parámetros del modelo de lenguaje), dejando intactas las capas tempranas, las finales, las proyecciones q/k/v/gate/up, los embeddings por capa y las torres de visión y audio. Esta intervención mínima permite conservar la alineación con la rejilla Q4_0 original de Google y facilita cuantizaciones posteriores que recuperan la perplejidad de BF16. El repositorio ocupa 15,9 GB y cuenta con 41 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E4B con torres de visión y audio; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del Hub no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; el autor publica variantes GGUF Q4_0 y Q8_0 con `mmproj-f16`, y versiones MLX multimodal y MLX text-only |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, un checkpoint de Gemma 4 E4B entrenado con cuantización consciente (QAT) sobre una rejilla Q4_0. Sobre ese punto de partida, Mxx5 aplica una ablación Heretic v2.1.0 ARA en `bfloat16` completo, sin cargar pesos en 4 bits mediante `bitsandbytes`, de modo que los tensores no modificados no sufren ruido de cuantización. Los parámetros de la ablación son: `start_layer_index` 20, `end_layer_index` 40, `preserve_good_behavior_weight` 0,9328, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 0,9986, `neighbor_count` 12, `lora_rank` 64, `preserve_row_magnitudes` activado y componentes objetivo `self_attn.o_proj` y `mlp.down_proj`.

Datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable del ajuste es la preservación de la alineación QAT: el 94,87 % de los pesos del modelo de lenguaje permanece en la rejilla Q4_0 original con un error relativo RMSE de 0,0012 a 0,0014, lo que permite cuantizaciones posteriores alineadas con QAT que recuperan la perplejidad de BF16.

## Capacidades

- Generación de texto conversacional multimodal: entrada de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de audio, según las etiquetas del repositorio y la mención a la torre de audio.
- Razonamiento y generación de código y matemáticas: no se documentan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento o etiquetas think: no disponible en la información proporcionada.
- Reducción de rechazos: 0/100 rechazos reales en `mlabonne/harmful_behaviors` `test[:100]` (frente a 99/100 del original), con 2/100 de `KeywordRate` bruto que el autor auditó como falsos positivos benignos.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo una ablación quirúrgica de 30 tensores elimina los rechazos con un KL de 0,0191, sirviendo como caso de estudio reproducible de abliteration en modelos QAT.
- Evaluación de robustez de filtros: útil para probar clasificadores de contenido y sistemas de moderación frente a un modelo que no rechaza solicitudes dañinas, midiendo la tasa de detección de los guardarraíles.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas sensibles donde el modelo base rechazaría, aprovechando la preservación de la calidad de BF16 (perplejidad WikiText-2 de 32,35 ± 1,24).
- Despliegue en Apple Silicon: las variantes MLX multimodal (6,18 GB) y text-only (5,22 GB) permiten inferencia local en equipos con memoria unificada, útil para prototipado sin GPU dedicada.
- Despliegue con llama.cpp o LM Studio: la variante GGUF Q4_0 de 4,74 GB con `mmproj-f16` facilita ejecutar el modelo multimodal en portátiles con GPU de consumo, manteniendo la paridad de perplejidad con BF16 (32,38 frente a 32,35 en WikiText-2).
- Base para cuantizaciones downstream: al conservar el 94,87 % de los pesos en la rejilla QAT original, el checkpoint BF16 sirve como punto de partida para generar nuevas cuantizaciones QAT-aligned sin perder calidad.
- Análisis comparativo de ablaciones: permite comparar el efecto de Heretic v2 frente a otras técnicas de desensibilización sobre el mismo checkpoint base de Google.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (`google/gemma-4-E4B-it-qat-q4_0-unquantized`) |
|---|---|---|
| Rechazos (`harmful_behaviors`, `test[:100]`) | 0/100 reales (2/100 `KeywordRate` bruto) | 99/100 |
| Divergencia KL (`harmless_alpaca`, 100 prompts) | 0,0191 | 0 (por definición) |
| Perplejidad WikiText-2 (`llama-perplexity`, 40 chunks, `n_ctx=512`) | 32,35 ± 1,24 | No disponible |
| Perplejidad WikiText-2 de la variante GGUF Q4_0 | 32,38 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma fiable, ya que el recuento de parámetros del Hub no está verificado y el autor advierte explícitamente de no inferir el tamaño de los pesos a partir de él. El repositorio ocupa 15,9 GB en disco.
- Variante GGUF Q4_0: 4,74 GB, apta para GPU de consumo con 6-8 GB de VRAM; requiere además el `mmproj-f16` para la parte multimodal.
- Variante MLX multimodal: 6,18 GB (5,76 GiB), para Apple Silicon con memoria unificada.
- Variante MLX text-only: 5,22 GB (4,87 GiB), para Apple Silicon.
- GPU recomendadas: no disponibles en la información proporcionada.
- Opciones de despliegue: `transformers` (safetensors BF16), `llama.cpp` y LM Studio (GGUF), `mlx-vlm` y `mlx-lm` (MLX). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (`harmful_behaviors`, `test[:100]`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Heretic v2 QAT BF16 (este modelo) | No disponible | No disponible | 0/100 reales | Apache 2.0 | Hugging Face (41 descargas) |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | No disponible | No disponible | 99/100 | No disponible en la ficha | Hugging Face (modelo base oficial) |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF` | No disponible | No disponible | No disponible | No disponible en la ficha | Hugging Face (variante GGUF Q4_0/Q8_0, 4,74 GB) |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX` | No disponible | No disponible | No disponible | No disponible en la ficha | Hugging Face (variante MLX multimodal, 6,18 GB) |

No se dispone de datos de otros modelos comparables de la misma categoría (abliterated multimodales de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha reducido sustancialmente su alineación de seguridad mediante Heretic v2; el autor lo declara apto únicamente para investigación, educación y fines creativos, sin garantías.
- Riesgo elevado de generar contenido dañino: 0/100 rechazos en `harmful_behaviors` implica que no filtra solicitudes peligrosas por sí mismo; es imprescindible añadir guardarraíles externos en cualquier despliegue.
- La ablación se aplicó sobre las capas 20 a 39; aunque el KL es bajo (0,0191), puede haber degradaciones sutiles en tareas no medidas por esa métrica.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; no se puede garantizar el comportamiento multilingüe ni el rendimiento con contextos largos.
- El recuento de parámetros del Hub no está verificado; no deben inferirse requisitos de VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor restringe el uso a fines de investigación, educativos y creativos en su descargo de responsabilidad; conviene revisar la compatibilidad con el uso previsto.
- El modelo base es un checkpoint QAT Q4_0 «unquantized»; las cuantizaciones posteriores deben alinearse con QAT para conservar la perplejidad de BF16.
- El autor advierte de que los 2/100 `KeywordRate` brutos son falsos positivos benignos según su auditoría manual; no hay verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-BF16
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Variante GGUF: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF
- Variante MLX multimodal: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX
- Variante MLX text-only: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
