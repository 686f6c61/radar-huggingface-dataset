# Ayush1029384756/llama3.1-8b-medical-triage

## Resumen

Llama3.1-8b-medical-triage es un ajuste fino (fine-tuning) del modelo Meta-Llama-3.1-8B-Instruct realizado por el usuario Ayush1029384756 mediante la librería Unsloth y la técnica QLoRA en 4 bits. El modelo está orientado a tareas de triaje médico y preguntas y respuestas clínicas, y se distribuye como un adaptador LoRA sobre el checkpoint base cuantizado `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`. El repositorio ocupa 0,2 GB, lo que confirma que se trata de los pesos del adaptador y no del modelo completo.

El problema que aborda es la generación de respuestas médicas educativas y la clasificación inicial de síntomas, un nicho con demanda creciente en aplicaciones de salud digital. Sin embargo, se trata de un experimento de bajo perfil: cero descargas, cero likes, sin licencia declarada y sin resultados de benchmarks publicados, por lo que su madurez para producción es muy limitada.

La relevancia de esta ficha es principalmente documental: ilustra el patrón habitual de fine-tuning médico con Unsloth sobre Llama 3.1 8B y permite evaluar con criterio si merece la pena reutilizarlo o, por el contrario, conviene partir de un modelo base con garantías. La arquitectura subyacente es la de Llama 3.1 8B (transformer decoder-only denso, 8.030 millones de parámetros, contexto de 128.000 tokens), pero las capacidades efectivas tras el ajuste no están verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1 8B) con adaptador LoRA |
| Parametros totales | 8.030 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada tras el ajuste) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit (bitsandbytes); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Modelo base | unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit |
| Tamano del repositorio | 0,2 GB |
| Hardware de entrenamiento | NVIDIA Tesla T4 (Kaggle) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.1 8B Instruct, un transformer decoder-only denso con 8.030 millones de parámetros, atención con RoPE y ventana de contexto de 128.000 tokens. Sobre ese checkpoint, el autor aplicó QLoRA en 4 bits con Unsloth, lo que congela los pesos base cuantizados y entrena únicamente matrices de bajo rango. El repositorio contiene exclusivamente el adaptador resultante, no los pesos fusionados.

El conjunto de entrenamiento se compone de 25.000 ejemplos de preguntas y respuestas médicas extraídos de tres fuentes abiertas: 15.000 consultas filtradas de `lavita/ChatDoctor-HealthCareMagic-100k`, 6.000 conceptos clínicos de `medalpaca/medical_meadow_medical_flashcards` y 4.000 casos de razonamiento diagnóstico de `medalpaca/medical_meadow_medqa`. El entrenamiento se ejecutó durante 500 pasos con un batch efectivo de 16 (8.000 ejemplos vistos, aproximadamente un tercio del dataset), y la pérdida de validación descendió de 1,361 en el paso 100 a 1,287 en el paso 500. No se documenta ninguna fase de RLHF, DPO ni evaluación humana, y no se especifican los hiperparámetros de LoRA (rango, alpha, dropout) ni la composición exacta del split de validación.

## Capacidades

- Generación de texto en inglés con orientación a preguntas y respuestas de temática médica.
- Triaje inicial de síntomas según la intención declarada en la model card, aunque sin protocolo clínico validado ni umbrales documentados.
- Explicación de conceptos clínicos básicos, apoyada en el subconjunto de flashcards médicas.
- Razonamiento diagnóstico elemental, derivado de los casos de MedQA.
- Conversación multi-turno en inglés, heredada del modelo Instruct base.
- Tool calling y function calling: no verificado tras el ajuste; el modelo base lo soporta, pero el adaptador no documenta su preservación.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Educación médica para estudiantes: el modelo puede generar explicaciones de conceptos clínicos a partir de preguntas tipo flashcard, aprovechando los 6.000 ejemplos de `medical_meadow_medical_flashcards` con los que fue ajustado.
- Prototipado de asistentes de triaje no clínico: útil para construir demos de clasificación de síntomas en entornos de investigación, siempre con revisión humana y sin uso diagnóstico real.
- Generación de material de estudio y preguntas de repaso: el ajuste sobre MedQA permite producir preguntas de razonamiento diagnóstico con respuestas razonadas para plataformas de formación.
- Chatbot de orientación sanitaria en inglés: puede gestionar conversaciones multi-turno sobre síntomas comunes, apoyándose en la ventana de 128.000 tokens del modelo base para mantener contexto largo.
- Investigación sobre fine-tuning médico con QLoRA: sirve como referencia reproducible del pipeline Unsloth + QLoRA sobre Llama 3.1 8B, con métricas de pérdida de validación documentadas.
- Filtrado y resumen de consultas médicas: el modelo puede resumir o reformular consultas de pacientes en inglés, una tarea alineada con el dataset ChatDoctor empleado en el entrenamiento.
- Evaluación comparativa de adaptadores médicos: como checkpoint de referencia en experimentos que comparen distintos ajustes finos sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la evolución de la pérdida de validación (1,361 en el paso 100; 1,287 en el paso 500) y no incluye métricas como MMLU, MedQA, HumanEval o GSM8K, ni comparaciones con otros modelos.

