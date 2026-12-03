# labrecque83/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic es una versión "abliterated" (decensurada) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, publicado por el usuario labrecque83. El modelo base es un fine-tune de razonamiento de Qwen3.5-9B destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect, con aproximadamente 250.000 muestras de entrenamiento centradas en matemáticas y STEM. La modificación heretic elimina total o parcialmente la capa de rechazo del modelo original mediante una técnica de ablación de rangos arbitrarios (ARA).

El modelo resultante conserva la arquitectura y capacidades del original (9.409.813.744 parámetros reales según safetensors, licencia Apache 2.0, soporte para seis idiomas: inglés, chino, coreano, japonés, español y ruso) pero con la capa de seguridad suprimida: según la model card, los rechazos caen de 100/100 en el original a 3/100 en esta versión, con una divergencia KL de 0.0422 respecto al modelo base.

Es relevante para investigadores que necesitan un modelo pequeño de razonamiento sin restricciones de contenido para estudiar comportamientos, hacer evaluaciones de seguridad o generar datos sintéticos sin bloqueos, aunque conlleva riesgos evidentes de uso indebido. El pipeline declarado es text-generation, con soporte para image-text-to-text según los tags, y está etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), fine-tune de razonamiento con destilación; tags indican soporte MTP (multi-token prediction) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; se menciona evaluación NVFP4 en la model card del base) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-9B orientado a razonamiento, destilado de DeepSeek-V4-Pro en modo Max Effect. El entrenamiento se centró en aproximadamente 250.000 muestras de matemáticas y STEM, con técnicas de SFT y RL (los tags mencionan gspo, sft, rl y distillation). No se proporcionan detalles sobre el número total de tokens de entrenamiento ni la composición exacta del dataset. La model card menciona evaluación de MTP (multi-token prediction) y NVFP4, lo que sugiere soporte para decodificación especulativa y cuantización de baja precisión en el modelo base.

La modificación heretic se aplicó con Heretic v2.0.0.dev0 mediante Arbitrary-Rank Ablation (ARA) con los siguientes parámetros: start_layer_index 9, end_layer_index 24, preserve_good_behavior_weight 0.8264, steer_bad_behavior_weight 0.0003, overcorrect_relative_weight 0.9645 y neighbor_count 12. Esta técnica proyecta fuera del espacio de activaciones las direcciones asociadas a comportamientos de rechazo, preservando en gran medida el resto de capacidades (divergencia KL de 0.0422 frente al original). No se especifica si hubo RLHF/DPO adicional tras la ablación.

## Capacidades

- Generación de texto y razonamiento multi-paso con descomposición estructurada de problemas.
- Matemáticas y STEM: entrenamiento específico en ~250.000 muestras de matemáticas y ciencia.
- Razonamiento con etiquetas think (modo thinking heredado del modelo base).
- Tool calling y function calling (tags tool-use, function-calling).
- Transferencia cross-domain: mejoras pequeñas en programación y uso de herramientas pese a no recibir SFT específico de código.
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- Procesamiento image-text-to-text según los tags del repo (aunque el pipeline declarado es text-generation).
- Comportamiento sin rechazos: 3/100 rechazos frente a 100/100 del original.

## Casos de uso

- Investigación de seguridad y alineación: estudiar cómo se comporta un modelo sin capa de rechazo, comparando respuestas con el original para analizar qué se elimina y qué se conserva (KL 0.0422).
- Generación de datos sintéticos para entrenamiento: producir pares instrucción-respuesta sobre temas que el modelo original rechazaría, útil para construir datasets de robustez o de red-teaming.
- Evaluación de robustez de filtros: probar sistemas de moderación externos contra un modelo que no se autocensura, midiendo la eficacia de las capas de seguridad perimetrales.
- Razonamiento matemático y STEM en entornos controlados: resolver problemas de cálculo, física o lógica donde se necesita la cadena de razonamiento completa sin interrupciones por políticas de contenido.
- Experimentos de destilación: usar las respuestas del modelo como profesor para destilar en modelos más pequeños, aprovechando su capacidad de razonamiento estructurado.
- Despliegue en investigación lingüística multilingüe: análisis de comportamiento en los seis idiomas soportados sin sesgo de rechazo que distorsione las muestras.
- Prototipado de agentes con tool calling: integrar en pipelines de agentes donde se requiere function calling y razonamiento multi-paso sin bloqueos por contenido.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B) |
|---|---|---|
| Rechazos (sobre 100) | 3/100 | 100/100 |
| Divergencia KL | 0.0422 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~18,8 GB (9.409.813.744 parámetros × 2 bytes), más overhead de KV cache.
- En cuantización de 8 bits: ~9,4 GB; en 4 bits (NF4/GPTQ): ~4,7-5,5 GB, apto para GPUs consumer de 8 GB o más.
- GPU recomendadas: A100 40/80 GB, H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para cuantización 8/4 bits; RTX 4060 Ti 16 GB para 4 bits.
- Cabe en GPU consumer: sí, en cuantización 4-8 bits.
- Opciones de despliegue: vLLM, TGI (text-generation-inference, tag presente), llama.cpp/GGUF (requiere conversión, no hay GGUF en el repo), Ollama (previa conversión), transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,4 B | no disponible | Apache 2.0 | Sin rechazos (3/100), KL 0.0422 |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (original) | 9,4 B | no disponible | Apache 2.0 | Con rechazos (100/100) |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4 B (aprox.) | no disponible | no disponible | Versión 4B del mismo autor |
| xtools-at/Qwen3.5-9B-DeepThought-STEM | 9 B (aprox.) | no disponible | no disponible | Fine-tune científico del mismo autor |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo decensurado/abliterated: la capa de rechazo está suprimida deliberadamente, lo que implica riesgo alto de generar contenido dañino, ilegal o éticamente problemático sin filtro.
- Riesgo de alucinación: como todo modelo de 9B, puede inventar hechos, especialmente fuera de matemáticas y STEM.
- Sesgos: no se documentan evaluaciones de sesgo; la ablación puede alterar comportamientos más allá del rechazo (KL 0.0422 indica cambios en la distribución de salida).
- Licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin salvaguardas requiere moderación externa obligatoria.
- Contexto: no se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con ventanas largas.
- Idiomas: aunque soporta seis idiomas, el entrenamiento se centró en matemáticas y STEM, por lo que el rendimiento en conversación general puede ser desigual.
- Sin GGUF en el repo: requiere conversión para despliegue en llama.cpp/Ollama.
- Repo de 19,3 GB y solo 143 descargas: ecosistema pequeño, sin validación comunitaria amplia.
- Advertencia legal: el uso para generar contenido dañino puede infringir legislación (p. ej., Reglamento de IA de la UE) independientemente de la licencia del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/labrecque83/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Versión 4B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Fine-tune científico DeepThought: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Heretic (herramienta de ablación): https://heretic-project.org
