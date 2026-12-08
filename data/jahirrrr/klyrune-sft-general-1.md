# Jahirrrr/Klyrune-SFT-General-1

## Resumen

Klyrune-SFT-General-1 (también presentado como Klyrune-2B-General) es un ajuste fino supervisado de 2.516.756.480 parámetros construido sobre el checkpoint intermedio `openbmb/MiniCPM5-2B-Midtrain`, no sobre el MiniCPM5-2B publicado. Lo desarrolla el usuario Jahirrrr y se distribuye en Hugging Face bajo la librería transformers con pesos en safetensors. El objetivo declarado es explorar hasta dónde puede llegar un modelo compacto en matemáticas, código, ciencia, razonamiento y preguntas cotidianas, sirviendo además como base para futuras especializaciones de la familia Klyrune.

El modelo se presenta con un perfil claramente orientado a razonamiento y generación de código: declara resultados de 79,60% en MATH-500 y 69,50% en HumanEval pass@1, con un rendimiento mucho más discreto en seguimiento de instrucciones (26,3% estricto / 31,3% laxo en IFBench) y en razonamiento general (28,00% en BrainBench). Es relevante ahora porque ejemplifica la tendencia de ajustes comunitarios de bajo coste sobre checkpoints intermedios de modelos pequeños, y porque publica sus resultados con un nivel de detalle metodológico poco habitual en este segmento, incluyendo recuentos de preguntas, configuraciones de decodificación y advertencias sobre comparaciones no controladas.

