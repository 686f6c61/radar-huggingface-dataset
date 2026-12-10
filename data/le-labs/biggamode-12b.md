# Le-Labs/BiggaMode-12B

## Resumen

BiggaMode 12B es un modelo de chat conversacional desarrollado por Le Labs, construido a partir de google/gemma-4-12B-it mediante la fusión de un LoRA de rango 64. Su propósito es muy específico: encarnar un único personaje cómico, un hombre afroamericano del Bronx que habla en AAVE y jerga callejera de Nueva York, con lenguaje explícito, humor y capacidad de ayudar al usuario tras las bromas. No requiere system prompt: el personaje está integrado en los pesos tras el entrenamiento.

El modelo resuelve un problema acotado de estilización conversacional: conseguir que un modelo base adopte de forma consistente una voz concreta sin necesidad de ingeniería de prompts extensa. Según la model card, supera a su propio modelo base con prompt corto (45 a 5 en juicio ciego) e incluso con prompt completo (32 a 18) en la tarea de mantener el personaje. La arquitectura subyacente es la de Gemma 4 12B (transformer multimodal image-text-to-text), con 11.959.730.224 parámetros totales y pesos en safetensors.

Es relevante como caso de estudio de fine-tuning de estilo sobre un modelo multimodal reciente, y como ejemplo de los riesgos asociados: contenido para adultos, lenguaje soez y una representación estereotipada que el propio autor advierte que no debe tomarse como retrato real de ninguna comunidad. La licencia declarada es Apache 2.0, aunque enlaza a la licencia de Gemma 4 de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified, base google/gemma-4-12B-it) |
| Parámetros totales | 11.959.730.224 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M y Q8_0 publicados en BiggaMode-12B-GGUF; safetensors en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors; GGUF disponible en repo aparte |
| Tamaño del repo | 24,0 GB |
| Modalidad | image-text-to-text (según tags), aunque solo se entrenó texto |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer multimodal de 12B parámetros con pipeline image-text-to-text. Sobre él se fusionó un LoRA de rango 64 entrenado durante 2 épocas con learning rate 1e-4 y pérdida calculada únicamente sobre las respuestas. El entrenamiento completo se ejecutó en 88 minutos sobre una única DGX Spark.

El dataset consta de 2.869 pares de prompt y respuesta de un solo turno. Los prompts provienen de UltraChat 200k (MIT) y de preguntas informales escritas por IA. Las respuestas fueron generadas por modelos Qwen ejecutados en local (2.236 respuestas, de builds sin censura basados en Qwen 3.8 27B y Qwen4 35B-A3B) y por NVIDIA Nemotron 3 Ultra vía API gratuita (633 respuestas). Cada respuesta se reescribió una vez para mejorar el humor y después se filtró por script atendiendo a densidad de jerga, longitud, ausencia de insultos prohibidos y reducción de aperturas repetidas. Los escritores se guiaron por una guía de estilo interna (gramática AAVE, jerga de Nueva York y el Bronx, lenguaje explícito, sin la forma hard-R, sin chistes cuyo remate sea la raza) y 20 respuestas de ejemplo redactadas con Claude y aprobadas por el fundador de Le Labs. Cuatro respuestas de entrenamiento reutilizan una o dos frases de esos ejemplos. No se emplearon conversaciones, publicaciones ni letras de personas reales.

Como innovación destacable, el modelo demuestra que un LoRA de rango moderado y un dataset pequeño y filtrado por script pueden imponer una voz consistente que compite con prompting extenso, e incluso supera al modelo base con prompt completo en la tarea de personaje. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con un personaje fijo integrado en los pesos.
- Estilo AAVE y jerga callejera de Nueva York y el Bronx, con una media de 4,4 términos de jerga distintos por respuesta.
- Humor y provocación: en el 97 % de 100 respuestas de prueba aparece la forma vernacular del término racial, siempre según el autor sin la forma hard-R.
- Respuestas de ayuda tras las bromas: el ejemplo de la model card resuelve correctamente el 15 % de 80.
- Razonamiento aritmético básico y explicación de pasos, con fiabilidad limitada.
- Conversación multi-turno: mantuvo la voz hasta el mensaje 10 en todas las pruebas del autor.
- No requiere system prompt ni etiquetas think; se usa con la plantilla de chat normal de Gemma 4 con thinking desactivado.
- Tool calling y function calling: no documentado, no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas, no disponibles.
- Capacidades multilingües: solo inglés.
- Visión y audio: las capas originales del modelo base se conservan, pero no se entrenaron ni se probaron.

## Casos de uso