## Requisitos de hardware

- El repositorio contiene solo el adaptador (0,2 GB); para inferencia es necesario cargar el modelo base `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit` o los pesos originales de Llama 3.1 8B Instruct.
- VRAM estimada en 4 bits: en torno a 6-7 GB para los pesos, más overhead de contexto; viable en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090).
- VRAM estimada en FP16/BF16: aproximadamente 16 GB para los pesos, más caché KV; recomendable A100 40 GB, H100 o RTX 4090 24 GB para contextos largos.
- Opciones de despliegue: llama.cpp y Ollama tras fusionar el adaptador y convertir a GGUF; vLLM o TGI si se fusiona el adaptador en el modelo base; también es posible cargar el adaptador con PEFT sobre transformers.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3.1-8b-medical-triage | 8.030 M (adaptador LoRA) | 128.000 tokens (heredado) | Triaje y Q&A médica | no disponible | Hugging Face, 0 descargas |
| Meta-Llama-3.1-8B-Instruct | 8.030 M | 128.000 tokens | Propósito general | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Medalpaca 13B | 13.000 M | 2.048 tokens | Instrucciones médicas | no disponible (revisar) | Hugging Face |
| ChatDoctor (Llama-based) | 7.000-13.000 M | 2.048-4.096 tokens | Consultas médicas | no disponible (revisar) | Hugging Face |

La comparación con modelos médicos consolidados es desfavorable en trazabilidad: los alternativos cuentan con documentación más extensa y comunidades activas, mientras que este adaptador carece de licencia declarada y de evaluaciones publicadas.

## Limitaciones y advertencias

- No es un dispositivo médico ni sustituye el criterio de un profesional sanitario; la propia model card lo restringe a fines educativos y de investigación.
- Riesgo elevado de alucinación en contenido clínico: un ajuste con 8.000 ejemplos vistos y sin RLHF no garantiza precisión factual en dosis, diagnósticos o interacciones farmacológicas.
- Sesgos potenciales derivados de los datasets de origen (ChatDoctor, Medical Meadow), cuya composición demográfica y sesgos no se han auditado.
- Soporte limitado al inglés; no se han validado capacidades en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial ni la compatibilidad con la Llama 3.1 Community License del modelo base, lo que supone un riesgo legal para producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas médicas.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- El repositorio contiene solo el adaptador; el despliegue requiere fusionarlo o cargarlo junto al modelo base, lo que añade pasos y posibles errores de configuración.
- Contexto efectivo no verificado tras el ajuste: aunque el modelo base soporta 128.000 tokens, el entrenamiento con ejemplos cortos puede degradar el rendimiento en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayush1029384756/llama3.1-8b-medical-triage
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Dataset ChatDoctor-HealthCareMagic-100k: https://huggingface.co/datasets/lavita/ChatDoctor-HealthCareMagic-100k
- Dataset Medical Meadow Flashcards: https://huggingface.co/datasets/medalpaca/medical_meadow_medical_flashcards
- Dataset Medical Meadow MedQA: https://huggingface.co/datasets/medalpaca/medical_meadow_medqa
- Llama 3.1 (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