La información disponible no incluye detalles sobre la composición del dataset de ajuste fino, el número de tokens de entrenamiento, la licencia ni los idiomas soportados más allá de la etiqueta `en` en los metadatos. El repositorio ocupa 5,0 GB y acumula 47 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de MiniCPM5-2B-Midtrain); detalles internos no disponibles |
| Parámetros totales | 2.516.756.480 (≈2,52B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; al ser safetensors es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | Inglés (etiqueta `en` en metadatos); lista oficial no disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM5-2B-Midtrain |
| Librería | transformers |
| Tamaño del repositorio | 5,0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MiniCPM5-2B-Midtrain, un transformer decoder-only de aproximadamente 2,52B de parámetros. La model card no documenta la configuración interna (número de capas, dimensiones ocultas, mecanismo de atención, uso de atención lineal o híbrida, tokenizador). Tampoco se especifica si el checkpoint intermedio incorpora innovaciones como decodificación especulativa o modos de razonamiento explícito.

El ajuste realizado por el autor es un SFT (supervised fine-tuning) sobre ese checkpoint intermedio, no sobre el modelo final publicado por OpenBMB. La model card insiste en esta distinción al comparar con MiniCPM5-2B, señalando que son checkpoints diferentes y que la comparación directa no aísla el efecto del entrenamiento de Klyrune. No se aportan datos sobre volumen de tokens de SFT, composición del dataset, uso de RLHF/DPO, ni hiperparámetros de entrenamiento. Las evaluaciones se realizaron con EvalScope 1.14.1 en modo determinista (`do_sample=False`), con límites de 1.519 tokens de salida en HumanEval y 904 en IFBench.

## Capacidades

- Generación de texto conversacional en inglés, orientada a preguntas generales y de dominio científico.
- Razonamiento matemático: resolución de problemas tipo competición (MATH-500, AIME) con resultados declarados de 79,60% y 30,77% respectivamente.
- Generación de código Python: 69,50% pass@1 en HumanEval sobre 164 tareas.
- Razonamiento científico: evaluación por rúbrica en SciReason-Bench con 57,33% de puntuación normalizada media.
- Razonamiento biológico sin recuperación: 42,00% en LitQA v0 (21/50 preguntas).
- Razonamiento agrícola: 37,18% de micro-F1 en AgReason.
- Seguimiento de instrucciones con formato y restricciones: capacidad limitada, 26,3% estricto en IFBench.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no documentadas.
- Modo thinking explícito: no documentado.

## Casos de uso

- Tutoría de matemáticas de nivel secundaria y bachillerato: el modelo obtiene 79,60% en MATH-500, por lo que puede resolver y explicar problemas de álgebra, cálculo y geometría con un grado de acierto razonable para un modelo de 2,5B, siempre con verificación humana en problemas de competición.
- Asistente de programación en Python para entornos con recursos limitados: con 69,50% pass@1 en HumanEval y 2,52B de parámetros, es viable ejecutarlo en una GPU de consumo para autocompletado, generación de funciones y explicación de código, integrándolo en editores o pipelines de revisión.
- Generación de ejercicios y soluciones para plataformas educativas: puede producir problemas de matemáticas y ciencias con solución paso a paso, útil para poblar bancos de ejercicios con revisión posterior por parte de docentes.
- Preprocesamiento y anotación científica asistida: su rendimiento en SciReason-Bench (57,33%) y LitQA v0 (42,00%) lo hace apto para tareas de extracción de hechos y comprobación numérica en dominios como biología, con supervisión obligatoria en síntesis complejas.
- Chatbot de dominio acotado en inglés: para atención al cliente o FAQ técnicas donde las respuestas sean cortas y verificables, evitando escenarios que exijan cumplir muchas restricciones de formato simultáneas, dado su bajo IFBench.
- Base para ajustes especializados: al ser un SFT sobre un checkpoint intermedio, sirve como punto de partida para fine-tuning adicional en dominios concretos (legal, médico, financiero) con datasets propios, aprovechando su tamaño manejable y su formato safetensors estándar.
- Experimentación académica en razonamiento de modelos pequeños: útil para estudiar la brecha entre capacidad matemática y seguimiento de instrucciones en modelos de menos de 3B, replicando las evaluaciones publicadas con EvalScope.

## Benchmarks y rendimiento

Resultados declarados por el autor. Las comparaciones con otros modelos son referencias no controladas (prompts, decodificación y jueces pueden diferir).

| Área | Benchmark | Klyrune-2B-General | Notas |
|---|---|---:|---|
| Matemáticas | MATH-500 | 79,60% | 398/500 preguntas |
| Matemáticas | AIME 2026 | 30,77% | 8/26 preguntas, puntuación interna |
| Código | HumanEval | 69,50% | 164 tareas Python, EvalScope pass@1 |
| Seguimiento de instrucciones | IFBench (estricto) | 26,3% | 300 prompts, EvalScope 1.14.1 |
| Seguimiento de instrucciones | IFBench (laxo) | 31,3% | 300 prompts |
| Seguimiento de instrucciones | IFBench (estricto, nivel instrucción) | 29,1% | 344 comprobaciones |
| Seguimiento de instrucciones | IFBench (laxo, nivel instrucción) | 34,0% | 344 comprobaciones |
| Razonamiento general | BrainBench | 28,00% | 100 preguntas |
| Biología | LitQA v0 | 42,00% | 21/50, sin recuperación |
| Razonamiento científico | SciReason-Bench | 57,33% | Media normalizada por rúbrica, 100 preguntas |
| Razonamiento agrícola | AgReason | 37,18% | Micro-F1, 100 preguntas |

Comparativas de referencia incluidas en la model card:

| Modelo | Parámetros | MATH-500 | HumanEval pass@1 |
|---|---:|---:|---:|
| MiniCPM5-2B (publicado) | 2,52B | 94,6% | — |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 83,9% | — |
| Klyrune-2B-General | 2,52B | 79,6% | 69,5% |
| GPT-4o (baseline reportado) | No divulgado | 74,6% | — |
| Qwen2.5-3B-Instruct | 3B | — | 74,4% |
| Phi-3.5 Mini Instruct | 3,8B | — | 72,6% |
| Gemma 2 2B IT | 2B | — | 68,9% |
| Qwen2.5-1.5B-Instruct | 1,5B | — | 61,6% |

Desglose de SciReason-Bench por habilidad (juez: Gemini 3.8 Flash High):

| Habilidad | Klyrune-2B | Phi-3 Mini | Mistral 7B | Llama 3.2 3B |
|---|---:|---:|---:|---:|
| Conocimiento factual | 75,0% | 78,3% | 70,0% | 66,7% |
| Comprensión conceptual | 60,0% | 70,0% | 65,0% | 58,3% |
| Razonamiento numérico | 65,0% | 36,7% | 36,7% | 45,0% |
| Síntesis interdisciplinar | No disponible en el extracto | — | — | — |

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 5,0 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica entre 6 y 8 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 2,7-3,0 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 1,5-1,8 GB de pesos; cabe holgadamente en GPUs de consumo de 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para inferencia local; A100/H100 solo necesarias para servir muchas peticiones concurrentes o fine-tuning.
- Cabe en GPU de consumo: sí, en todas las RTX con 8 GB o más en cuantización 4/8 bits, y en 6 GB con cuantización agresiva.
- Opciones de despliegue: transformers (nativo), llama.cpp y Ollama tras conversión a GGUF, vLLM y TGI para serving con throughput, así como EvalScope para reproducir las evaluaciones publicadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | HumanEval | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Klyrune-2B-General | 2,52B | No disponible | 79,6% | 69,5% | No disponible | Hugging Face (Jahirrrr) |
| MiniCPM5-2B (publicado) | 2,52B | No disponible | 94,6% | No disponible | Consultar OpenBMB | Hugging Face (OpenBMB) |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (según documentación pública de Qwen) | No disponible | 74,4% | Apache 2.0 (según Qwen) | Hugging Face (Qwen) |
| Gemma 2 2B IT | 2B | 8.192 tokens (según documentación pública de Gemma) | No disponible | 68,9% | Gemma Terms of Use | Hugging Face (Google) |
| Phi-3.5 Mini Instruct | 3,8B | 128.000 tokens (según documentación pública de Microsoft) | No disponible | 72,6% | MIT (según Microsoft) | Hugging Face (Microsoft) |

Los datos de contexto y licencia de los modelos comparables provienen de su documentación pública y no de la model card de Klyrune; conviene verificarlos antes de tomar decisiones de producción. Klyrune queda por debajo de MiniCPM5-2B publicado en MATH-500 (aunque parten de checkpoints distintos), ligeramente por debajo de Qwen2.5-3B-Instruct y Phi-3.5 Mini en HumanEval, y por encima de Gemma 2 2B IT en esa misma prueba.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el repositorio antes de desplegarlo en producción.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Seguimiento de instrucciones débil: 26,3% estricto en IFBench indica que fallará con frecuencia en tareas que exijan cumplir múltiples restricciones de formato, longitud o estructura simultáneas.
- Razonamiento general limitado: 28,00% en BrainBench, muy por debajo de lo esperable en modelos mayores; no es adecuado como asistente generalista sin supervisión.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de calibración; en tareas científicas y biológicas (42,00% en LitQA v0) el margen de error es alto.
- Comparaciones no controladas: el propio autor advierte que las tablas comparativas no constituyen un leaderboard; prompts, decodificación y jueces difieren entre modelos.
- Jueces distintos en SciReason-Bench: Klyrune se evaluó con Gemini 3.8 Flash High y las referencias con Gemini 3.1 Flash Lite Preview, lo que introduce sesgo de comparación.
- Checkpoint base intermedio: parte de MiniCPM5-2B-Midtrain, no del modelo final, por lo que no hereda necesariamente las garantías ni el comportamiento del MiniCPM5-2B publicado.
- Contexto desconocido: sin longitud de contexto documentada no se pueden planificar aplicaciones de documentos largos ni conversaciones multi-turno extensas.
- Metadatos de evaluación incompletos: AIME 2026 se midió sobre 26 de 30 preguntas con puntuación interna, no bajo protocolo estandarizado de respuesta final.
- Modelo de nicho con tracción mínima: 47 descargas y 1 like; no hay evidencia de uso en producción ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jahirrrr/Klyrune-SFT-General-1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-Midtrain
- Referencia arXiv citada en los tags (arxiv:2505.19259): https://arxiv.org/abs/2505.19259
- EvalScope (framework de evaluación usado): https://github.com/modelscope/evalscope
- Repositorio de MiniCPM (OpenBMB): https://github.com/OpenBMB/MiniCPM
- No se han encontrado en la información proporcionada blogs, demos ni repositorios adicionales específicos del modelo.
