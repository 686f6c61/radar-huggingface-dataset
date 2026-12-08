# HSJ-Lab/Peeko-R3

## Resumen

Peeko-R3 es un modelo multimodal de tipo image-text-to-text especializado en imagen médica, desarrollado por HSJ-Lab. Se trata de un ajuste fino (fine-tune) del modelo base google/medgemma-1.5-4b-it, que a su vez deriva de la familia Gemma de Google adaptada al dominio sanitario. El modelo está orientado a tareas de radiología, ecografía y respuesta visual a preguntas médicas (medical VQA), y se distribuye en formato GGUF para su uso con llama.cpp.

Con aproximadamente 3.880 millones de parámetros, Peeko-R3 se posiciona en el segmento de modelos compactos que pueden ejecutarse en hardware de consumo o en entornos de investigación con recursos limitados. Su relevancia radica en ofrecer una alternativa abierta (aunque con licencia restrictiva) para experimentación en visión-lenguaje aplicada a imagen médica, un área donde la mayoría de modelos de referencia son propietarios o de acceso muy limitado.

Es importante subrayar que el propio repositorio marca el modelo como "research-only" y "not-for-clinical-use": no está validado para diagnóstico ni para uso clínico real. Su licencia es la de Google Health AI Developer Foundations, que impone condiciones adicionales sobre el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma; detalles específicos de atención y visión no disponibles |
| Parametros totales | 3.880.263.168 (≈3,88 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas en la información disponible) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | health-ai-developer-foundations (Google Health AI Developer Foundations); etiquetada como "other" y "research-only" |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

Peeko-R3 es un fine-tune del modelo google/medgemma-1.5-4b-it, que pertenece a la familia MedGemma de Google, una línea de modelos derivada de Gemma y adaptada al dominio médico mediante entrenamiento adicional con datos sanitarios. La arquitectura subyacente es un transformer multimodal que combina un codificador de imagen con un decodificador de lenguaje, aunque los detalles concretos del codificador visual, la política de atención y la composición exacta del dataset de ajuste no están disponibles en la información proporcionada.

El ajuste realizado por HSJ-Lab se orienta específicamente a radiología, ecografía y medical VQA, según los tags del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las heredadas del modelo base. El formato de distribución es GGUF, lo que sugiere que el ajuste se empaquetó para inferencia con llama.cpp.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de pares imagen-texto.
- Interpretación de imágenes médicas en dominios de radiología y ecografía (según los tags del repositorio).
- Respuesta visual a preguntas (medical VQA): responder preguntas en lenguaje natural sobre una imagen médica dada.
- Conversación multi-turno (tag "conversational"), con soporte para diálogos con contexto de imagen.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue mediante APIs compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking", visión adicional, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación en medical VQA: el modelo permite experimentar con pipelines de pregunta-respuesta sobre imágenes médicas en entornos académicos, aprovechando su naturaleza research-only para estudios comparativos de modelos visión-lenguaje en dominios clínicos.
- Prototipado de asistentes de radiología: en un contexto de laboratorio, se puede usar para generar descripciones preliminares de hallazgos en radiografías o ecografías y evaluar su calidad frente a anotaciones de expertos, sin uso diagnóstico.
- Anotación asistida de datasets médicos: el modelo puede preetiquetar imágenes con descripciones o respuestas candidatas que luego revisa un especialista, acelerando la construcción de corpus de imagen médica.
- Evaluación de sesgos y robustez en IA médica: al ser un modelo abierto (aunque con acceso restringido), sirve para estudiar cómo responde ante distintas modalidades de imagen y poblaciones, contribuyendo a la investigación sobre equidad en IA sanitaria.
- Docencia y formación: como herramienta didáctica para mostrar las capacidades y limitaciones actuales de los modelos visión-lenguaje en imagen médica, siempre con supervisión y sin uso clínico.
- Integración en pipelines de investigación con llama.cpp: al distribuirse en GGUF, puede desplegarse en entornos de laboratorio con GPUs de consumo o CPU para experimentos reproducibles y de bajo coste.
- Desarrollo de demos interactivas multilingües (inglés/chino): útil para equipos que trabajan en ambos idiomas y necesitan un prototipo conversacional sobre imágenes médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ≈3,88 mil millones de parámetros, una cuantización GGUF de 4 bits requeriría del orden de 2,5-3 GB solo para los pesos; en 8 bits, en torno a 4-5 GB; en FP16, aproximadamente 8 GB. Estas cifras son estimaciones basadas en el número de parámetros y no en mediciones publicadas.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo podría ejecutarse en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), así como en A100/H100 para despliegues de mayor throughput, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: probablemente sí, en función de la cuantización GGUF elegida, aunque no se dispone de confirmación oficial.
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y endpoints compatibles según los tags; vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Peeko-R3 | ≈3,88 B | no disponible | health-ai-developer-foundations (research-only) | Hugging Face, acceso restringido (gated) | Fine-tune de MedGemma 1.5-4B-IT, formato GGUF |
| google/medgemma-1.5-4b-it | ≈4 B (según modelo base) | no disponible | licencia de Google (Health AI Developer Foundations) | Hugging Face | Modelo base del que deriva Peeko-R3 |
| Gemma (familia base) | variable (2B, 7B, etc.) | variable según versión | Gemma Terms of Use | Hugging Face, ampliamente disponible | Modelos generalistas; no especializados en imagen médica |

La comparación con alternativas específicas de medical VQA de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el repositorio marca explícitamente "research-only" y "not-for-clinical-use". No debe emplearse para diagnóstico, triaje ni decisiones clínicas.
- Riesgo de alucinación: como todo modelo generativo, puede producir descripciones o respuestas plausibles pero incorrectas sobre imágenes médicas, con consecuencias potencialmente graves si se malinterpretan.
- Sesgos conocidos: no documentados en la información proporcionada; cabe esperar sesgos heredados del modelo base y del dataset de ajuste (poblaciones, modalidades de imagen, equipos).
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está disponible, lo que dificulta planificar usos con historiales largos o múltiples imágenes.
- Restricciones de licencia: la licencia health-ai-developer-foundations impone condiciones adicionales; el uso comercial puede estar restringido o requerir autorización. El acceso es gated y requiere aceptar condiciones en Hugging Face.
- Validación insuficiente: sin benchmarks publicados ni métricas clínicas, no es posible evaluar su fiabilidad objetiva frente a alternativas.
- Madurez del proyecto: 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario inexistentes.
- Producción: no recomendado para entornos de producción sanitaria sin validación externa, auditoría de sesgos y supervisión de especialistas.

## Enlaces

- Hugging Face: https://huggingface.co/HSJ-Lab/Peeko-R3
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
