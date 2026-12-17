# medinstructbench/medinstructbench-omni-3b-av

## Resumen

MedInstructBench Omni 3B AV es un conjunto de adaptadores LoRA sobre el modelo base Qwen2.5-Omni-3B, desarrollado en el contexto del paper *MedInstructBench: Vision-Audio-Language Benchmark Towards Procedural Step Segmentation and Captioning in Medical Instructional Videos*. El modelo resuelve una tarea muy concreta: dado un vídeo médico instructivo junto con su audio y una pregunta de salud con su respuesta, segmenta el clip en pasos procedimentales con marcas temporales de inicio y fin, y genera un pie de foto imperativo para cada paso.

Se trata de un ajuste fino en dos fases: primero SFT con LoRA sobre el modelo de lenguaje y el codificador de audio, y después GRPO con LoRA únicamente sobre el modelo de lenguaje, entrenado sobre el conjunto MedInstruct10K. El resultado son adaptadores PEFT que deben fusionarse secuencialmente con el modelo base Qwen2.5-Omni-3B (revisión `f75b40e3da2003cdd6e1829b1f420ca70797c34e`) para reproducir exactamente los modelos evaluados en el paper.

Su relevancia es acotada pero específica: cubre la intersección entre comprensión de vídeo densa, procesamiento multimodal audio-vídeo y dominio médico, una combinación poco frecuente en modelos de 3B parámetros. La licencia Qwen Research restringe su uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen2.5-Omni-3B (modelo base multimodal audio-vídeo-lenguaje) |
| Parametros totales | No disponible (depende del modelo base; el repo de adaptadores ocupa 1,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (Qwen Research License Agreement, solo uso no comercial) |
| Formato de pesos | safetensors (adaptadores LoRA PEFT, carpetas `sft/` y `grpo/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Omni-3B, un modelo multimodal de 3.000 millones de parámetros que acepta entrada de texto, audio y vídeo. Sobre él se aplican dos adaptadores LoRA: el primero (`sft/`) se entrena con supervisión fina sobre el modelo de lenguaje y el codificador de audio; el segundo (`grpo/`) se aplica únicamente sobre el modelo de lenguaje y se entrena con GRPO (Group Relative Policy Optimization), una técnica de optimización de política por refuerzo.

El entrenamiento se realizó sobre MedInstruct10K, un conjunto orientado a segmentación de pasos procedimentales y generación de pies de foto en vídeos médicos instructivos. La fusión de ambos adaptadores sobre el base, en el orden indicado, produce modelos idénticos tensor a tensor a los evaluados en el paper. La configuración de inferencia del repositorio usa decodificación greedy y muestreo de fotogramas a 0,2 fps.

## Capacidades

- Segmentación de vídeo médico instructivo en pasos procedimentales con marcas temporales de inicio y fin.
- Generación de pies de foto imperativos para cada paso segmentado.
- Comprensión conjunta de audio y vídeo (modalidad A+V) para tareas de dominio médico.
- Procesamiento de preguntas de salud y respuestas asociadas como contexto de la tarea.
- Capacidades de generación de texto y razonamiento heredadas del modelo base Qwen2.5-Omni-3B.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Segmentación automática de vídeos quirúrgicos o de procedimientos clínicos: el modelo divide un clip en fases con marcas temporales, lo que permite indexar y navegar vídeos largos de formación médica.
- Generación de subtítulos instructivos para plataformas de e-learning sanitario: produce pies de foto imperativos por paso, útiles para transcripciones y accesibilidad.
- Construcción de bases de datos estructuradas de procedimientos médicos: a partir de vídeos con audio, extrae pasos con timestamps para alimentar sistemas de recuperación.
- Evaluación y control de calidad de material formativo: comparar la segmentación generada con la anotación de referencia para detectar vídeos mal estructurados.
- Investigación en comprensión de vídeo multimodal: sirve como línea base reproducible para tareas de segmentación procedimental en el benchmark MedInstructBench.
- Asistencia a la creación de guías clínicas a partir de grabaciones: los pasos segmentados y sus pies de foto pueden revisarse por personal sanitario para redactar protocolos.
- Análisis de adherencia a protocolos en vídeo: al disponer de pasos con tiempos, se puede comprobar si una grabación sigue la secuencia esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen2.5-Omni-3B y de la cuantización empleada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repositorio oficial usa un script de inferencia propio (`inference/run_qwen25omni.py`) tras fusionar los adaptadores con `training/merge_lora.py`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (segmentación procedimental de vídeo médico multimodal).

## Limitaciones y advertencias

- Licencia Qwen Research: solo permite uso no comercial (investigación o evaluación). No apta para producción comercial sin autorización adicional.
- Los adaptadores no incluyen los pesos del modelo base; es obligatorio descargar Qwen2.5-Omni-3B en la revisión exacta indicada para reproducir los resultados.
- La fusión debe hacerse en orden (primero `sft/`, luego `grpo/` sobre el modelo fusionado); invertir el orden no está soportado.
- Tarea muy especializada: el ajuste está orientado a vídeo médico instructivo con audio; su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en pies de foto y marcas temporales: no se han publicado métricas de fiabilidad en la información disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá del modelo base.
- Contexto máximo no disponible; vídeos largos pueden requerir muestreo de fotogramas (el repositorio usa 0,2 fps).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- La configuración de inferencia del paper es greedy con 0,2 fps; desviarse de ella puede alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/medinstructbench/medinstructbench-omni-3b-av
- Repositorio de código del paper: https://anonymous.4open.science/r/medinstructbench-5080/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Licencia: https://huggingface.co/medinstructbench/medinstructbench-omni-3b-av/blob/main/LICENSE
- Aviso legal: https://huggingface.co/medinstructbench/medinstructbench-omni-3b-av/blob/main/NOTICE
