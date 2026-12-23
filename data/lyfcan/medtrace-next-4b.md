# lyfcan/MedTrace-Next-4B

## Resumen

MedTrace-Next-4B es un modelo de visión-lenguaje (VLM) especializado en razonamiento sobre imágenes médicas, desarrollado por lyfcan y presentado en el artículo MedTrace (arXiv:2612.36561). Se trata de un ajuste fino de Qwen3.5-4B mediante aprendizaje por refuerzo con parámetros completos, orientado a generar respuestas verificables paso a paso a preguntas sobre una o varias imágenes médicas. El checkpoint "Next" incorpora una curación de datos centrada en razonamiento y una segunda etapa de RL dirigida.

El modelo resuelve el problema del razonamiento visual médico fiable: en lugar de dar solo una respuesta final, puede producir detalles del examen, observaciones por imagen y una conclusión, permitiendo verificar cada paso. Con 4.660 millones de parámetros (incluyendo el codificador visual y el módulo de predicción multi-token), 9,3 GB de pesos en safetensors y licencia Apache 2.0, es relevante ahora porque ofrece una alternativa abierta y ligera para investigación en razonamiento médico multimodal, con resultados competitivos frente a su versión general y frente a checkpoints de 9B en varios benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), basada en Qwen3.5-4B con codificador visual y módulo MTP |
| Parámetros totales | 4.659.865.088 (4,66 B, incluye codificador visual y MTP) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/otras no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

MedTrace-Next-4B parte de Qwen3.5-4B, un modelo multimodal de tipo transformer con codificador visual y un módulo de predicción multi-token (MTP). El ajuste se realiza con aprendizaje por refuerzo de parámetros completos sobre Qwen3.5. El conjunto de datos MedTrace-Data mapea anotaciones médicas existentes a referencias para pasos individuales de lectura e incluye preguntas multi-imagen, multi-corte y con fundamento en conocimiento. Durante el entrenamiento, la recompensa de un paso verificado se asigna a los tokens de ese paso, lo que permite entrenar el razonamiento paso a paso de forma verificable.

La variante "Next" añade una curación de datos orientada al razonamiento y una segunda etapa específica de RL. El prompt de ejemplo de la model card desactiva el modo de pensamiento (enable_thinking=False) y muestra que un prompt paso a paso puede elicitar detalles del examen, observaciones por imagen y conclusión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó RLHF/DPO adicional.

## Capacidades

- Generación de texto y razonamiento visual sobre imágenes médicas (visual question answering).
- Soporte de preguntas con una o varias imágenes, incluyendo multi-imagen y multi-corte.
- Razonamiento paso a paso verificable: detalles del examen, observaciones por imagen y conclusión.
- Preguntas con fundamento en conocimiento (knowledge-grounded questions).
- Soporte de conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Modo de pensamiento desactivable mediante el parámetro enable_thinking en la plantilla de chat.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling y de agentes: no disponible en la información.
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluación de razonamiento médico en investigación: el modelo puede ejecutarse sobre benchmarks como M3CoTBench, PMC-VQA, SLAKE, PathVQA y VQA-RAD para medir F1 de pasos y precisión de respuesta, gracias a su entrenamiento con recompensas por paso verificado.
- Análisis asistido de imágenes médicas con trazabilidad: usando un prompt paso a paso se obtienen observaciones por imagen y una conclusión separada, lo que permite revisar cada paso de forma independiente en un entorno de investigación.
- Preguntas multi-imagen y multi-corte: el modelo acepta una entrada de imagen por cada imagen referenciada en la pregunta, adecuado para comparar cortes o estudios con varias vistas.
- Sistemas de soporte a la lectura de informes: integrado vía Transformers con AutoModelForImageTextToText, puede generar descripciones de hallazgos visibles antes de responder una pregunta concreta.
- Investigación en RL verificable: el checkpoint sirve como referencia para estudiar asignación de recompensas por paso y curación de datos de razonamiento en dominios médicos.
- Prototipado de asistentes conversacionales médicos en investigación: con la plantilla de chat y modo de pensamiento desactivable, se puede desplegar en entornos de evaluación controlados con latencia moderada dado su tamaño de 4,66 B.

