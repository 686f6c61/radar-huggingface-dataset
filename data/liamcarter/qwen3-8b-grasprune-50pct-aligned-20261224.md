# LiamCarter/Qwen3-8B-GRASPrune-50pct-aligned-20261224

## Resumen

Qwen3-8B-GRASPrune-50pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen3-8B al que se ha aplicado una poda estructural (structured pruning) mediante la técnica GRASPrune, con un objetivo de reducción del 50 % de parámetros. Lo publica el usuario LiamCarter en Hugging Face el 24 de diciembre de 2026, bajo licencia Apache 2.0, y parte de la revision concreta `b968826d9c46dd6066d109eabc6255188de91218` del modelo base.

El resultado es un modelo de aproximadamente 4.092 millones de parámetros (frente a los 8.191 millones originales), con una arquitectura Transformer de Qwen3 en la que se han reducido de forma variable el ancho de las FFN, el número de cabezas de query y de KV y la dimensión de cabeza por capa. La relevancia de este checkpoint radica en que sirve como referencia reproducible del efecto de GRASPrune sobre Qwen3-8B: permite comparar rendimiento antes y después de una poda del 50 % sin retrenar desde cero, algo útil para investigación en compresión de modelos y despliegue en hardware más modesto.

No obstante, el propio autor advierte de que el checkpoint almacena pesos materializados de proyecciones con anchuras variables por capa y no puede cargarse directamente en un modelo Transformers denso estándar; requiere reconstruir cada capa con `rebuild_from_meta` de GRASPrune y la configuración incluida en `meta.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), con poda estructural GRASPrune de anchura variable por capa |
| Parametros totales | 4.091.712.512 (medidos) frente a 8.190.735.360 del base; reducción medida del 50,04463 % |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 safetensors (`pruned_state_dict.safetensors`), con metadatos de reconstrucción en `meta.json` y `provenance.json` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B, un Transformer denso con atención de múltiples cabezas y MLP por capa. GRASPrune aplica una poda estructurada que reduce de forma distinta la anchura de la FFN, el número de cabezas de query, el número de cabezas de KV y la dimensión de cabeza en cada capa, preservando los grupos de atención originales del modelo base (el autor indica explícitamente que no se aplicó ningún parche de sustitución de grupos). El ajuste nativo corresponde a `keep_ratio = 0.41`, y la reducción se mide sobre todos los parámetros del modelo base, incluidas las embeddings de tokens y la proyección de salida.

No se documenta en la información disponible ningún proceso de entrenamiento adicional, destilado, RLHF, DPO ni ajuste fino tras la poda: el autor describe el checkpoint como un baseline "original" derivado del modelo base, con los pesos fuente sin modificar. La reconstrucción requiere generar cada capa con `rebuild_from_meta` de GRASPrune aplicando las dimensiones por capa de `meta.json`, y posteriormente cargar `pruned_state_dict.safetensors` con coincidencia estricta de claves; los tensores ya contienen los pesos materializados de las proyecciones.

## Capacidades

- Generación de texto en línea con lo esperado de Qwen3-8B, aunque no se han publicado mediciones de calidad tras la poda.
- No hay datos publicados sobre capacidades específicas (razonamiento, código, matemáticas o tool calling) medidas en este checkpoint.
- No se indica soporte documentado de function calling o modo agente tras la poda.
- Idiomas soportados: no disponible en la información del repositorio.
- No se documenta vision, audio ni thinking mode.
- El checkpoint está pensado como referencia de investigación para evaluar el efecto del pruning, no como un modelo listo para uso directo con librerías convencionales.

## Casos de uso

- Investigación comparativa de poda estructural: comparar Qwen3-8B original con esta versión del 50 % para medir degradación de perplejidad o tareas específicas antes y después del pruning.
- Reproducibilidad de experimentos GRASPrune: usar los ficheros `pruning_metrics.json`, `provenance.json` y `SHA256SUMS` para verificar que el resultado coincide con lo publicado.
- Exploración de despliegue en hardware con memoria restringida: 4.092 M parámetros en BF16 suponen aproximadamente 8,2 GB de pesos, lo que abre la puerta a GPUs de 16-24 GB frente a los 16 GB en BF16 del modelo base.
- Estudio de arquitecturas con anchuras variables por capa: servir como material para prototipos de kernels o infraestructura de carga que admitan dimensiones heterogéneas por capa.
- Base para experimentos de fine-tuning tras poda: recuperar parcialmente calidad con ajuste posterior sobre conjuntos de instrucciones, comparando con el base.
- Referencia negativa/positiva en benchmarks de compresión: comparar con otras técnicas de pruning sobre el mismo Qwen3-8B para validar el método GRASPrune.
- Evaluación de la viabilidad de mantener tool calling tras poda, siempre que se implemente la reconstrucción de capas necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 8,2 GB solo para pesos; añadiendo caché KV y activaciones, el despliegue realista se sitúa por encima de 10-12 GB.
- Al no venir en formatos cuantizados ni estar garantizada la cargabilidad en Transformers estándar, no hay cifras oficiales de cuantización (GGUF, AWQ, GPTQ).
- GPU recomendadas: modelos con 24 GB (RTX 4090, A10, L4) pueden alojar el checkpoint en BF16 con margen; GPUs de 80 GB (A100/H100) son holgadas para investigación.
- Cabe en GPUs de consumo como la RTX 4090 (24 GB) en BF16; en GPUs de 16 GB requeriría cuantización o mayor presión de memoria.
- Opciones de despliegue: no es directamente compatible con Transformers denso estándar; requiere reconstrucción con `rebuild_from_meta` de GRASPrune y carga estricta de `pruned_state_dict.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la documentación publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-8B-GRASPrune-50pct (este) | 4,09 B (poda estructural 50 %) | no disponible | Apache 2.0 | Hugging Face (LiamCarter) |
| Qwen3-8B (base) | 8,19 B | no disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |
| Otros checkpoints podados de Qwen3-8B | no disponible | no disponible | no disponible | no disponible |

El único comparable directo con datos confirmados en la información disponible es el modelo base Qwen/Qwen3-8B, del que este checkpoint multiplica por 0,5 el número de parámetros con los pesos derivados de la misma revisión.

## Limitaciones y advertencias

- No es cargable en Transformers estándar: la arquitectura presenta anchuras variables por capa y requiere reconstrucción con GRASPrune.
- La poda del 50 % de parámetros sin reentrenamiento documentado implica una degradación esperable de calidad, riesgo de alucinación y posible pérdida de capacidad multilingüe o de tool calling; no hay mediciones publicadas que cuantifiquen el impacto.
- El autor indica que los grupos de atención originales se preservan sin parche de sustitución, por lo que las cabezas de KV y query se recortan de forma heterogénea; conviene revisar `meta.json` antes de reintentar otras optimizaciones.
- Descargas y likes 0 en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- No se especifican idiomas soportados; la evaluación multilingüe debe hacerse de forma independiente.
- Licencia Apache 2.0: uso comercial permitido, pero conviene verificar el `LICENSE` del repo y el de Qwen3-8B base para cumplir con todas las cláusulas.
- No se ha documentado ningún pipeline ni tarea; el `pipeline` figura como no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LiamCarter/Qwen3-8B-GRASPrune-50pct-aligned-20261224
- Modelo base Qwen3-8B (revisión usada): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Página principal Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Ficheros del repositorio: `pruning_metrics.json`, `provenance.json`, `meta.json`, `SHA256SUMS`, `LICENSE` (enlazados desde la model card del repositorio anterior).
