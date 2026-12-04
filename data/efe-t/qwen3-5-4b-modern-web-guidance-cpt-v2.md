# efe-T/Qwen3.5-4B-modern-web-guidance-CPT-v2

## Resumen

Qwen3.5-4B-modern-web-guidance-CPT-v2 es un ajuste fino por preentrenamiento continuado (continued pretraining, CPT) de parámetros completos sobre el backbone de lenguaje del checkpoint post-entrenado Qwen3.5-4B de Alibaba. Lo desarrolla el usuario independiente efe-T y su objetivo es especializar el modelo en las guías de desarrollo web moderno publicadas por el proyecto Google Chrome Modern Web Guidance. El modelo conserva la configuración, el tokenizador, la plantilla de chat, la torre de visión y los tensores MTP del checkpoint original, modificando únicamente los pesos del backbone de texto.

El modelo tiene 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y un repositorio de 18,7 GB en formato safetensors. La relevancia de esta ficha es acotada: se trata de un experimento de nicho con 26 descargas y ningún "like" en el momento de la consulta, orientado a evaluar si un CPT de corpus pequeño (518.515 tokens originales en 298 documentos) puede inculcar conocimiento técnico específico sobre APIs web modernas sin degradar el resto de capacidades.

El entrenamiento se realizó con predicción causal estándar del siguiente token en Transformers Trainer, precisión mixta BF16 con actualizaciones de parámetros en FP32, AdamW con estados del optimizador en 8 bits, 2 épocas y una tasa de aprendizaje máxima de 1e-05 sobre una única NVIDIA H100 de 80 GB. El autor no ha publicado benchmarks de retención de razonamiento ni de rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; backbone de texto con torre de visión y tensores MTP heredados del checkpoint base |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el checkpoint se distribuye en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint post-entrenado oficial Qwen3.5-4B y aplica un preentrenamiento continuado de parámetros completos (sin adaptadores LoRA ni QLoRA) únicamente sobre el backbone de lenguaje. La configuración del modelo, el tokenizador, la plantilla de chat, la torre de visión y los tensores MTP se mantienen idénticos al checkpoint fuente. El objetivo de entrenamiento es la predicción causal estándar del siguiente token, por lo que las ramas de visión y MTP no se ejercitan y sus tensores se copian directamente del modelo original.

El corpus de entrenamiento contiene 298 documentos y 518.515 tokens originales extraídos del repositorio de código fuente de Google Chrome Modern Web Guidance, conservando Markdown nativo, ejemplos de código y repeticiones. Las tareas de evaluación, las soluciones de referencia y los ficheros de calificación quedaron fuera del corpus. El entrenamiento constó de 2 épocas (checkpoint en el paso 170, época 2,0000) con 1.036.434 objetivos de predicción procesados, tasa de aprendizaje máxima de 1e-05, 10 pasos de calentamiento y decaimiento coseno hasta 0,1 veces el pico, en BF16 con actualizaciones FP32 y AdamW con estados en 8 bits sobre una H100 de 80 GB. El autor no documenta innovaciones técnicas adicionales más allá del propio procedimiento de CPT.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del checkpoint Qwen3.5-4B post-entrenado.
- Conocimiento especializado en desarrollo web moderno inculcado mediante CPT sobre las guías de Google Chrome Modern Web Guidance (APIs web, patrones de plataforma, ejemplos de código del corpus).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de visión no fue entrenada en este ajuste y sus pesos son los originales.
- Plantilla de chat y tokenizador originales de Qwen3.5, lo que facilita la integración con el ecosistema transformers.
- Capacidades de razonamiento, código, matemáticas y tool calling: no verificadas ni documentadas para este checkpoint; deben asumirse las del modelo base, sin garantía tras el CPT.
- Capacidades multilingües: no documentadas.
- Modo thinking: no documentado para este checkpoint (la model card no menciona etiquetas think ni su conservación).

## Casos de uso

