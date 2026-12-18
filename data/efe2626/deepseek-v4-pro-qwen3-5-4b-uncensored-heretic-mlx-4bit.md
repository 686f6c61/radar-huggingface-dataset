# Efe2626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-mlx-4Bit

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-mlx-4Bit es una conversión a formato MLX en cuantización de 4 bits del modelo xxvoidsxx/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicada por el usuario Efe2626 en Hugging Face. Se trata de un fine-tune de tipo "abliterated" o "uncensored" sobre una base etiquetada como Qwen3.5 de 4B de parámetros, con soporte declarado para seis idiomas (inglés, chino, coreano, japonés, español y ruso) y pipeline de generación de texto e imagen-texto-a-texto.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y una conversión MLX específica para ejecución en Apple Silicon mediante la librería mlx-lm (versión 0.31.2). El repositorio ocupa 2,4 GB, coherente con un modelo de aproximadamente 4B de parámetros cuantizado a 4 bits. No hay descargas ni likes registrados en el momento de la consulta, y no se han publicado resultados de benchmarks ni detalles de entrenamiento en la información disponible.

Su relevancia es limitada pero concreta: ofrece una variante sin filtros de contenido ("heretic", "decensored", "abliterated") de un modelo pequeño, ejecutable en hardware Apple con MLX, orientada a desarrolladores que necesitan un modelo local sin restricciones de rechazo para tareas de investigación o generación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags); detalles no disponibles |
| Parametros totales | No disponible (el ID sugiere 4B, sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base referencia GGUF |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base pertenece a la familia Qwen3.5 y que ha sido sometido a un proceso de fine-tuning con las etiquetas "heretic", "uncensored", "decensored" y "abliterated", lo que en la práctica implica una modificación de los pesos para reducir los mecanismos de rechazo del modelo original. Los tags también mencionan "distillation", "sft", "reasoning", "math" y "stem", lo que sugiere un entrenamiento supervisado orientado a razonamiento y materias técnicas, aunque no se proporcionan cifras de tokens, composición del dataset ni detalles de RLHF o DPO.

La conversión a MLX se realizó con mlx-lm 0.31.2 y cuantización de 4 bits, lo que reduce el tamaño del repositorio a 2,4 GB. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional y de razonamiento (tag "reasoning").
- Resolución de problemas matemáticos y de ciencia e ingeniería (tags "math", "stem").
- Capacidad multimodal de entrada imagen-texto-a-texto según el pipeline declarado, aunque no se detallan modalidades soportadas.
- Soporte multilingüe en inglés, chino, coreano, japonés, español y ruso.
- Comportamiento "uncensored": el modelo está ajustado para reducir rechazos ante peticiones sensibles.
- Compatible con endpoints de text-generation-inference según los tags.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de técnicas de abliteration comparando su comportamiento con el modelo base, útil en laboratorios que analizan mecanismos de rechazo.
- Generación de contenido técnico sin restricciones editoriales: para redacción de documentación interna, guiones o material formativo donde los filtros estándar resultan demasiado conservadores.
- Ejecución local en Mac con Apple Silicon: la cuantización MLX 4 bits permite inferencia en portátiles y equipos de escritorio Apple mediante mlx-lm, sin GPU dedicada.
- Prototipado rápido de asistentes conversacionales multilingües: al cubrir seis idiomas, sirve para probar flujos de chat en español, inglés o asiáticos antes de invertir en modelos mayores.
- Experimentos de razonamiento matemático y STEM en entornos educativos: los tags de math y stem indican un ajuste orientado a problemas técnicos, adecuado para demostraciones en clase o cuadernos de investigación.
- Evaluación comparativa de cuantizaciones: al existir versión GGUF y MLX 4 bits del mismo base, permite medir degradación de calidad entre formatos en pipelines de benchmarking.
- Base para fine-tuning posterior con Unsloth: el tag "unsloth" sugiere compatibilidad con flujos de entrenamiento eficiente, útil para adaptar el modelo a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,4 GB en 4 bits, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria unificada o VRAM, sin contar el contexto.
- GPU recomendadas: orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; en GPU NVIDIA funcionaría con el modelo base en GGUF o safetensors, no con esta conversión MLX.
- Compatibilidad con GPU de consumo: sí, cabe en equipos Apple con 8 GB o más de memoria unificada; en NVIDIA, la versión GGUF del base cabría en RTX 3060 12 GB o superiores.
- Opciones de despliegue: mlx-lm para Apple Silicon; para el base, llama.cpp, Ollama, vLLM o TGI según formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Efe2626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-mlx-4Bit | ~4B (sin verificar) | No disponible | Apache 2.0 | MLX 4 bits | Variante uncensored, solo Apple Silicon |
| xxvoidsxx/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4B (sin verificar) | No disponible | Apache 2.0 | safetensors / GGUF | Modelo base del que deriva esta conversión |
| Qwen3.5-4B (modelo original de la familia) | ~4B | No disponible | Apache 2.0 (segun familia Qwen) | safetensors | Base alineada, con filtros de seguridad |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Alternativa alineada de tamaño similar |

La comparativa se limita a datos estructurales; no hay benchmarks que permitan comparar rendimiento real entre estas opciones.

## Limitaciones y advertencias

- El ajuste "uncensored" y "abliterated" reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin advertencia; no es recomendable en producción orientada al público general.
- Riesgo de alucinación no evaluado; no hay benchmarks que cuantifiquen su fiabilidad.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de plataformas o normativas sectoriales.
- La conversión MLX 4 bits está destinada exclusivamente a Apple Silicon; no es portable a GPU NVIDIA sin reconvertir.
- El repositorio no tiene descargas ni validación comunitaria, por lo que la calidad de la conversión y del fine-tune no está contrastada.
- El nombre del modelo ("DeepSeek-V4-Pro-Qwen3.5-4B") mezcla referencias a familias distintas y puede inducir a confusión sobre su origen real; conviene verificar el modelo base antes de usarlo.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Efe2626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-mlx-4Bit
- Modelo base: https://huggingface.co/xxvoidsxx/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Librería MLX LM: https://github.com/ml-explore/mlx-lm
