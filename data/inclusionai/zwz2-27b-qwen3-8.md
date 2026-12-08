# inclusionAI/ZwZ2-27B-Qwen3.8

## Resumen

ZwZ2-27B-Qwen3.8 es un modelo de lenguaje y visión (image-text-to-text) desarrollado por inclusionAI, construido mediante ajuste fino del modelo base Qwen/Qwen3.8-27B. Forma parte de la familia Zooming-without-Zooming-v2 (ZwZ2), cuyo objetivo es que el modelo aprenda a conectar evidencia visual distribuida entre distintas regiones de una imagen mediante comparación, agregación, emparejamiento y razonamiento en varios pasos, sin necesidad de herramientas de zoom en el momento de la inferencia.

La innovación central es el método EvidenceConnect, que construye preguntas verificadas multi-región a partir de imágenes SA-1B y entrena con GRPO (Group Relative Policy Optimization) sin una etapa adicional de ajuste supervisado. El conjunto de entrenamiento ronda los 20.000 ejemplos. El modelo tiene 27.356.728.560 parámetros (unos 27,36 mil millones) según los pesos en safetensors, con un repositorio de 54,7 GB en formato bfloat16.

Es relevante ahora porque aborda el razonamiento visual multi-región de forma nativa, un escenario donde muchos modelos de visión-lenguaje fallan al requerir integración de información espacialmente dispersa. Esta variante sustituye el backbone original Qwen3.6-27B por Qwen3.8-27B, manteniendo la misma receta de datos y entrenamiento que la familia ZwZ2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | 27.356.728.560 (aprox. 27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (remite a la licencia de los pesos y del backbone) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5, cargado mediante la clase `Qwen3_5ForConditionalGeneration`, con un procesador asociado (`AutoProcessor`) y una plantilla de chat propia distribuida como `chat_template.jinja`. El backbone es Qwen3.8-27B, sobre el que se aplica el ajuste ZwZ2. La inferencia trabaja con imágenes completas sobre las que se dibujan contornos de regiones coloreados; los recortes privilegiados (zoom) se emplean únicamente durante la construcción de datos, no en producción.

El entrenamiento sigue la receta EvidenceConnect: se agrupan entre 3 y 7 regiones relacionadas de imágenes SA-1B y se generan preguntas usando vistas ampliadas privilegiadas; las respuestas se validan mediante acuerdo entre modelos y pruebas de eliminación de una región (drop-one region); las preguntas verificadas se convierten en tareas de cuatro opciones y se entrenan con GRPO, sin etapa de ajuste supervisado previa. El conjunto de datos es ZwZ2-RL-VQA, con aproximadamente 20.000 ejemplos de entrenamiento. La plantilla solicita la respuesta final dentro de etiquetas answer, y el ejemplo de la model card emplea modo no-thinking (enable_thinking=False).

## Capacidades

- Generación de texto e imagen-a-texto (pipeline image-text-to-text).
- Razonamiento visual multi-región: comparación, agregación, emparejamiento y razonamiento en varios pasos sobre evidencia distribuida en la imagen.
- Comprensión de imágenes con contornos de región coloreados para referenciar zonas concretas.
- Modo thinking configurable (la plantilla admite enable_thinking; el ejemplo usa modo no-thinking).
- Respuestas estructuradas dentro de etiquetas answer según la plantilla de chat.
- Soporte de conversación multi-turno mediante plantilla de chat.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: evaluado en el benchmark AgentVista, pero sin detalles de integración de herramientas.

## Casos de uso

- Inspección de documentos e infografías: el modelo puede relacionar datos dispersos entre varias zonas de una misma imagen (tablas, leyendas, anotaciones) y responder preguntas que exigen cruzar esa información, aprovechando su entrenamiento en conexión de evidencia multi-región.
- Análisis de imágenes médicas o técnicas con regiones anotadas: útil para comparar hallazgos entre distintas áreas marcadas, aunque requiere validación humana por el riesgo de error espacial.
- Control de calidad visual en fabricación: comparar el estado de varias piezas o zonas delimitadas en una imagen de inspección y detectar discrepancias entre regiones.
- Asistentes de accesibilidad: describir imágenes complejas indicando relaciones entre elementos situados en zonas distintas, con respuestas estructuradas en etiquetas answer.
- Evaluación de interfaces y capturas de pantalla: razonar sobre elementos distribuidos en una UI (menús, paneles, indicadores) para tareas de verificación o soporte.
- Investigación en razonamiento visual: servir como checkpoint de referencia para estudiar el efecto de GRPO sin SFT en tareas de VQA multi-región, dado que el dataset ZwZ2-RL-VQA es público.
- Procesamiento por lotes en pipelines de visión: al ser un modelo de 27 B en bfloat16, encaja en despliegues con GPUs de 80 GB para inferencia offline sobre imágenes completas sin herramientas de zoom.

## Benchmarks y rendimiento

La model card incluye resultados sobre una suite de 25 benchmarks, pero los valores numéricos se presentan en imágenes (assets/zwz2_performance_highlights.png y assets/zwz2_qwen38_27b_results.png) y no como texto en la información disponible. El único dato numérico textual es AgentVista (209 tareas, fallos de API contados como incorrectos): 11,96 % para Qwen3.8-27B y 21,05 % para ZwZ2-27B-Qwen3.8. También se menciona que MMLongBench* usa el subconjunto visual-core (25 tareas no-Counting). No se han publicado en la información disponible el resto de puntuaciones en formato tabular.

| Benchmark | ZwZ2-27B-Qwen3.8 | Qwen3.8-27B (referencia) |
|---|---|---|
| AgentVista (209 tareas, % fallo) | 21,05 | 11,96 |
| Resto de suite de 25 benchmarks | no disponible en formato textual | no disponible en formato textual |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 54,7 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24 GB con sharding) para bfloat16.
- En GPU de consumo: no cabe en una única RTX 4090 (24 GB) en bfloat16; requeriría cuantización, cuyos formatos no se documentan en la información disponible.
- Opciones de despliegue: transformers 5.13.1 con accelerate (según la model card); vLLM, llama.cpp, Ollama o TGI no se confirman en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZwZ2-27B-Qwen3.8 | aprox. 27,36 B | Qwen3.8-27B | no disponible | no disponible | Hugging Face (inclusionAI) |
| ZwZ2-27B | no disponible | Qwen3.6-27B | no disponible | no disponible | Hugging Face (inclusionAI) |
| ZwZ2-9B | no disponible | Qwen3.5-9B | no disponible | no disponible | Hugging Face (inclusionAI) |
| ZwZ2-4B | no disponible | Qwen3.5-4B | no disponible | no disponible | Hugging Face (inclusionAI) |

