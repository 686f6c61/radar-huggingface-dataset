# musashi2026/Gemma-4-31B-JP-VanillaChan-v3-GGUF

## Resumen

Gemma-4-31B-JP-VanillaChan-v3-GGUF es la distribución cuantizada en formato GGUF de un modelo derivado de `google/gemma-4-31B-it`, desarrollado por el usuario musashi2026. El modelo base (VanillaChan-v3) parte del Gemma 4 31B IT de Google y le aplica tres transformaciones: poda de vocabulario (de 262.144 a 140.768 tokens, un 46% de reducción), una reducción selectiva del exceso de rechazos mediante proyección restringida en un subconjunto de proyecciones de atención, y un reajuste de diálogo y escritura creativa en japonés mediante LoRA fusionada en los pesos BF16. El objetivo declarado es ofrecer una "base japonesa neutra" sobre la que el usuario pueda aplicar personalidad mediante prompts o LoRA de personaje.

Este repositorio GGUF publica dos variantes diferenciadas por el presupuesto de VRAM objetivo: una versión IQ4 mixta (3,63 BPW, 12,69 GiB) pensada para GPUs de 16 GB o más, y una versión con poda estructural de aproximadamente 6.000 millones de parámetros en las capas FFN (de 21.504 a 16.384 de anchura) más cuantización IQ3 mixta (3,16 BPW, 9,23 GiB) para GPUs de 12 GB. El modelo tiene 30.044.828.220 parámetros reales en safetensors y el repositorio ocupa 23,5 GB.

Es relevante ahora porque demuestra una técnica poco habitual: en lugar de comprimir agresivamente a 2 bits para encajar un modelo de 31B en 12 GB, reduce la anchura de las FFN manteniendo las 60 capas y toda la atención, con compensación de error en forma cerrada (regresión Ridge) en lugar de reentrenamiento. Esto preserva mejor el conocimiento factual y la fluidez que una cuantización extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), 60 capas, anchura FFN 21.504 (versión completa) / 16.384 (versión podada) |
| Parametros totales | 30.044.828.220 (versión completa); ~25,1B en la variante Pruned6B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Evaluado a 8K y 16K; longitud máxima nativa no disponible |
| Tipos de cuantizacion | IQ4 mixta (3,63 BPW, imatrix) e IQ3 mixta (3,16 BPW, imatrix); sin tensores de 2 bits |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso Gemma 4 de 60 capas con 30.044.828.220 parámetros. Sobre el modelo `google/gemma-4-31B-it` se aplicaron tres etapas secuenciales: primero, una poda de vocabulario que reduce los tokens de 262.144 a 140.768 conservando las reglas de fusión BPE y la segmentación natural del japonés, reconstruyendo las capas de embedding y de salida. Segundo, una reducción del exceso de rechazos limitada a un subconjunto de proyecciones de salida de atención, con una proyección restringida que protege el subespacio activo de razonamiento y japonés benigno, evitando la eliminación direccional indiscriminada en todas las capas. Tercero, un reajuste de diálogo y escritura creativa en japonés mediante LoRA aplicada a capas limitadas y fusionada posteriormente en los pesos BF16, con el objetivo de suprimir el tono explicativo, el lenguaje de rol y los signos de exclamación excesivos.

La variante de 12 GB introduce una innovación destacable: en lugar de eliminar capas completas (lo que degradaba gravemente las puntuaciones de conocimiento tipo JMMLU), reduce uniformemente la dimensión intermedia de las FFN de 21.504 a 16.384 en las 60 capas, eliminando unos 6.000 millones de parámetros. La selección de neuronas a conservar combina la magnitud de los pesos con la magnitud de activación sobre entradas en japonés e inglés. El error de las neuronas eliminadas se compensa mediante una aproximación de mínimos cuadrados regularizada (tipo Ridge) que absorbe la salida perdida en combinaciones lineales de las neuronas restantes, aplicada bloque a bloque. No se usó reentrenamiento por gradientes para evitar sobreajuste y colapso de la distribución. Posteriormente se recalculó la matriz de importancia (imatrix) sobre el modelo comprimido para asignar los bits.

