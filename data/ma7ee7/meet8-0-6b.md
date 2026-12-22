# Ma7ee7/Meet8-0.6B

## Resumen

Meet8-0.6B es un modelo de lenguaje de 596 millones de parámetros desarrollado por Ma7ee7 como un experimento de post-entrenamiento de parámetros completos (full-parameter) sobre Qwen/Qwen3-0.6B-Base. El modelo se presenta como una variante conversacional con soporte para un modo de razonamiento opcional activado mediante el prefijo `/think`, que el modelo resuelve con etiquetas think internas y una respuesta final fuera de ellas.

El entrenamiento combina supervisión fina (SFT) sobre instrucciones, identidad, chat escrito por humanos y datos generados, seguida de RL con GRPO (Group Relative Policy Optimization) durante aproximadamente 3.500 pasos de optimizador sobre tareas de matemáticas, ciencia y lógica. El modelo está pensado como una pieza experimental para explorar cómo un modelo de 0,6B puede aprender a alternar entre respuesta directa y razonamiento explícito, no como un modelo de producción.

Su relevancia radica en que documenta de forma transparente los resultados de un pipeline completo de post-entrenamiento (SFT + GRPO) sobre una base pequeña de la familia Qwen3, con diagnósticos propios que muestran mejoras claras en tareas aritméticas y GSM8K en modo think, pero también limitaciones severas en otras tareas y en generación creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card advierte de que el dataset no_robots es CC BY-NC 4.0 y pide consultar licencias upstream) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,2 GB |
| Modelo base | Qwen/Qwen3-0.6B-Base |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

Meet8-0.6B parte de la arquitectura de Qwen3-0.6B-Base, un transformer decoder-only denso de 596 millones de parámetros. El autor no introduce cambios arquitectónicos propios: el trabajo se centra en el post-entrenamiento de parámetros completos.

El pipeline de entrenamiento tiene dos fases principales. Primero, un SFT sobre una mezcla de datos que incluye instrucciones (Ma7ee7/Instruct-Data-7M-Tokens), identidad (mrfakename/identity), chat escrito por humanos (HuggingFaceH4/no_robots), cadenas de pensamiento (kaist-ai/CoT-Collection), razonamiento corto (Ba2han/Short_Thinking-1.7k) y ejemplos generados de instrucciones FineWeb y escritura creativa. Se incluye un calentamiento emparejado de respuesta directa y modo `/think` con ejemplos de razonamiento breve. Segundo, un GRPO de parámetros completos sobre tareas de matemáticas (openai/gsm8k), ciencia (allenai/ai2_arc) y lógica, con aproximadamente 3.500 pasos de optimizador de RL.

La innovación destacable no es arquitectónica sino de comportamiento: el modelo aprende a alternar entre respuesta directa y razonamiento explícito según el prefijo `/think` del mensaje del usuario, con el comportamiento controlado mediante un system prompt específico que el autor recomienda usar.

## Capacidades

- Generación de texto conversacional en modo directo y en modo razonamiento (`/think`).
- Razonamiento explícito mediante etiquetas think internas cuando el mensaje comienza con `/think`.
- Resolución de problemas aritméticos, de matemáticas de primaria (GSM8K) y de ciencia elemental (ARC-Easy).
- Razonamiento lógico procedural y sobre reglas (RuleTaker, Knights and knaves), con rendimiento limitado.
- Identidad controlada mediante system prompt (el modelo se identifica como Meet8-0.6B, desarrollado por Ma7ee7).
- Soporte de plantilla de chat del tokenizer guardado.
- Capacidad multilingüe: no disponible (no se documentan idiomas soportados).
- Tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentación académica con post-entrenamiento: el modelo sirve como caso de estudio reproducible de un pipeline SFT + GRPO sobre una base de 0,6B, útil para investigadores que quieran analizar cómo el RL afecta el razonamiento en modelos pequeños.
- Evaluación de modos de razonamiento: permite comparar en un mismo modelo la respuesta directa frente al modo `/think` en tareas de aritmética y ciencia, gracias a su prefijo explícito y a los diagnósticos publicados.
- Prototipado de asistentes conversacionales ligeros: con 596M de parámetros y pesos safetensors de 1,2 GB, puede desplegarse en entornos con recursos limitados para probar flujos de chat con identidad configurable por system prompt.
- Generación de respuestas cortas de matemáticas y ciencia elemental: en modo `/think` alcanza un 84,38% en aritmética y un 84,38% en ARC-Easy en los diagnósticos del autor, lo que lo hace adecuado para demos de resolución de problemas sencillos.
- Investigación sobre compliance de system prompts: el autor documenta que la identidad y el comportamiento `/think` dependen fuertemente del system prompt, por lo que el modelo es útil para estudiar robustez de instrucciones en modelos pequeños.
- Base para fine-tuning posterior: al estar construido sobre Qwen3-0.6B-Base y publicarse en safetensors con transformers, puede servir como punto de partida para experimentos de SFT específicos de dominio en entornos con una sola GPU consumer.
- Análisis de fallos de razonamiento: sus limitaciones documentadas (explicaciones plausibles pero incorrectas, bucles de repetición en escritura creativa) lo convierten en un banco de pruebas para estudiar alucinación y degeneración en modelos pequeños.