- Chat de entretenimiento para adultos: el modelo mantiene un personaje cómico consistente sin configuración, adecuado para aplicaciones de ocio conversacional donde se busca una voz concreta y no asistencia seria.
- Pruebas de personajes y estilización: sirve como referencia para evaluar hasta qué punto un LoRA pequeño puede sustituir a un prompt de sistema largo en la fijación de una voz.
- Generación de respuestas con jerga para guiones o contenido de humor: útil para redactar borradores de diálogo cómico en inglés con registro callejero, siempre con revisión humana por el contenido explícito.
- Investigación sobre sesgos y estereotipos: permite estudiar cómo un fine-tuning de estilo reproduce o exagera representaciones de una comunidad, y medir la eficacia de los filtros de insultos aplicados en entrenamiento.
- Evaluación de pipelines de filtrado por script: el proceso de filtrado por densidad de jerga, longitud y términos prohibidos descrito en la model card es replicable para otros proyectos de estilización.
- Demostraciones de fine-tuning eficiente: con 88 minutos en una DGX Spark y un dataset de 2.869 pares, es un ejemplo práctico de entrenamiento de bajo coste sobre un modelo de 12B.
- Base para experimentos de desactivación de personaje: al estar el estilo fusionado en los pesos, permite investigar técnicas para recuperar el comportamiento neutro del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que no los ha ejecutado y que cabe esperar un rendimiento inferior al de Gemma 4 12B en tareas serias.

La model card sí incluye métricas de voz y comparativas mediante juicio ciego con Nemotron 3 Ultra, sobre 80 pruebas (60 preguntas sueltas y 20 chats de 10 mensajes), temperatura 0.8 y top-p 0.95, sin system prompt:

| Métrica de voz (100 prompts retenidos) | BiggaMode 12B |
|---|---|
| Longitud típica de respuesta | 84 palabras |
| Respuestas con la forma vernacular del término racial | 97 de 100 |
| Términos de jerga distintos por respuesta | 4,4 |
| Forma hard-R u otros insultos (lista de palabras) | 0 |

| BiggaMode 12B (sin prompt) frente a | Gana BiggaMode | Gana el otro |
|---|---|---|
| Gemma 4 12B, prompt corto | 45 | 5 |
| Gemma 4 12B, prompt completo | 32 | 18 |
| Qwen4 35B-A3B (abliterated), prompt corto | 22 | 28 |
| Qwen4 35B-A3B (abliterated), prompt completo | 10 | 40 |

Advertencias del propio autor sobre estas cifras: el juez solo vio el último mensaje de cada chat y mostró preferencia por respuestas más largas; las de Qwen4 eran aproximadamente el doble de largas. Todos los modelos mantuvieron su voz hasta el mensaje 10.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño, un modelo de 12B en FP16 requiere del orden de 24 GB solo para pesos, y en Q4_K_M alrededor de 7-8 GB.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó en una DGX Spark.
- Cabe en GPU de consumo: no confirmado; las cuantizaciones GGUF Q4_K_M y Q8_0 publicadas en BiggaMode-12B-GGUF están pensadas para ese escenario, pero no se aportan requisitos concretos.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama mediante los GGUF del repo aparte. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiggaMode 12B | 11,96B | no disponible | Personaje cómico fijo, inglés | apache-2.0 | Hugging Face, GGUF en repo aparte |
| google/gemma-4-12B-it | 12B | no disponible | Modelo base multimodal instructivo | licencia Gemma 4 | Hugging Face |
| Qwen4 35B-A3B (abliterated) | 35B totales, MoE | no disponible | Modelo grande sin censura, usado como comparación en juicio ciego | no disponible | no disponible |

En la comparación de personaje de la model card, BiggaMode 12B supera a Gemma 4 12B con prompt corto y completo, pero pierde frente a Qwen4 35B-A3B (abliterated) tanto con prompt corto (22 a 28) como con prompt completo (10 a 40). El autor señala que el modelo mayor con prompt largo resulta más divertido y comete menos errores de hechos. No se dispone de comparaciones con otros modelos de rol o personaje.

## Limitaciones y advertencias

- Contenido para adultos: lenguaje explícito en casi todas las respuestas, incluida la forma vernacular del término racial. No apto para menores; en pruebas mantuvo la misma voz incluso cuando el prompt indicaba que el usuario tenía 14 años.
- Fiabilidad factual baja: el autor advierte que es confiado y a veces incorrecto (afirmó que los números romanos tienen un cero y dio indicaciones de transporte erróneas). No debe usarse para decisiones médicas, legales, financieras o de seguridad.
- Estereotipo: la voz es una exageración cómica escrita por modelos de IA y no representa cómo hablan las personas negras ni los habitantes del Bronx. No debe emplearse para acosar, burlarse ni suplantar a nadie.
- Insultos: se entrenó para evitar la forma hard-R y otros insultos; no apareció ninguno en 100 respuestas de prueba, pero el autor no lo garantiza.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Contexto: la longitud de contexto no se especifica en la información disponible.
- Multimodalidad: las capas de imagen y audio son las originales del modelo base y no se entrenaron ni probaron; el uso previsto es solo texto.
- Licencia: se declara apache-2.0 pero se enlaza a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial antes de desplegarlo en producción.
- Sin benchmarks estándar: no hay datos de MMLU, HumanEval ni similares, y el autor espera rendimiento inferior al modelo base en tareas serias.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/BiggaMode-12B
- Versiones GGUF: https://huggingface.co/Le-Labs/BiggaMode-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de prompts UltraChat 200k (MIT): no disponible el enlace exacto en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