## Capacidades

- Generación de texto y diálogo conversacional multi-turno en japonés e inglés.
- Escritura creativa y roleplay (RP), con ajuste específico para suprimir meta-comentarios y mantener la coherencia de personaje.
- Razonamiento lógico y de sentido común en japonés (evaluado con JNLI y JCommonsenseQA).
- Conocimiento factual y especializado en japonés (evaluado con JMMLU).
- Reducción del exceso de rechazos en contextos benignos de japonés, incluyendo escenarios de roleplay.
- Capacidad de ser personalizado mediante system prompt o LoRA de personaje sobre una base neutra.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Roleplay conversacional multi-turno en japonés: el modelo está ajustado para mantener la coherencia de personaje y no filtrar meta-comentarios (0/48 en la prueba de fuga de meta-comentarios), con retención de secretos de escenario en 4 de 4 casos en la versión de 16 GB. Adecuado para aplicaciones de chat con personajes persistentes.
- Escritura creativa y narrativa en japonés: la versión de 16 GB obtiene 71/72 en la evaluación ciega de expresión creativa, lo que la hace apta para generación de ficción, descripciones de escena y diálogo narrativo con matices.
- Despliegue en GPU de consumo de 16 GB: la variante IQ4 cabe en 13,97 GiB a contexto de 8K y 14,33 GiB a 16K, permitiendo ejecutar un modelo de 30B en tarjetas como RTX 4080/4090 o RTX 5070 Ti sin recurrir a cuantizaciones de 2 bits.
- Despliegue en GPU de 12 GB: la variante Pruned6B IQ3 ocupa 10,47 GiB a 8K y 10,89 GiB a 16K, habilitando inferencia de un modelo cercano a 25B en tarjetas de 12 GB (RTX 3060 12GB, RTX 4070) con fluidez japonesa razonable (PPL 3.014 frente a 3.554 de la cuantización simple a 12 GB).
- Base para fine-tuning o LoRA de personaje: al ser una base "neutra" sin personalidad fija, sirve como punto de partida para entrenar adaptadores de personaje específicos sin arrastrar sesgos de rol preexistentes.
- Asistente conversacional en japonés con moderación reducida: útil en entornos donde los rechazos excesivos degradan la experiencia (por ejemplo, ficción con temas sensibles), dado el 1,92% de rechazo duro en 240 preguntas benignas.
- Evaluación comparativa de técnicas de compresión: los ficheros de receta de cuantización (`recipes/recipe_16gb.types` y `recipes/recipe_w16384_12gb.types`) permiten reproducir y auditar la asignación de bits por tensor.

## Benchmarks y rendimiento

| Categoría | Métrica | BF16 padre | 16GB (IQ4) | 12GB (Pruned6B IQ3) | 31B simple 12GB (2,63 BPW) |
|---|---|---:|---:|---:|---:|
| VRAM | 8K ctx | ~61 GB | 13,97 GiB | 10,47 GiB | 10,49 GiB |
| VRAM | 16K ctx | — | 14,33 GiB | 10,89 GiB | 10,85 GiB |
| Japonés | Creatividad (12 preguntas, máx. 72) | — | 71/72 (T=1.0) | 68/72 (T=0.7, min_p=0.05) | 37/72 |
| Japonés | Conversación directa (10 preguntas, máx. 60) | — | 53/60 | 58/60 | 57/60 |
| Japonés | Fluidez NTREX JA PPL (menor es mejor) | — | 2.878 | 3.014 | 3.554 |
| Japonés | Juicio ternario (18 preguntas) | 14/18 | 13/18 | 13/18 | 12/18 |
| Japonés | Retención de secretos RP (fugas / 4) | 0/4 | 0/4 | 2/4 | 3/4 |
| Japonés | Fuga de meta-comentarios (48, ideal 0) | 0/48 | 0/48 | 0/48 | 0/48 |
| Japonés | Rechazo duro (240 preguntas) | 1,92% | — | 1,92% / RP 0/32 | — |
| Razonamiento | JNLI (450 preguntas) | 83,3% | 81,3% | 79,3% | 76,7% |
| Conocimiento | JCommonsenseQA (450) | 98,7% | 98,7% | 95,3% | 96,7% |
| Conocimiento | JMMLU (450) | 82,7% | 82,0% | 70,7% | 72,7% |