- Asistente de documentación web interna: el modelo puede responder preguntas sobre APIs y patrones de la plataforma web moderna descritos en el corpus de Modern Web Guidance, útil como base para un chatbot de documentación técnica de un equipo frontend.
- Generación de ejemplos de código de plataforma web: dado que el corpus incluía ejemplos de código Markdown nativo, el modelo puede producir fragmentos ilustrativos de APIs web modernas para guías o tutoriales, siempre con revisión humana.
- Prototipado de herramientas de formación para desarrolladores: servir como motor de un tutor que explica conceptos de la guía de Chrome a programadores junior, aprovechando que el conocimiento está inyectado en los pesos.
- Evaluación de técnicas de CPT: el checkpoint es útil como caso de estudio para investigadores que quieran medir cuánto conocimiento específico se absorbe con 518.515 tokens y 2 épocas, y cuánto se degrada el resto.
- Base para un ajuste posterior con instrucciones: al conservar tokenizador y plantilla de chat de Qwen3.5, puede servir de punto de partida para un SFT específico de soporte a desarrolladores web.
- Experimentos de alineación y retención: dado que el autor no ha medido la retención de razonamiento, el modelo es un sujeto adecuado para estudiar olvido catastrófico tras un CPT de corpus pequeño.
- Integración en pipelines de CI de documentación: podría emplearse para generar borradores de notas de migración de APIs web, con validación automática posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la retención de razonamiento no ha sido evaluada ("Reasoning retention has not been benchmarked") y no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas de desarrollo web.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parámetros × 2 bytes), más memoria para el contexto y las activaciones; en la práctica, entre 12 y 16 GB según longitud de secuencia.
- Cuantización a 8 bits: alrededor de 4,7 GB de pesos; a 4 bits, alrededor de 2,3 GB, aunque no se distribuyen variantes cuantizadas oficiales y habría que generarlas.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H100 de 80 GB; para inferencia son suficientes GPUs consumer de gama alta (RTX 4090 de 24 GB, RTX 4080 de 16 GB) en BF16, o GPUs con 8-12 GB si se cuantiza.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 4080 y modelos con al menos 12 GB en BF16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints (tag endpoints_compatible), y previsiblemente vLLM o TGI para el backbone; llama.cpp u Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-modern-web-guidance-CPT-v2 | 4,66 mil millones | no disponible | CPT en guías web de Chrome | Apache 2.0 | Hugging Face, 26 descargas |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | Modelo generalista post-entrenado | Apache 2.0 | Hugging Face (oficial) |
| Alternativas de ~4B para código web | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras alternativas de la misma categoría no está disponible en la información proporcionada. El único punto de referencia fiable es el checkpoint base Qwen3.5-4B, del que este modelo hereda configuración, tokenizador, torre de visión y tensores MTP, diferenciándose solo en los pesos del backbone de texto.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño (298 documentos, 518.515 tokens) y solo 2 épocas: el conocimiento inculcado puede ser superficial y limitado a los temas exactos del corpus.
- Riesgo de olvido catastrófico: al ser un CPT de parámetros completos sobre el backbone de texto, las capacidades generales de razonamiento, código y matemáticas pueden haberse degradado; el autor no las ha medido.
- La retención de razonamiento no está evaluada, por lo que no debe asumirse paridad con Qwen3.5-4B en tareas generales.
- La torre de visión y los tensores MTP no fueron entrenados; las capacidades multimodales son las del modelo base sin garantía de que el CPT no las haya afectado indirectamente.
- Sesgos conocidos: no documentados; se heredan los del checkpoint base, no caracterizados en esta ficha.
- Riesgo de alucinación: no cuantificado; en dominios fuera del corpus, el comportamiento es el del modelo base y puede alucinar APIs o detalles técnicos.
- Idiomas soportados no documentados; el corpus es presumiblemente en inglés, lo que puede sesgar las respuestas hacia ese idioma.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo se distribuye sin evaluación de calidad.
- Repositorio con 26 descargas y ningún "like": ecosistema mínimo, sin validación comunitaria; no recomendable como dependencia de producción sin evaluación propia.
- No se distribuyen cuantizaciones oficiales ni formatos GGUF, lo que limita el despliegue en entornos ligeros sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efe-T/Qwen3.5-4B-modern-web-guidance-CPT-v2
- Checkpoint base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio fuente de Modern Web Guidance: https://github.com/GoogleChrome/modern-web-guidance-src/tree/562019ef7f4d5931373e74111b35c99621ee726f
