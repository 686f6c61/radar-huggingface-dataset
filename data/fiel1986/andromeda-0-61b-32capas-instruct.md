# fiel1986/Andromeda-0.61B-32capas-instruct

## Resumen
Andrómeda 0.61B · 32 capas · Instruct es un modelo de lenguaje de 613 millones de parámetros derivado de Andromeda-0.5B-destilada (fiel1986), construido mediante depth upscaling: se duplicaron las capas intermedias (8 a 15) del modelo original de 24 capas para obtener 32 capas (0.613B parámetros). Tras el procedimiento, el autor realizó un fine-tuning completo de 1 época sobre 8.000 instrucciones en español del dataset Pablogd0/alpaca-spanish, con ejemplos adicionales para fijar la identidad del modelo.

La arquitectura del backbone es Qwen2 (transformer decoder-only) con cuantización únicamente en los pesos distribuidos en safetensors. El modelo está orientado a generación de texto conversacional y asistencia en español, con soporte secundario de inglés. Por su tamaño reducido (unos 2 GB en fp16), es relevante como opción ligera para experimentación, prototipado local y despliegue en hardware modesto o incluso formato GGUF en dispositivos móviles, aunque su rendimiento real está limitado por el tamaño y por el dataset de entrenamiento.

No se han publicado benchmarks ni datos de contexto o cuantizaciones específicas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2 (depth upscaling desde Andromeda-0.5B-destilada) |
| Parametros totales | 613.331.840 (~0.613B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (metadatos indican solo safetensors; el autor recomienda formato GGUF) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Andromeda-0.5B-destilada, un modelo de 24 capas y ~0.5B parámetros con arquitectura Qwen2. Siguiendo la técnica de depth upscaling empleada en SOLAR, el autor copió las capas 8 a 15 (capas intermedias) y las insertó antes de las capas finales, resultando en un modelo de 32 capas y 0.613B parámetros. Este procedimiento, soportado por mergekit y documentado en los tags del repositorio, preserva las capacidades del backbone original mientras incrementa la profundidad del modelo.

Tras la inserción de capas, se realizó un full fine-tuning de 1 época sobre 8.000 instrucciones en español procedentes del dataset Pablogd0/alpaca-spanish, añadiendo ejemplos para estabilizar la identidad conversacional del modelo (Andrómeda, creada por Anafiel). El entrenamiento se llevó a cabo en una única GPU T4 en Kaggle. No se informa del número total de tokens de entrenamiento, la composición exacta del dataset, ni de si se aplicaron fases de RLHF o DPO.

## Capacidades
- Generación de texto en español e inglés con un tono conversacional definido.
- Asistencia y respuesta a preguntas directas en español (formatos instruct/chat mediante template de chat de Qwen2).
- Mantenimiento de identidad personalizada (se presenta como Andrómeda, creada por Anafiel).
- Soporte de conversaciones multi-turno básicas, aunque con limitaciones de coherencia en diálogos largos según el autor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modos de razonamiento explícitos (etiquetas think).

## Casos de uso
- Prototipado de asistentes conversacionales en español: el modelo sirve para validar pipelines de chat con el template de Qwen2 en entornos de desarrollo con recursos limitados (VRAM ~2 GB en fp16).
- Experimentación académica sobre depth upscaling: el repositorio permite reproducir el método SOLAR en modelos destilados pequeños y evaluar el efecto de añadir 8 capas antes del fine-tuning.
- Generación de texto en aplicaciones educativas o demostraciones locales: su tamaño reducido permite integrarlo en notebooks de Kaggle o portátiles con GPU modestas.
- Despliegue en dispositivos con poca memoria si se convierte a GGUF (el autor recomienda esta vía para móviles y equipos modestos).
- Chatbots de prototipo para pruebas de UX en español, con revisión humana obligatoria dada la tasa de error esperable en un modelo de 0.613B.
- Filtrado o generación de respuestas cortas en pipelines de datos que requieran un modelo ligero en CPU/GPU con fine-tuning específico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~2 GB en fp16 (según el autor). No se ofrecen estimaciones para cuantizaciones específicas.
- GPU recomendadas: cualquier GPU consumer con al menos ~2-3 GB de VRAM (por ejemplo GTX 1650, RTX 3060, T4). El propio autor entrenó en una T4 de Kaggle.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con ≥3 GB de VRAM. En CPU es viable para inferencia lenta.
- Opciones de despliegue: transformers con AutoModelForCausalLM (código de ejemplo en la model card); el autor menciona formato GGUF como opción para dispositivos modestos, aunque no se distribuyen pesos GGUF en el repo. No se documenta soporte verificado de vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Andromeda-0.61B-32capas-instruct | 0.613B | no disponible | Apache 2.0 | Hugging Face (fiel1986) | Depth upscaling desde Andromeda-0.5B-destilada |
| Qwen2-0.5B-Instruct | 0.49B | no disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo original de la familia; base arquitectónica y referencia natural |
| SOLAR-10.7B | 10.7B | no disponible | no disponible en la información proporcionada | Hugging Face | Referencia del método depth upscaling original; mucho mayor tamaño |
| Andromeda-0.5B-destilada | 0.5B | no disponible | no disponible en la información proporcionada | Hugging Face (fiel1986) | Modelo base del que deriva este por upscaling |

No se dispone de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias
- Modelo pequeño (0.613B): el autor advierte que, aunque responde bien a preguntas directas, puede perder el hilo en conversaciones multi-turno largas.
- Riesgo de alucinación alto en un modelo de este tamaño y con un dataset de 8.000 instrucciones; no debe usarse en producción sin validación humana.
- Sesgos conocidos: no se documentan, pero el entrenamiento sobre alpaca-spanish (dataset sintético traducido) implica posibles sesgos de estilo y cobertura limitada de dominios.
- Longitud de contexto no especificada; no está claro el límite efectivo tras el upscaling (el backbone Qwen2 suele soportar 32K, pero no se confirma en este modelo).
- Idiomas: centrado en español e inglés; no se garantiza calidad en otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright y las condiciones de la licencia; no se indica si hereda restricciones del base_model.
- Procedimiento de merge (mergekit + depth upscaling): la calidad puede degradarse frente al base en tareas no cubiertas por el dataset de instrucciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni evaluación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fiel1986/Andromeda-0.61B-32capas-instruct
- Modelo base: https://huggingface.co/fiel1986/Andromeda-0.5B-destilada
- Dataset de entrenamiento: https://huggingface.co/datasets/Pablogd0/alpaca-spanish
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
