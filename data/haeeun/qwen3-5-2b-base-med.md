# haeeun/Qwen3.5-2B-Base-MED

## Resumen

Qwen3.5-2B-Base-MED es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario haeeun, con 2.213.241.664 parámetros totales (aproximadamente 2,2 mil millones) y un repositorio de 4,4 GB en formato safetensors. El identificador y las etiquetas del Hub indican que se trata de un ajuste fino (SFT, mediante la librería TRL) de la familia Qwen3.5 en su variante Base de 2B, orientado a un dominio que el sufijo "MED" sugiere médico, aunque la model card no lo confirma explícitamente.

El modelo está registrado con el pipeline `image-text-to-text` y la arquitectura `qwen3_5`, lo que implica capacidad de procesar imágenes junto con texto y generar respuestas textuales. Es relevante como ejemplo de adaptación de dominio de un modelo base pequeño y multimodal, utilizable en entornos con recursos limitados de GPU.

La información pública disponible es muy escasa: la model card es la plantilla automática de Hugging Face sin rellenar, no se declara licencia, idiomas, datos de entrenamiento ni resultados de evaluación. Esta ficha documenta lo que puede inferirse de los metadatos del Hub y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text) |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,4 GB |
| Metodo de ajuste | SFT (etiqueta trl) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5`, correspondiente a la familia Qwen3.5 de Alibaba, en una variante multimodal capaz de recibir imagen y texto. El pipeline `image-text-to-text` confirma la presencia de un codificador visual acoplado a un modelo de lenguaje, aunque no se publican detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni resolución de imagen soportada.

En cuanto al entrenamiento, las etiquetas del Hub indican un proceso de ajuste supervisado (SFT) realizado con TRL sobre el modelo base Qwen3.5-2B-Base. No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de etapas de RLHF o DPO, ni hiperparámetros. La model card no contiene ninguna sección técnica completada: todas las entradas aparecen como "[More Information Needed]". Tampoco se documenta si el ajuste afectó a la torre visual, al modelo de lenguaje o a ambos.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Conversación multi-turno: la etiqueta `conversational` indica formato de chat.
- Ajuste de dominio mediante SFT: el sufijo "MED" sugiere especialización en contenido médico, aunque no está documentado.
- Razonamiento, código, matemáticas, tool calling, agentes y modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Asistente de triaje visual en entornos clínicos de baja carga: el modelo podría recibir una imagen (por ejemplo, una fotografía de una lesión superficial) junto con una consulta en texto y generar una descripción preliminar. Su tamaño de 2,2 B permite desplegarlo en una única GPU consumer, lo que encaja en consultorios o prototipos de bajo presupuesto, siempre que se valide antes el dominio real del ajuste.
- Clasificación y etiquetado de imágenes médicas en pipelines de datos: integrado vía `transformers` en un script por lotes, el modelo puede generar descripciones textuales de radiografías o fotografías clínicas para construir datasets anotados, aprovechando su formato conversacional.
- Generación de informes preliminares a partir de imagen y texto: en un flujo de documentación asistida, el modelo recibe la imagen del estudio y un prompt con la plantilla del informe, y devuelve un borrador textual que un profesional revisa.
- Chatbot multimodal de educación sanitaria: con la etiqueta `conversational`, puede gestionar diálogos multi-turno en los que el usuario adjunta imágenes de prospectos, etiquetas de medicamentos o material divulgativo y formula preguntas.
- Prototipado de investigación en adaptación de dominio: al ser un SFT de un base de 2B, sirve como punto de partida reproducible para estudiar cómo el ajuste supervisado con TRL modifica las capacidades multimodales de un modelo pequeño.
- Evaluación comparativa de modelos pequeños multimodales: su tamaño reducido permite ejecutarlo en paralelo con otros modelos de 2-3 B en una sola máquina para comparar calidad de descripción de imágenes y robustez conversacional.
- Despliegue en el borde (edge) con requisitos de privacidad: al caber en GPUs de 8-16 GB, puede ejecutarse en estaciones locales sin enviar imágenes clínicas a servicios en la nube, si la licencia lo permite (actualmente no declarada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye la sección de evaluación completada y el Hub no muestra métricas asociadas al repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,213 mil millones de parámetros, en bf16/fp16 se requieren aproximadamente 4,4 GB solo de pesos, más overhead de activaciones y del codificador visual; en la práctica, entre 6 y 8 GB de VRAM para inferencia con contexto moderado. En cuantización de 8 bits, alrededor de 2,5-3 GB de pesos; en 4 bits, aproximadamente 1,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM es suficiente en precisión completa; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs de datacenter como A100 o H100 funcionan sin problema, aunque estas últimas están sobredimensionadas para un modelo de 2 B.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más; en 4 bits podría ejecutarse en GPUs de 6 GB.
- Opciones de despliegue: `transformers` (librería declarada), y en principio servidores compatibles con modelos de Hugging Face como vLLM o TGI si la arquitectura `qwen3_5` está soportada por la versión correspondiente. No se han publicado conversiones a GGUF, por lo que llama.cpp y Ollama requerirían convertir los pesos manualmente.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-MED (este) | ~2,2 B | no disponible | imagen + texto | no disponible | Hub de Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct | ~2,2 B | 32 768 tokens (ampliable) | imagen + texto | Apache 2.0 (según la familia Qwen2-VL) | Ampliamente disponible |
| Qwen2.5-VL-3B-Instruct | ~3,7 B | 32 768 tokens | imagen + texto | Apache 2.0 (según la familia Qwen2.5-VL) | Ampliamente disponible |
| SmolVLM-2.2B-Instruct | ~2,2 B | 8 192 tokens | imagen + texto | Apache 2.0 | Ampliamente disponible |

La comparativa se basa en el tamaño y la modalidad declarados; los datos de los modelos alternativos provienen de sus fichas públicas y deben verificarse en la fuente. Este modelo no publica contexto, licencia ni evaluación, por lo que no es posible comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Model card sin completar: todas las secciones técnicas aparecen como "[More Information Needed]"; no hay información sobre datos de entrenamiento, evaluación ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Dominio supuesto: el sufijo "MED" sugiere especialización médica, pero no está confirmado; usar el modelo para decisiones clínicas sin validación sería imprudente.
- Riesgo de alucinación: no evaluado; los modelos de 2 B ajustados con SFT sin etapa de preferencias suelen presentar alucinaciones frecuentes, especialmente en dominios técnicos.
- Idiomas no declarados: no se garantiza el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto desconocida: no puede planificarse su uso en tareas que requieran ventanas largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Sin cuantizaciones publicadas: el despliegue en llama.cpp u Ollama exige conversión manual y verificación de compatibilidad de la arquitectura `qwen3_5`.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero un ajuste de dominio médico sin auditoría puede amplificar sesgos de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haeeun/Qwen3.5-2B-Base-MED
- Paper citado en los metadatos (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact#compute
- TRL (librería de ajuste declarada): https://github.com/huggingface/trl
- Transformers: https://github.com/huggingface/transformers
