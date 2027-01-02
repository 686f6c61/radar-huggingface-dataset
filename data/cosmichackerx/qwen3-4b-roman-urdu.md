# cosmichackerx/qwen3-4b-roman-urdu

## Resumen
`cosmichackerx/qwen3-4b-roman-urdu` es un ajuste fino del modelo Qwen3-4B Instruct (2507) orientado a conversación natural en roman urdu (urdu escrito con alfabeto latino) e hinglish, manteniendo capacidades de inglés, código y conversión entre escritura urdu y roman urdu. Lo publica el usuario cosmichackerx en Hugging Face y se distribuye con licencia Apache 2.0.

El entrenamiento se realizó con QLoRA sobre el checkpoint cuantizado en 4 bits de Unsloth del Qwen3-4B-Instruct-2507, usando el dataset propio `cosmichackerx/roman-urdu-instruct-5k` (5.000 ejemplos aproximadamente, filtrados por toxicidad y deduplicados). El resultado se exporta en safetensors fusionados y en un GGUF Q4_K_M listo para Ollama y llama.cpp.

Su relevancia práctica radica en cubrir un nicho poco atendido: asistentes conversacionales para hablantes de urdu romanizado, una variedad muy usada en redes sociales, mensajería y entornos de software en Pakistán y la diáspora. Con 4B parámetros, el despliegue es viable en GPU de consumo y en portátiles mediante cuantización.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4B (según el modelo base Qwen3-4B; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M; pesos safetensors en precisión fusionada (merged_16bit) |
| Idiomas soportados | ur, hi, en (enfocado a roman urdu / hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
Parte de `unsloth/Qwen3-4B-Instruct-2507-bnb-4bit`, un Qwen3-4B Instruct ya cuantizado en 4 bits por Unsloth. Sobre esa base se aplicó QLoRA con rango r=16, lora_alpha=32, lora_dropout=0 y optimizador adamw_8bit, usando Unsloth junto a TRL `SFTTrainer`. El dataset de ajuste es `cosmichackerx/roman-urdu-instruct-5k`, descrito como limpio, deduplicado y filtrado con `Toxic == 0`.

La ejecución de entrenamiento documentada consta de 164 pasos sobre 4.980 filas, con pérdida final de entrenamiento de 1,7375, realizada en GPU gratuita (Kaggle T4x2 / Colab T4). La exportación final fusiona los adaptadores LoRA en el modelo base y genera un GGUF Q4_K_M (`qwen3-4b-roman-urdu-Q4_K_M.gguf`). No se documentan innovaciones técnicas adicionales ni detalles del dataset más allá del filtrado y la deduplicación.

## Capacidades
- Generación de texto conversacional en roman urdu e hinglish con tono cercano y cotidiano.
- Mantenimiento de inglés, código y capacidades generales heredadas de Qwen3-4B Instruct.
- Conversión entre escritura urdu y roman urdu (según los tags y la descripción de la model card).
- Diálogo multi-turno con plantilla de chat tipo `apply_chat_template`.
- Compatibilidad con inferencia vía transformers, llama.cpp, Ollama y text-generation-inference.
- Soporte de system prompts personalizados (la model card muestra un ejemplo de system prompt en roman urdu).
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible. Dado que el base es Qwen3, estas capacidades podrían estar parcialmente presentes, pero no están verificadas ni documentadas para este ajuste.

## Casos de uso
- Atención al cliente en roman urdu: un asistente para e-commerce o servicios en Pakistán puede gestionar conversaciones multi-turno con mensajes escritos en urdu latino, manteniendo inglés como idioma de respaldo. Adecuado por el ajuste específico en roman urdu y el tamaño del modelo.
- Soporte de programación bilingüe: explicar conceptos de Python o JavaScript en roman urdu con ejemplos en inglés. La model card muestra precisamente un ejemplo de integración de la librería y de listas en Python, lo que valida este caso.
- Moderación o resumen de conversaciones informales: analizar mensajes de redes sociales en hinglish y producir resúmenes o etiquetas en inglés o roman urdu. Útil para equipos de análisis de contenido de la diáspora sudasiática.
- Transcripción normalizada: convertir texto en escritura urdu a roman urdu y viceversa para sistemas de TTS o de búsqueda. El tag bilingual ur/hi/en y la orientación del ajuste lo respaldan.
- Educación y tutoría básica: explicaciones de matemáticas, ciencias y lenguaje en roman urdu para estudiantes de secundaria en Pakistán, con 4B parámetros suficiente para respuestas cortas.
- Chatbots ciudadanos en Pakistán: atención de consultas sobre trámites en roman urdu en portales gubernamentales, con despliegue local mediante Ollama para evitar dependencia de APIs en la nube.
- Despliegue en dispositivos modestos: como el GGUF Q4_K_M está incluido, se puede ejecutar en un portátil con GPU de consumo o incluso en CPU para prototipos y demos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el dato de entrenamiento: 164 pasos, pérdida final de 1,7375 sobre 4.980 filas en T4.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión 16 bits: del orden de 8-9 GB (4B parámetros más valores del contexto y KV cache).
- VRAM estimada con GGUF Q4_K_M: aproximadamente 2,5-3,5 GB, según longitud de contexto y overhead de llama.cpp.
- GPU recomendadas: NVIDIA T4, RTX 3060 12 GB, RTX 4060 8 GB o superiores para fp16 con contexto moderado; RTX 4090, A100 y H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU de consumo: sí, especialmente en cuantización Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4070, incluso GPUs de 4-6 GB con contexto reducido).
- Opciones de despliegue: transformers con `device_map="auto"`, llama.cpp, Ollama (`ollama run hf.co/cosmichackerx/qwen3-4b-roman-urdu`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada; las cifras típicas de un 4B en Q4 están en el orden de decenas de tokens por segundo en GPU de consumo, pero no se han documentado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmichackerx/qwen3-4b-roman-urdu | 4B | no disponible | ur, hi, en | Apache 2.0 | HF, GGUF Q4_K_M, Ollama |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la fuente | multilingüe amplio | Apache 2.0 | HF, GGUF |
| cosmichackerx/qwen3-1.7b-codereason | 1,7B | no disponible | no disponible | no disponible en la fuente | HF, dataset codereason-1k |
| cosmichackerx/whisper-large-v3-turbo-rtl | ASR (Whisper large-v3-turbo) | no aplica | árabe, urdu, persa, hebreo, pastún, sindhi | no disponible en la fuente | HF |

Nota: las comparativas con modelos específicos de roman urdu en la misma categoría no están disponibles en la información proporcionada. El modelo más directamente comparable es el Qwen3-4B-Instruct-2507 original, del que hereda arquitectura y licencia; la diferencia es el ajuste en roman urdu con QLoRA sobre 4.980 filas.

## Limitaciones y advertencias
- Superficie de ajuste pequeño (4.980 filas y 164 pasos): el modelo puede generalizar mal fuera de los dominios presentes en el dataset y presentar regresiones en inglés, código o urdu formal frente al Qwen3-4B original.
- No se han publicado benchmarks: la calidad del ajuste en roman urdu no está cuantificada de forma independiente.
- Dataset filtrado por toxicidad, pero no se documentan evaluaciones de sesgos ni de seguridad del modelo final.
- Riesgo de alucinación típico de modelos de 4B, especialmente en preguntas factuales o matemáticas complejas; no se documenta ningún modo de razonamiento o auto-verificación.
- Contexto: la model card no especifica la longitud de ventana, por lo que no se debe asumir el contexto original de Qwen3 sin verificación.
- Idioma objetivo es específicamente roman urdu / hinglish de Pakistán; la variante india de hinglish puede no estar bien cubierta.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad sobre el cumplimiento de la licencia y la evaluación de riesgos recae en el usuario; no se documentan cláusulas de uso acceptable.
- El modelo hereda las limitaciones de Qwen3-4B-Instruct-2507 base, que no están recopiladas en esta card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cosmichackerx/qwen3-4b-roman-urdu
- Dataset de ajuste: https://huggingface.co/datasets/cosmichackerx/roman-urdu-instruct-5k
- Modelo base (Unsloth 4 bits): https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-bnb-4bit
- Whisper RTL ASR del mismo autor: https://huggingface.co/cosmichackerx/whisper-large-v3-turbo-rtl
- Llama 3.2 3B Roastmaster: https://huggingface.co/cosmichackerx/llama3.2-3b-roastmaster
- Dataset Roastmaster: https://huggingface.co/datasets/cosmichackerx/roastmaster-1k
- Qwen3 1.7B CodeReason: https://huggingface.co/cosmichackerx/qwen3-1.7b-codereason
- Dataset CodeReason: https://huggingface.co/datasets/cosmichackerx/codereason-1k
- Nova Novel Writer v1: https://huggingface.co/cosmichackerx/nova-novel-writer-v1
- Space WebGPU del autor: https://huggingface.co/spaces/cosmichackerx/chatforge-webgpu
