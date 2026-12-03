# Abraham234/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic es una variante "decensored" (también llamada abliterated o heretic) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un fine-tune de razonamiento de Qwen3.5-9B destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect. Lo publica el usuario Abraham234 en Hugging Face, aplicando la herramienta Heretic v2.0.0.dev0 sobre el modelo base para eliminar los comportamientos de rechazo (refusals) mediante una técnica de ablación de rangos arbitrarios (ARA, Arbitrary-Rank Ablation).

El modelo conserva la naturaleza del base: un transformer denso de 9.409.813.744 parámetros (aproximadamente 9,4 mil millones), orientado a razonamiento estructurado, matemáticas y STEM, con capacidades de generación de texto, tool calling y multimodalidad image-text-to-text según los tags del repositorio. Su interés actual radica en que combina un modelo pequeño y desplegable en hardware de consumo con un ajuste fino de destilación de un profesor de gran escala, y añade una capa de "decensoring" que reduce drásticamente las negativas a responder.

La relevancia práctica es doble: por un lado, ofrece un razonador compacto con contexto y capacidades de Qwen3.5; por otro, la modificación heretic lo hace adecuado para investigación sobre alineación, evaluación de sesgos y escenarios donde los rechazos del modelo base resultan un obstáculo, a costa de asumir riesgos de seguridad y de calidad que deben evaluarse con cuidado antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con soporte multimodal image-text-to-text según tags |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; se asume compatibilidad con GGUF/AWQ vía ecosistema, pero no confirmado) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-9B, un transformer denso de aproximadamente 9,4 mil millones de parámetros. El entrenamiento del base consistió en destilación desde DeepSeek-V4-Pro en modo Max Effect, con un conjunto de aproximadamente 250.000 muestras centradas en matemáticas y razonamiento científico (STEM). Según la model card, se emplearon técnicas de SFT y RL (con GSPO mencionado en los tags), además de evaluar MTP (multi-token prediction) y NVFP4. El ajuste se concentró en señales supervisadas de matemáticas y STEM, preservando la eficiencia y desplegabilidad de la clase 9B, y se reportan pequeñas ganancias en programación y uso de herramientas pese a no incluir datos SFT específicos de código.

La modificación heretic aplica una ablación de rangos arbitrarios (ARA) sobre las capas 9 a 24, con parámetros concretos: start_layer_index 9, end_layer_index 24, preserve_good_behavior_weight 0,8264, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 0,9645 y neighbor_count 12. El resultado declarado es una reducción de rechazos de 100/100 en el modelo original a 3/100 en esta variante, con una divergencia KL de 0,0422 respecto al base. No se detalla la composición exacta del dataset de destilación ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con descomposición estructurada de problemas.
- Razonamiento matemático y científico (STEM) reforzado por destilación de DeepSeek-V4-Pro.
- Generación y asistencia en código, con mejoras transferidas pese a la ausencia de SFT específico de programación.
- Soporte de tool calling y function calling (tags tool-use y function-calling).
- Capacidades multimodales image-text-to-text según los tags del repositorio (no detalladas en la model card).
- Multilingüe en inglés, chino, coreano, japonés, español y ruso.
- Modo de razonamiento (reasoning) con etiquetas think, heredado del base.
- Comportamiento "decensored": reducción drástica de rechazos (3/100 frente a 100/100 del original).

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo base frente a la variante heretic para estudiar cómo la ablación ARA afecta a la tasa de rechazos y a la calidad de las respuestas en dominios sensibles.
- Tutoría de matemáticas y STEM: el modelo puede descomponer problemas y explicar pasos intermedios, aprovechando las ~250.000 muestras de destilación centradas en matemáticas y ciencia.
- Asistencia en resolución de problemas científicos: útil para generar borradores de derivaciones, comprobar unidades y plantear hipótesis en contextos de investigación exploratoria.
- Generación de código en pipelines internos: con soporte de tool calling, puede integrarse en flujos de automatización para tareas de scripting y transformación de datos, aunque sin garantías de calidad de un modelo específico de código.
- Evaluación de robustez y jailbreak: al tener una tasa de rechazo muy baja, sirve como caso de estudio para medir la eficacia de filtros de seguridad externos y clasificadores de contenido.
- Prototipado multilingüe: cubre inglés, chino, coreano, japonés, español y ruso, adecuado para demos de conversación multi-idioma en entornos controlados.
- Experimentación con cuantización y despliegue en hardware de consumo: su tamaño de 9,4B permite probar técnicas de compresión y servir el modelo en GPUs de gama alta para consumidores.

## Benchmarks y rendimiento

La model card solo reporta métricas de la modificación heretic, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Este modelo | Modelo original (Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B) |
|---|---|---|
| Rechazos (refusals) | 3/100 | 100/100 |
| Divergencia KL | 0,0422 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18,8 GB solo para pesos (9,4B × 2 bytes), más overhead de activaciones y KV cache; se recomienda 24 GB o más.
- Cuantización a 8 bits: alrededor de 9,4 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantización a 4 bits: alrededor de 4,7-5,5 GB de pesos, viable en GPUs de consumo de 8 GB o más (con margen para contexto).
- GPUs recomendadas: A100 40/80 GB, H100, L40S para servicio en fp16; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 para 8 bits; RTX 3060 12 GB o similar para 4 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-8 bits; en fp16 requiere 24 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), y por compatibilidad de ecosistema Qwen se esperan vLLM, llama.cpp/Ollama y TGI, aunque no se confirman explícitamente en la información.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic) | 9,4B | no disponible | apache-2.0 | Variante decensored, 3/100 rechazos, KL 0,0422 |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9,4B | no disponible | apache-2.0 (según base) | Modelo base, 100/100 rechazos |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4B | no disponible | no disponible | Versión 4B de la misma familia heretic |
| xtools-at/Qwen3.5-9B-DeepThought-STEM | ~9B | no disponible | no disponible | Fine-tune científico sobre este modelo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La modificación heretic elimina deliberadamente los rechazos, lo que implica un riesgo elevado de generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción sin filtros externos.
- La divergencia KL de 0,0422 respecto al base indica cambios medibles en la distribución de salida que pueden degradar la calidad en tareas distintas de las evaluadas.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados; la destilación desde un profesor grande no garantiza fidelidad factual.
- No se han publicado benchmarks estándar, por lo que el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.
- La longitud de contexto no está documentada; no se debe asumir la ventana de Qwen3.5 sin verificación.
- Los datos de entrenamiento y la composición exacta del dataset de destilación no se detallan, lo que limita la reproducibilidad.
- Aunque la licencia es apache-2.0, el uso comercial de una variante decensored puede contravenir políticas de plataformas y normativas locales; revisar términos de uso.
- El soporte multimodal (image-text-to-text) figura en los tags pero no se describe en la model card; su funcionamiento no está verificado.
- El modelo tiene muy pocas descargas (108) y ningún like en el momento de la ficha, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Abraham234/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Versión 4B heretic: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Fine-tune científico DeepThought: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Proyecto Heretic: https://heretic-project.org