## Benchmarks y rendimiento

Resultados reportados en el manuscrito de MedTrace (precisión de respuesta; M3CoTBench reporta F1 de pasos y precisión directa y paso a paso). El promedio usa la precisión directa de M3CoTBench y la precisión de los otros cinco benchmarks.

| Modelo | M3CoTBench F1 | M3CoTBench direct | M3CoTBench step-by-step | MedFrameQA | PMC-VQA | SLAKE | PathVQA | VQA-RAD | Avg. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MedTrace-4B | 64,64 | 50,95 | 55,75 | 58,61 | 59,20 | 84,51 | 82,75 | 76,49 | 68,75 |
| MedTrace-Next-4B | 68,10 | 56,54 | 58,11 | 53,84 | 62,60 | 86,20 | 83,55 | 76,89 | 69,94 |
| MedTrace-9B | 65,36 | 59,69 | 57,32 | 62,61 | 61,15 | 85,92 | 84,00 | 80,88 | 72,38 |
| MedTrace-Next-9B | 67,67 | 59,41 | 59,50 | 59,56 | 64,20 | 86,48 | 85,90 | 84,86 | 73,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,66 B de parámetros en precisión completa (16 bits) se estiman aproximadamente 9,3 GB de pesos, más memoria para activaciones y el codificador visual.
- GPU recomendadas: no disponibles en la información; por tamaño, GPUs de 24 GB o más (por ejemplo, RTX 4090, A100, H100) son adecuadas para precisión completa.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de pesos (9,3 GB) sugiere que sí en GPUs de consumo de 16-24 GB, pero no hay datos oficiales.
- Opciones de despliegue: Transformers con AutoModelForImageTextToText y AutoProcessor (transformers>=5.5.4, torch, torchvision, accelerate, pillow); el tag endpoints_compatible indica compatibilidad con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Avg. (benchmarks médicos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedTrace-Next-4B | 4,66 B | no disponible | 69,94 | Apache 2.0 | Hugging Face (lyfcan) |
| MedTrace-4B | 4 B (según nombre) | no disponible | 68,75 | Apache 2.0 | Hugging Face (lyfcan) |
| MedTrace-9B | 9 B (según nombre) | no disponible | 72,38 | Apache 2.0 | Hugging Face (lyfcan) |
| MedTrace-Next-9B | 9 B (según nombre) | no disponible | 73,40 | Apache 2.0 | Hugging Face (lyfcan) |

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación en razonamiento de imágenes médicas y evaluación de benchmarks; no es un dispositivo médico ni debe usarse para diagnóstico clínico.
- Puede leer mal imágenes individuales o producir una conclusión incorrecta.
- Durante el entrenamiento, cada referencia cubre solo las propiedades respaldadas por su anotación de origen; los detalles fuera de ese alcance pueden quedar sin verificar.
- Se recomienda comprobar de forma independiente las observaciones por imagen y las respuestas al analizar el comportamiento del modelo.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: explícitamente advertido por el autor.
- Limitaciones de idioma y contexto: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el uso clínico no está respaldado por la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/lyfcan/MedTrace-Next-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web del proyecto: https://csyifan.github.io/medtrace/
- Código de entrenamiento y evaluación: https://github.com/csyifan/medtrace
- Artículo (arXiv): https://arxiv.org/abs/2612.36561
- Checkpoint MedTrace-4B: https://huggingface.co/lyfcan/MedTrace-4B
- Checkpoint MedTrace-9B: https://huggingface.co/lyfcan/MedTrace-9B
- Checkpoint MedTrace-Next-9B: https://huggingface.co/lyfcan/MedTrace-Next-9B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
