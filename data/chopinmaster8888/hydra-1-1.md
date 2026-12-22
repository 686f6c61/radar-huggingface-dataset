# ChopinMaster8888/Hydra-1.1

## Resumen
Hydra-1.1 es un modelo de lenguaje causal de 361,8 millones de parámetros desarrollado por ChopinMaster8888, construido sobre el checkpoint base SmolLM2-360M de HuggingFaceTB. Está especializado en dos tareas concretas: razonamiento matemático paso a paso mediante cadena de pensamiento (CoT) y respuesta a preguntas de ciencia de opción múltiple en formato zero-shot. Su relevancia radica en que, con una huella muy reducida, el autor declara que supera a modelos de 2x a 3x su tamaño en estas tareas, lo que lo hace adecuado para despliegues en CPU, edge o móvil.

La arquitectura es la de un transformer causal estándar heredada de SmolLM2-360M, con pesos en formato safetensors y licencia Apache 2.0. El modelo se distribuye bajo la librería transformers y es compatible con text-generation-inference y endpoints. Su entrenamiento combina alineación CoT de etapa 1 sobre OpenThoughts-114k con ajuste fino por muestreo de rechazo (RFT) sobre trazas verificadas de GSM8K y alineación específica para opción múltiple en ARC-Challenge, ARC-Easy y SciQ.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), basada en SmolLM2-360M |
| Parámetros totales | 361.824.960 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (límite declarado por el autor) |
| Tipos de cuantización | no disponible (el autor sugiere 4-bit/8-bit GGUF o AWQ como opción posterior) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB) |

## Arquitectura y entrenamiento
Hydra-1.1 parte de SmolLM2-360M, un transformer causal decoder-only de 361,8 M de parámetros. Sobre esa base, el autor aplica dos fases de alineación: primero una alineación de cadena de pensamiento (CoT) de etapa 1 usando el dataset OpenThoughts-114k, y después un ajuste fino por muestreo de rechazo (Rejection Sampling Fine-Tuning, RFT) sobre trazas matemáticas verificadas de GSM8K. Adicionalmente, se incorpora alineación específica para razonamiento científico de opción múltiple con los datasets ARC-Challenge, ARC-Easy y SciQ, formateados como preguntas con opciones A/B/C/D y respuesta directa.

El modelo emplea el formato ChatML con etiquetas `<|im_start|>` y `<|im_end|>`, y delimitadores estructurados de razonamiento (`<|begin_of_thought|>`, `<|end_of_thought|>`, `<|begin_of_solution|>`, `<|end_of_solution|>`) con la respuesta final envuelta en `\boxed{}`. No se han publicado detalles sobre el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO durante el proceso. El autor sugiere que el modelo puede post-entrenarse posteriormente con DPO, GRPO/RLVR o cuantizarse a 4/8 bits.

## Capacidades
- Generación de texto en inglés con formato ChatML.
- Razonamiento matemático paso a paso (aritmética y álgebra básica) con CoT estructurado y respuesta final en `\boxed{}`.
- Respuesta a preguntas de ciencia y sentido común de opción múltiple en formato zero-shot (ARC-Challenge, ARC-Easy, SciQ).
- Soporte de razonamiento multi-paso mediante etiquetas de pensamiento y solución.
- No se declara soporte de tool calling, function calling, visión, audio ni capacidades de agente.
- Capacidad multilingüe limitada al inglés.
- Compatible con text-generation-inference y endpoints de Hugging Face.

## Casos de uso
- Resolución de problemas aritméticos y algebraicos en entornos educativos: el modelo genera trazas de razonamiento paso a paso y una respuesta final extraíble de `\boxed{}`, útil para tutores automáticos de matemáticas básicas con verificación programática.
- Evaluación de opción múltiple en ciencias: el formato `Question: ... \nA. ... \nAnswer:` permite puntuar directamente preguntas de ciencia y sentido común en pipelines de evaluación académica o cuestionarios automatizados.
- Despliegue en edge y dispositivos con recursos limitados: con 361,8 M de parámetros y pesos safetensors de 1,4 GB, cabe en CPU, móvil o Raspberry Pi, y puede cuantizarse a 4/8 bits para reducir aún más la huella.
- Generación de explicaciones didácticas en aplicaciones de aprendizaje: el formato de dos secciones (pensamiento y solución) produce explicaciones estructuradas y legibles para el usuario final.
- Prototipado rápido de asistentes de razonamiento en investigación: al ser compatible con transformers y text-generation-inference, se integra en pipelines de experimentación con poco código.
- Base para post-entrenamiento con DPO o GRPO/RLVR: el autor lo plantea como punto de partida para experimentos de alineación en tareas verificables de matemáticas y código.
- Test-time compute con votación por mayoría (maj@8): recomendado por el autor para mejorar la fiabilidad de las respuestas matemáticas extrayendo la respuesta final programáticamente.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados):

| Benchmark | Configuración | Métrica | Valor |
|---|---|---|---|
| AI2 ARC (Challenge) | test, 0-shot | acc_norm | 45,0 |
| AI2 ARC (Easy) | test, 0-shot | acc_norm | 68,0 |
| MATH-500 | test, 0-shot | pass@1 | 5,0 |
| IFEval | train, 0-shot | prompt_level_strict | 24,0 |

El autor declara que el modelo supera a modelos de 2x a 3x su tamaño, aunque no se proporcionan resultados comparativos detallados en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 (361,8 M de parámetros), alrededor de 0,4 GB en 8 bits y 0,2 GB en 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU y en dispositivos edge.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM; también en CPU.
- Opciones de despliegue: transformers, text-generation-inference, endpoints de Hugging Face; el autor menciona GGUF y AWQ como opciones de cuantización para inferencia local.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hydra-1.1 | 361,8 M | 2.048 | Apache 2.0 | Hugging Face | Especializado en CoT matemático y opción múltiple científica |
| SmolLM2-360M | 360 M | no disponible en la información | Apache 2.0 | Hugging Face | Modelo base sobre el que se construye Hydra-1.1 |
| Qwen2.5-0.5B | ~500 M | no disponible en la información | Apache 2.0 | Hugging Face | Alternativa generalista de tamaño similar |

Los datos comparativos de rendimiento entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Capacidad limitada por el tamaño: con 361,8 M de parámetros puede cometer errores aritméticos en cálculos de varios dígitos y tiene dificultades con geometría o cálculo avanzados.
- Sensibilidad al formato del prompt: requiere ChatML con etiquetas de pensamiento para matemáticas y el formato `Question: ... \nAnswer:` para opción múltiple; otros formatos pueden degradar el rendimiento.
- Ventana de contexto limitada a 2.048 tokens; no apto para contextos largos.
- Solo inglés; no se declara soporte multilingüe.
- Riesgo de alucinación en conocimiento factual abierto, fuera del alcance de un modelo de 360 M.
- Sesgos heredados de SmolLM2-360M y de los datasets de entrenamiento (OpenThoughts-114k, GSM8K, AI2 ARC, SciQ).
- No apto para decisiones de alto riesgo en medicina, derecho, finanzas o seguridad.
- Los benchmarks son autodeclarados por el autor y no están verificados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ChopinMaster8888/Hydra-1.1
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset AI2 ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset SciQ: https://huggingface.co/datasets/allenai/sciq
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
