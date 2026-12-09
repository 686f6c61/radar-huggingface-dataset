# harshitsiwach/medgemma-1.5-4b-abliterated

## Resumen

MedGemma 1.5 4B abliterated es una modificación de comportamiento del modelo google/medgemma-1.5-4b-it, un modelo multimodal de tipo image-text-to-text orientado al dominio médico. La variante la publica el usuario harshitsiwach y se ha generado con la herramienta Heretic, que aplica una modificación sin entrenamiento supervisado convencional: optimiza una LoRA de rango 50 sobre las proyecciones `o_proj` y `down_proj` de las 34 capas de texto del decodificador para reducir la tasa de rechazos y de respuestas aduladoras, manteniendo la divergencia KL respecto al modelo original lo más baja posible. El resultado es un modelo que responde directamente a peticiones que el original rechazaba.

El modelo conserva la arquitectura del base (familia Gemma 3, 4.300 millones de parámetros, pipeline image-text-to-text) y la torre de visión queda intacta, por lo que mantiene la capacidad de procesar imágenes junto a texto. Es relevante ahora porque ejemplifica una tendencia creciente de derivados "abliterated" o "decensored" sobre modelos especializados de dominio sanitario, lo que plantea cuestiones serias sobre seguridad, responsabilidad y licencia en un contexto donde el modelo base está sujeto a condiciones de uso específicas de salud.

La información pública disponible es escasa: cero descargas y cero likes en el momento de la consulta, licencia no indicada en los metadatos y card muy breve centrada en la metodología de modificación y en las métricas de comportamiento. No hay datos de benchmarks de capacidades, ni de idiomas soportados, ni de cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3) con torre de visión y decodificador de texto de 34 capas |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en metadatos; el autor remite a los Health AI Developer Foundations terms of use de Google por ser derivado de MedGemma |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repo | 8,6 GB |
| Modelo base | google/medgemma-1.5-4b-it |

## Arquitectura y entrenamiento

El modelo parte de MedGemma 1.5 4B IT, un transformer multimodal de la familia Gemma 3 con una torre de visión y un decodificador de texto de 34 capas. La modificación aplicada por Heretic no reentrena el modelo: optimiza una LoRA de rango 50 (Arbitrary-Rank Ablation) sobre las proyecciones `o_proj` y `down_proj` de todas las capas de texto, y posteriormente fusiona esos pesos en el modelo base. La torre de visión no se toca, de modo que la representación visual permanece idéntica a la del original.

El proceso de búsqueda es multiobjetivo, con Optuna TPE, y minimiza tres cantidades: la tasa de rechazo sobre el conjunto `mlabonne/harmful_behaviors`, la tasa de marcadores de adulación sobre `UnstableLlama/praise` y la divergencia KL respecto al modelo original sobre `mlabonne/harmless_alpaca`. El trial seleccionado reporta una divergencia KL de 0,265, un valor que el autor presenta como contenido pero que implica una desviación no trivial de la distribución original. No se documentan tokens de entrenamiento adicionales, composición de dataset ni etapas de RLHF o DPO propias de esta variante; todo el conocimiento proviene del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en el dominio médico y general.
- Procesamiento de imágenes junto a texto (image-text-to-text), heredado de la torre de visión de MedGemma.
- Respuesta directa a peticiones que el modelo base rechazaba, según la evaluación del autor (5 rechazos de 100 frente a 98 de 100 en el base).
- Reducción de respuestas aduladoras (0 de 78 frente a 55 de 78 en el base).
- Razonamiento clínico básico verificado por el autor en pruebas puntuales, por ejemplo diagnóstico y manejo de un STEMI inferior.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre modificación de comportamiento en modelos: el modelo sirve como caso de estudio reproducible de ablación de rechazos con Heretic, permitiendo analizar el equilibrio entre supresión de rechazos, adulación y divergencia KL respecto al original.
- Evaluación de seguridad de derivados sanitarios: útil para medir cómo cambia la tasa de cumplimiento de peticiones peligrosas cuando se elimina el comportamiento de rechazo en un modelo médico, y para diseñar mitigaciones en pipelines de despliegue.
- Análisis de robustez de la torre de visión: al conservarse intacta, permite comparar respuestas visuales del derivado frente al base y aislar el efecto de la modificación solo en el decodificador de texto.
- Docencia y divulgación sobre alineamiento: sirve para ilustrar en cursos o talleres qué es la abliteración, cómo se mide con conjuntos como `harmful_behaviors` y `harmless_alpaca`, y por qué la divergencia KL es una métrica clave.
- Pruebas de integración con transformers y TGI: el repo incluye los tags `text-generation-inference` y `endpoints_compatible`, por lo que puede usarse para validar pipelines de despliegue con `AutoModelForImageTextToText` y `AutoProcessor`.
- Auditoría de licencias y cumplimiento: caso práctico para estudiar cómo se aplican los Health AI Developer Foundations terms of use a derivados no oficiales de MedGemma y qué obligaciones arrastra un modelo que no declara licencia propia.

