# Lordjayder/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF es una compilación de pesos GGUF publicada por el usuario Lordjayder a partir de dos linajes: la cuantización GSQ-RCO de ISTA-DASLab sobre Qwen4-35B-A3B y el delta de abliteración de rango 2 de OpenUncensored. El objetivo es ofrecer un modelo multimodal (image-text-to-text) con la censura reducida, pero sin necesidad de forks personalizados de llama.cpp ni de vectores de control en tiempo de ejecución: las modificaciones están horneadas directamente en los tensores del GGUF.

El modelo hereda la arquitectura híbrida de Qwen4-35B-A3B, con atención QSA en determinadas capas, capas Gated DeltaNet (SSM) y un bloque MoE con expertos enrutados y compartidos, además de una cabeza MTP de decodificación especulativa. El repositorio contiene únicamente cuantizaciones de 2 y 3 bits (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S), pensadas para ejecutarse en GPUs de consumo con VRAM limitada.

La relevancia práctica es doble: por un lado, demuestra una técnica de edición selectiva de pesos (78 de 911 tensores) con métricas de perplejidad y KLD publicadas; por otro, ocupa un nicho muy concreto de modelos sin censura, donde las alternativas suelen exigir hardware mayor o runtimes modificados. El coste es un desplazamiento medible de la distribución respecto al modelo original, cuantificado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención QSA + capas Gated DeltaNet (SSM) + MoE con expertos compartidos y enrutados, más cabeza MTP de decodificación especulativa |
| Parametros totales | 20.480.458.752 (según safetensors del modelo base); la nomenclatura comercial indica 35B-A3B |
| Parametros activos | 3B aproximados (MoE, según nombre del modelo; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (GGUF, 2-3 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantización, patrón `-00001-of-00002` / `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención QSA (una variante de atención por bloques) en las capas 11, 15, 19, 23, 27 y 31, capas Gated DeltaNet (state space model) en el resto de la pila, y una mezcla de expertos con proyecciones `ffn_down_shexp` (expertos compartidos) y `ffn_down_exps` (expertos enrutados). Incluye además una cabeza MTP (`blk.40.*`) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La edición de este repositorio es una fusión lineal por tensor: `W_stock + alpha * (W_uncensored - W_stock)`, calculada en BF16 y posteriormente cuantizada. Se modifican 78 de los 911 tensores del shard principal (capas 8-33): 6 proyecciones de salida de atención QSA con `alpha = 0.40`, 20 proyecciones de salida Gated DeltaNet con `alpha = 0.85` (con la permutación de columnas `(16, 2, 128)` de llama.cpp aplicada, verificada con coseno mínimo 0.9958), 26 proyecciones `ffn_down_shexp` a `Q8_0` y 26 `ffn_down_exps` cuantizadas con la importance matrix de mradermacher/Qwen4-35B-A3B-i1-GGUF (con 138 slices de expertos sin conteo rellenados con la media de expertos activos). Los 833 tensores restantes se copian byte a byte desde ISTA-DASLab, verificado con SHA-256 por tensor.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`): el modelo es vision-language.
- Modo de razonamiento con etiquetas think, activable y desactivable (el autor distingue resultados de refusal con Thinking On y Thinking Off).
- Generación de código y matemáticas: capacidad esperable del modelo base, aunque no se aportan benchmarks específicos en la información disponible.
- Decodificación especulativa mediante cabeza MTP (`blk.40`), que acelera la inferencia en llama.cpp.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Multilingüismo: no disponible.
- Comportamiento sin censura: reducción de rechazos respecto al modelo original, con 2/100 rechazos (Thinking Off) y 1/100 (Thinking On) reportados en la fuente BF16 a fuerza completa.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar cómo varía la distribución de salida al aplicar una abliteración parcial (alpha 0.40/0.85) frente al modelo original, con métricas de KLD y Top-1 publicadas para reproducir el experimento.
- Despliegue en GPU de consumo: las cuantizaciones IQ3_S (17,34 GB de archivo, ~15,20 GiB en GPU) e IQ2_S (13,81 GB, ~11,92 GiB) caben en tarjetas de 16-24 GB, lo que permite ejecutar un modelo multimodal MoE en hardware doméstico.
- Generación de texto creativo sin restricciones temáticas: el autor documenta que las pruebas manuales con prompts rechazados por el modelo original pasan en casi todos los casos, lo que lo hace adecuado para narrativa o guiones con contenido sensible.
- Análisis de imágenes en local: al ser image-text-to-text, puede usarse para descripción de imágenes, OCR o respuesta a preguntas visuales en entornos sin conexión, siempre que el runtime soporte el pipeline multimodal.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir el impacto en throughput de la generación especulativa en llama.cpp sin modificar el modelo.
- Evaluación de cuantizaciones de 2-3 bits: el repositorio incluye cuatro niveles con perplejidad y KLD medidos, útil para elegir el punto de equilibrio entre tamaño y calidad en un pipeline de producción.
- Base para fine-tuning o merges posteriores: al estar en GGUF y con licencia Apache 2.0, puede servir como referencia para comparar técnicas de edición de pesos en modelos MoE híbridos.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad (WikiText-2, 8 chunks, `n_ctx=512`) y KLD frente a la cuantización GSQ-RCO original de ISTA-DASLab:

| Cuantización | Tamano archivo | Tamano GPU estimado | PPL stock | PPL este build | Delta PPL | KLD medio vs stock | Mismo Top-1 |
|---|---|---|---|---|---|---|---|
| IQ2_S | 13,81 GB | 11,92 GiB | 7,6046 | 7,5858 | -0,0189 | 0,10923 | 86,77% |
| Q2_K_XL | 15,39 GB | 13,39 GiB | 7,4028 | 7,2802 | -0,1226 | 0,10937 | 86,13% |
| IQ3_XXS | 16,34 GB | 14,27 GiB | 7,2937 | 7,1134 | -0,1803 | 0,10117 | 88,14% |
| IQ3_S | 17,34 GB | 15,20 GiB | 7,1670 | 7,1537 | -0,0133 | 0,08727 | 89,71% |

Control de abliteración nula sobre IQ3_S (alpha = 0,0, recuantizando solo los 78 tensores editados):

| Condición IQ3_S (vs stock IQ3_S) | PPL | KLD medio | Mismo Top-1 |
|---|---|---|---|
| Control alpha = 0,0 | 7,2971 | 0,06491 | 90,98% |
| Este release (0,40 QSA / 0,85 GDN+MoE) | 7,1537 | 0,08727 | 89,71% |
| Delta neto de abliteración | -0,1434 | +0,02236 | -1,27% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,92 GiB (IQ2_S), 13,39 GiB (Q2_K_XL), 14,27 GiB (IQ3_XXS) y 15,20 GiB (IQ3_S), sin contar KV cache ni contexto. El embedding (`token_embd.weight`, 1,02 GB) puede residir en RAM.
- GPU recomendadas: RTX 4090 (24 GB) para IQ3_S con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para IQ2_S o Q2_K_XL; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más para las cuantizaciones bajas, y en 24 GB para IQ3_S.
- Opciones de despliegue: llama.cpp estándar, KoboldCpp, LM Studio y Ollama, sin fork personalizado. El shard 1 debe emparejarse con un shard `00002-of-00002` renombrado o enlazado simbólicamente.
- Shards de engram (`ngram`): se recomienda usar `Q8_0` cuando haya RAM suficiente.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP puede mejorar la velocidad de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Lordjayder) | ~20,5B (35B-A3B nominal) | no disponible | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S | Apache 2.0 | Sin censura, visión, GGUF listo para llama.cpp |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~20,5B | no disponible | GSQ-RCO 2-3 bits | Apache 2.0 | Base de cuantización, con censura estándar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~20,5B | no disponible | BF16 principalmente | Apache 2.0 | Abliteración a fuerza completa (1,50), requiere más VRAM |
| Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF | ~20,5B | no disponible | i1 (imatrix estándar), bits más altos | Apache 2.0 | Alternativa con cuantizaciones de mayor precisión |

## Limitaciones y advertencias

- La abliteración introduce un desplazamiento medible de la distribución: +0,022 de KLD medio y -1,27% de coincidencia Top-1 respecto al control sin edición, según las propias mediciones del autor.
- Puede aparecer hesitación o rechazo suave en prompts límite, ya que las capas QSA se atenúan a alpha 0,40 y el resto a 0,85 para preservar coherencia.
- El benchmark formal de rechazos (100 prompts) no se ha ejecutado en esta build; las conclusiones se basan en pruebas manuales.
- Las cuantizaciones de 2-3 bits implican pérdida de calidad frente a BF16; la perplejidad en WikiText-2 ronda 7,1-7,6, superior a la del modelo completo.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del modelo base Qwen4 y del proceso de abliteración.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en un modelo de este tamaño y cuantización.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir políticas de plataformas o legislación según el contexto; la responsabilidad recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria.
- La fecha de creación (2026-12-11) y el tamaño del repo (97,1 GB) deben tenerse en cuenta al planificar la descarga y el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Lordjayder/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo base de cuantización: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa i1: https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Importance matrix utilizada: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- Shard de engram recomendado: `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` (referenciado en la model card, sin URL directa en la información disponible)
