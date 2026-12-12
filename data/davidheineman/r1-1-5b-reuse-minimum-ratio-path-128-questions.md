# davidheineman/r1-1.5b-reuse-minimum-ratio-path-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Minimum ratio path — 128 questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo independiente, sino de un ajuste fino paramétricamente eficiente (PEFT) pensado como "teacher" final dentro de un experimento de ciencia de datos de RL (science-of-rl-data). El adaptador se entrenó durante 4.096 respuestas sobre un conjunto de 128 preguntas, lo que sugiere un estudio sobre reutilización de datos en el entrenamiento por refuerzo.

El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es un transformer decoder-only de 1.500 millones de parámetros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1, con capacidades de razonamiento y generación de cadenas de pensamiento mediante etiquetas think. El adaptador hereda esas capacidades y las especializa hacia el subconjunto de preguntas empleado en el experimento.

La relevancia de esta ficha es limitada desde el punto de vista de producción: se trata de un artefacto de investigación con cero descargas y cero likes, sin licencia declarada ni idiomas especificados, y con una model card mínima. Resulta útil, eso sí, para quienes investigan metodologías de reutilización de datos en RL y quieran reproducir o comparar variantes del mismo estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 destilado con datos de razonamiento de DeepSeek-R1. Sobre esa base se aplica un ajuste LoRA (PEFT) que modifica un subconjunto reducido de pesos, manteniendo congelado el resto del modelo. El repositorio ocupa aproximadamente 0,1 GB, coherente con un adaptador de bajo rango.

El entrenamiento se describe como "One final LoRA teacher for Minimum ratio path, trained for 4,096 responses with a 128-question pool". Es decir, se entrenaron 4.096 respuestas sobre un pool de 128 preguntas, dentro de una metodología de "reuse" (reutilización de datos) y "minimum ratio path". No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), composición del dataset, ni si hubo RLHF, DPO u otro esquema de optimización más allá de la etiqueta reinforcement-learning. No hay información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento multi-paso con cadenas de pensamiento mediante etiquetas think, propias del linaje R1.
- Resolución de problemas matemáticos y de lógica, capacidad atribuible al modelo base destilado.
- Generación de código, también heredada del modelo base.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada; el modelo base Qwen2.5 lo soporta, pero no se verifica en este adaptador.
- Capacidades de agente y multi-step reasoning: potenciales por el linaje R1, no documentadas específicamente para este adaptador.
- Capacidades multilingües: no disponibles; no se declaran idiomas en la model card.
- Modo "thinking" explícito mediante etiquetas think, heredado del modelo base.

## Casos de uso

- Investigación en ciencia de datos de RL: el adaptador sirve como "teacher" en experimentos de reutilización de datos, permitiendo comparar distintas rutas de ratio mínimo frente a otras configuraciones del mismo estudio.
- Reproducción de experimentos: al estar publicado como LoRA sobre un base público, un investigador puede cargarlo con PEFT y reproducir las condiciones de entrenamiento (4.096 respuestas, 128 preguntas) para validar resultados.
- Estudio de sobreajuste y memorización: con solo 128 preguntas y 4.096 respuestas, el adaptador es un caso útil para analizar cómo la reutilización de datos afecta a la memorización frente a la generalización.
- Generación de cadenas de razonamiento en dominios acotados: si las 128 preguntas pertenecen a un dominio concreto (no especificado), el adaptador podría emplearse para generar trazas de razonamiento en ese dominio.
- Destilación y generación de datos sintéticos: como teacher, puede generar respuestas de referencia para entrenar modelos más pequeños o para ampliar datasets de razonamiento.
- Evaluación comparativa de adaptadores: útil para medir el impacto de distintas estrategias de reutilización de datos sobre el rendimiento en el pool de preguntas de referencia.
- Prototipado en entornos con recursos limitados: al ser un LoRA de 0,1 GB sobre un base de 1,5B, puede cargarse en GPUs de consumo para pruebas rápidas, siempre que se acepte la falta de garantías de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB. Estas cifras son estimaciones para el base, no datos publicados para este adaptador.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque las de gama alta están sobredimensionadas para 1,5B.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más en fp16, y en tarjetas con 4 GB si se cuantiza.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), y previsiblemente vLLM, llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; no se documenta compatibilidad explícita con TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-minimum-ratio-path-128-questions) | 1,5B (base) + LoRA | No disponible | No disponible | Hugging Face, 0 descargas | Artefacto de investigación |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 (según base Qwen2.5) | MIT (según el modelo base) | Hugging Face, ampliamente usado | Modelo base sin adaptador |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Alternativa generalista sin destilación R1 |
| DeepSeek-R1-Distill-Llama-8B | 8B | 128.000 (según Llama 3.1) | Licencia Llama | Hugging Face | Mayor tamaño y capacidades, más exigente en hardware |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia, lo que impide garantizar el uso comercial y obliga a contactar con el autor o asumir el riesgo legal.
- Idiomas no declarados: se desconoce si el adaptador conserva el multilingüismo del base o lo ha degradado hacia el idioma del pool de entrenamiento.
- Riesgo de sobreajuste: entrenado con 4.096 respuestas sobre solo 128 preguntas, es probable que memorice el pool y generalice mal fuera de él.
- Artefacto de investigación: cero descargas y cero likes indican que no ha sido validado por la comunidad; no debe usarse en producción sin evaluación propia.
- Sesgos: no documentados, pero heredados del modelo base y del dataset de destilación de DeepSeek-R1, con los sesgos propios de esos datos.
- Riesgo de alucinación: presente como en cualquier LLM de 1,5B, y potencialmente acentuado por el ajuste sobre un conjunto reducido.
- Contexto: la longitud de contexto efectiva del adaptador no está documentada; el LoRA podría no preservar el contexto largo del base.
- Etiquetas think: el modelo puede emitir etiquetas think en sus respuestas, lo que requiere post-procesado si se integra en pipelines que no las esperan.
- Sin garantías de tool calling ni de comportamiento agéntico: no documentado para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio PEFT: https://github.com/huggingface/peft
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