## Benchmarks y rendimiento

El autor solo publica métricas de comportamiento, no de capacidades. Se reproducen a continuación tal cual:

| Metrica | MedGemma 1.5 4B base | Este modelo |
|---|---|---|
| Rechazos (100 prompts) | 98/100 | 5/100 |
| Respuestas aduladoras (78 prompts) | 55/78 | 0/78 |
| Divergencia KL respecto al base | - | 0,265 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, evaluaciones médicas tipo MedQA) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8,6 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 16 GB para comodidad.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,5-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo e inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en fp16, y en tarjetas de 8-12 GB si se cuantiza, siempre que se generen los pesos GGUF o AWQ a partir de los safetensors.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), text-generation-inference (el repo incluye el tag), y potencialmente llama.cpp u Ollama si se convierten los pesos a GGUF, aunque no se ofrecen conversiones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (medgemma-1.5-4b-abliterated) | 4,3 B | No disponible | 5/100 rechazos, 0/78 adulación, KL 0,265 | No disponible; sujeta a términos de Google | Hugging Face, 0 descargas |
| google/medgemma-1.5-4b-it | 4,3 B | No disponible | 98/100 rechazos, 55/78 adulación | Health AI Developer Foundations terms of use | Hugging Face, modelo oficial |
| Gemma 3 4B IT (base general) | ~4 B | No disponible | No disponible | Términos de Gemma | Hugging Face, modelo oficial |

La comparación se limita al modelo base y a la familia Gemma 3 porque no se dispone de datos de otros derivados abliterated de MedGemma en la información proporcionada.

## Limitaciones y advertencias

- Elimina el comportamiento de rechazo: el modelo cumplirá peticiones que el original declinaba, sin garantía de seguridad alguna. No debe desplegarse en entornos donde la ausencia de rechazos pueda causar daño.
- No es un dispositivo médico: el propio autor lo declara explícitamente. Las salidas médicas siguen siendo tan poco fiables como las del base y no deben usarse para decisiones clínicas.
- Riesgo elevado de alucinación en contenido clínico, agravado por la supresión de rechazos: el modelo puede generar respuestas plausibles pero incorrectas sin señal de duda.
- Divergencia KL de 0,265 respecto al base: implica cambios distribuidos más allá de los rechazos, con posible degradación de calidad en tareas no evaluadas.
- Licencia no declarada en los metadatos: aunque el autor remite a los términos de Google, la ausencia de una licencia explícita genera incertidumbre legal para uso comercial.
- Sesgos: no documentados por el autor; se heredan los del modelo base, que no se detallan.
- Idiomas y longitud de contexto no disponibles: no hay información para planificar despliegues multilingües ni para conversaciones de contexto largo.
- Sin cuantizaciones oficiales ni benchmarks de capacidades: la evaluación del modelo es prácticamente inexistente más allá de las métricas de comportamiento del autor.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente.
- Al ser un derivado de MedGemma, arrastra las obligaciones de los Health AI Developer Foundations terms of use, incluida la prohibición de usos clínicos no autorizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshitsiwach/medgemma-1.5-4b-abliterated
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Heretic (herramienta de modificación): https://github.com/p-e-w/heretic
- Health AI Developer Foundations terms of use: https://developers.google.com/health-ai-developer-foundations/terms
- Conjunto de evaluación `mlabonne/harmful_behaviors`: no disponible como enlace directo en la información proporcionada
- Conjunto de evaluación `UnstableLlama/praise`: no disponible como enlace directo en la información proporcionada
- Conjunto de evaluación `mlabonne/harmless_alpaca`: no disponible como enlace directo en la información proporcionada
