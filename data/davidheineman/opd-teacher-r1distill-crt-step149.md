# davidheineman/opd-teacher-R1Distill-CRT-step149

## Resumen

`opd-teacher-R1Distill-CRT-step149` es un modelo de lenguaje afinado por el usuario davidheineman a partir de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un modelo de 1.500 millones de parámetros derivado de la familia Qwen2 y destilado del razonamiento de DeepSeek-R1. El modelo se publica como un "teacher" dentro de un pipeline de destilación o generación de datos de razonamiento, concretamente etiquetado como entrenado sobre la tarea "Crt" (probablemente un conjunto de tareas de razonamiento).

El propósito declarado en la model card es actuar como profesor de tareas de razonamiento dentro de un flujo de trabajo de "science-of-rl-data": un checkpoint intermedio (step 149) entrenado con refuerzo o afinado para producir trazas de razonamiento que luego se usarían para supervisar o destilar modelos más pequeños. Su relevancia es principalmente metodológica y de investigación, no como modelo listo para producción.

La información pública es muy escasa: la model card apenas contiene un snippet de código y una línea descriptiva, sin detalles de entrenamiento, datos, licencia ni evaluación. El repositorio ocupa 3,6 GB y usa pesos en safetensors con arquitectura Qwen2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), segun el campo `base_model` y los tags |
| Parametros totales | 1.500 millones (heredado de DeepSeek-R1-Distill-Qwen-1.5B; no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; los pesos originales estan en safetensors (posible cuantizacion a GGUF/AWQ/BnB no documentada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`: un transformer decoder-only con atención de tipo GQA, RoPE y tokenizador Qwen. Al ser un distill de R1, el modelo base fue entrenado para emitir trazas de razonamiento extensas (etiquetas think) antes de la respuesta final, lo que lo hace adecuado como generador de cadenas de pensamiento.

Sobre esa base, este checkpoint se ha afinado adicionalmente dentro de un experimento de "science-of-rl-data" y "reinforcement-learning" con la tarea "Crt", alcanzando el paso 149 de entrenamiento. La model card no especifica el dataset, el número de tokens, el algoritmo de RL (PPO, GRPO, DPO u otro) ni la composición de la mezcla de tareas. No hay información sobre innovaciones técnicas en la propia ficha.

## Capacidades

- Generación de texto en inglés y, probablemente, multilingüe limitado (heredado de Qwen2), aunque no está documentado.
- Razonamiento multi-paso con trazas internas (etiquetas think), característico de los modelos destilados de DeepSeek-R1.
- Resolución de problemas de matemáticas y razonamiento lógico, presumiblemente reforzada por el entrenamiento RL sobre la tarea "Crt".
- Generación de código básica (heredada del base model).
- Soporte de conversación multi-turno (tag `conversational`).
- Compatible con `text-generation-inference` y endpoints de Hugging Face.
- Tool calling, function calling, agentes y visión: no documentados y probablemente no soportados de forma nativa.

## Casos de uso

- Generación de datos de razonamiento para destilación: el modelo actúa como "teacher" que produce trazas de cadena de pensamiento sobre problemas de la tarea "Crt", que luego se usan para afinar modelos más pequeños o para construir datasets de RL.
- Investigación sobre science-of-rl-data: evaluar cómo evoluciona la calidad del razonamiento a lo largo del entrenamiento (el nombre del checkpoint, step149, sugiere un punto intermedio de una curva de aprendizaje).
- Experimentos de destilación de profesor a estudiante: usar las salidas del modelo como pseudoetiquetas para entrenar un modelo de menor tamaño en tareas de razonamiento.
- Evaluación comparativa de checkpoints: comparar este step 149 con otros pasos del mismo run para medir el efecto del entrenamiento RL sobre la precisión en tareas de razonamiento.
- Prototipado de pipelines de RLHF/RLVR: servir como política inicial o de referencia en entornos de investigación con recompensas verificables.
- Análisis de trazas de razonamiento: estudiar la estructura y longitud de las cadenas de pensamiento generadas por un modelo de 1.5B afinado con RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3-4 GB para pesos más overhead de activaciones y KV cache (estimación basada en 1.5B parámetros; no verificada en el repo).
- En cuantización de 8 bits: ~2 GB; en 4 bits: ~1-1,5 GB.
- GPU recomendadas: cabe con holgura en RTX 3060 12 GB, RTX 4070, RTX 4090; también en A100/H100 para servir en lote.
- Cabe en GPU de consumo (RTX 3060, 4060 Ti 8 GB, 4070, 4090) con cuantización o en fp16.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag oficial), `vLLM`, `llama.cpp` (si se convierte a GGUF), `Ollama` (si se publica versión GGUF).
- Latencia y throughput: no disponibles; para un 1.5B en una RTX 4090 se espera del orden de decenas a cientos de tokens por segundo en fp16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `davidheineman/opd-teacher-R1Distill-CRT-step149` | 1.5B | No disponible | No disponible | Hugging Face (23 descargas) | Checkpoint de investigación, sin evaluación publicada |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1.5B | 32K (según ficha oficial) | MIT (según ficha oficial) | Hugging Face | Modelo base del que deriva; benchmarks publicados por DeepSeek |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.5B | 32K | Apache 2.0 | Hugging Face | Alternativa generalista sin modo razonamiento explícito |

## Limitaciones y advertencias

- La model card no documenta licencia, datos de entrenamiento ni evaluación; el uso comercial es incierto y debe consultarse con el autor antes de emplearlo en producción.
- Es un checkpoint intermedio (step 149) de un experimento de investigación, no un modelo final validado.
- Riesgo elevado de alucinación y de trazas de razonamiento incorrectas, ya que no hay benchmarks publicados que cuantifiquen su precisión.
- El nombre del repositorio (`opd-teacher-R1Distill-CRT-step149`) no coincide con el nombre referenciado en el snippet de la model card (`davidheineman/r1-1.5b-teacher-crt`), lo que puede causar errores al cargarlo.
- Idiomas soportados no documentados; probablemente limitado a inglés y chino por herencia de Qwen2.
- Longitud de contexto no especificada en el repo; asumir la del base model (32K) solo como referencia no garantizada.
- No hay garantía de soporte de tool calling ni de uso en agentes.
- El tamaño del repo (3,6 GB) sugiere pesos en fp32 o múltiples ficheros; verificar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/opd-teacher-R1Distill-CRT-step149
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Perfil del autor: https://huggingface.co/davidheineman
