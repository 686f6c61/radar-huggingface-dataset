# Fazal098/qwen2.5-1.5b-medmcqa-qlora

## Resumen

El modelo `Fazal098/qwen2.5-1.5b-medmcqa-qlora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario Fazal098 en Hugging Face. Su propósito es el ajuste fino para responder preguntas de opción múltiple del dominio médico, utilizando el conjunto de datos MedMCQA (openlifescienceai/medmcqa). No se trata de un modelo completo, sino de un conjunto de pesos de adaptador que debe combinarse con el modelo base para su uso.

El modelo aborda el problema de la baja precisión de los modelos generalistas en tareas de conocimiento médico estructurado (preguntas de examen tipo test). Según la model card, el ajuste fino eleva la precisión en 500 preguntas reservadas de MedMCQA del 42,80 % al 46,60 %, una mejora modesta pero medible. El autor indica que existe una versión más potente basada en el modelo de 7B.

La relevancia de esta ficha es limitada: se trata de un experimento de investigación con muy pocas descargas (16) y sin datos publicados de benchmarks estándar, idiomas soportados ni pipeline. Es útil como ejemplo de aplicación de QLoRA a dominios especializados con modelos pequeños, pero no está pensado para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el adaptador es de ~0,1 GB; el modelo base Qwen2.5-1.5B-Instruct tiene 1,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens, pero no se confirma para este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estándar de Qwen2.5) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA (quantized low-rank adaptation) sobre el modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. QLoRA congela los pesos del modelo base en cuantización de 4 bits y entrena únicamente matrices de bajo rango insertadas en las capas de atención y feed-forward, lo que reduce drásticamente los requisitos de memoria frente a un ajuste fino completo.

El dataset de entrenamiento es `openlifescienceai/medmcqa`, un corpus de preguntas de opción múltiple de exámenes médicos de India (AIIMS, NEET-PG y similares). La model card no especifica el número de tokens de entrenamiento, la composición exacta del split, hiperparámetros (rango LoRA, alpha, learning rate) ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del uso estándar de QLoRA.

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple en el dominio médico (formato MedMCQA).
- Razonamiento básico sobre conocimiento médico factual, limitado por el tamaño del modelo base (1,5B).
- Herencia de las capacidades del modelo base Qwen2.5-1.5B-Instruct: generación de texto, código y matemáticas elementales, aunque el ajuste fino puede degradar parcialmente estas capacidades fuera del dominio médico.
- Soporte de tool calling y function calling: no confirmado para el adaptador; el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero no se garantiza tras el ajuste fino.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluación de técnicas de ajuste fino eficiente: el adaptador sirve como referencia para reproducir un pipeline QLoRA sobre un modelo pequeño y un dataset médico, midiendo la mejora de precisión (42,80 % → 46,60 %) con bajo coste computacional.
- Investigación educativa en NLP médico: útil para estudiar cómo el ajuste fino con datasets de exámenes (MedMCQA) afecta al comportamiento de modelos de 1,5B en preguntas de opción múltiple.
- Prototipado de asistentes de estudio para exámenes médicos: el modelo puede generar respuestas razonadas a preguntas tipo test, siempre con supervisión humana y sin uso clínico.
- Benchmarking de adaptadores LoRA: comparar el rendimiento de este adaptador con la versión de 7B del mismo autor o con el modelo base sin ajustar para cuantificar el efecto del tamaño del modelo.
- Generación de datos sintéticos de preguntas médicas: el modelo puede utilizarse para producir borradores de preguntas y respuestas que luego se filtran manualmente en la creación de datasets.
- Docencia y formación en informática médica: ejemplo práctico de aplicación de QLoRA a un dominio regulado, útil en cursos sobre despliegue de modelos especializados.

## Benchmarks y rendimiento

| Benchmark | Modelo base (Qwen2.5-1.5B-Instruct) | Adaptador QLoRA | Mejora |
|---|---|---|---|
| MedMCQA (500 preguntas reservadas, accuracy) | 42,80 % | 46,60 % | +3,80 puntos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en safetensors ocupa ~0,1 GB; el modelo base en FP16 requiere ~3 GB, y en cuantización de 4 bits (GGUF/AWQ) aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, etc.) para el modelo base en FP16; para entrenamiento QLoRA se recomienda al menos 8-12 GB (RTX 3060/4070).
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador, llama.cpp/Ollama si se fusiona y convierte el modelo base, vLLM y TGI para el modelo base fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MedMCQA (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fazal098/qwen2.5-1.5b-medmcqa-qlora | 1,5B (base) + adaptador | No disponible | 46,60 % | Apache 2.0 | Hugging Face (16 descargas) |
| Fazal098/qwen2.5-7b-medmcqa-qlora | 7B (base) + adaptador | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | 32 768 tokens (según model card oficial) | 42,80 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Precisión limitada: 46,60 % en MedMCQA está lejos de un uso clínico fiable; el modelo falla en más de la mitad de las preguntas reservadas.
- Riesgo de alucinación: al ser un modelo de 1,5B ajustado con un dataset de opción múltiple, puede generar respuestas médicas plausibles pero incorrectas.
- Sesgos: el dataset MedMCQA proviene del sistema de exámenes médicos de India, lo que puede introducir sesgos geográficos y de práctica clínica.
- Restricciones de uso: la model card indica explícitamente "research/education only — not medical advice"; no debe usarse para diagnóstico ni consejo médico.
- Licencia Apache 2.0: permite uso comercial del adaptador, pero el autor desaconseja el uso clínico; conviene revisar también la licencia del modelo base.
- Idiomas: no se documentan los idiomas soportados; el dataset es mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste fino.
- Madurez: 16 descargas y 0 likes indican un modelo experimental sin validación comunitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Fazal098/qwen2.5-1.5b-medmcqa-qlora
- Versión 7B del mismo autor: https://huggingface.co/Fazal098/qwen2.5-7b-medmcqa-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