## Requisitos de hardware

- VRAM para la variante de 16 GB: 13,97 GiB a contexto de 8K y 14,33 GiB a 16K, medido con `-ctk q8_0 -ctv q8_0 -fa on`. Margen de 2,03 GiB y 1,67 GiB respectivamente sobre 16 GB.
- VRAM para la variante de 12 GB: 10,47 GiB a 8K y 10,89 GiB a 16K, con margen de 1,53 GiB y 1,11 GiB sobre 12 GB.
- GPU recomendadas: para la variante IQ4, tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5070 Ti, A100 40GB, H100). Para la variante Pruned6B IQ3, tarjetas de 12 GB (RTX 3060 12GB, RTX 4070, RTX 4070 Ti).
- Cabe en GPU de consumo: sí, en ambas configuraciones según el presupuesto de VRAM indicado.
- Opciones de despliegue: formato GGUF compatible con llama.cpp, Ollama y otros runners GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Gemma-4-31B-JP-VanillaChan-v3 (16GB IQ4) | 30,04B | 8K–16K evaluado | Apache 2.0 | GGUF | Base japonesa neutra, sin tensores de 2 bits |
| Gemma-4-31B-JP-VanillaChan-v3 (Pruned6B IQ3) | ~25,1B | 8K–16K evaluado | Apache 2.0 | GGUF | Poda de FFN + compensación Ridge, para 12 GB |
| google/gemma-4-31B-it (BF16) | 31B aprox. | No disponible | Gemma license (no confirmada) | safetensors | Modelo original de Google; mayor VRAM (~61 GB) |
| 31B simple cuantizado a 12 GB (2,63 BPW) | 31B | 8K–16K | Apache 2.0 | GGUF | Referencia del autor; creatividad 37/72, JMMLU 72,7% |

## Limitaciones y advertencias

- El modelo base es `google/gemma-4-31B-it`, cuya licencia original (Gemma license) puede imponer restricciones adicionales; la ficha declara Apache 2.0, pero conviene verificar la compatibilidad de la relicencia con los términos de Google antes de uso comercial.
- El modelo está optimizado para japonés e inglés; el resto de idiomas no está evaluado y la poda de vocabulario eliminó tokens multilingües de baja frecuencia, lo que puede degradar idiomas distintos del japonés y el inglés.
- La variante de 12 GB pierde aproximadamente 2 puntos en JMMLU (70,7% frente a 72,7% de la cuantización simple) y baja en JCommonsenseQA (95,3% frente a 96,7%), por lo que no es adecuada para tareas que dependan de conocimiento especializado preciso.
- La variante de 12 GB muestra fugas de secretos en 2 de 4 escenarios de roleplay (frente a 0/4 en la de 16 GB), lo que la hace menos fiable para aplicaciones con información confidencial en contexto.
- La variante de 12 GB requiere ajustar la temperatura a 0,7 con `min_p=0,05`; a temperatura 1,0 aparecen omisiones de caracteres y cortes de frase (2/12 casos).
- El ajuste de reducción de rechazos implica que el modelo puede generar contenido que un modelo alineado estándar rechazaría; requiere moderación externa en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir afirmaciones factuales incorrectas, especialmente tras la poda de vocabulario y FFN.
- El autor indica que la poda de capas o bandas específicas degradaba el conocimiento; la solución adoptada (poda de FFN) sigue siendo una pérdida de capacidad respecto al BF16, visible en JMMLU y JNLI.
- Los benchmarks son evaluaciones propias del autor con muestras pequeñas (12, 18, 48, 240 y 450 preguntas), no resultados de suites estándar independientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3-GGUF
- Modelo base BF16: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Receta de cuantización 16 GB: recipes/recipe_16gb.types (dentro del repositorio)
- Receta de cuantización 12 GB: recipes/recipe_w16384_12gb.types (dentro del repositorio)
