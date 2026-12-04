# Fazal098/Clinexa-AI

## Resumen

Clinexa-AI es un adaptador LoRA (QLoRA) publicado por el usuario Fazal098 sobre el modelo base Qwen/Qwen2.5-7B-Instruct, especializado en respuesta a preguntas médicas de opción múltiple. El adaptador se ha entrenado sobre aproximadamente 22.800 preguntas del conjunto de datos MedMCQA (openlifescienceai/medmcqa), un corpus de preguntas de exámenes de admisión médica en la India, con explicaciones breves asociadas. El objetivo declarado es mejorar la precisión del modelo base en tareas de elección entre cuatro opciones (A/B/C/D) dentro del dominio médico.

El modelo es relevante como ejemplo de ajuste eficiente con recursos limitados: todo el entrenamiento se realizó en GPUs gratuitas de Kaggle (T4), en dos etapas que suman aproximadamente 3,2 horas de cómputo. No se trata de un modelo fundacional nuevo, sino de un adaptador PEFT de unos 0,3 GB que debe cargarse junto al modelo base de 7.000 millones de parámetros.

La relevancia práctica es acotada: mejora la precisión en MedMCQA de un 56,60 % (base) a un 63,00 % (adaptador v3), un incremento de 6,4 puntos porcentuales estadísticamente significativo (McNemar p = 0,0008), pero el propio autor señala que el rendimiento se estabiliza en torno al 63 % y que el modelo no es apto para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct); el adaptador LoRA añade un subconjunto reducido no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantización y cómputo en fp16; el adaptador se distribuye en safetensors (precisión del adaptador no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El ajuste utiliza QLoRA: cuantización 4-bit NF4 con doble cuantización y cómputo en fp16, con adaptadores LoRA de rango r=16, alpha=32 y dropout 0,05 insertados en todas las proyecciones de atención y MLP. El entrenamiento se realizó en dos etapas: la primera (v2) con 7.600 preguntas, una época, learning rate 2e-4, una T4 y 92 minutos; la segunda (v3) continuó desde v2 con 15.200 preguntas nuevas, una época, learning rate 1e-4, dos T4 en DDP y 102 minutos. Se usó batch efectivo de 16, schedule coseno, pérdida calculada solo sobre los tokens de respuesta (prompt enmascarado) y longitud máxima de 320 tokens.

Los datos provienen de openlifescienceai/medmcqa, con preguntas de opción múltiple y explicaciones breves. El prompt de sistema indica al modelo que responda con la letra de la opción correcta seguida de una explicación breve. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre el formato de respuesta del dataset.

## Capacidades

- Respuesta a preguntas médicas de opción múltiple (formato A/B/C/D) con explicación breve posterior.
- Generación de texto en inglés dentro del dominio médico y de ciencias de la salud.
- Razonamiento de elección entre opciones, evaluado con rotaciones de las opciones para medir robustez al orden (63,60 % en versión con opciones barajadas).
- Herencia de las capacidades del modelo base Qwen2.5-7B-Instruct (generación general, código, matemáticas), aunque el adaptador está orientado a la tarea médica y no se documenta su impacto en otras tareas.
- Soporte de tool calling y function calling: no documentado en la información proporcionada; se desconoce si el ajuste lo preserva.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Evaluación académica de ajuste fino: el adaptador sirve como referencia reproducible de QLoRA sobre un modelo de 7B con recursos de GPU gratuitos, útil para comparar metodologías de ajuste eficiente en dominios especializados.
- Investigación en QA médico de opción múltiple: permite estudiar la robustez frente al orden de las opciones (evaluación con rotaciones) y la calibración de probabilidades en tareas de elección forzada.
- Generación de bancos de preguntas de estudio: el modelo puede producir preguntas y explicaciones con estilo similar al de MedMCQA para materiales de formación, siempre con revisión humana por el riesgo de referencias inventadas.
- Prototipado de asistentes de repaso para estudiantes de medicina: con el prompt de sistema adecuado, responde preguntas de examen con justificación breve, útil en entornos educativos no clínicos.
- Benchmarking de adaptadores LoRA: sirve como punto de comparación en experimentos sobre tamaño de dataset, etapas de entrenamiento y tasas de aprendizaje en ajuste de modelos médicos.
- Filtrado y anotación asistida de corpus médicos: puede preetiquetar respuestas de opción múltiple en pipelines de curación de datos, con verificación posterior por expertos.

## Benchmarks y rendimiento

Resultados sobre las mismas 500 preguntas de validación reservadas de MedMCQA, según la model card del autor:

| Modelo | Precisión estándar | Precisión con opciones barajadas (4 rotaciones) |
|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 42,80 % | no disponible |
| Qwen2.5-1.5B + QLoRA (7,6k) | 46,60 % | no disponible |
| Qwen2.5-7B-Instruct (base) | 56,60 % | 60,40 % |
| Qwen2.5-7B + QLoRA v2 (7,6k) | 62,40 % | 63,00 % |
| Qwen2.5-7B + QLoRA v3 (este modelo, +15,2k) | 63,00 % | 63,60 % |

El autor reporta que v3 frente al modelo base corrige 60 respuestas y rompe 28 (McNemar p = 0,0008, significativo), y que v3 frente a v2 mejora 0,6 puntos porcentuales sin significación estadística, con meseta en torno al 63 %. La puntuación se obtiene de las probabilidades del modelo para A/B/C/D inmediatamente después de «Answer:». No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en fp16 requiere aproximadamente 14-16 GB; en cuantización 4-bit (GGUF/AWQ/GPTQ) puede reducirse a unos 5-6 GB, más el adaptador LoRA (0,3 GB en el repositorio).
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con concurrencia; RTX 4090 (24 GB) suficiente para fp16 en una sola GPU.
- GPU de consumo: sí cabe en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB si se cuantiza el modelo base a 4-bit.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se completó en 92 minutos (una T4) y 102 minutos (dos T4), lo que da una idea del coste de ajuste, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MedMCQA (500 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clinexa-AI (este modelo) | 7B + adaptador LoRA | no disponible | 63,00 % (estándar) / 63,60 % (barajado) | Apache 2.0 | Hugging Face, 22 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible en esta ficha | 56,60 % (estándar) / 60,40 % (barajado) | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B + QLoRA | 1,5B + adaptador | no disponible | 46,60 % (estándar) | Apache 2.0 | Hugging Face (variante del mismo autor) |

No se dispone de datos de otros modelos médicos comparables (por ejemplo, Meditron, BioMistral o MedLLaMA) en la información proporcionada para incluirlos en la comparativa con cifras verificadas.

## Limitaciones y advertencias

- Entrenado exclusivamente para preguntas de opción múltiple; las respuestas en formato libre son menos fiables según el propio autor.
- Las explicaciones imitan el estilo del dataset y pueden citar referencias de libros de texto inexactas o inventadas.
- Uso declarado solo para investigación y educación; no es un dispositivo médico ni constituye consejo médico.
- Solo soporta inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación en contenido médico, especialmente en justificaciones y referencias bibliográficas.
- Rendimiento en meseta (~63 % en MedMCQA): el margen de mejora con más datos del mismo tipo parece limitado.
- Sesgos potenciales derivados de MedMCQA (preguntas de exámenes de admisión médica de la India), no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios términos que deben verificarse; además, el uso comercial en contexto médico exige validación regulatoria independiente.
- El repositorio tiene muy poca tracción (22 descargas, 0 likes) y fue creado recientemente; no hay validación externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fazal098/Clinexa-AI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Revisión del adaptador v2: https://huggingface.co/Fazal098/Clinexa-AI/tree/c799cf513c64ed3f4cb7517532af9b3d3abdb299
- Librería PEFT: https://github.com/huggingface/peft
