# Fazal098/qwen2.5-7b-medmcqa-qlora

## Resumen

Fazal098/qwen2.5-7b-medmcqa-qlora es un ajuste fino mediante QLoRA del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario Fazal098 y publicado en Hugging Face. El adaptador se entrena sobre 7.599 preguntas de opción múltiple con explicaciones breves del conjunto de datos MedMCQA (openlifescienceai/medmcqa), un corpus de preguntas de exámenes de admisión médica en India. El objetivo es mejorar el rendimiento del modelo base en tareas de respuesta a preguntas médicas de tipo test.

El modelo no es un modelo completo, sino un adaptador LoRA (formato PEFT) que debe combinarse con los pesos del Qwen2.5-7B-Instruct original. La relevancia radica en que demuestra que un ajuste fino ligero, realizado en una única GPU T4 de Kaggle en 91 minutos, mejora la precisión en MedMCQA del 56,60% al 62,60% sobre 500 preguntas de validación reservadas, un incremento de 6 puntos porcentuales estadísticamente significativo (McNemar p = 0,0016).

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con aproximadamente 7.600 millones de parámetros y una ventana de contexto de 32.768 tokens (según las especificaciones del modelo base). El adaptador ocupa 0,2 GB, lo que lo hace fácil de distribuir y aplicar sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | ~7.600 millones (modelo base Qwen2.5-7B-Instruct); adaptador LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Entrenado con 4-bit NF4 + doble cuantizacion; el adaptador se puede aplicar sobre el base en fp16/bf16 o cuantizado |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención causal estándar. El ajuste fino utiliza QLoRA: cuantización 4-bit NF4 con doble cuantización y cómputo en fp16 sobre una GPU T4. Los adaptadores LoRA tienen rango r=16, alpha=32 y dropout de 0,05, aplicados a todas las proyecciones de atención y MLP. El entrenamiento se realizó durante 1 época con tasa de aprendizaje 2e-4, scheduler coseno, batch efectivo de 16 y longitud máxima de 320 tokens. La pérdida se calcula únicamente sobre los tokens de respuesta (prompt enmascarado), lo que concentra el aprendizaje en la generación de la letra de la opción correcta y la explicación.

El conjunto de entrenamiento consta de 7.599 preguntas de opción múltiple con explicaciones breves extraídas de MedMCQA. No se menciona el uso de RLHF ni DPO; se trata de un ajuste supervisado (SFT) clásico. La innovación técnica principal es la eficiencia del proceso: un ajuste en una GPU de consumo (T4, 16 GB) en 91 minutos que produce una mejora medible y estadísticamente significativa en el dominio médico.

## Capacidades

- Generación de texto y razonamiento en dominios médicos y de ciencias de la salud.
- Respuesta a preguntas de opción múltiple (formato A/B/C/D) con explicación breve posterior.
- Explicaciones de razonamiento médico imitando el estilo de las soluciones de MedMCQA.
- Capacidades heredadas del modelo base: generación de código, matemáticas y razonamiento general (no evaluadas en la model card para este adaptador).
- Soporte de tool calling y function calling heredado de Qwen2.5-7B-Instruct (no verificado específicamente tras el ajuste).
- Capacidades multilingües del modelo base (Qwen2.5 soporta varios idiomas), aunque el ajuste se realizó solo en inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Evaluación educativa automatizada: el modelo puede corregir y explicar preguntas de opción múltiple de exámenes médicos, generando la letra correcta y una justificación breve, adecuado por su entrenamiento específico en el formato de MedMCQA.
- Generación de bancos de preguntas de práctica: a partir de conceptos médicos, el modelo puede producir preguntas tipo test con opciones y explicaciones, útil para plataformas de formación de estudiantes de medicina.
- Asistente de estudio para exámenes de admisión médica: responde preguntas de tipo test con explicaciones, aprovechando el contexto de 32.768 tokens para incluir material de referencia extenso en el prompt.
- Investigación en NLP médico: sirve como línea base para experimentos de ajuste fino ligero en dominios especializados, dado su bajo coste de entrenamiento (91 minutos en T4) y su licencia permisiva.
- Clasificación de preguntas médicas: el modelo puede emplearse para etiquetar o categorizar preguntas de opción múltiple por tema o dificultad, usando su capacidad de generar la respuesta y la explicación.
- Prototipado de sistemas de triaje informativo: en entornos de investigación, puede generar respuestas preliminares a consultas médicas estructuradas, siempre con supervisión humana y sin uso clínico.
- Fine-tuning incremental: el adaptador puede servir como punto de partida para ajustes posteriores en subdominios médicos específicos, gracias a su formato PEFT y licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados sobre 500 preguntas de validación reservadas de MedMCQA (precisión comparando probabilidades de A/B/C/D tras `Answer:`):

| Modelo | Precision |
|---|---|
| Qwen2.5-1.5B-Instruct (base) | 42,80% |
| Qwen2.5-1.5B + QLoRA | 46,60% |
| Qwen2.5-7B-Instruct (base) | 56,60% |
| Qwen2.5-7B + QLoRA (este modelo) | 62,60% |

Mejora sobre el base 7B: +6,00 puntos porcentuales (58 corregidas, 28 empeoradas; McNemar p = 0,0016). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB en fp16 para el modelo base completo; ~5-6 GB con cuantización 4-bit (NF4) del base más el adaptador.
- GPU recomendadas: T4 (16 GB) para entrenamiento e inferencia cuantizada; A100/H100 para inferencia en fp16 con mayor throughput; RTX 4090 (24 GB) para fp16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB con cuantización 4-bit.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM y TGI requieren fusionar el adaptador con el base previamente; llama.cpp/Ollama requieren convertir a GGUF tras la fusión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedMCQA (500 val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-7B + QLoRA) | ~7,6B + adaptador | 32.768 | 62,60% | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | ~7,6B | 32.768 | 56,60% | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B + QLoRA | ~1,5B + adaptador | 32.768 | 46,60% | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | ~1,5B | 32.768 | 42,80% | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con otros modelos médicos especializados (por ejemplo, Meditron, BioMistral) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con preguntas de opción múltiple; las respuestas en formato libre son menos fiables.
- Las explicaciones imitan el estilo del conjunto de datos y pueden citar referencias de libros de texto inexactas o inventadas.
- Solo para investigación y educación; no es un dispositivo médico ni constituye consejo médico.
- Idioma limitado al inglés en el ajuste; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación en explicaciones y referencias bibliográficas.
- Sesgos potenciales heredados del modelo base y del corpus MedMCQA (preguntas de exámenes de admisión en India).
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe explícitamente el uso a investigación y educación.
- El adaptador requiere el modelo base Qwen2.5-7B-Instruct para funcionar; no es un modelo autónomo.
- No se han evaluado capacidades de tool calling ni agentes tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fazal098/qwen2.5-7b-medmcqa-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Librería PEFT: https://github.com/huggingface/peft