## Limitaciones y advertencias

- Puede alucinar detalles visuales y leer mal texto presente en la imagen.
- Comete errores de conteo y de razonamiento espacial, según reconoce el autor.
- El rendimiento depende de la resolución de imagen, la longitud de contexto y el formato del prompt.
- Idiomas: solo inglés declarado; el uso en castellano no está soportado oficialmente.
- Licencia no especificada: hay que consultar la licencia de los pesos y la del backbone Qwen3.8-27B antes de uso comercial.
- En AgentVista el fallo es notablemente mayor que en el modelo base (21,05 % frente a 11,96 %), lo que sugiere posibles regresiones en tareas agénticas.
- Requiere transformers 5.13.1 y la clase Qwen3_5ForConditionalGeneration; no se garantiza compatibilidad con versiones anteriores.
- La plantilla de chat impone respuestas dentro de etiquetas answer; un system message personalizado sustituye esa instrucción por defecto.
- No se documentan formatos de cuantización ni soporte de tool calling, lo que limita su integración directa en agentes con herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8
- Paper: https://arxiv.org/abs/2610.37037
- Paper (versión HTML): https://arxiv.org/html/2610.37037v1
- Repositorio del proyecto: https://github.com/inclusionAI/Zooming-without-Zooming-v2
- Colección ZwZ2: https://huggingface.co/collections/inclusionAI/zooming-without-zooming-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/inclusionAI/ZwZ2-RL-VQA
- Modelo ZwZ2-4B: https://huggingface.co/inclusionAI/ZwZ2-4B
- Modelo ZwZ2-9B: https://huggingface.co/inclusionAI/ZwZ2-9B
- Modelo ZwZ2-27B: https://huggingface.co/inclusionAI/ZwZ2-27B
- Paper de la primera generación ZwZ: https://huggingface.co/papers/2602.11858
- Código de la primera generación: https://github.com/inclusionAI/Zooming-without-Zooming