## Benchmarks y rendimiento

El autor publica diagnósticos propios en conjuntos retenidos pequeños (32 preguntas por tarea y modo, evaluación greedy), que no son puntuaciones estándar de splits completos:

| Tarea | Precision directa | Precision think |
|---|---:|---:|
| GSM8K | 12,50% | 37,50% |
| ARC-Easy | 81,25% | 84,38% |
| Aritmetica | 56,25% | 84,38% |
| Logica procedural | 56,25% | 50,00% |
| RuleTaker | 53,13% | 46,88% |
| Knights and knaves | 28,13% | 15,63% |
| Countdown | 3,13% | 0,00% |

El autor advierte de que las particiones direct y think pueden contener preguntas distintas y de que no dispone de una comparación estandarizada exitosa entre la base y Meet8. No se han publicado resultados de benchmarks estándar completos (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, alrededor de 2-3 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,6-1 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,3-0,5 GB de pesos (requiere generar la cuantización, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más, e incluso en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag del Hub), endpoints compatibles; llama.cpp/Ollama/vLLM requerirían conversión o configuración adicional no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meet8-0.6B | 596M | No disponible | Diagnósticos propios (GSM8K think 37,50%, ARC-Easy 84,38%) | No disponible | Hugging Face (112 descargas) |
| Qwen/Qwen3-0.6B-Base | 596M | No disponible en esta ficha | Base del modelo; sin comparación estandarizada publicada por el autor | No disponible en esta ficha | Hugging Face |
| Qwen3-0.6B (instruct) | 596M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparación con alternativas de la misma categoría (modelos densos de ~0,6B) no está documentada en la información proporcionada; el propio autor indica que no dispone de una comparación estandarizada entre la base y Meet8.

## Limitaciones y advertencias

- La escritura creativa puede entrar en bucles severos de repetición.
- Las explicaciones de razonamiento pueden ser incorrectas aunque parezcan plausibles.
- La identidad y el comportamiento `/think` dependen fuertemente del system prompt; sin el system prompt recomendado, el cumplimiento se degrada.
- No se ha establecido una mejora global sobre el modelo base.
- Los diagnósticos publicados son conjuntos pequeños (32 preguntas por tarea y modo) y no equivalen a benchmarks estándar; las particiones direct y think pueden contener preguntas distintas.
- El entrenamiento incluyó HuggingFaceH4/no_robots, distribuido bajo CC BY-NC 4.0, lo que puede restringir el uso comercial; la licencia del modelo no está declarada y el autor pide consultar las licencias upstream.
- No se proporciona una auditoría completa de procedencia ni de solapamiento de los datos de entrenamiento.
- El modelo está etiquetado como experimental; no se recomienda su uso en producción sin evaluación adicional.
- No se documentan idiomas soportados ni longitud de contexto.
- Riesgo de alucinación: el autor advierte explícitamente de explicaciones plausibles pero incorrectas en el modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ma7ee7/Meet8-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de instrucciones: https://huggingface.co/datasets/Ma7ee7/Instruct-Data-7M-Tokens
- Dataset de identidad: https://huggingface.co/datasets/mrfakename/identity
- Dataset no_robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset CoT-Collection: https://huggingface.co/datasets/kaist-ai/CoT-Collection
- Dataset Short_Thinking-1.7k: https://huggingface.co/datasets/Ba2han/Short_Thinking-1.7k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset AI2 ARC: https://huggingface.co/datasets/allenai/ai2_arc
